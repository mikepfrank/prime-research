"""One quadratic character checks an arbitrary candidate set in a short window.

Standard library only. The decoder consumes no prime table or primality test.
It sums the formal logarithm over ordered tuples of odd integers, followed by
prime-power inversion. The independent audit script uses a reference sieve.
"""

from decimal import Decimal, localcontext
from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm

SCALE = 10**24


def window(n):
    """Inclusive integer endpoints of [win(n), exp(1/2) win(n)], ignoring 2,3."""
    if n < 1:
        raise ValueError("Positive level required")
    with localcontext() as ctx:
        ctx.prec = 60
        a = Decimal(n).ln()
        t = (max(Decimal(0), a.next_minus()) ** 2).next_minus()
        u = (a.next_plus() ** 2).next_plus()
        lower = t.exp().next_minus()
        upper = u.exp().next_plus()
        last_lo = (t + Decimal("0.5")).next_minus().exp().next_minus()
        last_hi = (u + Decimal("0.5")).next_plus().exp().next_plus()
        if (n > 1 and int(lower) != int(upper)) or int(last_lo) != int(last_hi):
            raise ArithmeticError("Window endpoints need more precision")
        return max(5, int(lower) + 1), int(last_lo)


@lru_cache(maxsize=None)
def weight(m):
    """Floor of SCALE * log(m)/m. Decimal.ln is correctly rounded."""
    with localcontext() as ctx:
        ctx.prec = 64
        a = Decimal(m).ln()
        lo = ((a.next_minus() * SCALE).next_minus() / m).next_minus()
        hi = ((a.next_plus() * SCALE).next_plus() / m).next_plus()
        if int(lo) != int(hi):
            raise ArithmeticError("Weight needs more precision")
        return int(lo)


def jacobi(a, m):
    if m <= 0 or m % 2 == 0:
        raise ValueError("Expected positive odd denominator")
    a %= m
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if m % 8 in (3, 5):
                sign = -sign
        if a % 4 == m % 4 == 3:
            sign = -sign
        a, m = m % a, a
    return sign if m == 1 else 0


def field(lo, hi, hits):
    """All true primes in hits have sign -1. The others have sign +1."""
    if lo < 5 or hi >= 2 * lo or any(not lo <= m <= hi for m in hits):
        raise ValueError("Use a set of integers from a window with 5 <= L and U < 2L")
    base = lcm(*range(lo | 1, hi + 1, 2))
    d = 1 + 4 * base
    for m in sorted(hits):
        if m % 2 == 0:
            continue
        stride = 8 * (base // m)
        # No assumption about the Jacobi symbol at a composite denominator.
        for j in range(1, m):
            if jacobi(1 + j * stride, m) == -1:
                d += j * stride
                break
    if d % 8 != 5:
        raise ArithmeticError("Unexpected square class")
    return d


def integer_sums(lo, hi, d, degree, *, negate_at=frozenset()):
    """Return twisted power sums 0..degree and the scaled log weight.

    Odd integers only, including powers and products. No table of coefficients
    indexed by the product and no prime labels are formed. The optional
    comparison changes the test function on a set, not the character.
    """
    if degree < 0 or lo < 5:
        raise ValueError("Invalid degree or interval")
    size = degree + 2
    top = 0
    while 3**(top + 1) <= hi:
        top += 1
    totals = {(r, k): [0] * size for r in range(1, top + 1)
              for k in range(1, top // r + 1)}
    visits = 0
    signs = {a: jacobi(d, a) for a in range(3, hi + 1, 2)}

    def visit(product, length, symbol):
        nonlocal visits
        for a in range(3, hi // product + 1, 2):
            m, k, sign = product * a, length + 1, symbol * signs[a]
            visits += 1
            power, twist, r = m, sign, 1
            while power <= hi:
                if power >= lo:
                    row = totals[r, k]
                    value = -twist if power in negate_at else twist
                    part = value
                    for i in range(degree + 1):
                        row[i] += part
                        part *= power
                    row[-1] += value * weight(power)
                r += 1
                power *= m
                twist *= sign
            if 3 * m <= hi:
                visit(m, k, sign)

    visit(1, 0, 1)
    values = {}
    for r in range(top, 0, -1):
        row = [Fraction(0) for _ in range(size)]
        for k in range(1, top // r + 1):
            for i, value in enumerate(totals[r, k]):
                row[i] += Fraction(value if k % 2 else -value, k)
                if k > 1:
                    row[i] -= Fraction(values[r * k][i], k)
        if any(entry.denominator != 1 for entry in row):
            raise ArithmeticError("Nonintegral inversion")
        values[r] = tuple(int(v) for v in row)
    return values.get(1, (0,) * size), visits


def error_moments(lo, hi, hits, d, degree):
    twisted, visits = integer_sums(lo, hi, d, degree)
    power_sums = [twisted[j] + sum(m**j for m in hits) for j in range(degree + 1)]
    mass = twisted[-1] + sum(weight(m) for m in hits)
    return power_sums, mass, twisted[-1], visits


def find_roots(lo, hi, moments):
    """Newton identities, then evaluate the monic polynomial on the interval."""
    e = moments[0]
    if e < 0 or e > hi - lo + 1 or len(moments) != e + 1:
        raise ValueError("Unexpected number of errors or moments")
    coeffs = [1]
    for k in range(1, e + 1):
        v = -sum(coeffs[k - j] * moments[j] for j in range(1, k + 1))
        if v % k:
            raise ArithmeticError("Nonintegral Newton coefficient")
        coeffs.append(v // k)
    roots = set()
    for m in range(lo, hi + 1):
        y = 0
        for c in coeffs:
            y = y * m + c
        if y == 0:
            roots.add(m)
    if len(roots) != e:
        raise ArithmeticError("Error polynomial does not split on this grid")
    return roots


def diagnose(lo, hi, hits):
    d = field(lo, hi, hits)
    counts, mass, signed, visits = error_moments(lo, hi, hits, d, 0)
    e = counts[0]
    if e < 0 or e > max(0, hi - lo + 1):
        raise ArithmeticError("Out-of-range count")
    full = error_moments(lo, hi, hits, d, e)
    if full[1:] != (mass, signed, visits):
        raise ArithmeticError("Mismatched scalar sums")
    errors = find_roots(lo, hi, full[0]) if e else set()
    if sum(weight(m) for m in errors) != mass:
        raise ArithmeticError("Weight disagrees with error locations")
    return d, errors - hits, errors & hits, full


def test_list():
    """An intentionally corrupted example with three matching ordinary totals."""
    lo, hi = window(10)
    hits = {m for m in range(lo, hi + 1) if gcd(m, 210) == 1}
    hits -= {209, 223, 241, 257, 289, 299, 319, 323}
    return lo, hi, hits


def main():
    lo, hi, hits = test_list()
    d, missed, spurious, (errors, mass, signed, visits) = diagnose(lo, hi, hits)
    # A separate, untwisted calculation for comparison and normalization only.
    reference, _ = integer_sums(lo, hi, 1, 2)
    ordinary = [sum(m**j for m in hits) for j in range(3)]
    control, _ = integer_sums(lo, hi, 1, errors[0], negate_at=hits)
    if (control[-1] != signed or any(control[j] + sum(m**j for m in hits) != total
                                     for j, total in enumerate(errors))):
        raise ArithmeticError("Untwisted comparison failed")
    print("Shtuka window at n=t=10, integer endpoints", lo, hi)
    print("Input", sorted(hits))
    print("Candidate count, sum, sum of squares", ordinary)
    print("Untwisted reference", list(reference[:3]))
    print("D bits", d.bit_length(), "D mod 8", d % 8)
    print("D =", d)
    print("Ordered tuples per contraction", visits)
    print("Error count and power sums", errors)
    print("Untwisted signed test function agrees on all powers and weight")
    print("Missed", sorted(missed))
    print("Spurious", sorted(spurious))
    print("Weights below use floors in units of 10^-24.")
    print("Full mass", reference[-1], "signed", signed, "error", mass)
    plus = Fraction(reference[-1] + signed, 2)
    if plus.denominator != 1 or plus != sum(weight(m) for m in missed):
        raise ArithmeticError("Incorrect split mass")
    print("Positive-sign mass fraction (rounded)", format(float(plus / reference[-1]), ".12f"))
    if ordinary != list(reference[:3]):
        raise ArithmeticError("This input should fool the first three untwisted tests")
    corrected = (hits - spurious) | missed
    check = diagnose(lo, hi, corrected)[-1]
    if check[0] != [0] or check[1] != 0:
        raise ArithmeticError("Second diagnosis failed")
    print("After correction, error count and scaled mass", check[0][0], check[1])


if __name__ == "__main__":
    main()
