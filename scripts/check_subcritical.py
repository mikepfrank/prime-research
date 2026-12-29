"""Independent numerical diagnostics for the proposed subcritical tail exponent.

Run from the project root with python -B scripts/check_subcritical.py.
No input files. The MC slopes are finite-size diagnostics, not fitted parameters
in either proof. The polynomial example uses deterministic quantiles.
"""
import os
for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

import math
import platform

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.linalg import eigvalsh
from scipy.optimize import brentq
from scipy.special import digamma, roots_legendre

from check_spectral_limit import matrix

PI = np.pi
SEED = 20261230


def a(r):
    return (digamma((2*r+3)/4) - digamma((2*r+1)/4)) / PI


def exponent(alpha):
    if 0 < alpha < 1:
        return brentq(lambda r: a(r)-alpha, 0., 1.0/alpha)
    if alpha > 1:
        return brentq(lambda r: a(-r)-alpha, 0., .5-1e-11)
    return 0.


def integral(f, lo=0., hi=PI/2):
    return quad(f, lo, hi, epsabs=4e-12, epsrel=4e-12, limit=250)[0]


def checks():
    assert abs(a(1)-(4/PI-1)) < 1e-14
    assert abs(a(.5)-2*math.log(2)/PI) < 1e-14
    print("Integral checks: alpha, p, H, I, I/(2H), edge integral / pi")
    for alpha in (.1, a(1), .4, a(.5), .6, .8, .95):
        rho = 1/alpha
        p = exponent(alpha)
        # Use t=sin(theta), exp(-g(t))=tan(theta/2), independently of digamma.
        def g(x):
            return -math.log(math.tan(x/2))
        def q(x):
            return rho * math.exp(-2*p*g(x))
        def cost(x):
            return rho-q(x)-2*p*g(x)*q(x)
        I = 2*integral(lambda x: cost(x)*math.cos(x))
        H = PI - 2*integral(lambda x: g(x)*q(x)*math.cos(x))
        edge = 2*integral(q)/PI
        print(f"{alpha:10.7f} {p:11.7f} {H:11.7f} {I:11.7f} {I/(2*H):11.7f} {edge:12.9f}")
        assert H > 0 and I > 0
        assert abs(I-2*p*H) < 3e-10 and abs(edge-1) < 3e-10
    count = 0
    for r in (.04, .5, 1., 2., 4.):
        for theta in np.linspace(.05, PI-.05, 41):
            # Direct normal derivative via half-strip Poisson kernel after
            # z = exp(-s), split near the almost-singular ends by quadrature.
            c = math.cos(theta)
            def density(z):
                return (2*math.sin(theta)/PI *
                        (1/(1+z*z-2*z*c)+1/(1+z*z+2*z*c)))
            val = integral(lambda z: z**(2*r)*density(z), 0, 1)
            assert abs(integral(density, 0, 1)-1) < 2e-10
            assert val+1e-10 >= a(r)
            if abs(c) < 1e-10:
                assert abs(val-a(r)) < 1e-10
            count += 1
    print(f"Passed {count} half-strip normal derivative comparisons.")


def quantiles(R, A):
    """Symmetric p=1/2 example. Return the positive inserted and removed roots."""
    eta = .05
    alpha = a(.5)
    b, c = 1-eta, (1-2*eta)/alpha
    # Sample density Q(t)=c*t/(1+sqrt(1-t^2)) on [0,1]. Its integral
    # is c*(1-s+log((1+s)/2)), s=sqrt(1-t^2).
    mass = c*(1-math.log(2))
    k = round(R*mass)

    def cumulative(t):
        s = math.sqrt((1-t)*(1+t))
        return c*(1-s+math.log((1+s)/2))
    fractions = (np.arange(k)+.5)/k
    inside = np.array([brentq(lambda t: cumulative(t)-mass*v, 0., 1.)
                       for v in fractions])
    # Exterior mass in z=sqrt(y^2-1) via the arctangent integral.
    x,w = roots_legendre(192)
    theta = (x+1)*PI/4
    weights = w*(PI/4)*c*np.tan(theta/2)*np.cos(theta)
    assert abs(weights.sum()-mass) < 1e-12
    cs = np.cos(theta)

    def base(z):
        return 2/PI * (np.arctan(z/cs) @ weights)
    omitted = mass-base(math.sqrt(A*A-1))

    def full(z):
        return base(z)+omitted*min(1., max(0., math.hypot(z,1)-2))
    z = np.array([brentq(lambda u: full(u)-mass*v, 0., math.sqrt(A*A-1))
                  for v in fractions])
    m = 8192*R
    l = math.floor(b*m)
    index = np.floor(z*l*R/m).astype(int)
    assert len(np.unique(index)) == k
    angle = PI*(index+.5)/l
    # acos(cos(a)*cos(angle)), evaluated with the half-angle formula.
    aa = PI*R/m
    y = 2*m/(PI*R)*np.arcsin(np.sqrt(math.sin(aa/2)**2
                                     + math.cos(aa)*np.sin(angle/2)**2))
    assert np.all((y>1) & (y<A+.02))
    # Reference log growth H_eta from the density.
    target = PI*b + 2*c*integral(lambda t: math.tan(t/2)*math.cos(t)*math.log(math.tan(t/2)))
    # The truncated balayage moves the tail back to [2,3] and its reflection.
    # Compute the resulting center shift independently, integrating from
    # z=sqrt(A^2-1) to infinity with psi=atan(cos(theta)/z).
    upper = np.arctan(cs/math.sqrt(A*A-1))
    average = 3*math.log(3)-2*math.log(2)-1

    def correction(t):
        vals = .5*np.log1p((cs/np.tan(upper*t))**2)-average
        return (4/PI)*(weights @ (upper*vals))
    shift = integral(correction, 0, 1)
    return m,l,inside,y,target,shift


def polynomial_checks():
    print("p=1/2, eta=.05. Symmetric deterministic quantiles.")
    print("    R    A   roots  log|B(0)|/R      H_eta  correction   residual   exterior/R")
    for R,A in ((16,32), (64,32), (256,32), (1024,32), (1024,128), (1024,512)):
        m,l,inside,outside,target,shift = quantiles(R,A)
        h = PI*R/m
        central = l*math.asinh(math.tan(h))
        logbase = central+math.log1p(math.exp(-2*central))-math.log(2)
        value = logbase+2*np.log(np.sin(h*inside)/np.sin(h*outside)).sum()
        # The shift keeps the quotient away from cancelled factors.
        grid = np.unique(np.r_[np.linspace(1,1.2,301), np.geomspace(1,m/(2*R),501),
                               outside])
        maximum = -np.inf
        for part in np.array_split(grid, 20):
            x = part+1j/R
            z = l*np.arccos(np.cos(h*x)/math.cos(h))
            # log|cos z| without exponentiating the growing term.
            amp = np.abs(z.imag)
            assert np.max(amp) <= 4*PI*math.sqrt(R)
            logs = amp+np.log(np.abs(1+np.exp(-2*amp+2j*z.real)))-math.log(2)
            for sign, roots in ((1,inside),(-1,outside)):
                # sin(x-r) sin(x+r) = sin(x)^2 - sin(r)^2.
                ratios = np.sin(h*x[:,None])**2-np.sin(h*roots)**2
                logs += sign*np.log(np.abs(ratios)).sum(axis=1)
            maximum = max(maximum, float(logs.max()))
        resid = value/R-target-shift
        print(f"{R:5} {A:4} {2*len(inside):7} {value/R:12.7f} {target:10.7f}"
              + f" {shift:11.7f} {resid:10.7f} {maximum/R:12.7f}")
        assert abs(resid) < .1
        if R == 1024:
            assert abs(resid) < .015 and maximum/R < .16
    print("Correction from truncating the exterior density at A, residual after correction.")
    print("Exterior = maximum log|B(x+i)| on an exterior mesh. No continuum maximization.")


def mc():
    rng = np.random.Generator(np.random.PCG64(SEED))
    n, trials = 600, 96
    print(f"MC using PCG64 seed {SEED}, n={n}, trials={trials}.")
    print("Positive eigenvalue counts pooled over trials. Floor omitted.")
    cuts = 10.**(-np.arange(2,8))
    print(" alpha  exponent   " + "  ".join(f"{t:7.0e}" for t in cuts)
          + "   slope 1e-3 to 1e-6 (SE)")
    for ratio in (.4, .6, .8):
        m = round(ratio*n)
        p = exponent(m/n)
        total = np.zeros((trials,len(cuts)))
        for j in range(trials):
            v = matrix(rng.random(n),m)
            assert v.shape == (m,n)
            # The row Gram is unitarily equivalent to the original row Gram.
            x = eigvalsh(v@v.T, check_finite=False)
            assert x.min() > -1e-10 and abs(x.sum()-m) < 1e-9
            total[j] = np.searchsorted(x, cuts, side="right")
        counts = total.sum(axis=0).astype(int)
        big,small = 1,4
        assert min(counts[big], counts[small])>0
        span = math.log(cuts[big]/cuts[small])
        slope = math.log(counts[big]/counts[small])/span
        ratio1 = total[:,big]/total[:,big].mean()
        ratio2 = total[:,small]/total[:,small].mean()
        se = (ratio1-ratio2).std(ddof=1)/(span*math.sqrt(trials))
        print(f"{m/n:6.3f} {p:9.5f}   "+"  ".join(f"{x:7}" for x in counts)
              +f"   {slope:.5f} ({se:.5f})")
    print("SE uses the paired delta method. It excludes finite-size and scale bias.")


if __name__ == "__main__":
    print(f"Python {platform.python_version()}  NumPy {np.__version__}  SciPy {scipy.__version__}")
    checks()
    polynomial_checks()
    mc()
