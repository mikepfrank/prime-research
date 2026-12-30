"""One quadratic character for all odd primes through U, plus checks.

The construction visits odd integers in decreasing order. It never requests a
prime list. Only the independent controls below use reference primes.
"""

from itertools import product
from math import lcm

from check_shtuka_windows import error_moments, find_roots, jacobi


def character(upper, predictions):
    """Match prescribed signs at ALL odd primes <= upper.

    Return an integer D == 5 mod 8. We use the sign - at predicted primes.
    Even inputs and predictions outside the range are immaterial.
    """
    if upper < 3:
        raise ValueError("upper must be at least 3")
    base = lcm(*range(3, upper+1, 2))
    d = 5
    for m in reversed(range(3, upper+1, 2)):
        power = m
        while power*m <= upper:
            power *= m
        step = 8 * (base//power)
        target = -1 if m in predictions else 1
        for j in range(m):
            if jacobi(d+j*step, m) == target:
                d = (d+j*step) % (8*base)
                break
    assert 0 < d < 8*base and d % 8 == 5
    return d


def diagnosed(upper, hits):
    """Use the old integer sums on [5, upper], without its window restriction."""
    if upper < 5 or any(x < 5 or x > upper for x in hits):
        raise ValueError("Expected predictions in 5..upper")
    d = character(upper, hits)
    degree = error_moments(5, upper, hits, d, 0)[0][0]
    moments = error_moments(5, upper, hits, d, degree)[0]
    errors = find_roots(5, upper, moments)
    return d, errors


def checked_signs(upper, hits, d):
    # A separate trial-division table, Euler's criterion, and no Jacobi calls.
    from math import isqrt
    primes = set()
    for p in range(3, upper+1, 2):
        if all(p % k for k in range(2, isqrt(p)+1)):
            expected = p-1 if p in hits else 1
            assert pow(d, (p-1)//2, p) == expected
            primes.add(p)
    return primes


def check_characters():
    upper = 27
    odds = range(3, upper+1, 2)
    outputs = set()
    for labels in product((0, 1), repeat=len(odds)):
        hits = {x for x, b in zip(odds, labels) if b}
        d = character(upper, hits)
        checked_signs(upper, hits, d)
        outputs.add(d)
    print("Odd labels on 3..27:", 2**len(odds), "distinct D:", len(outputs))

    upper = 17
    for mask in range(1 << (upper-4)):
        hits = {x for x in range(5, upper+1) if mask & (1 << (x-5))}
        d, recovered = diagnosed(upper, hits)
        exact = checked_signs(upper, hits, d) - {3}
        assert recovered == exact ^ hits
    print("Complete decodings on 5..17:", 1 << (upper-4))

    # A real input to the decoder can be supplied by any rule.
    upper = 1000
    hits = {x for x in range(5, upper+1) if (x*x-1) % 24 == 0}
    d, recovered = diagnosed(upper, hits)
    primes = checked_signs(upper, hits, d) - {3}
    assert recovered == primes ^ hits
    print("5..1000, x*x = 1 mod 24: predictions", len(hits), "D bits", d.bit_length())
    print("Missed", len(recovered-hits), "spurious", len(recovered & hits))

    for upper in (31, 81, 121, 243, 729, 1000, 2187):
        for ans in (set(), set(range(3, upper+1, 2)),
                    {i for i in range(3, upper+1) if i % 7 < 3}):
            checked_signs(upper, ans, character(upper, ans))
    print("All sign and power-boundary checks passed.")


def compare_cosets():
    """All saturated sets for two compatible quotient maps.

    Uniform joint group modulo lcm(a,b), with maps to mod a and mod b.
    These contain every possible fiber size in the two-quotient proof.
    """
    pairs = 0
    sharp = set()
    for a in range(1, 9):
        for b in range(1, 9):
            n = lcm(a, b)
            d = max(a, b)
            def sets(k):
                return [sum(1 << i for i in range(n) if bits >> (i % k) & 1)
                        for bits in range(1 << k)]
            for x, y in product(sets(a), sets(b)):
                pairs += 1
                if x != y:
                    diff = (x ^ y).bit_count()
                    assert diff*d >= n
                    if diff*d == n:
                        sharp.add(d)
                if x & ~y:
                    assert (x & ~y).bit_count()*a*b >= n
    assert sharp == set(range(1, 9))
    print("Pairs of cylinder sets for all cyclic quotients of sizes 1..8:", pairs)
    print("Minimum symmetric difference 1/d attained for d=1..8.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This check needs assertions enabled")
    check_characters()
    compare_cosets()
