"""Independent checks of the saved moving-sieve table, run with python -B.

Use a uniform grid for the Fourier integrals, a least-divisor table for labels,
and a direct convolution even on the longer interval. Reuse only the zero list.
"""
import math
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.signal import fftconvolve

from moving_sieve import read_zeros

REPORT = Path(__file__).resolve().parents[1] / "research/moving-sieve-results.txt"


def check_local_factors():
    # c_y(j) is P(center unit | neighbor unit) / P(center unit) modulo W.
    for primes in ((), (2,), (2, 3), (2, 3, 5), (2, 3, 5, 7)):
        w = math.prod(primes)
        units = [i for i in range(w) if math.gcd(i, w) == 1]
        total = 0
        for j in range(1, w + 1):
            factor = math.prod(Fraction(p * (p - 1 - int(j % p != 0)), (p-1)**2)
                               for p in primes)
            good = sum(math.gcd(i-j, w) == 1 for i in units)
            assert factor == Fraction(w * good, len(units)**2)
            total += factor
        assert total == w


def check_table():
    s = np.linspace(-.49, .49, 8193)
    q = np.zeros_like(s)
    q[1:-1] = np.exp(-1 / (1 - (s[1:-1] / .49)**2))
    q /= q.sum()
    g = CubicSpline(np.linspace(-.98, .98, 2*len(s)-1),
                    2*math.pi * fftconvolve(q, q) / (.98 / (len(s)-1)))

    def kernel(t):
        return np.sum(q * np.cos(s * t))**2

    edge = brentq(lambda t: kernel(t) - .5, 0, 6)
    assert abs(edge - 4.162449075) < 5e-10
    z = read_zeros()
    numbers = np.arange(2**20 + 2048)
    least = numbers.copy()
    for d in range(math.isqrt(int(numbers[-1])), 1, -1):
        least[d*d::d] = d
    primes = (least == numbers) & (numbers > 1)
    lam = np.zeros(len(numbers))
    p = numbers[primes]
    powers = p
    while powers.size:
        lam[powers] = np.log(p)
        valid = powers * p < len(numbers)
        powers, p = powers[valid] * p[valid], p[valid]

    blocks = REPORT.read_text(encoding="ascii").split("\nX=")[1:]
    assert len(blocks) == 5
    checked = 0
    for block in blocks:
        x = int(block.split()[0])
        b = .95 if "b=0.95000000" in block else 1/math.sqrt(math.log(x))
        n = np.arange(x+1, 2*x+1)
        jmax = math.ceil(256/b)
        half = [kernel(j*b) for j in range(jmax+1)]
        signal = np.pad(lam[:2*x+jmax+1], (jmax, 0))[x+1:]
        additive = np.convolve(signal, half[:0:-1] + half, mode="valid") / np.log(n)
        if x < 2000:
            assert z[-1] > .98*b*2*x
            arg = np.minimum(z[None, :] / (n[:, None]*b), .98)
            terms = np.exp(np.log(n[:, None]) * (-.5 + 1j*z)) * g(arg)
            spectral = (g(0) - 2 * terms.sum(axis=1).real) / (b*np.log(n))
            print(f"X={x} b={b:.8f} independent max discrepancy "
                  f"{np.max(abs(additive-spectral)):.6g}")
            for threshold in (.5, 1.5):
                assert np.array_equal(spectral > threshold, additive > threshold)
        nearby = np.zeros_like(n, dtype=bool)
        for j in range(1, math.ceil(edge/b)):
            nearby |= primes[n-j] | primes[n+j]
        for line in block.splitlines()[3:]:
            fields = line.split()
            if not fields:
                continue
            shifts = [int(h) for h in fields[0].split(",")]
            y = int(fields[1].rstrip("*"))
            k = len(shifts)
            if fields[1].endswith("*"):
                u = (b*math.log(x))**(1/(2*(k+1)))
                assert y == math.floor(math.exp(math.log(x)/u))
            keep = np.minimum.reduce([least[n+h] for h in shifts]) > y
            missing = sum(~primes[n+h] for h in shifts)
            true = missing == 0
            yes = keep & (additive > k-.5)
            fp = yes & ~true
            expected = [keep, true, keep & ~true, fp, yes & (missing == 1),
                        yes & (missing == 2), true & ~yes]
            if k == 1:
                proxy = keep & ~true & nearby
                expected.extend([proxy, proxy ^ fp])
            assert fields[9] == ("0" if x < 2000 else "-")
            assert list(map(int, fields[2:9] + fields[10:])) == [
                int(mask.sum()) for mask in expected], line
            checked += 1
    assert checked == 38
    print(f"Passed all {checked} rows and exact local-factor checks.")


if __name__ == "__main__":
    check_local_factors()
    check_table()
