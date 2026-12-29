"""Check a log-scale description of the square random Fourier matrix.

The cardinal polynomials are evaluated on a shifted regular grid. The
resulting matrix has the inverse singular values exactly in exact arithmetic.
The scaled logarithms avoid extremely small singular values in binary64.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key] = "1"
import math
import platform

import numpy as np
import scipy
from scipy.linalg import svdvals
from scipy.special import logsumexp

from check_spectral_limit import matrix

SEED = 20261232


def rows(n, block=96):
    for j in range(0,n,block):
        yield slice(j,min(n,j+block))


def logstats(u, check=False):
    n = len(u)
    denom = np.empty(n)
    grid = (np.arange(n)+.3819660112501051)/n
    for sl in rows(n):
        sep = 2*np.abs(np.sin(np.pi*(u[sl,None]-u)))
        ids = np.arange(sl.start,sl.stop)
        sep[np.arange(len(ids)),ids] = 1.
        denom[sl] = np.log(sep).sum(axis=1)
    col = np.full(n,-np.inf)
    peak = -np.inf
    if check:
        normalized = np.empty((n,n))
    for sl in rows(n):
        sines = 2*np.sin(np.pi*(grid[sl,None]-u))
        terms = np.log(abs(sines))
        log_abs = terms.sum(axis=1,keepdims=True)-terms-denom
        twice = 2*log_abs
        col = np.logaddexp(col,logsumexp(twice,axis=0))
        peak = max(peak,float(logsumexp(twice,axis=1).max()))
        if check:
            # Row and column phases and product signs have no effect on singular values.
            normalized[sl] = np.sign(sines)*np.exp(log_abs)
    upper = logsumexp(col)
    lower = max(peak,float(col.max()))
    assert lower <= upper+1e-10 and upper-lower <= math.log(n)+1e-10
    if check:
        sv = svdvals(matrix(u))
        inverse = svdvals(normalized)
        predict = -2*math.log(sv[-1])
        assert max(abs(inverse*sv[::-1]-1)) < 1e-7
        assert lower-1e-7 <= predict <= upper+1e-7
    # log of reciprocal least eigenvalue between lower and upper.
    # log of the scaled inverse trace is upper-log n.
    return np.array([lower,upper,upper-math.log(n)])/math.sqrt(n)


def main():
    rng = np.random.Generator(np.random.PCG64(SEED))
    print(f"Python {platform.python_version()}  NumPy {np.__version__}  SciPy {scipy.__version__}")
    print(f"PCG64 seed {SEED}. All logs divided by sqrt(n).")
    for n in (2,3,4,6,8,10,12,14):
        for _ in range(10):
            logstats(rng.random(n),True)
    print("Passed 80 direct SVD comparisons. Bounds use row/column norms and Frobenius norm.")
    print("    n  trials  lower mean  upper mean   lower SE   upper SE  mean log budget")
    for n,reps in ((64,240),(256,144),(1024,80),(2048,48)):
        v = np.array([logstats(rng.random(n)) for _ in range(reps)])
        lo,hi,cost = v.mean(axis=0)
        se = v.std(axis=0,ddof=1)/math.sqrt(reps)
        print(f"{n:5d} {reps:7d} {lo:11.6f} {hi:11.6f} {se[0]:10.6f} {se[1]:10.6f} {cost:16.6f}",flush=True)

    # A discretized bridge underestimates the range between grid points.
    n = 4096
    def bridges(count):
        x = rng.standard_normal((count,n))/math.sqrt(n)
        x -= x.mean(axis=1, keepdims=True)
        return 2*math.pi*np.ptp(np.cumsum(x,axis=1),axis=1)
    r = np.concatenate([bridges(100) for _ in range(100)])
    print(f"2*pi*bridge range on {n} steps, mean of {len(r)} paths {r.mean():.6f}"
          f" (SE {r.std(ddof=1)/math.sqrt(len(r)):.6f}).")
    print(f"Continuum 2*pi*bridge range, theoretical mean {2*math.pi*math.sqrt(math.pi/2):.6f}.")
    print("Sampling errors exclude finite matrix size, grid discretization and roundoff.")


if __name__ == "__main__":
    main()
