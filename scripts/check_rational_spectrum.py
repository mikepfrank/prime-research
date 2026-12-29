"""Check the rational witness spectrum and the entire prime function in note 04.

Python 3.11+, standard library only. The zeta calculation uses integer
bounds. The square-family convergence and integral tests are diagnostics.
"""
from csv import DictReader
from fractions import Fraction
from math import cos, fsum, isqrt, pi, sin
from pathlib import Path


def require(condition, explanation):
    if not condition:
        raise ArithmeticError(explanation)


def ceil_div(n, d):
    return -(-n // d)


def pell_residuals():
    a, q = 1, 0
    for _ in range(48):
        a, q = a + 2*q, a + q
        require(abs(a*a - 2*q*q) == 1, "cleared residual")
    print(f"Last of 48 Pell approximants: {a}/{q}")
    print(f"Exact absolute residual |y^2-2| = 1/{q*q}")


def lattice_modes():
    # x^2 = n, y = x^A. Here x = a/q, y = b/q.
    # Every valid rational x is integral. The theoretical height at j^2
    # is j^A. Check it by enumerating a, b and q without this shortcut.
    checked = 0
    for B in (2, 5, 11, 20):
        for A in (2, 3, 6):
            for n in range(2, 26):
                best = B+1
                for q in range(1, B+1):
                    for a in range(-B, B+1):
                        if a*a != n*q*q:
                            continue  # First energy term is already positive.
                        for b in range(-B, B+1):
                            if b*q**(A-1) == a**A:
                                best = min(best, max(q, abs(a), abs(b)))
                j = isqrt(n)
                target = min(B+1, j**A) if j*j == n else B+1
                require(best == target, ("least height", n, A, B, best))
                checked += 1
    print(f"Square-family finite height tests: {checked}")


def rate_experiment():
    # Normalized half-integer gap times J^3, eta = J^(-A).
    limit = 2**18
    print("Square-family half-integer errors, normalized by J^3")
    print(" A     J=32       J=128      J=512      J=2048     predicted limit")
    for A in (2, 3, 6):
        values = []
        for J in (32, 128, 512, 2048):
            normalized = (J**3/pi**2)*fsum(
                1 / ((1 + (J/j)**(2*A)) * (j*j - 0.5)**2)
                for j in range(2, limit+1)
            )
            values.append(normalized)
        predicted = 1 / (2*pi*A*sin(3*pi/(2*A)))
        require(abs(values[-1] - predicted) < 0.0001, ("rate", A))
        print(f"{A:2d} " + "".join(f"{s:11.8f}" for s in values) + f"    {predicted:.8f}")
    print(f"Analytic upper bound for omitted tail after scaling: "
          f"{4*(2048/limit)**3/(3*pi*pi):.3g} (rounded)")


def mellin_check(support):
    # At s=3/2 put x=tan(pi*v/2)^2 in the negative-axis integral.
    # This is a midpoint-rule diagnostic on the finite, recovered prime set.
    steps = 256
    subtotal = []
    for j in range(steps):
        angle = pi*(j+0.5)/(2*steps)
        c, s = cos(angle)**2, sin(angle)**2
        subtotal.append(fsum(2*c/(n*c+s)**2 for n in support))
    quadrature = fsum(subtotal) / steps
    direct = fsum(n**-1.5 for n in support)
    print(f"Finite Mellin transform at 3/2: {quadrature:.12f}, direct: {direct:.12f}")
    require(abs(quadrature-direct) < 1e-12, "Mellin normalization")


def zeta_bounds(s, scale, terms):
    # Alternating zeta, transformed by binomial finite differences.
    # Each mean at level k has rounding error <= 2^k in scale units.
    row = [scale // (j+1)**s for j in range(terms)]
    low, high = 0, 0
    for k in range(terms):
        weight = 1 << (k+1)
        low += (row[0] - (1 << k)) // weight
        high += ceil_div(row[0] + (1 << k), weight)
        row = [x-y for x, y in zip(row, row[1:])]
    high += ceil_div(scale, 1 << terms)
    factor = 1 << (s-1)
    return max(scale, low*factor//(factor-1)), ceil_div(high*factor, factor-1)


def log_bounds(n, scale):
    # Evaluate ln(n/scale) = 2 atanh((n-scale)/(n+scale)).
    # Nonnegative interval arithmetic, rounding out at every step.
    require(scale <= n <= 2*scale, "logarithm range")
    a, b = n-scale, n+scale
    lo, hi = a*scale//b, ceil_div(a*scale, b)
    x, y = lo, hi
    low, high = 0, 0
    terms = 114
    for j in range(terms):
        low += 2*x//(2*j+1)
        high += ceil_div(2*y, 2*j+1)
        x = (x*lo*lo)//(scale*scale)
        y = ceil_div(y*hi*hi, scale*scale)
    high += ceil_div(3*scale, 3**(2*terms+1))
    return low, high


def prime_zeta_bounds(scale, order):
    # Euler product inversion without an input list of primes.
    # P(s) = ln(zeta(s)) - sum_{m>=2} P(ms)/m.
    tail = ceil_div(3*scale, 2**order)
    series = {}
    for s in range(order, 1, -1):
        zl, zu = zeta_bounds(s, scale, order)
        low = log_bounds(zl, scale)[0] - tail
        high = log_bounds(zu, scale)[1]
        for m in range(2, order//s + 1):
            l, u = series[m*s]
            low -= ceil_div(u, m)
            high -= l//m
        series[s] = (max(0, low), high)
        require(high >= max(0, low), ("Euler inversion", s))
    return series


def atan_inv(d):
    # Alternating series at 1/d. Starts with a positive term.
    value = sum(Fraction((-1)**j, (2*j+1)*d**(2*j+1)) for j in range(90))
    return value, value + Fraction(1, 181*d**181)


def pi_bounds():
    a, b = atan_inv(5)
    c, d = atan_inv(239)
    return 16*a - 4*d, 16*b - 4*c


def decimal_bin(bounds, digits):
    l, u = bounds
    left, right = int(l*10**digits), int(u*10**digits)
    require(0 < l < u < 1 and left == right, "decimal interval")
    return "0." + str(left).zfill(digits)


def prime_function():
    # First compute both quantities from zeta without opening a prime table.
    order, scale = 256, 10**108
    series = prime_zeta_bounds(scale, order)
    p2 = tuple(Fraction(v, scale) for v in series[2])
    low, high = pi_bounds()
    moments = [sum(Fraction((s-1)*series[s][k], (1 << (s-2))*scale)
                   for s in range(2, order+1)) for k in (0, 1)]
    moments[1] += Fraction(order+1, 4**(order-1))
    half = 1-moments[1]/low**2, 1-moments[0]/high**2
    print(f"Zeta-only calculation (no prime table), s = 2 through {order}")
    print("P(2)       =", decimal_bin(p2, 60), "(truncated)")
    print("A_0(1/2)   =", decimal_bin(half, 60), "(truncated)")
    # Cross-check against the saved 79-zero experiment, through n=500.
    source = Path(__file__).resolve().parents[1]/"research"/"note-03"/"recovered.csv"
    with source.open(encoding="utf-8", newline="") as stream:
        rows = list(DictReader(stream))
    require([int(row["n"]) for row in rows] == list(range(2, 501)), "saved grid")
    support = [int(row["n"]) for row in rows if row["exponent"] == "1"]
    require(len(support) == 95, "saved prime count")
    partial_p2 = sum(Fraction(1, n*n) for n in support)
    partial_moment = sum(Fraction(4, (2*n-1)**2) for n in support)
    p2_gap = p2[0]-partial_p2, p2[1]-partial_p2
    half_gap = 1-partial_moment/low**2-half[1], 1-partial_moment/high**2-half[0]
    require(0 < p2_gap[0] < p2_gap[1] < Fraction(1, 500), "P(2) table tail")
    require(0 < half_gap[0] < half_gap[1] < 2/(999*low**2), "half table tail")
    print("Omitted P(2) contribution above 500:     ", decimal_bin(p2_gap, 18))
    print("Omitted 1-A_0(1/2) contribution above 500:", decimal_bin(half_gap, 18))
    mellin_check(support)


def main():
    pell_residuals()
    lattice_modes()
    prime_function()
    rate_experiment()


if __name__ == "__main__":
    main()
