"""Rebuild the eight-page guide with reportlab==5.2.0 from the project root."""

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
sys.path.insert(0, str(ROOT/"scripts"))
from check_prime_cover import primes
from check_projective_lifts import cost

PUBLIC = "https://github.com/mikepfrank/prime-research/blob/main/research/note-06/"
OUT = HERE/"output"/"pdf"/"how-short-is-a-witness.pdf"
OUT.parent.mkdir(parents=True, exist_ok=True)
for face, variant in (("Lato", "400Regular"), ("Bold", "700Bold")):
    pdfmetrics.registerFont(TTFont(face, str(ROOT/"source"/"fonts"/f"Lato_{variant}.ttf")))

W, H, L, R = 612, 792, 48, 564
ink, teal, rust, gray, rule, mint, sand, white, purple, ghost = map(HexColor, (
    "#142E42", "#006E70", "#AB401F", "#455E6E", "#C5D5D8", "#E4F3EF",
    "#FBEDE4", "#FFFFFF", "#604880", "#F2F6F6"))
c = Canvas(str(OUT), pagesize=(W, H), invariant=1, pageCompression=1)
c.setTitle("How short is a witness? | Prime spectra, research note 06")
c.setSubject("Local points, height, zeta zeros and the cost of defining integers")
c.setAuthor("Prime spectra research project")


def txt(x, y, value, size=11, col=ink, face="Lato", align="left"):
    value = str(value)
    for char in value:
        if not pdfmetrics.getFont(face).face.charToGlyph.get(ord(char)):
            raise ValueError((value, char))
    width = pdfmetrics.stringWidth(value, face, size)
    left = x - {"left": 0, "center": width/2, "right": width}[align]
    if left < L-1 or left+width > R+1:
        raise ValueError((value, left, left+width))
    c.setFont(face, size)
    c.setFillColor(col)
    c.drawString(left, H-y, value)
    return width


def line(x1, y1, x2, y2, col=rule, width=.6):
    c.setStrokeColor(col)
    c.setLineWidth(width)
    c.line(x1, H-y1, x2, H-y2)


def box(x, y, w, h, col):
    c.setFillColor(col)
    c.rect(x, H-y-h, w, h, fill=1, stroke=0)


def dot(x, y, col=teal, radius=3, outline=None):
    c.setFillColor(col)
    c.setLineWidth(1)
    c.setStrokeColor(outline or col)
    c.circle(x, H-y, radius, stroke=int(outline is not None), fill=1)


def paragraph(y, body, bottom, size=12.25, lead=17.3, x=L, width=R-L, col=ink, face="Lato"):
    lines = simpleSplit(body, face, size, width)
    for j, part in enumerate(lines):
        txt(x, y+j*lead, part, size, col, face)
    if y+(len(lines)-1)*lead > bottom:
        raise ValueError((body[:64], y+(len(lines)-1)*lead, bottom))


def sub(y, body):
    txt(L, y, body, 16.8, ink, "Bold")


def title(num, tag, head, intro):
    c.bookmarkPage(f"p{num}")
    c.addOutlineEntry(head, f"p{num}")
    txt(L, 41, "PRIME SPECTRA     /     RESEARCH NOTE 06", 9.6, teal, "Bold")
    txt(R, 41, tag.upper(), 9.6, gray, "Bold", "right")
    line(L, 54, R, 54, teal, 1.15)
    txt(L, 99, head, 28, ink, "Bold")
    paragraph(129, intro, 152, 14.1, 20, col=gray)


def footer(num, links):
    x = L
    line(L, 715, R, 715)
    for name, target in links:
        w = txt(x, 737, name, 10.2, teal, "Bold")
        line(x, 739.8, x+w, 739.8, teal, .6)
        c.linkURL(urljoin(PUBLIC, target), (x, H-742, x+w, H-726),
                  relative=0, thickness=0)
        x += w+21
    if x > R-32:
        raise ValueError(x)
    txt(R, 737, f"{num}   /   8", 10, ink, "Bold", "right")
    txt(L, 761, "30 December 2026     /     Research draft for review", 9.4, gray)
    txt(R, 761, "mikepfrank / prime-research", 9.4, gray, "Lato", "right")
    c.showPage()


def opening():
    title(1, "The original question", "How short is a witness?",
          "A witness is a tuple of numbers that solves the equations for a given input. What can the size of a rational witness tell us that ordinary local tests miss?")
    sub(191, "Try a simpler equation first")
    paragraph(217, "Take y² = x. At x = 7 a real square root exists. A square root also exists at every power of 3. Neither is a rational square root. We can see the difference in a small experiment.", 258)
    q = 3**8
    squares = {y*y % q for y in range(q)}
    vals = list(range(-9, 65))
    local = [x for x in vals if x % q in squares]
    exact = [j*j for j in range(9)]
    if len(local) != 29 or cost((1, 4549), q) != 75:
        raise ValueError("Square control changed")
    for j, (name, selected, col) in enumerate([
            ("Integer inputs", vals, gray),
            ("Square modulo 6,561", local, rust),
            ("Short rational lift", exact, teal)]):
        y = 293+j*47
        txt(L, y+3.5, name, 11, col, "Bold")
        for i, a in enumerate(vals):
            px = 182+4.61*i
            box(px-1.53, y-8, 3.06, 16, col if a in selected else ghost)
        txt(R, y+5, len(selected), 14, col, "Bold", "right")
    for n in (-9, 7, 25, 49, 64):
        x = 182+(n+9)*4.61
        line(x, 399, x, 404)
        txt(x, 416, n, 9.3, gray, "Lato", "center")
    box(L, 440, R-L, 90, mint)
    txt(L+15, 464, "What makes the last row different?", 13, teal, "Bold")
    paragraph(486, "Require a numerator and denominator of size at most 8. Then any cleared error has magnitude below 6,561. If it vanishes modulo 6,561, it is exactly zero.", 517,
              x=L+15, width=R-L-30, size=11.9, lead=16.5)
    sub(567, "Why 7 disappears")
    paragraph(592, "One modular root is 4,549. The cheapest way to match it is to multiply by 75 and get residue 3. The multiplier exceeds 8. In fact 3² - 7 × 75² is a nonzero multiple of 6,561.", 635)
    paragraph(666, "This is a control for the method. Square inputs and prime inputs are different problems. The next pages explain how the test extends to several equations.", 700,
              col=gray, size=11.6, lead=16.5)
    footer(1, [("Lifting proof", "lifting.md"), ("Square test", "lift-check.txt"),
               ("Research overview", "README.md")])


def boxes():
    title(2, "A finite count", "Look for a repeat in a box",
          "For each grid point (d, u), write down the remainder of u - zd after division by 729. A repeat means that a short integer difference points along the chosen direction z.")
    sub(190, "Two choices of z, the same 100 points")
    for j in range(2):
        x = 77+j*269
        slope = 5*pow(2, -1, 729) % 729 if not j else 4549 % 729
        groups = {}
        for d in range(10):
            for u in range(10):
                groups.setdefault((u-slope*d) % 729, []).append((d, u))
        if len(groups) != [60, 100][j]:
            raise ValueError(len(groups))
        def pt(d, u):
            return x+19*d, 413-19*u
        col = teal if not j else rust
        txt(x+85.5, 216, "z = 5/2 modulo 729" if not j else "z² = 7 modulo 729",
            12.1, col, "Bold", "center")
        for i in range(10):
            line(*pt(i, 0), *pt(i, 9), ghost, 1)
            line(*pt(0, i), *pt(9, i), ghost, 1)
        for pairs in groups.values():
            if len(pairs) > 1:
                line(*pt(*pairs[0]), *pt(*pairs[-1]), teal, .85)
            for d, u in pairs:
                dot(*pt(d, u), col if j or len(pairs) > 1 else white,
                    2.7, col if not j and len(pairs) == 1 else None)
        txt(x-16, 246, "9", 9.4, gray)
        txt(x-16, 417, "0", 9.4, gray)
        txt(x-16, 331, "u", 10.5, gray, "Bold")
        for i in [0, 9]:
            txt(x+19*i, 431, i, 9.4, gray, "Lato", "center")
        txt(x+85.5, 431, "d", 10.5, gray, "Bold", "center")
        txt(x+85.5, 462, f"{len(groups)} distinct outputs", 14.2, col, "Bold", "center")
    paragraph(495, "On the left, a step of 2 across and 5 up preserves the output. There are 40 linked pairs and 20 single points. On the right, even the smallest nonzero relation is too long to fit.", 538)
    sub(575, "From this picture to an equation over the rationals")
    paragraph(601, "Use a common denominator as one more coordinate. Normalize a coordinate that is a unit modulo the chosen prime. A short relation recovers an integer tuple, and a sufficiently large modulus forces every cleared equation to hold exactly.", 651)
    paragraph(670, "One extra check is essential. The multiplier must leave the denominator nonzero. Otherwise a point at infinity can masquerade as a short rational solution.", 699,
              size=11.6, lead=16.3, col=gray)
    footer(2, [("Box count", "flag-rank.md"), ("A false hit at infinity", "lifting.md"),
               ("Reproduce the counts", "box-check.txt")])


def curves():
    title(3, "The role of the shtuka", "What survives averaging?",
          "A flag records information at successive levels of detail. In two examples from Note 05, the averaged flags agree with standard digit flags in the limiting metric.")
    sub(190, "How quickly the number of distinct outputs grows")
    paragraph(213, "For three coordinates and two outputs, divide the log count by the log modulus. A bend marks where new independent integer relations begin to fit inside the box.", 248,
              size=11.6, col=gray, lead=16.4)
    def pt(t, v):
        return 85+449*t, 449-91*v
    for y in (0, .5, 1, 1.5, 2):
        line(*pt(0, y), *pt(1, y))
        txt(73, pt(0, y)[1]+3, f"{y:g}", 9.7, gray, "Lato", "right")
    for x, s in ((0, "0"), (.25, "1/4"), (.5, "1/2"), (2/3, "2/3"), (1, "1")):
        px, py = pt(x, 0)
        line(px, py, px, py+4)
        txt(px, 466, s, 9.8, gray, "Lato", "center")
    txt(85, 256, "Normalized log count", 9.8, gray, "Bold")
    txt(534, 485, "Fraction of digits retained", 10, gray, "Bold", "right")
    graph = [([(0, 0), (2/3, 2), (1, 2)], purple),
             ([(0, 0), (.5, 1.5), (1, 2)], rust), ([(0, 0), (1, 2)], teal)]
    for i, (points, col) in enumerate(graph):
        if i == 1:
            c.setDash(5, 4)
        for p1, p2 in zip(points, points[1:]):
            line(*pt(*p1), *pt(*p2), col, 2.4)
        c.setDash()
        for p in points[1:-1]:
            dot(*pt(*p), col, 3.6)
    for x, name, col in [(52, "Rational", teal), (160, "Quadratic", rust), (287, "Cubic", purple)]:
        if col == rust:
            c.setDash(4, 3)
        line(x, 512, x+27, 512, col, 2.6)
        c.setDash()
        txt(x+34, 516, name, 11.5, col, "Bold")
    txt(R, 516, "Limiting curves", 10.5, gray, "Lato", "right")
    sub(555, "Where the signal enters")
    paragraph(580, "The finite count has an elementary proof. Under the stated laws of the Lean project, a pairing with a quotient flag gives the same limiting curve. At half the digits, its excess over the rational baseline measures a capped logarithmic height.", 634)
    paragraph(665, "A change of basis alone can shift the measured position while preserving every Frobenius trace. The probe supplies information that the average alone does not.", 700,
              size=11.6, lead=16.3, col=gray)
    footer(3, [("All cutoffs", "full-curve.md"), ("Coordinate example", "orientations.md"),
               ("Conditional assumptions", "flag-rank.md")])


def spectral():
    title(4, "A spectral control", "Can zeros score a list?",
          "Give each integer from 8 through 64 a yes or no label. A weighted sum over zeta zeros can count how many of the yes labels belong to primes.")
    data = (HERE/"pole-check.txt").read_text(encoding="utf-8")
    rows = [("All integers", "all"), ("Squares modulo 6,561", "3-adic squares"),
            ("Actual squares", "squares"), ("One above a square", "square plus 1"),
            ("Reciprocal height at most 20", "reciprocal B=20")]
    txt(L, 192, "Rule for the yes label", 11, gray, "Bold")
    txt(R, 192, "Prime count", 11, gray, "Bold", "right")
    line(L, 204, R, 204)
    for j, (name, key) in enumerate(rows):
        count = int(re.search("^"+re.escape(key)+r"\s+count\s+.*\]\s+(\d+)$", data, re.M)[1])
        y = 231+j*38
        col = rust if j == 2 else teal
        txt(L, y+4, name, 11.7, ink, "Bold" if j == 2 else "Lato")
        for k in range(14):
            box(245+19.5*k, y-6, 15, 12, col if k < count else ghost)
        txt(R, y+5, count, 14.4, col, "Bold", "right")
    line(L, 407, R, 407)
    paragraph(428, "With 2,080 positive zeros through height 2,600 and their conjugates, all 57 interval widths sum to less than 0.047. Every subset has just one possible integer count.", 461,
              size=11.5, col=gray, lead=16.3)
    box(L, 479, R-L, 90, sand)
    txt(L+15, 502, "A control that should give zero", 13.4, rust, "Bold")
    paragraph(525, "Squares contain prime powers such as 9 and 25. An uncorrected weighted sum gave 0.0345. After removing the higher powers, the result was consistent with zero to within 0.000033.", 561,
              size=11.6, lead=15.4, x=L+15, width=R-L-30)
    sub(608, "What this buys us")
    paragraph(633, "We can score solutions of an equation without looking up which inputs are prime. Each coefficient comes from ordinary integers. A separate reference count checked every answer. Computing the zeros is expensive, and a sieve is cheaper for this example.", 692)
    footer(4, [("Formula and error bounds", "pole.md"), ("Interval results", "pole-check.txt"),
               ("All subsets", "subset-check.txt"), ("Code", "../../scripts/export_witness_counts.py")])


def cover():
    title(5, "The transfer theorem", "A fraction of the primes can suffice",
          "Suppose one fixed rational system never accepts a noninteger. It may accept composites. What if it has short solutions for a fixed positive share of the primes?")
    sub(191, "A finite example with deliberately awkward inputs")
    A = [p for p in primes(5000) if p % 210 == 1]
    assert len(A) == 13 and {211, 4201} <= set(A)
    paragraph(216, "Keep only the primes through 5,000 that leave remainder 1 on division by 210. Just 13 survive. Every difference of two sums of two survivors is divisible by 210.", 255)
    x = lambda p: 57+495*p/5000
    line(57, 287, 552, 287, rule, 1.4)
    for p in A:
        dot(x(p), 287, rust if p in [211, 4201] else teal, 4)
    for p in [211, 4201]:
        txt(x(p), 273, f"{p:,}", 10.7, rust, "Bold", "center")
    txt(57, 308, 0, 9.6, gray)
    txt(552, 308, "5,000", 9.6, gray, "Lato", "right")
    box(L, 330, R-L, 83, mint)
    txt((L+R)/2, 362, "4,095  =  (4,201 + 421)  -  (211 + 421)  +  105",
        17.8, teal, "Bold", "center")
    txt((L+R)/2, 392, "The two nearest multiples of 210 are each 105 away from 4,095.",
        11.4, ink, "Lato", "center")
    paragraph(446, "In the computation, every integer from 1 to 5,000 took at most two four-prime differences and a correction of size at most 105. The algorithm checked the sums individually.", 488)
    sub(519, "Why a fixed system can cover every integer")
    paragraph(544, "For any fixed positive share at all large scales, a sumset theorem of Kaisa Matomäki gives many distinct pair sums. A shortest-path argument then bounds the required number of four-term differences and the correction by a constant depending only on the share.", 604)
    paragraph(631, "Use a fixed number of copies of the original equations and allow only the bounded integer corrections. Every output is an integer. If the original solutions used polynomially many bits in the input length, the enlarged system does too.", 695, col=gray, size=11.8)
    footer(5, [("Proof and hypotheses", "cover.md"), ("Computed paths", "cover-check.txt"),
               ("Matomäki, Theorem 2.1", "https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/SumsetsOfPrimes.pdf#page=3")])


def penalty():
    title(6, "A cost specific to one construction", "The cost of a short interval",
          "In Bhargava and Burungale’s definition of the integers, two rational endpoints must bracket the input in an extremely narrow interval. How many bits can this require?")
    sub(189, "A lower bound in three steps")
    for j, (tag, head, detail) in enumerate([
        ("6", "Six linear factors", "A product of six terms forces a divisor M. For almost every prime input near X, M grows like X to the sixth power on a logarithmic scale."),
        ("48", "The norm is a square", "Doubling makes the norm numerator a square divisible by M². The width rule uses its 24th power. The exponent on M is at least 2 × 24 = 48."),
        ("288", "The endpoint cost", "Using S. David’s theorem on elliptic logarithms, even the double logarithm of endpoint height exceeds X raised to any fixed power below 6 × 48 = 288 for almost all primes near X.")]):
        y = 215+j*104
        box(L, y, 72, 76, mint if j < 2 else sand)
        txt(84, y+48, tag, 24, rust if j == 2 else teal, "Bold", "center")
        txt(137, y+14, head, 13, ink, "Bold")
        paragraph(y+36, detail, y+88, size=11.5, lead=15.5, x=137, width=427, col=gray)
    line(L, 528, R, 528)
    data = (HERE/"sextic-check.txt").read_text(encoding="utf-8")
    q = re.search(r"5000000\s+(\d+)\s+\S+\s+(\S+)", data)
    txt(L, 562, f"{100*float(q[2]):.3f}%", 22, teal, "Bold")
    paragraph(547, f"Of {int(q[1]):,} primes from five to ten million, this share had no square of a prime above 25 dividing the product. The limiting prediction is about 94.961%.",
              591, x=166, width=398, size=11.4, lead=15.5)
    sub(622, "What the experiment checks")
    paragraph(647, "It checks the arithmetic of the divisor M. No enormous endpoint was constructed. The proof constrains systems retaining these coordinates. Other ways to define integers may have very different costs.", 696)
    footer(6, [("Endpoint proof", "endpoints.md"), ("Distribution of M", "sextic.md"),
               ("Inert primes", "inert.md"), ("Theorem A", "https://arxiv.org/html/2611.16130v2#S1")])


def improvement():
    title(7, "Changing the construction", "Why check twice?",
          "A numerator can contain many unnecessary primes. The original interval shrinks to pay for all of them. Can a second test exclude the extras?")
    sub(188, "Keep only the common primes")
    paragraph(214, "Every prime required by the input must divide both numerators. We choose the second elliptic point so that an unwanted prime dividing the first numerator fails the second test.", 254)
    data = (HERE/"two-test-check.txt").read_text(encoding="utf-8")
    rows = re.findall(r"common numerator gcd (\d+) ratio to 4g (\d+)", data)
    assert len(rows)==2 and [int(x) for x,y in rows]==[718559100*101,718559100]
    txt(L, 286, "Small control at input 1", 11.3, gray, "Bold")
    txt(386, 286, "Greatest common divisor", 11.3, gray, "Bold", "right")
    txt(R, 286, "Extra factor", 11.3, gray, "Bold", "right")
    line(L, 298, R, 298)
    for j,(n,f) in enumerate(rows):
        y = 326+j*40
        col = rust if j==0 else teal
        txt(L, y, ["First trial", "Second trial"][j], 12, ink, "Bold")
        txt(386, y, f"{int(n):,}", 14, col, "Bold", "right")
        txt(R, y, "× "+f, 14, col, "Bold", "right")
    line(L, 383, R, 383)
    paragraph(404, "The first numerator has 37,702 bits. The trial that removed the unwanted factor 101 left exactly four times the six-factor product. This checks the arithmetic at one input.", 444, size=11.6, lead=16.5, col=gray)
    box(L, 468, R-L, 106, mint)
    txt(L+15, 493, "A smaller exponent for the displayed coordinates", 13, teal, "Bold")
    paragraph(517, "Near X, the new double logarithm of endpoint height can be bounded above by X to power 144 times a power of log X. The old lower bound approaches power 288. Another version uses powers of 2 in place of real endpoints.", 561, size=11.8, lead=16, x=L+15, width=R-L-30)
    sub(610, "Which costs remain unknown?")
    paragraph(635, "Both arguments use results from the Bhargava and Burungale preprints. We have no matching bound for the variables that implement their denominator tests and arithmetic on point indices. The complete witness could still be much larger.", 698)
    footer(7, [("Two tests", "two-tests.md"), ("Three tests", "three-tests.md"),
               ("Exact comparison", "two-test-check.txt"), ("Original cost", "endpoints.md")])


def closing():
    title(8, "Where the pieces meet", "What would count as progress?",
          "Can one fixed system define the integers over the rationals with witnesses whose bit length is polynomial in the bit length of the input?")
    box(L, 178, R-L, 134, mint)
    txt(L+16, 203, "AN EQUIVALENT TARGET", 10.7, teal, "Bold")
    paragraph(233, "Find equations that never admit a noninteger and whose short solutions earn a fixed positive share in the zeta test at every sufficiently large scale.", 293,
              x=L+16, width=R-L-32, size=15.2, lead=21.8, face="Bold")
    sub(350, "How the pieces fit")
    points = [
        ("01", "Local arithmetic", "At each integer, test projective solutions with a size limit and a denominator check. At sufficient precision these scores agree exactly with rational solvability within the budget."),
        ("02", "The spectral test", "Weight the scores on integers between the square root of X and X. A sum over zeta zeros measures overlap with the primes. A positive lower limit supplies a fixed share at suitable scales."),
        ("03", "The covering step", "Bounded sums of those certified integers give a definition of all integers. This step needs global exclusion of nonintegers, which no finite experiment here proves.")]
    for j, (n, head, body) in enumerate(points):
        y = 389+j*87
        txt(L, y, n, 16.1, teal, "Bold")
        txt(L+42, y, head, 13.1, ink, "Bold")
        paragraph(y+20, body, y+65, 11.55, 15.7, x=L+42, width=R-L-42, col=gray)
    line(L, 635, R, 635)
    paragraph(659, "The equivalence and finite counts stand independently of the flag model. Its conditional contribution is a geometric interpretation of witness cost. Finding equations that meet the target remains open in this study.", 704, size=11.9, lead=16.7)
    footer(8, [("Read the criterion", "pole.md"), ("Worst-case rates", "rates.md"),
               ("Prior audit", "audit-05.md"), ("All notes and code", "README.md")])


if __name__ == "__main__":
    for section in (opening, boxes, curves, spectral, cover, penalty, improvement, closing):
        section()
    c.save()
    print(OUT)
