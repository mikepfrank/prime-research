"""Test the actual ZIP offline and on loopback. Requires Playwright and Chrome."""

from contextlib import contextmanager, redirect_stdout
from functools import partial
from hashlib import sha256
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import io
import json
from math import isqrt
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
from threading import Thread
from zipfile import ZipFile

from playwright.sync_api import sync_playwright
from build import NEW, NOTE, archive, content


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@contextmanager
def local(folder):
    with ThreadingHTTPServer(("127.0.0.1",0), partial(Handler,directory=folder)) as web:
        thread = Thread(target=web.serve_forever,daemon=True)
        thread.start()
        try:
            yield "http://127.0.0.1:"+str(web.server_port)+"/"
        finally:
            web.shutdown()
            thread.join()


def boxes_and_roots(page):
    table = page.evaluate("""() => {
      const s=document.getElementById("side"), out=[];
      for (let n=3;n<=30;n++) {
        s.value=String(n);
        s.dispatchEvent(new Event("input"));
        out.push(["left","right"].map(id=>[
          +document.getElementById(id+"-count").textContent,
          document.querySelectorAll("#"+id+"-plot circle").length,
          document.querySelectorAll("#"+id+"-plot line").length]));
      }
      return out;
    }""")
    for n,row in enumerate(table,3):
        for side,z in zip(row,[367,175]):
            rem = len({(u-z*d)%729 for d in range(n) for u in range(n)})
            assert side == [rem,n*n,n*n-rem]
    assert table[7][0][0]==60 and table[7][1][0]==100
    assert next(i for i,r in enumerate(table,3) if r[1][2])==26
    page.locator("#side").press("Home")
    page.locator("#side").press("ArrowRight")
    assert page.locator("#left-count").text_content()=="16"
    data = page.evaluate("""() => {
      const val=id=>document.getElementById(id).textContent;
      return Array.from(document.querySelectorAll("#numbers button"), b=>{
        b.click();
        return [+b.dataset.n,b.className,val("real"),val("residue"),val("cost"),
                val("decision"),val("why"),b.getAttribute("aria-pressed")];
      });
    }""")
    assert [r[0] for r in data]==list(range(-9,65))
    q = 6561
    for x,tag,real,residue,cost,decision,why,pressed in data:
        assert pressed=="true" and real==("Yes" if x>=0 else "No")
        roots = [r for r in range(q) if (r*r-x)%q==0]
        if roots:
            # Check all pairs by increasing radius, without choosing closest residues.
            size = next(h for h in range(1,82)
                        if any((r*d)%q in (u%q,(-u)%q)
                               for r in roots for d in range(1,h+1)
                               for u in ([h] if d<h else range(h+1))))
            assert int(residue.replace(",","")) in roots and int(cost)==size
        else:
            assert residue=="None" and cost=="No match"
        square = x>=0 and isqrt(x)**2==x
        assert decision==("Yes, y = "+str(isqrt(x)) if square else "No")
        assert tag==("exact" if square else "local" if roots else "none")
        assert why and ("remainder -" not in why)
    page.locator("#reset-root").click()
    assert page.locator("#cost").text_content()=="75"
    page.locator("#numbers [data-n='7']").press("ArrowRight")
    assert page.locator("#equation").text_content()=="y² = 8"
    assert page.locator("#numbers button:focus").text_content()=="8"
    print("Both plots at 28 sizes, 74 rational tests and keyboard controls passed.")


def subsets(page):
    numbers = set(range(8,65))
    primes = {n for n in numbers if all(n%j for j in range(2,isqrt(n)+1))}
    rows = {n: bounds for n,*bounds in json.loads((NOTE/"cells.json").read_text())["cells"]}
    choices = {
        "local":sorted(numbers & {r*r%6561 for r in range(6561)}),
        "all":sorted(numbers),
        "square":sorted(n for n in numbers if isqrt(n)**2==n),
        "plus":sorted(n for n in numbers if isqrt(n-1)**2==n-1),
        "short":list(range(8,21)),
        "none":[]
    }
    assert page.locator("#prime-count").text_content()=="6"
    page.locator("#show-errors").click()
    rng = Random(20261230)
    cases = list(choices.values()) + [[j] for j in sorted(numbers)] + [
        sorted(primes),sorted(numbers-primes),[]] + [
        sorted(rng.sample(sorted(numbers),rng.randrange(58))) for _ in range(50)]
    out = page.evaluate("""([keys,sets]) => {
      const buttons=Array.from(document.querySelectorAll('#choices button'));
      const text=id=>document.getElementById(id).textContent;
      const ids=filter=>buttons.filter(filter).map(b=>+b.dataset.n);
      return sets.map((s,i)=>{
        if (i<keys.length) document.querySelector('[data-mask="'+keys[i]+'"]').click();
        else for (const b of buttons)
          if ((b.getAttribute('aria-pressed')==='true')!==s.includes(+b.dataset.n)) b.click();
        return [
          ids(b=>b.getAttribute('aria-pressed')==='true'),+text('prime-count'),
          +text('missed'),+text('extra'),text('interval'),text('contrast'),
          ids(b=>b.classList.contains("miss")),ids(b=>b.classList.contains("extra")),
          document.querySelector('[data-mask][aria-pressed=true]')?.dataset.mask || null
        ];
      });
    }""",[list(choices),cases])

    def display(lo,hi):
        def label(n):
            return f"{n/100000:.5f}".replace("-","−")
        return "["+label(lo//10**7)+", "+label(-(-hi//10**7))+"]"

    for sel,(actual,k,m,e,iv,contrast,miss,extra,preset) in zip(cases,out,strict=True):
        assert sel==actual and k==len(primes.intersection(sel)) and m==14-k and e==len(sel)-k
        assert miss==sorted(primes.difference(sel)) and extra==sorted(set(sel)-primes)
        assert preset==next((name for name,s in choices.items() if s==sel),None)
        a,b,c,d,u,v=[sum(rows[n][j] for n in sel) for j in range(6)]
        assert a<=k*10**12<=b and iv.endswith(display(a,b))
        assert display(u,v) in contrast and display(c,d) in contrast
    page.locator("[data-mask=none]").click()
    page.locator("#choices [data-n='10']").press("ArrowRight")
    page.keyboard.press("Enter")
    assert page.locator("#prime-count").text_content()=="1"
    page.locator("#show-errors").click()
    assert not page.locator(".extra,.miss").count()
    print(len(cases),"selections incl. all singletons, presets, mismatch markers and rounding passed.")


def check_browser(browser, url, detailed):
    page = browser.new_page()
    issues = []
    aborted,loaded = set(),set()
    def failed(r):
        # Legacy fragments issue location.replace during initial parsing.
        # Canceled fetches must succeed elsewhere in this same browser run.
        if r.failure=="net::ERR_ABORTED" and r.resource_type!="document":
            aborted.add(r.url)
        else:
            issues.append((r.url,r.failure))

    def assets_ready():
        assert page.evaluate("""async()=>{
          await document.fonts.ready;
          await Promise.all(Array.from(document.images, img=>img.decode()));
          return Array.from(document.images).every(img=>img.complete && img.naturalWidth>0)
                 && Array.from(document.fonts).every(f=>f.status!=='error');
        }""")

    page.on("pageerror",lambda e:issues.append(str(e)))
    page.on("requestfailed",failed)
    page.on("requestfinished",lambda r:loaded.add(r.url))
    page.on("response",lambda r:issues.append((r.url,r.status)) if r.status>=400 else None)
    page.on("request",lambda r:issues.append(r.url) if not r.url.startswith(url) else None)
    page.goto(url+"index.html")
    assets_ready()
    assert page.locator("#prime-count").text_content()=="6"
    for w in (320,360,375,390,480,610,611,768,850,851,900,1080,1280,1440,1920):
        page.set_viewport_size({"width":w,"height":860})
        for expanded in [True,False]:
            dims = page.evaluate("""open=>{
                document.querySelectorAll('details').forEach(b=>b.open=open);
                const buttons=[...document.querySelectorAll('.numbers button')];
                return [document.documentElement.scrollWidth,
                        Math.min(...buttons.map(b=>b.getBoundingClientRect().width)),
                        Math.max(...buttons.map(b=>b.scrollWidth-b.clientWidth))];
            }""",expanded)
            assert dims[0]<=w and dims[1]>=30 and dims[2]<=1, (w,dims)
    if detailed:
        boxes_and_roots(page)
        subsets(page)
    else:
        page.locator("[data-mask=square]").click()
        assert page.locator("#prime-count").text_content()=="0"
    for anchor in ("experiment","table","proof","precision","note","files"):
        page.goto(url+"index.html#"+anchor,wait_until="commit")
        name="original" if anchor=="experiment" else "table"
        page.wait_for_url(url+name+".html#"+anchor)
        assert page.locator("#"+anchor).count()==1
        assets_ready()
    assert not (aborted-loaded),aborted-loaded
    assert not issues,issues
    page.close()
    print("File" if detailed else "Loopback", "passed 15 widths and 6 legacy anchors without external requests.")


def main():
    with redirect_stdout(io.StringIO()):
        data = archive(content())
    assert NEW.read_bytes()==data
    print("Rebuilt release exact match", sha256(data).hexdigest())
    with TemporaryDirectory() as tmp, sync_playwright() as p:
        folder=Path(tmp)
        with ZipFile(NEW) as z:
            z.extractall(folder)
        browser=p.chromium.launch(channel="chrome",headless=True)
        try:
            check_browser(browser,folder.as_uri()+"/",True)
            with local(tmp) as url:
                check_browser(browser,url,False)
            print("Chrome",browser.version,"passed.")
        finally:
            browser.close()


if __name__=="__main__":
    main()
