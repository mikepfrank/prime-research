"""Finite diagnostics for the critical-energy and spectral-limit notes.

The iid values are Monte Carlo checks. The code never fits a tail exponent.
Use centered sine/cosine rows and singular values, avoiding a Gram solve at
very small t. Run with python -B scripts/check_spectral_limit.py.
"""
import os
for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"

import itertools
from math import gcd
import platform

import numpy as np
import scipy
from scipy.linalg import svdvals

SEED = 20261229
T = 10.**(-np.array([2, 4, 6, 8, 10, 12, 14]))


def matrix(u, m=None):
    """Columns indexed by phases in cycles. Centering leaves the spectrum unchanged."""
    n = len(u)
    m = n if m is None else m
    f = np.arange(1 + m % 2, m, 2)[:, None]
    angle = np.pi * ((f*u) % 2.)
    v = np.vstack((np.cos(angle), np.sin(angle))) * (2/n)**.5
    if m % 2:
        v = np.vstack((v, np.full(n, n**-.5)))
    return v


def diagnostics():
    # No dependence on a random draw for the identities.
    u = np.array([.025, .077, .252, .324, .478, .698, .821, .953])
    n = len(u)
    v = matrix(u)
    g = v.T @ v
    t = .06
    lhs = np.linalg.det(g + t*np.eye(n))
    j = np.mean(t / (svdvals(v)**2 + t))
    totals = np.zeros(3)
    with_jensen = 0
    # Principal minors, inverse diagonal sums and the local Jensen inequality.
    dist = abs(u[:, None] - u) * n
    dist = np.minimum(dist, n-dist)
    for size in range(n+1):
        for ids in itertools.combinations(range(n), size):
            sub = g[np.ix_(ids, ids)]
            weight = np.linalg.det(sub)*t**(n-size)/lhs
            b = np.diag(np.linalg.inv(sub)) if size else np.zeros(0)
            totals += weight*np.array([1., n-size, b.sum()])
            for r in [.25, .5, 1., 2., 3.8]:
                s = dist[np.ix_(ids, ids)].copy()
                np.fill_diagonal(s, np.inf)
                crowding = np.log(r / np.minimum(s, r)).sum(axis=1)
                assert np.all(crowding <= 2*r + .5*np.log(b) + 1e-10)
                with_jensen += size
    assert np.allclose(totals, [1, n*j, n*j/t], rtol=1e-11, atol=1e-11)
    # Check repetition for odd and even lengths and arbitrary common rotation.
    for points in [u, u[1:]]:
        for copies in (2, 3, 9):
            repeated = np.concatenate([(points+j)/copies for j in range(copies)])
            s = svdvals(matrix((repeated + .071) % 1))
            ref = np.repeat(svdvals(matrix(points)), copies)
            assert np.max(abs(s-ref)) < 1e-12
    for m in [1, 5, 8, 9, 12]:
        raw = np.exp(-2j*np.pi*np.outer(np.arange(m), u)) / np.sqrt(n)
        assert np.max(abs(svdvals(matrix(u, m))-svdvals(raw))) < 1e-12
    print(f"Passed centered phases, repetition, all {2**n} minors,"
          f" and {with_jensen} sample Jensen tests.")


def transforms(u):
    # The absolute singular-value scale at the last resolution is 1e-7.
    lam = svdvals(matrix(u), check_finite=False)**2
    return np.mean(T[:, None]/(T[:, None]+lam), axis=1)


def display(label, values):
    print(f"{label:17}" + "".join(f"{x:11.6f}" if x > 1e-5 else f"{x:11.3e}" for x in values))


def main():
    print(f"Python {platform.python_version()}  NumPy {np.__version__}  SciPy {scipy.__version__}")
    diagnostics()
    print(f"PCG64 seed {SEED}. Independent uniform phases. SE = sample SD / sqrt(reps).")
    print("t".ljust(17) + "".join(f"{x:11.0e}" for x in T))
    rng = np.random.Generator(np.random.PCG64(SEED))
    for n, reps in [(120, 80), (480, 40), (1440, 16)]:
        sample = np.array([transforms(rng.random(n)) for _ in range(reps)])
        avg = sample.mean(axis=0)
        display(f"J n={n} reps={reps}", avg)
        display("SE of J", sample.std(axis=0, ddof=1)/np.sqrt(reps))
        display("J log(1/t)", avg*np.log(1/T))
    print("Finite deterministic examples, no averaging over moduli.")
    for w in (30, 210, 2310):
        u = np.array([j/w for j in range(w) if gcd(j, w) == 1])
        z = transforms(u)
        display(f"J W={w} d={len(u)}", z)
        if w == 2310:
            assert abs(z[-1]/T[-1] - (len(u)/w)*(9997/2)) < 1e-3
    lattice = transforms(np.arange(480)/480)
    assert np.allclose(lattice, T/(1+T), rtol=1e-12, atol=1e-24)
    print("Equispaced control passed. Finite n is fixed in each row.")


if __name__ == "__main__":
    main()
