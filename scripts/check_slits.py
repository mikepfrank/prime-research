"""Deterministic stress tests for disconnected slits, the periodic barrier and roots.

The maximization on a grid only tests coordinate moves. No numerical step
claims a global maximizer or proves an asymptotic estimate.
"""
from check_subcritical import PI, a, exponent, integral, matrix
import math
import platform

import numpy as np
import scipy
from scipy.integrate import quad, solve_ivp
from scipy.special import polygamma


def slit_moments(left, right, r):
    """Green function on (-1,1) and the two reflected outer intervals.

    Integrate its real derivative after removing the edge square roots.
    The numerator is proportional to x^2-z0, with z0 fixed by equal Green
    values at the two outer endpoints. On the central interval x=sech(v).
    """
    def x2(theta):
        return left**2+(right**2-left**2)*math.sin(theta)**2
    z0 = integral(lambda t: 1/math.sqrt(x2(t)-1)) / integral(
        lambda t: 1/(math.sqrt(x2(t)-1)*x2(t)))
    c = left*right/z0
    assert left**2 < z0 < right**2

    def integrate(inside):
        def fun(t,y):
            if inside:
                x = 1/math.cosh(t)
                dx = x*math.tanh(t)
                dg = c*(z0-x*x)/math.sqrt((left**2-x*x)*(right**2-x*x))
            else:
                x = math.sqrt(x2(t))
                dx = (right**2-left**2)*math.sin(t)*math.cos(t)/x
                dg = c*(z0-x*x)/(x*x*math.sqrt(x*x-1))
            return [dg, y[0]*dx, -math.expm1(-2*r*y[0])*dx,
                    math.expm1(2*r*y[0])*dx]
        stop = 220. if inside else PI/2
        sol = solve_ivp(fun, (0.,stop), np.zeros(4), method="DOP853",
                        atol=2e-13, rtol=2e-12)
        assert sol.success and min(sol.y[0]) > -1e-9
        if not inside:
            assert abs(sol.y[0,-1]) < 1e-9
        return sol.y[1:,-1]
    g,below,above = integrate(True)+integrate(False)
    return below/(2*r*g), above/(2*r*g)


def slit_checks():
    print("D=(-1,1) plus a reflected pair, outer interval (l,r).")
    print("   l     r    power   concave excess    convex slack")
    for left,right in ((1.05,1.2),(1.2,4.),(2.,3.),(4.,8.)):
        for p in (.1,.25,.4):
            lo,hi = slit_moments(left,right,p)
            excess,slack = lo-a(p),a(-p)-hi
            print(f"{left:5.2f} {right:5.2f}  {p:7.2f} {excess:16.9f} {slack:15.9f}")
            assert excess>0 and slack>0


def barrier_checks():
    """Symmetric unit point mass at +/-t. Compare two ways of summing remote copies.

    The first uses the Green potential on the real axis convolved against the
    periodic Poisson derivative. The second uses the explicit normal derivative
    of each copy on the exterior, summed through k=5000 with a second-order tail.
    """
    print("Remote correction at x=.47, R=1, source at +/-t with equal weights.")
    print("    t    period  derivative/pi      L^2 times it    method diff")
    x = .47
    for t in (.03,.2,.25):
        v = math.sqrt(1-t*t)
        c = 1/(PI*v)

        def barrier(y):
            s = math.sqrt((1-y)*(1+y))
            # Rearranged kernel avoids cancellation in s-v for nearby y.
            return math.log(s+v)-.5*math.log(abs((t-y)*(t+y)))-s/v
        assert min(barrier(y) for y in np.linspace(-1,1,514)) > -2e-14
        for L in (6,12,24,48,96):
            def kernel(z):
                u = PI*z/L
                if abs(u)<.002:
                    return (1/3+u*u/15+2*u**4/189)/L**2
                return (1/math.sin(u)**2-1/u**2)/L**2
            val = quad(lambda y: barrier(y)*kernel(y-x),-1.,1.,
                       points=[-t,t],epsabs=3e-14,epsrel=2e-11,limit=400)[0]
            k = np.arange(1,5001,dtype=float)
            second = 0.
            for sign in (-1,1):
                z = 1/(k*L+sign*x)**2
                # Rationalize 1-sqrt(1-z)/(1-t^2 z).
                term = z*(1-2*t*t+t**4*z)/((1-t*t*z)*(1-t*t*z+np.sqrt(1-z)))
                second += c*(term.sum()+(.5-t*t)*polygamma(1,5001+sign*x/L)/L**2)
            assert val>0 and abs(val-second)<3e-12
            print(f"{t:5.2f} {L:8d} {val:14.8e} {L*L*val:16.9f} {abs(val-second):13.3g}")


def tilted_costs():
    print("Above critical width. Density via t=sech(v).")
    print("    alpha            p        H         I    I/(2H)")
    for alpha in (1.01,1.1,1.25,1.6,2.,4.,10.):
        p = exponent(alpha)
        rho = 1/alpha

        def value(v):
            return (2*rho*math.exp(-(1-2*p)*v)*math.tanh(v)/(1+math.exp(-2*v)))
        H = 2*integral(lambda v: v*value(v),0.,np.inf)-PI
        I = 2*(rho+integral(lambda v: (2*p*v-1)*value(v),0.,np.inf))
        assert H>0 and I>0 and abs(I/(2*H)-p) < 3e-11
        print(f"{alpha:9.2f} {p:12.8f} {H:9.4f} {I:9.4f} {I/(2*H):10.7f}")


def coordinate_checks():
    """Exchange free roots on a grid, then audit on the half-step grid."""
    L = 24.
    pitch = L/4096
    grid = np.arange(4096)*pitch
    fixed = np.array([0.,.011,.047,.42,.9,-.35,-1.3,2.4])
    free = np.arange(10)*L/10+.27
    def sine(x):
        return np.abs(np.sin(PI*x/L))
    for iteration in range(500):
        changed = 0
        for j in range(len(free)):
            other = np.r_[fixed,np.delete(free,j)]
            values = np.prod(sine(grid[:,None]-other),axis=1)
            best = grid[values.argmax()]
            if best!=free[j]:
                free[j] = best
                changed += 1
        if not changed:
            break
    assert changed==0
    x = grid+pitch/2
    bound = 0
    for j,y in enumerate(free):
        other = np.r_[fixed,np.delete(free,j)]
        card = np.prod(sine(x[:,None]-other)/sine(y-other),axis=1)
        bound = max(bound,float(card.max()))
    roots = np.r_[fixed[1:],free]
    d = len(roots)
    norm = np.max(np.prod(sine(x[:,None]-roots),axis=1))

    def product(t):
        return np.prod(sine(np.atleast_1d(t)[:,None]-roots),axis=1)/norm
    at_zero = product(0.)[0]
    jump = math.log(product(1j)[0]/at_zero)
    reference = .5*np.log1p((math.sinh(PI/L)/sine(roots))**2).sum()
    shift = PI*d/L-np.log(product(free+1j))
    print(f"Grid coordinate exchanges: {iteration+1} sweeps. Offset-grid max |L_j| {bound:.8f}.")
    print(f"Log cost at zero {-math.log(at_zero):.6f}. Max U at free roots {shift.max():.6f}.")
    print(f"Height correction {jump:.7f}. Product identity error {abs(jump-reference):.3g}.")
    assert abs(jump-reference)<1e-12 and bound<1.0002
    z = x[:,None]-roots
    finite = (np.log(product(x+1j*1.00001))-np.log(product(x+1j*.99999)))/.00002
    formula = PI/L*np.sum(math.sinh(2*PI/L)/(math.cosh(2*PI/L)-np.cos(2*PI*z/L)),axis=1)
    assert np.max(abs(finite-formula)) < 2e-8


def jensen_checks():
    rng = np.random.Generator(np.random.PCG64(20270101))
    count = 0
    minslack = np.inf
    for m,n in ((120,96),(90,60),(100,50)):
        for rep in range(35):
            u = rng.random(n)
            u[0] = 0.
            v = matrix(u,m)
            ds = np.minimum(u,1-u)*m
            for R in (.05,.2,.5,1.,2.,4.,8.,16.):
                selected = (ds<R) & (ds>0)
                score = np.arccosh(R/ds[selected]).sum()
                a0 = v[:,0]
                sub = v[:,selected]
                err = a0-sub@np.linalg.lstsq(sub,a0,rcond=None)[0]
                dist = np.linalg.norm(err)
                margin = .5*math.log(m/n)+PI*R-score-math.log(dist)
                assert margin > -1e-7
                count += 1
                minslack = min(minslack,margin)
    print(f"Passed {count} slit Jensen distance bounds. Minimum slack {minslack:.7g}.")


if __name__ == "__main__":
    print(f"Python {platform.python_version()}  NumPy {np.__version__}  SciPy {scipy.__version__}")
    slit_checks()
    barrier_checks()
    tilted_costs()
    coordinate_checks()
    jensen_checks()
