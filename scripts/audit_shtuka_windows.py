"""Independent arithmetic controls for check_shtuka_windows.py.

Here, and only in the reference checks, use a direct sieve and Euler's
criterion. The geometric tests use finite groups, without running Lean.
"""
import csv
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import random

import check_shtuka_windows as calc


def expect(test, message):
    if not test:
        raise ArithmeticError(message)


def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = b"\0\0"
    for i in range(2, isqrt(limit) + 1):
        if flags[i]:
            for m in range(i * i, limit + 1, i):
                flags[m] = 0
    return {i for i, flag in enumerate(flags) if flag}


def atanh_log(y, k=40):
    """Rational bounds on log y for 1 <= y <= 2."""
    z = (y - 1) / (y + 1)
    expect(0 <= z <= Fraction(1, 3), "log domain")
    t = z
    a = Fraction(0)
    for j in range(k):
        a += 2 * t / (2 * j + 1)
        t *= z * z
    return a, a + 2 * t / ((2 * k + 1) * (1 - z * z))


LOG_TWO = atanh_log(Fraction(2))


@lru_cache(maxsize=None)
def exact_weight(m):
    b = m.bit_length() - 1
    rest = atanh_log(Fraction(m, 1 << b))
    low, high = ((calc.SCALE * (b * x + y)) // m for x, y in zip(LOG_TWO, rest))
    expect(low == high, "ambiguous weight")
    return low


def sign(d, p):
    x = pow(d, (p - 1) // 2, p)
    expect(x in (1, p - 1), ("ramified prime", p))
    return 1 if x == 1 else -1


def audit_set(lo, hi, hits, primes, decode=True):
    truth = {p for p in primes if lo <= p <= hi}
    errors = truth ^ hits
    if decode:
        d, missed, spurious, row = calc.diagnose(lo, hi, hits)
        expect(missed == truth - hits and spurious == hits - truth, "error locations")
    else:
        d = calc.field(lo, hi, hits)
        row = calc.error_moments(lo, hi, hits, d, 2)
    powers, mass, signed, _ = row
    expect(d % 8 == 5, "field")
    expect({p for p in truth if sign(d, p) == -1} == truth & hits, "field signs")
    expected = [sum(m**j for m in errors) for j in range(len(powers))]
    expect(powers == expected, "power sums")
    expect(mass == sum(map(exact_weight, errors)), "independent error mass")
    expected_signed = sum(sign(d, p) * exact_weight(p) for p in truth)
    expect(signed == expected_signed, "independent signed mass")
    control, _ = calc.integer_sums(lo, hi, 1, len(powers) - 1, negate_at=hits)
    expect(control[-1] == signed, "untwisted mass comparison")
    expect(all(control[j] + sum(m**j for m in hits) == value
               for j, value in enumerate(powers)), "untwisted power comparison")
    return truth - hits, hits - truth


def archive_test(primes):
    path = Path(__file__).resolve().parents[1] / "research/note-02/scores-251-500.csv"
    with path.open(encoding="utf-8", newline="") as f:
        scores = {int(row["n"]): Fraction(row["score"]) for row in csv.DictReader(f)}
    expect(sorted(scores) == list(range(251, 501)), "score grid")
    hits = {m for m, score in scores.items() if score > Fraction(3, 4)}
    missed, spurious = audit_set(251, 500, hits, primes)
    print("Note 02 at threshold 0.75 on 251..500. Candidates", len(hits))
    print("Missed", sorted(missed), "spurious", sorted(spurious))


def line_index(m, a, b):
    """Direct index of the sum of two lines in (Z/m)^2."""
    span = {((x + y) % m, (a * x + b * y) % m)
            for x, y in product(range(m), repeat=2)}
    return m * m // len(span)


def test_geometry():
    pairs = 0
    for k in range(1, 4):
        m = 3**k
        for a, b in product(range(m), repeat=2):
            i = line_index(m, a, b)
            j = line_index(m // 3, a, b)
            expect(i == gcd(m, a - b), "quotient index")
            expect(i == j * (3 if a == b else 1), "successive levels")
            pairs += 1
    print("Direct subgroup enumerations, ordered slope pairs", pairs)
    tested = 0
    for n in range(1, 15):
        lo, hi = calc.window(n)
        if hi < lo:
            continue
        m = 3**n
        # Differences suffice, since both index and collision are functions of a-b.
        for delta in range(hi - lo + 1):
            expect(gcd(delta, m) == gcd(delta, m // 3) * (3 if delta == 0 else 1),
                   "window collision")
            tested += 1
    print("Differences tested at actual window levels 1..14", tested)


def test_layer(primes):
    # The proxy witness m*z = 1 has minimum rational height m.
    # It deliberately has solutions at composites too.
    lo, hi = calc.window(10)
    truth = {p for p in primes if lo <= p <= hi}
    integral = [0, 0]
    for b in range(hi):
        hits = set(range(lo, b + 1))
        d = calc.field(lo, hi, hits)
        _, mass, signed, _ = calc.error_moments(lo, hi, hits, d, 0)
        full = sum(map(exact_weight, truth))
        missing, rem = divmod(full + signed, 2)
        expect(rem == 0 and missing == sum(exact_weight(p) for p in truth if p > b),
               "threshold mass")
        expect(mass == sum(map(exact_weight, hits ^ truth)), "threshold errors")
        integral[0] += missing
        integral[1] += (2 * b + 1) * missing
    for r in (1, 2):
        expect(integral[r - 1] == sum(exact_weight(p) * p**r for p in truth),
               "layer integral")
    print("Height proxy m*z=1, thresholds 0..329, scaled first two moments", integral)


def main():
    primes = sieve(1800)
    for m in range(5, 1801):
        expect(calc.weight(m) == exact_weight(m), "logarithm rounding")
    print("Rational log enclosures matched all scaled weights 5..1800")
    test_geometry()
    audit_set(*calc.test_list(), primes)
    print("Synthetic six-error example verified against sieve")
    archive_test(primes)
    lo, hi = 13, 25
    for bits in range(1 << (hi - lo + 1)):
        hits = {m for m in range(lo, hi + 1) if (bits >> (m - lo)) & 1}
        audit_set(lo, hi, hits, primes)
    print("All 8192 labelings of 13..25 recovered, including empty and full")
    rng = random.Random(314159)
    stats = [0, 0]
    for n in range(1, 15):
        lo, hi = calc.window(n)
        grid = set(range(lo, hi + 1))
        truth = grid & primes
        for hits in (set(), grid, truth, {m for m in grid if gcd(m, 210) == 1}):
            audit_set(lo, hi, hits, primes, decode=len(hits ^ truth) <= 16)
            stats[0] += 1
        for j in range(9):
            changes = set(rng.sample(sorted(grid), min(j, len(grid))))
            audit_set(lo, hi, truth ^ changes, primes)
            stats[1] += 1
    print("Levels 1..14, fixed tests", stats[0], "seeded error-location tests", stats[1])
    print("Untwisted signed test function agreed on all audited sets")
    test_layer(primes)
    print("All reference checks passed.")


if __name__ == "__main__":
    main()
