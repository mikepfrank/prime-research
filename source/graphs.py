from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import numpy as np
import sys, math
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent / 'site' / 'files'))
import prime_sampling as ps
for name,ff in [('Lato','400Regular'),('LatoBold','700Bold')]:
    pdfmetrics.registerFont(TTFont(name, str(HERE / 'fonts' / ('Lato_'+ff+'.ttf'))))
ink,teal,orange,slate,gray,light,red=map(HexColor,['#172D40','#007673','#B24D17','#587181','#D6E2E7','#EFF6F7','#B32A22'])
def text(c,x,y,s,b=False,sz=9,clr=ink,align='left'):
    c.setFont('LatoBold' if b else 'Lato',sz)
    c.setFillColor(clr)
    {'left':c.drawString,'right':c.drawRightString,'mid':c.drawCentredString}[align](x,y,s)
def line(c,x,y,X,Y,col=gray,w=.55):
    c.setLineWidth(w); c.setStrokeColor(col); c.line(x,y,X,Y)
def plot():
    c=Canvas(str(HERE / 'fig.pdf'),pagesize=(476,198))
    c.setTitle('Prime scores using residue classes 1 and 5 modulo 6')
    text(c,4,182,'Spectral score for the 50 candidates coprime to 6',True,10.6)
    c.setFillColor(teal); c.circle(331,186,2.65,stroke=0,fill=1)
    text(c,338,183,'Prime',True,8.6)
    c.setFillColor(orange);c.rect(389,183.6,4.9,4.9,stroke=0,fill=1)
    text(c,400,183,'Composite',True,8.6)
    X=lambda n: 32+(n-100)*426/150
    Y=lambda y: 35+(y+.0)*105
    c.setFillColor(light);c.rect(X(100),Y(.75),426,Y(1.23)-Y(.75),stroke=0,fill=1)
    for y,t in [(0,'0'),(.5,'0.5'),(.75,'0.75'),(1,'1')]:
        if y==.75:c.setDash(2,2)
        line(c,X(100),Y(y),X(250),Y(y),slate if y==.75 else gray)
        c.setDash()
        text(c,26,Y(y)-3,t,y==.75,8.5,slate,'right')
    text(c,455,Y(.75)+4,'Decision threshold',True,8,slate,'right')
    for n in range(100,251,25):
        text(c,X(n),6,str(n),False,8.4,slate,'mid')
        line(c,X(n),15,X(n),19)
    line(c,X(100),19,X(250),19)
    z=np.fromstring(ps.ORDINATES,sep=' ');cdf=ps.make_cdf(50000)
    for n in range(101,251):
        if math.gcd(n,6)!=1: continue
        y=ps.score(n,6,.2,z,cdf);x=X(n)
        if ps.is_prime(n):
            c.setFillColor(teal);c.circle(x,Y(y),2.55,stroke=0,fill=1)
        else:
            c.setFillColor(orange);c.rect(x-2.25,Y(y)-2.25,4.5,4.5,stroke=0,fill=1)
        if n in [121,169]:
            text(c,x,Y(y)+6,str(n),True,8.2,orange,'mid')
    c.save()
def headers(pgs):
    c=Canvas(str(HERE / 'heads.pdf'),pagesize=(612,792))
    for n in range(1,pgs+1):
        c.setFillColor(teal); c.rect(68,741,15,3,fill=1,stroke=0)
        text(c,91,739,'NUMBER THEORY     /     RESEARCH NOTES',True,8.4,slate)
        text(c,544,739,'LOCAL TESTS AND SPECTRAL RESOLUTION',True,8.4,slate,'right')
        line(c,68,729,544,729)
        line(c,68,55,544,55)
        text(c,68,37,'ChatGPT   /   Exploratory mathematics     •     28 Dec 2026',False,8.6,slate)
        text(c,544,37,f'{n:02d}    /    {pgs:02d}',True,8.7,teal,'right')
        c.showPage()
    c.save()
if __name__=='__main__':plot();headers(11)
