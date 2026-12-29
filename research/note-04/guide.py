"""Build the five-page illustrated guide. Requires ReportLab 5.2.0.

Run from the repository root with python -B research/note-04/guide.py.
The two plots of research data read the saved calculation transcripts.
"""
import csv
import math
from pathlib import Path
from urllib.parse import urljoin

from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PUBLIC = "https://github.com/mikepfrank/prime-research/blob/main/research/note-04/"
OUT = HERE / "output" / "pdf" / "which-zeros.pdf"
OUT.parent.mkdir(parents=True, exist_ok=True)
for face, variant in (("Lato", "400Regular"), ("Bold", "700Bold")):
    pdfmetrics.registerFont(TTFont(face, str(ROOT/"source"/"fonts"/f"Lato_{variant}.ttf")))

W, H, L, R = 612, 792, 50, 562
ink, teal, orange, gray, rule, soft, peach, white = map(HexColor, (
    "#142E42", "#006E70", "#AD401F", "#49616E", "#C8D7D7", "#E7F3F1",
    "#FBEFE7", "#FFFFFF"))
c = Canvas(str(OUT), pagesize=(W, H), invariant=1, pageCompression=1)
c.setTitle("Which zeros identify primes? | Prime spectra, research note 04")
c.setAuthor("Prime spectra research project")
c.setSubject("A guide to rational witnesses, analytic filters and prime zeros")


def label(x, top, value, size=11, color=ink, font="Lato", align="left"):
    s = str(value)
    width = pdfmetrics.stringWidth(s, font, size)
    missing = [v for v in s if not pdfmetrics.getFont(font).face.charToGlyph.get(ord(v))]
    if missing:
        raise ValueError(f"Unsupported glyphs: {missing}")
    left = x - {"left": 0, "center": width/2, "right": width}[align]
    if left < L-2 or left+width > R+2:
        raise ValueError(f"Page margin violation {left:.1f}..{left+width:.1f}: {s}")
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawString(left, H-top, s)
    return width


def line(x1, y1, x2, y2, color=rule, width=0.65):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x1, H-y1, x2, H-y2)


def rect(x, y, w, h, color):
    c.setFillColor(color)
    c.rect(x, H-y-h, w, h, fill=1, stroke=0)


def circle(x, y, color=teal, radius=3, filled=True):
    c.setStrokeColor(color)
    c.setFillColor(color if filled else white)
    c.setLineWidth(1.45)
    c.circle(x, H-y, radius, stroke=1, fill=1)


def paragraph(top, body, last, size=12.4, lead=17.5, x=L, w=R-L, col=ink, font="Lato"):
    lines = simpleSplit(body, font, size, w)
    for j, s in enumerate(lines):
        label(x, top+j*lead, s, size, col, font)
    end = top + (len(lines)-1)*lead
    if end > last:
        raise ValueError(f"Paragraph ends at {end}, expected by {last}: {body[:60]}")


def title(num, tag, heading, intro):
    c.bookmarkPage(f"page{num}")
    c.addOutlineEntry(heading, f"page{num}")
    label(L, 44, "PRIME SPECTRA     /     RESEARCH NOTE 04", 9.7, teal, "Bold")
    label(R, 44, tag.upper(), 9.7, gray, "Bold", "right")
    line(L, 57, R, 57, teal, 1.2)
    label(L, 102, heading, 30, ink, "Bold")
    paragraph(132, intro, 157, size=14.6, lead=20.5, col=gray)


def section(y, txt):
    label(L, y, txt, 16.4, ink, "Bold")


def link(x, top, label_text, target):
    width = label(x, top, label_text, 10, teal, "Bold")
    line(x, top+2.5, x+width, top+2.5, teal, 0.5)
    c.linkURL(urljoin(PUBLIC, target), (x, H-top-4, x+width, H-top+10), relative=0, thickness=0)
    return x+width+22


def footer(page, links):
    line(L, 705, R, 705)
    x = L
    for name, path in links:
        x = link(x, 725, name, path)
    label(L, 755, "29 December 2026     /     Candidate arguments for review", 9.5, gray)
    label(R, 755, f"{page}   /   5", 10, gray, "Bold", "right")
    c.showPage()


def curve(points, color=teal, width=1.8):
    path = c.beginPath()
    path.moveTo(points[0][0], H-points[0][1])
    for x, y in points[1:]:
        path.lineTo(x, H-y)
    c.setLineWidth(width)
    c.setStrokeColor(color)
    c.drawPath(path, stroke=1, fill=0)


def field_page():
    title(1, "The field of solutions", "Which zeros identify primes?",
          "Keep the input fixed. Change which numbers are allowed in the other coordinates, and a composite can acquire solutions.")
    section(193, "A smaller question shows the issue")
    paragraph(218, "Does x² = n have a rational solution? For a positive integer n, that happens exactly at the squares. Over the reals we can take the square root of every positive input.", 255)
    xp = lambda v: 77 + 464*(v-1)/15
    yp = lambda v: 414 - 46*(v-1)
    for k in range(1, 5):
        line(77, yp(k), 541, yp(k))
        label(63, yp(k)+3.2, k, 10, gray, align="right")
    curve([(xp(v), yp(math.sqrt(v))) for v in (1+i/20 for i in range(301))])
    for n in range(1, 17):
        x, y = xp(n), yp(math.sqrt(n))
        exact = math.isqrt(n)**2 == n
        col = orange if n == 6 else teal
        circle(x, y, col, 4 if exact or n == 6 else 2.8, exact)
        label(x, 434, n, 10, col if n == 6 or exact else gray, "Bold" if exact or n == 6 else "Lato", "center")
    x, y = xp(6), yp(math.sqrt(6))
    line(x, y+6, x, 414, orange, 0.9)
    label(x-6, y-13, "√6 is irrational", 11, orange, "Bold", "right")
    circle(58, 458, teal, 3.1)
    label(68, 461, "Rational root", 10.2, gray)
    circle(159, 458, teal, 3.1, False)
    label(169, 461, "Irrational root", 10.2, gray)
    label(R, 461, "Positive branch only. Horizontal axis is n.", 10.2, gray, align="right")
    section(504, "The prime equations have the same vulnerability")
    paragraph(529, "Assume a fixed polynomial system has a rational witness exactly at the primes. A witness is the whole tuple of auxiliary coordinates. Over the reals its projection onto the input line is a finite union of intervals and points. It contains arbitrarily large primes, so it must contain every sufficiently large real input.", 608)
    rect(L, 616, R-L, 68, soft)
    paragraph(640, "At every sufficiently large composite, a real solution exists. At least one auxiliary coordinate in every solution is irrational. The input itself is still an integer.", 677, size=12.2, lead=16.4, x=L+15, w=R-L-30, font="Bold")
    footer(1, [("The argument and its hypotheses", "real-branches.md"),
               ("Research overview", "README.md")])


def choice_page():
    title(2, "Choosing a witness", "Why choosing one root can fail",
          "At a prime there really is a rational solution. A rule that returns a perfectly valid real solution can still miss it.")
    section(193, "What if we choose the shortest real solution?")
    paragraph(218, "Minimize the Euclidean length of the tuple and break ties in coordinate order. This is a fixed rule described by polynomial equalities and inequalities. The proposed result covers any such rule that returns finitely many candidates at each input.", 270)
    paragraph(287, "It can return an entirely rational tuple at only finitely many primes. The proof reduces the selected rational points to algebraic curves, then uses Siegel’s theorem on integral points. Applying the same argument to isolated roots shows that every rational witness at a sufficiently large prime has irrational real solutions arbitrarily close to it.", 364)
    section(399, "Tiny residuals can also mislead")
    paragraph(424, "Allow either the original equations or y² = 2. The extra option adds real roots at every input and preserves the rational answers. At y = a/q the absolute residual is the distance between (a/q)² and 2.", 473)
    rect(L, 489, R-L, 24, soft)
    for x, s, align in ((63, "Trial value a/q", "left"), (297, "Absolute residual", "right"), (545, "Residual multiplied by q²", "right")):
        label(x, 505, s, 10.6, teal, "Bold", align)
    for j, (a, q) in enumerate(((3, 2), (17, 12), (577, 408), (665857, 470832))):
        if abs(a*a - 2*q*q) != 1:
            raise ArithmeticError("Pell example")
        y = 534+25*j
        label(63, y, f"{a:,} / {q:,}", 12)
        label(297, y, f"1 / {q*q:,}", 12, ink, "Lato", "right")
        label(545, y, "1", 12, orange, "Bold", "right")
        line(L, y+8, R, y+8)
    paragraph(649, "For this quadratic equation the scaled residual is an integer. Anything below 1 would force exact equality. These examples sit right at that boundary.", 687, size=12.2, col=gray)
    footer(2, [("Choice rules and non-isolation", "real-branches.md"),
               ("Exact arithmetic checks", "spectrum-check.txt")])


def sine_page():
    title(3, "Analytic constraints", "What a periodic equation adds",
          "The real equation sin(πu) = 0 forces u to be an integer. Apply it to every numerator and a positive common denominator to recover the rational test.")
    section(193, "Can one unrestricted sine argument do the job?")
    paragraph(218, "Our proposed answer is no for an existential test using otherwise polynomial constraints. Write the angle as a whole number of periods plus a bounded remainder. This leaves one integer to choose. A theorem of Bergelson, Kolesnik and Son then helps compare the answers on primes and on ordinary integers.", 290)
    paragraph(311, "For some fixed modulus, within each residue class coprime to it, the two groups have the same limiting acceptance rate. This extends to fixed combinations of separate tests. It matters that their integer choices are independent of one another.", 375)
    section(400, "The tests themselves can be correlated")
    paragraph(425, "Require the fractional parts of both √n and √n + n/5 to be below 3/5. The second is obtained by rotating the first. Their overlap depends on the remainder of n after division by 5.", 470)
    rows = [s.split() for s in (HERE/"one-phase-check.txt").read_text(encoding="utf-8").splitlines()
            if s.startswith("10000000 ")]
    if len(rows) != 4:
        raise ValueError("phase comparison table")
    for x, s, align in ((L, "Remainder", "left"), (139, "Overlap in fifths", "left"),
                        (381, "All integers", "right"), (479, "Primes", "right"), (R, "Limit", "right")):
        label(x, 495, s, 10.5, teal, "Bold", align)
    line(L, 505, R, 505)
    for j, row in enumerate(rows):
        a = int(row[1])
        y = 525+26*j
        label(75, y, a, 11.7, ink, "Bold", "center")
        for k in range(5):
            rect(139+29*k, y-9, 26, 10, teal if k < 3 and (k+a) % 5 < 3 else soft)
        for x, index in [(381, 6), (479, 7), (R, 8)]:
            label(x, y, f"{100*float(row[index]):.2f}%" if index != 8 else f"{100*float(row[index]):.0f}%",
                  11.7, ink if index != 8 else teal, "Bold" if index == 8 else "Lato", "right")
    line(L, 615, R, 615)
    paragraph(640, "Exact counts through 10 million, shown as rounded percentages. The limits come from the proof. A different test, asking for an integer strictly between √n − 1 and √n, keeps every prime yet rejects all 3,162 perfect squares in this range.", 689, size=11.8, lead=16.6, col=gray)
    footer(3, [("Statement, proof and scope", "one-phase.md"), ("Counts and checks", "one-phase-check.txt")])


def analytic_page():
    title(4, "A different zero set", "An analytic function for primes",
          "Keep the rational condition by using integer numerators and denominators. Include an input once if it has any exact witness.")
    section(192, "Start with a function that singles out one integer")
    paragraph(217, "The function K(x) = (sin(πx)/(πx))² equals 1 at zero by continuity and 0 at every other integer. All integer translates add to 1. Subtract the translates centered on represented inputs.", 260)
    rect(L, 274, R-L, 45, soft)
    label(306, 303, "A(x) = 1 − ∑ K(x − p)     over all positive primes p", 16, teal, "Bold", "center")
    with (ROOT/"research"/"note-03"/"recovered.csv").open(encoding="utf-8", newline="") as stream:
        primes = [int(row["n"]) for row in csv.DictReader(stream) if row["exponent"] == "1"]
    if len(primes) != 95:
        raise ArithmeticError("prime table length")

    def value(x):
        if x.is_integer():
            return float(int(x) not in primes)
        return 1 - (math.sin(math.pi*x)/math.pi)**2*math.fsum(1/(x-p)**2 for p in primes)

    xp = lambda x: 78 + 478*(x-1)/19
    yp = lambda y: 471 - 119*y
    for k in (0, 0.5, 1):
        line(78, yp(k), 556, yp(k))
        label(67, yp(k)+3, k, 10, gray, align="right")
    curve([(xp(x), yp(value(x))) for x in (1+j/64 for j in range(19*64+1))])
    for n in range(1, 21):
        if n in primes:
            circle(xp(n), yp(0), orange, 2.9)
        label(xp(n), 489, n, 9.9, orange if n in primes else gray, "Bold" if n in primes else "Lato", "center")
    paragraph(514, "The graph uses the 95 primes through 500 recovered in Note 03. The omitted tail is below 0.00022 on this interval and vanishes at these integers.", 548, size=11.3, lead=15.2, col=gray)
    section(576, "What does zeta have to do with these zeros?")
    paragraph(601, "At a prime A is zero. At every other integer A is 1. Between integers A stays positive because the omitted translate centered at zero still contributes. The real zeros of A are therefore exactly the primes.", 642)
    paragraph(667, "The same A can be reconstructed from values of the Riemann zeta function by its Euler product. Zeta’s own complex zeros enter a separate formula for sums of prime weights.", 692, size=12.1, lead=16.8)
    footer(4, [("Construction and bandwidth proof", "rational-spectrum.md"),
               ("Source of the plotted primes", "../note-03/README.md")])


def height_page():
    title(5, "The cost of exactness", "How large is the first witness?",
          "The limiting function depends only on which inputs have a solution. The effort needed to see its zeros can depend on the equations.")
    section(191, "A way to measure resolution")
    paragraph(216, "Let h be the smallest possible maximum of the absolute numerators and positive common denominator. At scale B, weight a represented input by 1 / (1 + (h/B)²) in the sum on page 4. Its dip reaches half depth when B = h.", 264)
    xval = lambda u: 83 + (u+2)*454/4
    yval = lambda y: 389 - 101*y
    for k in (0, 0.5, 1):
        line(83, yval(k), 537, yval(k))
        label(70, yval(k)+3, k, 10, gray, align="right")
    curve([(xval(u), yval(1/(1+10**(-2*u)))) for u in (-2+i/100 for i in range(401))])
    for j, s in enumerate(("h/100", "h/10", "h", "10h", "100h")):
        label(xval(j-2), 407, s, 10.4, orange if j == 2 else gray, "Bold", "center")
    circle(xval(0), yval(0.5), orange, 3.4)
    label(325, 350, "Half depth", 10.6, orange, "Bold")
    label(306, 430, "Scale B on a logarithmic axis. The vertical axis is the weight.", 10.5, gray, "Lato", "center")
    section(467, "Even the prime 2 can require enormous integers")
    paragraph(492, "For the 14 integer equations of Jones, Sato, Wada and Wiens, the proposed minimum is governed by nested Pell equations. At 2 the largest coordinate of a smallest witness would have this many decimal digits.", 543)
    text = (HERE/"height-check.txt").read_text(encoding="utf-8").splitlines()
    digits = next(s for s in text if s.isdigit() and len(s) > 50)
    rect(L, 556, R-L, 48, peach)
    label(306, 586, digits, 14.0, orange, "Bold", "center")
    paragraph(631, "Integer bounds and a separate interval calculation agree on the digit count. Minimality relies on the proposed proof. This number concerns one particular system. It gives no lower bound of this size for all rational representations of primes.", 689, size=12.1, lead=17, col=gray)
    footer(5, [("Minimum witness argument", "pell-height.md"), ("Independent checks", "independent-check.txt"),
               ("Reproduce the calculations", "README.md")])


if __name__ == "__main__":
    for page in (field_page, choice_page, sine_page, analytic_page, height_page):
        page()
    c.save()
    print(OUT.name)
