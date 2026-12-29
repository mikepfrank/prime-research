"""Separate seeded experiment for the log slopes of very small eigenvalue counts.

Uses direct rectangular singular values, never eigenvalues of a numeric Gram
matrix. All aspect ratios tested here give m an integer. One BLAS thread.
"""
from check_subcritical import exponent, matrix
import math
import platform

import numpy as np
import scipy
from scipy.linalg import svdvals

SEED = 20261231
ORDERS = np.array([3, 6, 12, 18, 24])
CUTS = np.power(10., -.5*ORDERS)


def trial(m, n, rng):
    u = rng.random(n)
    x = svdvals(matrix(u, m), check_finite=False)[::-1]
    assert len(x) == min(m,n)
    assert abs(x@x-m) < 1e-8
    return np.searchsorted(x, CUTS, side="right")


def describe(alpha, n, reps, rng):
    m = round(n*alpha)
    assert m/n == alpha
    counts = np.array([trial(m,n,rng) for j in range(reps)])
    pooled = counts.sum(axis=0)
    print(f"alpha={alpha:.3f} n={n} m={m} reps={reps} p={exponent(alpha):.6f}")
    print("  counts"+ "".join(f"{c:15d}" for c in pooled))
    fields = []
    for j in range(len(CUTS)-1):
        a,b = counts[:,j], counts[:,j+1]
        span = (ORDERS[j+1]-ORDERS[j])*math.log(10.)
        if b.sum()<10:
            fields.append("sparse")
        else:
            slope = math.log(a.mean()/b.mean())/span
            se = (a/a.mean()-b/b.mean()).std(ddof=1)/(span*math.sqrt(reps))
            fields.append(f"{slope:.4f}({se:.4f})")
    print("  slopes"+"".join(f"{s:>15}" for s in fields),flush=True)


def main():
    print(f"Python {platform.python_version()}  NumPy {np.__version__}  SciPy {scipy.__version__}")
    print(f"PCG64 seed {SEED}, binary64 SVD on the centered rectangular matrix.")
    print("Counts pooled over trials, positive eigenvalues only. Cuts = 10^(-k).")
    print("       k"+ "".join(f"{k:15d}" for k in ORDERS))
    print("Slopes use consecutive cuts. Parentheses give paired delta-method SE.")
    print("Sparse if fewer than 10 observations at the smaller cut.")
    print("SE excludes finite-size, finite-scale and numerical errors.")
    rng = np.random.Generator(np.random.PCG64(SEED))
    for alpha in [.8,.9,1.25,1.6]:
        describe(alpha,600,100,rng)
    for alpha in [.8,1.25]:
        describe(alpha,1200,48,rng)


if __name__ == "__main__":
    main()
