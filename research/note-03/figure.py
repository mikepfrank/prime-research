"""Two vector figures for the sequential recovery note."""
import csv
import math
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas


HERE = Path(__file__).resolve().parent
OUT = HERE/"tmp/pdfs"
OUT.mkdir(parents=True, exist_ok=True)
for name, variant in [("Lato","400Regular"), ("Strong","700Bold")]:
    pdfmetrics.registerFont(TTFont(name, str(HERE.parents[1]/"source/fonts"/f"Lato_{variant}.ttf")))
ink, teal, orange, gray, rule, soft = map(HexColor, [
    "#142e42", "#007475", "#ad401f", "#516775", "#cad9d6", "#e8f2f0"])
with (HERE/"precision.csv").open(encoding="utf-8") as f:
    precision = [(int(r["fraction_bits"]), int(r["last_unique"])) for r in csv.DictReader(f)]
with (HERE/"recovered.csv").open(encoding="utf-8") as f:
    numbers = [(int(r["n"]),int(r["exponent"])) for r in csv.DictReader(f)]
assert len(numbers) == 499 and len(precision) == 19
assert dict(precision)[720] == 500 and dict(precision)[512] == 119


def label(x, y, txt, col=ink, size=9, face="Lato", align="left"):
    c.setFillColor(col)
    c.setFont(face,size)
    {"left": c.drawString, "middle": c.drawCentredString, "right": c.drawRightString}[align](x,y,str(txt))


def line(x,y,u,v,col=rule,width=.6):
    c.setLineWidth(width)
    c.setStrokeColor(col)
    c.line(x,y,u,v)


def mark(n, x, y, scale=1):
    c.setFillColor(orange if n > 1 else teal if n == 1 else rule)
    if n > 1:
        c.saveState()
        c.translate(x,y)
        c.rotate(45)
        c.rect(-1.85*scale,-1.85*scale,3.7*scale,3.7*scale,stroke=0,fill=1)
        c.restoreState()
    else:
        c.circle(x,y,(1.95 if n else 1.0)*scale,stroke=0,fill=1)


c = Canvas(str(OUT/"table.pdf"), pagesize=(472,164),invariant=1)
c.setTitle("All 499 recovered weights")
for i,(v,txt) in enumerate([(1,"95 primes"), (2,"19 proper prime powers"), (0,"385 other composites")]):
    x=[0,128,314][i]
    mark(v,x+4,156,1.4)
    label(x+13,152.5,txt,ink,10,"Strong")
for j in range(10):
    label(1,126-j*13.3, f"{2 if not j else j*50+1}–{j*50+50}",gray,8.9)
    if j in (4,9):
        line(0,120-j*13.3,472,120-j*13.3)
for n,e in numbers:
    j,k=divmod(n-1,50)
    mark(e,55+k*8.41+(k//10)*.9,129-j*13.3,1.37)
c.save()


c = Canvas(str(OUT/"precision.pdf"),pagesize=(472,201),invariant=1)
c.setTitle("Last entry reached before ambiguity, at nineteen input precisions")
X = lambda f: 30+.539*f
Y = lambda n: 30+.286*n
label(0,189,"Last integer reached",ink,10,"Strong")
label(472,189,"79 positive zeros   /   832 working bits",gray,9,"Lato","right")
for n in range(0,501,100):
    line(X(0),Y(n),X(800),Y(n))
    label(22,Y(n)-3,n,gray,9,"Lato","right")
for j in range(0,801,100):
    line(X(j),28,X(j),25)
    label(X(j),13,j,gray,9,"Lato","middle")
label(246,1,"Fractional bits per ordinate",ink,9,"Strong","middle")
for (a,b),(d,e) in zip(precision,precision[1:]):
    line(X(a),Y(b),X(d),Y(e),teal,1.2)
for f,n in precision:
    c.setFillColor(orange if f in (512,704,720) else teal)
    c.circle(X(f),Y(n),2.95 if f in (512,704,720) else 2.1,stroke=0,fill=1)
for f,n,dx,dy in [(512,119,-9,0),(704,458,-9,-4),(720,500,-12,2)]:
    label(X(f)+dx,Y(n)+dy,f"{f} bits  ·  {n}",orange,9,"Strong","right")
c.save()
