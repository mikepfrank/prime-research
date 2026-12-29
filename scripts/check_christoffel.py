"""Finite checks for the zero-only Christoffel estimator. No parameter search.

The estimator reads zero ordinates only. The arithmetic reference, prime labels
and evaluation of missed targets are confined to the validation functions.
"""
import math
import argparse
import csv
from pathlib import Path
import platform
import ast

import numpy as np
import scipy
from scipy.linalg import toeplitz

ROOT = Path(__file__).resolve().parents[1]


def zeros_from_literal():
    source = (ROOT / "site/files/prime_sampling.py").read_text(encoding="utf-8")
    literal, = [e.value for e in ast.parse(source).body if isinstance(e, ast.Assign)
                and any(getattr(t, "id", "") == "ORDINATES" for t in e.targets)]
    gamma = np.fromstring(ast.literal_eval(literal), sep=" ")
    assert gamma.size == 520 and np.all(np.diff(gamma) > 0)
    return gamma


def params(n):
    L = math.log(n)
    radius = n**.6
    a = radius/n
    N = radius/L
    h = N/math.sqrt(L)
    d = math.ceil((2 + 1/math.sqrt(L))*N)
    height = (math.pi*d + 4*h)/a
    return a, h, d, height


def zero_moments(n, gamma):
    a, h, d, height = params(n)
    if height >= gamma[-1]:
        raise ValueError("The zero table may be too short")
    used = gamma[gamma <= height]
    # In these numerical checks both signs have real part 1/2.
    zeros = .5 + 1j*np.r_[used, -used]
    negative = -2*np.arange(1, math.ceil(h)+1)
    ell = np.arange(d+1)
    def terms(s):
        s = np.asarray(s)[:, None]
        return a*np.sqrt(np.pi/h)*np.exp(s*np.log(n) +
                                        (a*s + 1j*np.pi*ell)**2/(4*h))
    moment = terms([1.])[0] - terms(zeros).sum(axis=0) - terms(negative).sum(axis=0)
    assert abs(moment[0].imag) < 1.e-10
    moment[0] = moment[0].real
    return moment, len(used)


def estimate(moments, h):
    g = toeplitz(moments.conj(), moments)
    regularized = g + np.exp(-h/2)*np.eye(len(g))
    np.linalg.cholesky(regularized)
    one = np.ones(len(g))
    solution = np.linalg.solve(regularized, one)
    mass = 1/solution.sum()
    assert abs(mass.imag) < 1e-10
    return mass.real, np.linalg.cond(regularized)


def prime_power_base(m):
    if m < 2:
        return 0
    p = next((p for p in range(2, math.isqrt(m)+1) if m % p == 0), m)
    while m % p == 0:
        m //= p
    return p if m == 1 else 0


def arithmetic_reference(n, mult):
    a, h, d, _ = params(n)
    lo = max(2, math.floor(n*math.exp(-mult*a)))
    hi = math.ceil(n*math.exp(mult*a))
    m = np.arange(lo, hi+1)
    lam = np.array([math.log(max(1, prime_power_base(int(k)))) for k in m])
    s = np.log(m/n)/a
    weighted = lam*np.exp(-h*s*s)
    moments = np.sum(weighted[:, None]*np.exp(1j*np.pi*np.outer(s, np.arange(d+1))), axis=0)
    # Independent weighted least squares, eliminating the constant coefficient.
    z = np.exp(1j*np.pi*s)
    design = z[:, None]**np.arange(d+1)
    features = np.vstack((np.sqrt(weighted[:, None])*design, np.exp(-h/4)*np.eye(d+1)))
    rhs = features[:, 0]
    mat = features[:, 1:] - rhs[:, None]
    coef = np.linalg.lstsq(mat, -rhs, rcond=None)[0]
    return moments, np.linalg.norm(rhs+mat@coef)**2


def run(first, last, gamma):
    rows = []
    for n in range(first, last+1):
        a, h, d, height = params(n)
        moments, used = zero_moments(n, gamma)
        mass, condition = estimate(moments, h)
        check, reference = arithmetic_reference(n, 6)
        longer, reference2 = arithmetic_reference(n, 8)
        assert abs(reference - reference2) < 1e-9
        assert np.max(abs(check - longer)) < 1e-9
        base = prime_power_base(n)
        truth = math.log(max(1, base))
        assert reference >= truth - 1e-10
        rows.append(dict(n=n, isprime=(n == base), score=mass/math.log(n),
                         true_mass=truth, mass=mass, reference=reference, d=d, h=h,
                         cap=height, used=used, condition=condition,
                         moment_error=np.max(abs(check-moments))))
    primes = [r for r in rows if r["isprime"]]
    rest = [r for r in rows if not r["isprime"]]
    print(f"\n{first}..{last}: {len(primes)} primes out of {len(rows)} integers")
    print(f"degree {min(r['d'] for r in rows)}..{max(r['d'] for r in rows)}"
          f", h {min(r['h'] for r in rows):.4f}..{max(r['h'] for r in rows):.4f}"
          f", max height {max(r['cap'] for r in rows):.4f}"
          f", positive zeros {max(r['used'] for r in rows)}")
    print(f"max |moment error| {max(r['moment_error'] for r in rows):.4g}"
          f", max |mass - direct| {max(abs(r['mass'] - r['reference']) for r in rows):.4g}"
          f", max condition {max(r['condition'] for r in rows):.4g}")
    for label, r in [("min prime", min(primes, key=lambda r:r["score"])),
                     ("max composite", max(rest, key=lambda r:r["score"])),
                     ("max mass error", max(rows, key=lambda r:abs(r["mass"]-r["true_mass"])))]:
        print(f"{label}: n={r['n']}, score={r['score']:.8f},"
              f" mass={r['mass']:.7f}, Lambda={r['true_mass']:.7f}")
    for k in (1, 2):
        tests = [([r] if k == 1 else [r, rows[i+2]]) for i,r in
                 enumerate(rows[:len(rows)-2*(k-1)])]
        truth = {g[0]['n'] for g in tests if all(r['isprime'] for r in g)}
        pred = {g[0]['n'] for g in tests if all(r['score'] > .75 for r in g)}
        print(f"k={k} true {len(truth)}, called {len(pred)},"
              f" misses {sorted(truth-pred)}, false positives {sorted(pred-truth)}")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="Optional fresh-interval data for the local note")
    args = parser.parse_args()
    print(f"Python {platform.python_version()}  NumPy {np.__version__}  SciPy {scipy.__version__}")
    print("Threshold > 0.75. Both targets must lie in the listed interval.")
    print("Real parts 1/2 assumed numerically. Arithmetic reference uses independent LS.")
    gamma = zeros_from_literal()
    fresh = run(251, 500, gamma)
    run(101, 250, gamma)
    if args.csv:
        with args.csv.open("w", encoding="utf-8", newline="") as out:
            writer = csv.DictWriter(out, fieldnames=list(fresh[0]))
            writer.writeheader()
            writer.writerows(fresh)
