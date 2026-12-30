"""Measure the explicit sextic divisor in Bhargava--Burungale's Theorem A.

All divisibility and counting steps are exact. Logarithms and comparison
constants below are floating point. No elliptic-curve witnesses are computed.
"""

from collections import Counter
from math import fsum, isqrt, log, prod

from check_prime_cover import primes

SHIFTS = (3, 5, 7, 9, 11, 13)


def sextic(q):
    x = 16*q+8
    g = prod(16*q+c for c in SHIFTS)
    assert g == (x*x-1)*(x*x-9)*(x*x-25)
    return g


def direct(q):
    """Independent small control. Remove prime powers one linear form at a time."""
    result = 1
    for c in SHIFTS:
        a, r = 16*q+c, 3
        while r*r <= a:
            exponent = 0
            while a % r == 0:
                exponent += 1
                a //= r
            if r > 25 and exponent % 2:
                result *= r
            r += 2
        if a > 25:
            result *= a
    return result


def penalties(X, P):
    """Build T=g/M for q in the prime window, using progressions.

    Small-prime multiplicities contribute one prime for each power.
    Large-prime multiplicities contribute r^2 for each even power.
    """
    cap = 32*X+13
    T = {q: 1 for q in P if X <= q < 2*X}
    big_square = set()
    for r in P:
        if r > 25 and r*r > cap:
            break
        if r == 2:
            continue
        factor = r if r <= 25 else r*r
        m = factor
        while m <= cap:
            inv = pow(16, -1, m)
            for c in SHIFTS:
                start = X+(-c*inv-X) % m
                for q in range(start, 2*X, m):
                    if q in T:
                        T[q] *= factor
                        if r > 25:
                            big_square.add(q)
            m *= factor
    return T, big_square


def model(R, P):
    terms, clean = [], []
    for r in P:
        if r > R:
            break
        if r == 2:
            continue
        if r <= 25:
            a = sum(c % r != 0 for c in SHIFTS)
            terms.append(log(r)*a*r/(r-1)**2)
        else:
            terms.append(log(r)*12*r/((r-1)*(r*r-1)))
            clean.append(1-6/(r*(r-1)))
    value, prob = fsum(terms), prod(clean)
    tail = 12*(log(R)+1)/R/((1-1/R)*(1-1/R**2))
    print("Model, primes through %d (floating point, analytic tails only)" % R)
    print("mean log(g/M)   %.8f   upper tail bound %.8f" % (value, tail))
    print("no r>25 square  %.8f   absolute tail bound %.8f" % (prob, 6/R))


def summarize(X, P):
    data, big = penalties(X, P)
    counts = Counter(data.values())
    ratios, logM = [], []
    for q, t in data.items():
        g = sextic(q)
        assert g % t == 0
        M = g//t
        if X <= 10000:
            assert M == direct(q)
        ratios.append(log(t))
        logM.append(log(M))
    k = len(data)
    assert sum(counts.values()) == k
    print("%8d %8d    %.6f       %.6f     %.6f %7d" %
          (X, k, fsum(ratios)/k, 1-len(big)/k,
           fsum(logM)/k, len(counts)))


def main():
    if not __debug__:
        raise RuntimeError("This check needs assertions enabled")
    P = primes(10_000_000)
    model(2_000_000, P)
    print("Observed prime windows [X,2X)")
    print("       X   primes    mean log(g/M)  no large sq  mean log M   #T")
    for X in (1000, 10000, 100000, 1000000, 5000000):
        summarize(X, P)
    print("Independent factor-by-factor controls passed through X=10000.")
    print("These data describe M, not the size of any computed witness.")


if __name__ == "__main__":
    main()
