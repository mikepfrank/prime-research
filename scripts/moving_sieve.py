"""Local controls for research/audit-01.md. Run with Python -B, NumPy and SciPy.

The zero experiment reads only the literal table in the original script.
The larger arithmetic control uses no zeros. No network or file writes.
"""
import ast
import math
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import brentq
from scipy.signal import fftconvolve
from scipy.special import roots_legendre


A = 0.49  # half-width of the initial bump, hence support of g in [-.98,.98]
SOURCE = Path(__file__).resolve().parents[1] / "site/files/prime_sampling.py"


def read_zeros():
    mod = ast.parse(SOURCE.read_text(encoding="utf-8"))
    (literal,) = [x.value for x in mod.body if isinstance(x, ast.Assign)
                  and any(getattr(t, "id", None) == "ORDINATES" for t in x.targets)]
    ordinates = np.fromstring(ast.literal_eval(literal), sep=" ")
    assert len(ordinates) == 520 and np.all(np.diff(ordinates) > 0)
    return ordinates


def bump(x):
    return np.exp(-1 / np.maximum(1 - (x / A) ** 2, 1e-14))


class Filter:
    def __init__(self, order):
        self.nodes, self.weights = roots_legendre(order)
        self.s = self.nodes * A
        self.mass = bump(self.s) * self.weights * A
        self.area = self.mass.sum()
        self.mass /= self.area

    def B(self, t):
        return np.sum(self.mass * np.cos(np.asarray(t)[..., None] * self.s), axis=-1)**2

    def g(self, freq):
        """Direct quadrature over the overlap for 2*pi*(q*q), q of mass one."""
        mid = np.abs(np.asarray(freq))[..., None] * .5
        half = np.maximum(A - mid, 0.)
        t = half * self.nodes
        val = (bump(mid - t) * bump(mid + t) * self.weights).sum(axis=-1)
        return (2 * math.pi / self.area**2) * half[..., 0] * val

    def spectral(self, n, b, zeros):
        if zeros[-1] <= 2 * A * b * n[-1]:
            raise ValueError("Embedded ordinates do not cover this support")
        main = self.g(0.)
        scores = []
        for m in n:
            z = zeros[:np.searchsorted(zeros, 2 * A * b * m, side="right")]
            v = np.sum(np.cos(z * np.log(m)) * self.g(z / (b * m)))
            scores.append((main - 2 * v / np.sqrt(m)) / (b * np.log(m)))
        return np.array(scores)

    def additive(self, n, b, mangoldt, radius):
        """Compute sum_j Lambda(n+j) B(bj) / log n, zero extending at m<=0."""
        lo, hi = n[0] - radius, n[-1] + radius
        assert hi < len(mangoldt)
        signal = np.pad(mangoldt[max(lo, 0):hi+1], (max(-lo, 0), 0))
        kernel = self.B(b * np.arange(-radius, radius + 1))
        convolution = np.convolve if len(n) < 2000 else fftconvolve
        return convolution(signal, kernel, mode="valid") / np.log(n)


def sieve(limit):
    prime = np.ones(limit + 1, dtype=bool)
    prime[:2] = False
    for p in range(2, math.isqrt(limit) + 1):
        if prime[p]:
            prime[p*p::p] = False
    m = np.zeros_like(prime, dtype=float)
    m[prime] = np.log(np.flatnonzero(prime))
    for p in np.flatnonzero(prime[:math.isqrt(limit)+1]).tolist():
        a = p*p
        while a <= limit:
            m[a] = math.log(p)
            a *= p
    return prime, m


def rough(prime, y):
    allowed = np.ones_like(prime)
    for p in np.flatnonzero(prime[:math.floor(y) + 1]):
        allowed[::p] = False
    return allowed


def experiment(x, b, zeros, low, high):
    L = math.log(x)
    n = np.arange(x + 1, 2*x + 1)
    r = math.ceil(256 / b)
    prime, mangoldt = sieve(2*x + r)
    additive = high.additive(n, b, mangoldt, r)
    short = low.additive(n, b, mangoldt, math.ceil(128 / b))
    print(f"\nX={x}  b={b:.8f}  v={b*L:.6f}  J={r}"
          f"  max|additive-short|={np.max(abs(additive-short)):.2e}")
    scores = additive
    if zeros is not None:
        scores = high.spectral(n, b, zeros)
        coarser = low.spectral(n, b, zeros)
        cap = 2*A * b * n[-1]
        print(f"Spectral  height={cap:.3f}  positive zeros={sum(zeros <= cap)}"
              f"  max|192-96|={np.max(abs(scores-coarser)):.2e}"
              f"  max|score-additive|={np.max(abs(scores-additive)):.3e}")
        assert np.max(abs(scores - coarser)) < 1e-7
    else:
        print("Additive control only. No spectral calculation.")
    assert np.max(abs(additive - short)) < 1e-6
    # This proxy uses B>1/2, independent of log ratios and other contributions.
    near = np.zeros_like(n, dtype=bool)
    for j in range(1, math.ceil(math.pi / (A*b)) + 1):
        if high.B(j*b) > .5:
            near |= prime[n-j] | prime[n+j]
    print(f"{'H':>4} {'y':>6}" + "".join(f"{s:>7}" for s in
          "sieve true sFP FP r1 r2 miss flip near diff".split()))
    for k in (1, 2):
        count = prime[n].astype(int)
        if k == 2:
            count += prime[n+2]
        decision = scores > k - .5
        if zeros is not None:
            assert np.array_equal(decision, coarser > k - .5)
        for cutoff in ([1, 7, 31, 127] if zeros is None else [1, 7]) + [None]:
            y = cutoff if cutoff else x ** ((b*L) ** (-1/(2*(k+1))))
            keep = rough(prime, y)
            keep_n = keep[n]
            if k == 2:
                keep_n &= keep[n+2]
            true = count == k
            assert np.all(keep_n[true])
            if cutoff is None:
                assert y >= math.sqrt(2*x + 2) and np.array_equal(keep_n, true)
            fp = keep_n & ~true & decision
            flip = np.count_nonzero(keep_n & (decision != (additive > k - .5)))
            stats = [keep_n.sum(), true.sum(), (keep_n & ~true).sum(), fp.sum(),
                     (fp & (count == k-1)).sum(), (fp & (count == k-2)).sum(),
                     (true & ~decision).sum()]
            assert stats[3] == stats[4] + stats[5]
            desc = str(cutoff) if cutoff else f"{math.floor(y)}*"
            out = f"{'0' if k == 1 else '0,2':>4} {desc:>6}" + "".join(
                f"{m:7d}" for m in stats) + f"{flip if zeros is not None else '-':>7}"
            if k == 1:
                proxy = keep_n & ~true & near
                out += f"{proxy.sum():7d}{(fp ^ proxy).sum():7d}"
            print(out)


def main():
    print(f"Python {platform.python_version()}  NumPy {np.__version__}  SciPy {scipy.__version__}")
    zeros = read_zeros()
    low, high = Filter(96), Filter(192)
    width = brentq(lambda t: high.B(t) - .5, 0, math.pi / A)
    assert abs(high.B(0) - 1) < 1e-12 and high.g(2*A) == 0
    assert abs(low.B(width) - .5) < 1e-9
    print(f"B(t)>1/2 for |t|<{width:.9f} (numerical endpoint). Last ordinate {zeros[-1]:.6f}.")
    print("sFP = sieve-only false positives. FP = false positives after score.")
    print("r1/r2 split FP by missing primes. miss = missed tuples. flip = decisions")
    print("different from additive on survivors. near = composite survivors with")
    print("a prime at 0<|bj|<endpoint. diff = symmetric difference with FP.")
    print("* = floor of draft y. b=.95 is a stress test outside the draft range.")
    for x in (420, 1024, 2**19):
        bandwidths = [1/math.sqrt(math.log(x))]
        if x != 1024:
            bandwidths.append(.95)
        for b in bandwidths:
            experiment(x, b, zeros if x < 2000 else None, low, high)


if __name__ == "__main__":
    main()
