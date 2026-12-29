"""Locate missing primes from normalized Taylor coefficients of 1-A.

The default run takes no table as input. With --check-table it reads
note 03 only after recovering the list. Requires python-flint 0.9.0.
"""
from argparse import ArgumentParser
from pathlib import Path

from flint import arb, ctx

from prime_zero_samples import moments, require

LIMIT = 500
ORDER = 2048
CELL_BITS = 1840


def rounded_cell(value):
    """Enclose a real number by its entire cell of width 2^-CELL_BITS."""
    floor = (value * (1 << CELL_BITS)).floor().unique_fmpz()
    require(floor is not None, "could not certify input truncation")
    return arb((2*int(floor) + 1, -CELL_BITS-1), (1, -CELL_BITS-1))


def bracket(s, a, b):
    """Outer bounds for the first missing prime from residuals at s and s+1."""
    require(a > 0 and b > 0, "lost positivity")
    lo = (a**(-arb(1)/s)).lower()
    hi = (a/b).upper()
    first, last = lo.ceil().unique_fmpz(), hi.floor().unique_fmpz()
    require(first is not None and last is not None and first <= last,
            "inconsistent bounds")
    return lo, hi, int(first), int(last)


def from_empty(limit, s, a, b):
    """Use these two inputs only. Never assume a parity or exclude a residue."""
    found = []
    while True:
        lo, hi, first, last = bracket(s, a, b)
        if first != last:
            return found, (lo, hi, first, last)
        if first > limit:
            return found, (lo, hi, first, last)
        require(first >= 2 and (not found or first > found[-1]), "out of order")
        found.append(first)
        w = arb(1)/first**s
        a -= w
        b -= w/first


def deficit(P, s, hits):
    return P[s] - sum(arb(1)/p**s for p in hits)


def summary(s, a, b):
    lo, hi, first, last = bracket(s, a, b)
    return f"{lo.str(12)} to {hi.str(12)}, integer range {first}..{last}"


def check_archive(P, recovered, beyond):
    from csv import DictReader
    import integer_moments
    require(integer_moments.CELL_BITS == CELL_BITS, "different input cell scales")
    cells = [integer_moments.moment_cell(s) for s in (201, 202)]
    for s, cell in zip((201, 202), cells):
        require((P[s]*(1 << CELL_BITS)).floor().unique_fmpz() == cell,
                ("moment cell comparison", s))
    direct, next_integer = integer_moments.decode(LIMIT, 201, *cells)
    require(direct == recovered and next_integer == beyond, "integer-only decoder")
    print("Both input cells and the integer-only decoder agree.")
    path = Path(__file__).resolve().parents[1]/"research"/"note-03"/"recovered.csv"
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(DictReader(f))
    require([int(r["n"]) for r in rows] == list(range(2, LIMIT+1)), "table domain")
    hits = [int(r["n"]) for r in rows if r["exponent"] == "1"]
    require(recovered == hits, "archive comparison")
    print("Independent comparison with the prior 79-zero table passed.")
    # These completeness tests treat all supplied positive entries as sound.
    for s in (2, 73, 74):
        value = deficit(P, s, hits)*LIMIT**s
        print(f"Scaled deficit C_{s} at X={LIMIT}: {value.str(13)}")
        require(value < 1 if s == 74 else value > 1, ("cutoff", s))
    a = deficit(P, 200, hits)
    b = deficit(P, 201, hits)
    print("Full list, s=200:", summary(200, a, b))
    for q in hits:
        weight = arb(1)/q**200
        missing_a, missing_b = a + weight, b + weight/q
        _, _, first, last = bracket(200, missing_a, missing_b)
        require(first == last == q, ("deliberate omission", q))
        if q == hits[-1]:
            print(f"Withhold {q}, s=200:", summary(200, missing_a, missing_b))
    print(f"Each of the {len(hits)} single omissions was identified.")


def run(check_table=False):
    ctx.prec = ORDER + 64
    P = moments(ORDER)
    print(f"Order {ORDER} for source computation, {CELL_BITS} fractional bits per moment")
    s = 201
    found, end = from_empty(LIMIT, s, rounded_cell(P[s]), rounded_cell(P[s+1]))
    lo, hi, first, last = end
    require(first == last and first > LIMIT, "did not isolate a prime past the cutoff")
    print(f"Empty start at orders {s},{s+1}: {len(found)} hits through {LIMIT}")
    print("Results:", " ".join(map(str, found)))
    print(f"Next integer: {first}  ({lo.str(12)} to {hi.str(12)})")
    prefix, failure = from_empty(LIMIT, 200, P[200], P[201])
    lo, hi, first, last = failure
    require(first < last and prefix == found[:len(prefix)], "lower-order comparison")
    # Confirm that the exact bounds themselves straddle both integers.
    a = deficit(P, 200, prefix)
    b = deficit(P, 201, prefix)
    require(a*first**200 > 1 and a > last*b, "rounding-only ambiguity")
    print(f"Orders 200,201 become ambiguous after {prefix[-1]}: {summary(200, a, b)}")
    if check_table:
        check_archive(P, found, end[2])
    return found


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check-table", action="store_true")
    run(parser.parse_args().check_table)
