"""Exercise the second edition as shipped, with a fresh browser and no public network."""
import argparse
import csv
import math
import threading
from contextlib import contextmanager
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
ZIP = ROOT/"releases/prime-spectra-netlify-v2.zip"


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@contextmanager
def local_site(folder):
    handler = partial(QuietHandler, directory=folder)
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        worker = threading.Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/"
        finally:
            server.shutdown()
            worker.join()


def unpack(folder):
    with ZipFile(ZIP) as source:
        assert source.testzip() is None
        assert len(source.namelist()) == len(set(source.namelist())) == 27
        for name in source.namelist():
            path = PurePosixPath(name)
            assert not path.is_absolute() and ".." not in path.parts and "\\" not in name
            assert ":" not in name and name.isascii()
            target = folder/name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(source.read(name))
    originals = [f for f in (ROOT/"site").rglob("*") if f.is_file()]
    assert len(originals) == 14
    for original in originals:
        name = original.relative_to(ROOT/"site")
        if str(name) == "index.html":
            name = "original.html"
        assert (folder/name).read_bytes() == original.read_bytes(), name


def check_table(page, folder):
    # Read every visible result, without referring to the page's JS data object.
    rendered = page.evaluate("""() => {
        const q = s => document.querySelector(s), rows = [];
        for (const page of document.querySelectorAll('#pages button')) {
            page.click();
            for (const b of document.querySelectorAll('#numbers button')) {
                b.click();
                if (b.tabIndex !== 0 || b.getAttribute('aria-current') !== 'true')
                    throw Error('Lost selection');
                rows.push([+b.dataset.n,b.className,q('#selected').textContent,
                            q('#weight').textContent,q('#enclosure').textContent,
                            q('#rival').textContent]);
            }
        }
        return rows;
    }""")
    with (folder/"files/recovered.csv").open(encoding="utf-8") as data:
        expected = list(csv.DictReader(data))
    assert len(rendered) == len(expected) == 499
    for n, (row, ref) in enumerate(zip(rendered, expected), 2):
        i, kind, title, weight, bounds, rival = row
        assert n == int(ref["n"]) == i
        e = int(ref["exponent"])
        code, name = [("other", "Composite"), ("prime", "Prime"),
                      ("power", "Prime power")][min(e, 2)]
        assert kind == code and title == f"{n} · {name}"
        lo = Decimal(ref["lower"]).quantize(Decimal("0.000001"), rounding=ROUND_FLOOR)
        hi = Decimal(ref["upper"]).quantize(Decimal("0.000001"), rounding=ROUND_CEILING)
        assert bounds.replace("−","-") == f"[{lo:.6f}, {hi:.6f}]", n
        choices = [0.] + [math.log(n)/j for j in range(1,n.bit_length())]
        assert [j for j,x in enumerate(choices) if float(lo) <= x <= float(hi)] == [e]
        def formula(j):
            return (f"log({n})" + (f" / {j}" if j>1 else "") +
                    f" ≈ {choices[j]:.5f}") if j else "0"
        assert weight == f"Λ({n}) = " + formula(e)
        close = min((j for j in range(len(choices)) if j!=e), key=lambda j: abs(choices[e]-choices[j]))
        assert rival == formula(close), n


def controls(page, mobile=False):
    loc = page.locator
    assert loc("#wheel path").count() == 499
    assert loc("#dial-number").text_content() == "95"
    assert loc("#selected").inner_text() == "348 · Composite"
    # Mark 499 has a unique position on the outside ring.
    mark = loc("#wheel path").nth(497)
    if mobile:
        mark.tap()
        assert page.url.endswith("#proof")
    else:
        mark.hover()
        assert loc("#dial-number").text_content() == "499"
        mark.click()
        assert page.url.endswith("#table")
    assert loc("#selected").inner_text() == "499 · Prime"
    loc("#forward").click()
    assert loc("#forward").is_disabled() and loc("#jump").input_value() == "500"
    loc("#back").click()
    loc("#jump").fill("1")
    assert not loc("#jump").evaluate("node => node.checkValidity()")
    loc("#jump").fill("2")
    loc("#finder button").click()
    assert loc("#back").is_disabled() and loc("#selected").inner_text() == "2 · Prime"
    loc('button[data-jump="256"]').click()
    assert "exponent 8" in loc("#explain").inner_text()
    loc('button[data-n="256"]').click()
    for key,n in (("ArrowLeft",255),("PageDown",355),("ArrowUp",345),("End",500),("Home",2)):
        page.keyboard.press(key)
        assert page.evaluate("document.activeElement.dataset.n") == str(n)
    loc("#inspect348").click()
    assert loc("#selected").inner_text() == "348 · Composite"
    if mobile:
        assert page.url.endswith("#proof")
        loc('button[data-n="349"]').tap()
        assert loc("#picked").inner_text() == "349 · Prime"
        loc(".compact a").tap()
        assert page.url.endswith("#proof")
    slider = loc("#bits")
    assert loc("#last").inner_text() == "119"
    slider.press("Home")
    assert loc("#last").inner_text() == "3"
    slider.press("End")
    assert loc("#last").inner_text() == "500"
    canvas = loc("#precision-chart")
    width = canvas.evaluate("el => el.clientWidth")
    canvas.click(position={"x":37+(width-56)*704/800, "y":43})
    assert loc("#bit-value").inner_text() == "704" and loc("#last").inner_text() == "458"
    slider.press("ArrowRight")
    assert loc("#bit-value").inner_text() == "720" and loc("#last").inner_text() == "500"
    for summary in loc("details summary").all():
        summary.click()
        assert summary.evaluate("s => s.parentElement.open")
    assert "715 fractional bits" in loc("#precision .reading").inner_text()


def sizes(page, folder):
    with (folder/"files/precision.csv").open(encoding="utf-8") as f:
        expected = [[r["fraction_bits"],r["last_unique"]] for r in csv.DictReader(f)]
    for width in (1440,1280,1081,1024,891,890,800,761,760,600,491,490,390,375,360,320):
        page.set_viewport_size({"width":width,"height":900})
        output = page.evaluate("""async () => {
            await document.fonts.ready;
            await new Promise(requestAnimationFrame);
            const q = s => document.querySelector(s), slider=q('#bits'), result=[];
            if(document.documentElement.scrollWidth > innerWidth)
                throw Error('Page overflow at '+innerWidth);
            for(let k=0;k<19;k++){
                slider.value=k;
                slider.dispatchEvent(new Event('input'));
                const svg=q('#precision-chart'), a=q('.selected-label').getBoundingClientRect();
                const box=svg.getBoundingClientRect();
                if(a.left<box.left || a.right>box.right || a.top<box.top || a.bottom>box.bottom)
                    throw Error('Chart label outside plot at '+innerWidth+', run '+k);
                for(const mark of svg.querySelectorAll('circle')){
                    const b=mark.getBoundingClientRect();
                    if(a.left < b.right && a.right > b.left && a.top < b.bottom && a.bottom > b.top)
                        throw Error('Chart label covers a point at '+innerWidth+', run '+k);
                }
                result.push([q('#bit-value').textContent,q('#last').textContent]);
            }
            return result
        }""")
        assert output == expected, width


def original(page, base):
    page.goto(base+"#experiment")
    page.wait_for_url("**/original.html#experiment")
    loc = page.locator
    loc("#mods button").last.click()
    assert "Missed 107, 193" in loc("#outcome").inner_text()
    loc("#threshold").evaluate("s => {s.value=0.62;s.dispatchEvent(new Event('input'))}")
    assert loc("#outcome").inner_text() == "Found all 28 primes. No composite crossed the threshold."
    loc("#reset").click()
    assert loc("#out").inner_text() == "0.75"
    assert loc('#mods [aria-pressed="true"]').inner_text() == "6"
    assert loc("#readout").inner_text().startswith("127 ·")
    w = loc("#plot").evaluate("svg => svg.clientWidth")
    loc("#plot").click(position={"x":33+(w-46)*93/150,"y":50})
    assert loc("#readout").inner_text().startswith("193 ·")


def run(browser, folder, base):
    errors = []
    for mobile in (False, True):
        context = browser.new_context(viewport={"width":390 if mobile else 1440,"height":900},
                                      is_mobile=mobile, has_touch=mobile)
        page = context.new_page()
        page.set_default_timeout(6500)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("response", lambda r: errors.append(r.url) if r.status>=400 else None)
        def local_only(route):
            if route.request.url.startswith((base,folder.as_uri()+"/")):
                route.continue_()
            else:
                errors.append(route.request.url)
                route.abort()
        page.route("**/*",local_only)
        page.goto((folder/"index.html").as_uri() if mobile else base)
        page.evaluate("document.fonts.ready")
        controls(page,mobile)
        if not mobile:
            check_table(page,folder)
            for link in page.locator("a[download]").all():
                path = link.get_attribute("href")
                with page.expect_download() as event:
                    link.click()
                assert event.value.path().read_bytes() == (folder/path).read_bytes(), path
            for link in page.locator(".downloads a[href$='.pdf']").all():
                path = link.get_attribute("href")
                resp = context.request.get(base+path)
                assert resp.ok and resp.body() == (folder/path).read_bytes()
                assert resp.body().startswith(b"%PDF-")
            sizes(page,folder)
        original(page,base)
        context.close()
    assert not errors, errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--channel",default="chrome",choices=("chrome","msedge","chromium"))
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without -O, checks require assertions")
    with TemporaryDirectory() as tmp, sync_playwright() as p:
        folder = Path(tmp).resolve()
        unpack(folder)
        with local_site(folder) as base:
            browser = p.chromium.launch(channel=args.channel,headless=True)
            try:
                run(browser,folder,base)
                print(f"{args.channel} {browser.version} passed the offline and local HTTP tests")
                print("499 intervals, 19 precision runs at 16 widths, old experiment, links and downloads")
            finally:
                browser.close()
