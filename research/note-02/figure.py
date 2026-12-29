"""Render the fresh interval in the second note. Requires reportlab."""
import csv
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

here = Path(__file__).resolve().parent
fonts = here.parents[1] / "source/fonts"
for name, kind in [("Lato", "400Regular"), ("Bold", "700Bold")]:
    pdfmetrics.registerFont(TTFont(name, str(fonts / f"Lato_{kind}.ttf")))
with (here / "scores-251-500.csv").open(encoding="utf-8") as data:
    rows = [(int(r["n"]), float(r["score"]), r["isprime"] == "True") for r in csv.DictReader(data)]
assert [n for n, y, p in rows] == list(range(251,501))
assert sum(p for n,y,p in rows)==42 and sum(y>.75 and not p for n,y,p in rows)==8
out = here / "tmp/pdfs"
out.mkdir(exist_ok=True, parents=True)
c = canvas.Canvas(str(out / "scores.pdf"), pagesize=(482,203), invariant=1)
c.setTitle("Zero-only score for 251 through 500")
ink, teal, orange, gray, grid = map(HexColor, ["#142E42","#007475","#BB431C","#637888","#D4DEDE"])


def text(x,y,label,color=ink,sz=9,align="left",bold=False):
    c.setFont("Bold" if bold else "Lato",sz)
    c.setFillColor(color)
    {"left":c.drawString,"right":c.drawRightString,"mid":c.drawCentredString}[align](x,y,str(label))


def line(x,y,u,v,color=grid,width=.6):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x,y,u,v)


def marker(x,y,k):
    c.setFillColor([gray,teal,orange][k])
    if k==2:
        c.saveState()
        c.translate(x,y)
        c.rotate(45)
        c.rect(-2.15,-2.15,4.3,4.3,stroke=0,fill=1)
        c.restoreState()
    elif k==1:
        c.circle(x,y,2.15,stroke=0,fill=1)
    else:
        c.circle(x,y,1.15,stroke=0,fill=1)


X = lambda x: 27+(x-250)*444/250
Y = lambda y: 22+89*y
text(0,191,"Estimated mass divided by log n",ink,10,bold=True)
for j,l,x in [(1,"prime",221),(0,"composite below cut",274),(2,"false positive",398)]:
    marker(x,194,j)
    text(x+7,191,l)
for v in [0, .5, .75, 1, 1.5]:
    if v==.75:
        c.setDash(3,2)
    line(27,Y(v),472,Y(v),ink if v==.75 else grid)
    c.setDash()
    text(21,Y(v)-3,f"{v:g}",ink if v==.75 else gray,8.3,"right",v==.75)
for n in range(250,501,25):
    line(X(n),19,X(n),16)
    text(X(n),5,n,gray,8.3,"mid")
for n,y,p in rows:
    marker(X(n),Y(y),1 if p else 2 if y>.75 else 0)
for n,y,p in rows:
    if n==348:
        text(X(n)+6,Y(y)-3,"348",orange,9,bold=True)
c.save()
