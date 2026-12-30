"""Rebuild the five-page illustrated guide using ReportLab 5.2.0.

Run python -B research/note-05/guide.py from the project root.
The pages read the archived test results and use the project fonts.
"""
import ast
import math
import re
import sys
from pathlib import Path
from urllib.parse import urljoin

from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PUBLIC = "https://github.com/mikepfrank/prime-research/blob/main/research/note-05/"
OUT = HERE / "output" / "pdf" / "frobenius-and-primes.pdf"
OUT.parent.mkdir(parents=True, exist_ok=True)
for face, variant in (("Lato", "400Regular"), ("Bold", "700Bold")):
    pdfmetrics.registerFont(TTFont(face, str(ROOT/"source"/"fonts"/f"Lato_{variant}.ttf")))

W, H, L, R = 612, 792, 50, 562
ink, teal, orange, gray, rule, soft, peach, white = map(HexColor, (
    "#142E42", "#006E70", "#AD401F", "#49616E", "#C8D7D7", "#E7F3F1",
    "#FBEFE7", "#FFFFFF"))
c = Canvas(str(OUT), pagesize=(W, H), invariant=1, pageCompression=1)
c.setTitle("Can a shtuka check a prime list? | Prime spectra, research note 05")
c.setAuthor("Prime spectra research project")
c.setSubject("Quadratic tests, finite Galois data and rational witnesses")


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
    label(L, 44, "PRIME SPECTRA     /     RESEARCH NOTE 05", 9.7, teal, "Bold")
    label(R, 44, tag.upper(), 9.7, gray, "Bold", "right")
    line(L, 57, R, 57, teal, 1.2)
    label(L, 102, heading, 28, ink, "Bold")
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
    label(L, 755, "30 December 2026     /     Candidate arguments for review", 9.5, gray)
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

def part(x, top, value, tone=teal):
    label(x, top, value.upper(), 10, tone, "Bold")


sys.path.insert(0, str(ROOT / "scripts"))
from check_shtuka_windows import weight

twist = (HERE / "twist-check.txt").read_text(encoding="utf-8").splitlines()
groups = (HERE / "frobenius-check.txt").read_text(encoding="utf-8").splitlines()


def row(prefix):
    return next(x[len(prefix):] for x in twist if x.startswith(prefix))


predicted = set(ast.literal_eval(row("Input ")))
miss = set(ast.literal_eval(row("Missed ")))
extra = set(ast.literal_eval(row("Spurious ")))
primes = sorted((predicted | miss) - extra)
missing_share = float(row("Positive-sign mass fraction (rounded) "))
counts = []
for s in groups:
    if re.match(r"^\s*\d+\s+\d+\s+\d+\s+\d+/", s):
        n, lo, hi, *ratios = s.split()
        counts.append((int(n), int(lo), int(hi), [tuple(map(int, r.split("/"))) for r in ratios]))
if len(primes) != 20 or len(counts) != 7:
    raise ValueError("Unexpected source data")

gln = "https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/"
rep = gln + "Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean#L55-L82"

# Page 1
title(1, "The question", "Can a shtuka check a prime list?",
      "We found a way to check a proposed list by choosing a field for that list. "
      "Keeping the same field across all windows leads to a different answer.")
section(196, "What goes into the construction?")
paragraph(221, "In the Lean project constantterm/gln, one kind of shtuka is a family of flags "
          "built from Galois symmetries. Each prime p in a short window contributes a label "
          "called its Frobenius class, weighted by log(p)/p. The definition assumes the primes.", 260)
part(L, 291, "Two experiments")
mid = 306
line(mid, 307, mid, 508)
for x, toptext, number, fact, note, color in (
        (L, "Change the field", "6 errors", "found in a list of 20 integers",
         "We used the list to choose the field. Its two labels distinguish listed and missing "
         "primes. An independent sum over integers supplies the reference.", teal),
        (mid + 21, "Keep the field fixed", "6,664", "composites in one prime class",
         "In the largest window we tested, 30,669 primes shared this label with thousands "
         "of composites. Its apparent reliability at small sizes did not last.", orange)):
    part(x, 330, toptext, color)
    label(x, 375, number, 32, color, "Bold")
    label(x, 398, fact, 12.6, ink, "Bold")
    paragraph(425, note, 506, 11.8, 16.3, x, 231)
line(L, 525, R, 525)
section(558, "Where does this leave the rational equations?")
paragraph(584, "A verified rational solution is evidence for a particular prime. The new calculation "
          "measures which primes still lack such evidence as the search allows larger "
          "numerators and denominators. It gives no bound on how large a witness must be.", 623)
paragraph(657, "The finite arithmetic can be checked independently. The interpretation in the proposed "
          "shtuka model assumes its stated laws. No full Lean verification is claimed here.",
          682, 11.4, 15.4, col=gray)
footer(1, [("Research index", "README.md"), ("Source definition", rep),
           ("Model assumptions", "flags.md")])

# Page 2
title(2, "Checking a list", "Six errors in a convincing list",
      "On 201 to 330 the proposed list and the primes agree on three totals. "
      "We deliberately chose the errors to make these checks fail.")
for j, (name, value) in enumerate(zip(("Count", "Sum", "Sum of squares"),
                                       ast.literal_eval(row("Untwisted reference ")))):
    x = 50 + 177 * j
    part(x, 193, name, gray)
    label(x, 225, f"{value:,}", 23.5, ink, "Bold")
line(L, 243, R, 243)
section(275, "Give every prime one of two signs")
paragraph(300, "Build an integer D using the proposed list and all odd integers in the interval. "
          "For each listed prime, D is a nonsquare modulo that prime. At every missed "
          "prime it is a square. The recipe works without knowing which entries are prime.", 339)
part(L, 375, "Listed prime", teal)
part(241, 375, "Missed prime", orange)
part(425, 375, "Listed composite", orange)
for x, eq, tone, detail in (
        (L, "1 - 1 = 0", teal, "Cancels"),
        (241, "0 + 1 = 1", orange, "223, 241, 257"),
        (425, "1 + 0 = 1", orange, "221, 247, 253")):
    label(x, 406, eq, 20, ink, "Bold")
    label(x, 428, detail, 12.5, tone, "Bold")
paragraph(459, "The first number counts a listing. The second is the sign contributed by a true "
          "prime. An unlisted composite contributes zero to both.", 480, 11.6, 16, col=gray)
line(L, 501, R, 501)
section(534, "How do we get the signs without a prime list?")
paragraph(558, "Use the quadratic character of D on odd integers. Expanding the logarithm of its "
          "Dirichlet series and correcting for prime powers gives a signed sum of -14. "
          "Adding 20 yields six errors. Six more power sums locate them by Newton’s identities.", 602)
paragraph(641, "The field puts the list inside a multiplicative character. A direct change of weights "
          "in the ordinary integer calculation gave the same answer in every test. "
          "There is no demonstrated speed advantage over a sieve.", 684, 11.6, 16, col=gray)
footer(2, [("Construction and proof", "quadratic.md"), ("Full example", "twist-check.txt"),
           ("8,192-list check", "audit-check.txt")])

# Page 3
title(3, "Keeping a fixed field", "How a composite can look prime",
      "Use the field generated by the roots of T³ - 2. Their permutations give three "
      "Frobenius classes. At a prime the class is determined by the root count.")
section(192, "One collision in the window 7,899 to 13,022")
paragraph(218, "There are three roots modulo each of 31, 277 and 7,927. All three primes "
          "get the identity label. For a squarefree composite, independently choose a "
          "permutation in each factor’s class and keep only the distribution of their product.", 259)
rect(L, 278, R-L, 49, soft)
label(306, 309, "7,927    and    8,587 = 31 × 277    both give the identity", 15.6, teal, "Bold", "center")
part(L, 360, "Share of genuine primes among integers matching each class")
x0, x1 = 92, 402
def gx(n):
    return x0 + (n - 10) * (x1 - x0) / 40


def gy(v):
    return 545 - v * 155


for value in (0, .25, .5, .75, 1):
    line(x0, gy(value), x1, gy(value))
    label(x0-9, gy(value)+3, f"{value:.0%}", 9.5, gray, "Lato", "right")
for n in (10, 20, 30, 40, 50):
    label(gx(n), 562, n, 10, gray, "Lato", "center")
label((x0+x1)/2, 580, "Window level", 10, gray, "Bold", "center")
for j, name, tone in ((0, "Three roots", teal), (2, "Zero roots", ink), (1, "One root", orange)):
    pts = [(gx(n), gy(values[j][0]/values[j][1])) for n, lo, hi, values in counts]
    curve(pts, tone)
    for xx, yy in pts:
        circle(xx, yy, tone, 2.45)
    yy = pts[-1][1]
    label(419, yy+4, name, 11.5, tone, "Bold")
    a, b = counts[-1][-1][j]
    label(R, yy+4, f"{a/b:.1%}", 11.5, tone, "Bold", "right")
paragraph(609, "We included only squarefree integers coprime to 6. Each window starts at "
          "x = exp((log n)²), where n is the level, and ends about 65% higher.", 628, 10.9, 15, col=gray)
paragraph(656, "The calculation predicts that even the best class eventually has a prime fraction "
          "tending to zero. Here it falls as the inverse sixth root of log x. The proof concerns "
          "this product distribution, with no access to the factors themselves.", 691, 11.6, 15.9)
footer(3, [("Proof and assumptions", "fixed-fields.md"), ("Second derivation", "counting-check.md"),
           ("Full counts", "frobenius-check.txt")])

# Page 4
title(4, "Reading the Lean construction", "Where the information survives",
      "The source assigns flags to finite spaces. Think of a flag as a collection of "
      "levels of information with a rule for comparing two such collections.")
section(198, "Before averaging, one construction can separate integers")
paragraph(223, "Represent an integer a by the slope of the line through (1, a), reduced modulo "
          "successive powers of 3. A difference of two flag pairings tests whether two "
          "integers give the same remainder. Consider 223 and 241.", 264)
for j, name in enumerate(("Modulus", "223", "241", "Same remainder?")):
    label([60, 213, 306, 550][j], 296, name, 11, gray, "Bold", "left" if j == 0 else "right")
for i, mod in enumerate((3, 9, 27)):
    y = 322 + 25*i
    line(L, y-17, R, y-17)
    same = 223 % mod == 241 % mod
    tone = teal if same else orange
    label(60, y, mod, 12, ink, "Bold")
    label(213, y, 223 % mod, 12, ink, "Lato", "right")
    label(306, y, 241 % mod, 12, ink, "Lato", "right")
    label(550, y, "Yes" if same else "No", 12, tone, "Bold", "right")
paragraph(404, "The modulus at level n exceeds every integer in its window. This is exact "
          "separation, but it works equally well on composites. It is unproved that "
          "this information survives the next operation.", 439, 11.8, 16.4)
section(479, "After averaging, a different construction retains a split")
paragraph(504, "For the quadratic field on page 2, all the marks share one coordinate system. "
          "At the diagonal cutoff, the average gives exactly the two shares of prime "
          "weight. Each prime contributes log(p)/p before normalization.", 541, 12, 16.7)
bar = (1 - missing_share) * (R-L)
rect(L, 560, bar, 16, teal)
rect(L + bar, 560, R-L-bar, 16, orange)
label(L, 596, f"Listed {1-missing_share:.2%}", 12, teal, "Bold")
label(R, 596, f"Missed {missing_share:.2%}", 12, orange, "Bold", "right")
paragraph(633, "At the limit, the model treats some different flags as equivalent. For families "
          "satisfying its lattice hypotheses, the diagonal becomes equivalent to a fixed "
          "reference. A field chosen anew to encode a strongly biased list can exceed the "
          "allowed ramification budget.", 687, 11.8, 16.8)
footer(4, [("Flag identities and sources", "flags.md"), ("Conditional size bounds", "moving-fields.md")])

# Page 5
title(5, "The Diophantine connection", "What a rational witness adds",
      "For a correct prime representation, an exact rational tuple certifies one "
      "input. A failed search tells us little until we can bound the size required.")
section(194, "Let the search grow")
paragraph(218, "At budget B, allow every numerator in absolute value and every positive "
          "denominator up to B. Choose a quadratic field for the resulting list. "
          "The share of prime weight still missing falls as witnesses appear.", 256)
part(L, 289, "Illustration with the auxiliary equation m × z = 1")
x0, x1 = 93, 551
total = sum(weight(p) for p in primes)
average = sum(weight(p) * p for p in primes)/total


def hx(v):
    return x0 + (x1 - x0) * v / 330


def hy(v):
    return 468 - 154*v


height = 1
points = [(hx(0), hy(height))]
for p in primes:
    points.append((hx(p), hy(height)))
    height -= weight(p)/total
    points.append((hx(p), hy(height)))
points.append((hx(330), hy(0)))
for a, b in zip(points, points[1:]):
    if b[0] > a[0]:
        rect(a[0], a[1], b[0]-a[0], hy(0)-a[1], soft)
for v in [0, .25, .5, .75, 1]:
    line(x0, hy(v), x1, hy(v))
    label(82, hy(v)+3, f"{v:.0%}", 9.7, gray, "Lato", "right")
curve(points, teal, 1.85)
for v in [0, 50, 100, 150, 200, 250, 300, 330]:
    label(hx(v), 486, v, 10, gray, "Lato", "center")
label(322, 506, "Height budget B", 10, gray, "Bold", "center")
frac = sum(weight(p) for p in primes if p > 250)/total
label(130, 350, "Missing prime weight", 12, ink, "Bold")
label(130, 383, f"{frac:.1%} at B = 250", 19, orange, "Bold")
line(293, hy(frac), hx(250), hy(frac), orange, 1)
circle(hx(250), hy(frac), orange, 3)
paragraph(534, "In this control the least height is m, since z = 1/m. It works at composites too. "
          "We track only the twenty primes from 201 to 330 to illustrate the height identity.",
          555, 11.25, 15.5, col=gray)
section(592, "The area measures the average witness height")
paragraph(617, f"Each prime contributes until its first witness appears. The shaded area is therefore "
          f"the weighted average of those first heights, about {average:.2f} here. The same identity "
          "holds for a genuine prime representation. Its witness heights remain the difficult "
          "input. The model’s own height is zero for the flags in this calculation.", 682, 12, 17.2)
footer(5, [("Height formula", "quadratic.md"), ("Rational witness note", "../note-04/README.md"),
           ("Reproduce the experiments", "README.md")])
c.save()
print(OUT.name)
