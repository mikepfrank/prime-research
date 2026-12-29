"""Floating-point checks of the filter-size argument in note 03.

Only NumPy and SciPy. No zero list or prime table enters these checks.
The Legendre matrix selects the even branch. Integrating the logarithmic
derivative from the endpoint avoids dividing by a tiny spectral sum.
"""
from math import acos, cos, log, pi, sqrt, tan

import numpy as np
import scipy
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.special import ellipe, ellipk, i0e, roots_legendre


def action(v):
    """Integral from the turning point to the endpoint, in angular coordinates."""
    m = 1-v*v
    value = ellipe(m) - v*v*ellipk(m)
    direct = quad(lambda t:sqrt(max(0,cos(t)**2-v*v)),0,acos(v),
                  epsabs=3e-14,epsrel=3e-14)[0]
    if abs(value-direct)>3e-13:
        raise ArithmeticError((v,value,direct))
    return value


def branch(c,v,extra=40,vector=False):
    # Multiplication by x on orthonormal Legendre polynomials has entries b_j.
    # Squaring it preserves parity. Work with chi/c^2 to keep magnitudes small.
    j = np.arange(0,2*c+extra,2,dtype=float)
    def b(k):
        return (k+1)/np.sqrt(np.abs((2*k+1)*(2*k+3)))
    diag = (j/c)*((j+1)/c)+b(j)**2+b(j-1)**2
    off = (b(j)*b(j+1))[:-1]
    values = eigh_tridiagonal(diag,off,eigvals_only=True,select='v',
                              select_range=(v*v-8/c,v*v+8/c))
    nu = min(values,key=lambda q:abs(q-v*v))
    if not 0<nu<1:
        raise ArithmeticError((c,v,nu))
    if not vector:
        return nu
    _,vec = eigh_tridiagonal(diag,off,select='v',select_range=(nu-1e-7,nu+1e-7))
    if vec.shape[1]!=1:
        raise ArithmeticError("Eigenvalue not isolated")
    coeff = np.zeros(2*len(j)-1)
    coeff[::2] = vec[:,0]*np.sqrt(j+.5)
    return nu,coeff


def interior(c,v):
    nu = branch(c,v)
    if abs(nu-branch(c,v,extra=124))>5e-13:
        raise ArithmeticError("Legendre truncation moved the selected value")
    turn,edge = acos(sqrt(nu)), 2*log(c)/c
    if edge>=turn:
        raise ArithmeticError("Target must precede the turning point")
    # r = (log y)'/c and z = (log y)/c. y(0)=1 in angular coordinates.
    def rhs(t,state):
        r,z = state
        return [c*(cos(t)**2-nu-r*r)-r/tan(t),r]
    t0=1e-6/c
    r0=c*(1-nu)*t0/2
    sol=solve_ivp(rhs,(t0,turn),(r0,r0*t0/2),method="DOP853",
                  rtol=4e-11,atol=1e-13,t_eval=[edge,turn])
    if not sol.success:
        raise ArithmeticError(sol.message)
    logs = c*sol.y[1,0]
    w = c*edge*sqrt(1-nu)
    difference = logs-w-log(i0e(w))
    low = c*edge*sqrt(cos(edge)**2-nu)
    if not low+log(i0e(low))-5e-8 <= logs <= w+5e-8:
        raise ArithmeticError("Endpoint comparison")
    return sqrt(nu),action(sqrt(nu)),sol.y[1,1],difference


def exterior(c,v):
    nu = branch(c,v)
    # y(cosh t) satisfies the exterior radial equation. Independent variable t
    # removes the singular coefficient of the second derivative at x=1.
    def rhs(t,state):
        y,r = state
        return [c*r,-r/np.tanh(t)-c*(np.cosh(t)**2-nu)*y]
    t0 = 1e-6/c
    r0 = -c*(1-nu)*t0/2
    x = np.linspace(2,5,3001)
    t = np.arccosh(x)
    sol = solve_ivp(rhs,(t0,t[-1]),(1+r0*c*t0/2,r0),method="DOP853",
                    rtol=3e-10,atol=2e-13,t_eval=t)
    if not sol.success:
        raise ArithmeticError(sol.message)
    y,r=sol.y
    # r = d/dt y(cosh t)/c. Divide by sinh(t) for the x derivative.
    energy = y*y+r*r/(x*x-nu)
    if np.max(np.diff(energy))>2e-10 or max(energy)>1:
        raise ArithmeticError("Exterior energy loss")
    return max(np.sqrt(c)*x*np.hypot(y,r/np.sqrt(x*x-1)))


def fourier(c,v):
    # Check F_c y = mu y using an independently propagated endpoint on
    # three exterior rays, including points slightly off the real axis.
    nu,coeff = branch(c,v,vector=True)
    u,w = roots_legendre(220)
    values = np.polynomial.legendre.legval(u,coeff)
    def transform(s):
        return np.dot(w*values,np.exp(1j*c*u*s))
    mu=transform(0)/np.polynomial.legendre.legval(0,coeff)
    if abs(mu)>sqrt(2*pi/c)*(1+1e-11):
        raise ArithmeticError("Fourier normalization")
    y1 = np.polynomial.legendre.legval(1,coeff)
    err=0.
    for z in (1.3,2.5,2.5+.1j):
        # Change independent variable to t with s = 1 + (z-1)t.
        step=z-1
        def rhs(t,state):
            y,d=state
            x=1+t*step
            return np.array([step*d,-(2*x*d+c*c*(x*x-nu)*y)/(t*(x+1))])
        t0=1e-11
        d=-c*c*(1-nu)/2
        sol=solve_ivp(rhs,(t0,1.),[1.+step*d*t0+0j,d+0j],
                      method="DOP853",rtol=2e-12,atol=2e-14)
        if not sol.success:
            raise ArithmeticError(sol.message)
        err=max(err,abs(transform(z)/(mu*y1)-sol.y[0,-1]))
    if err>1e-6:
        raise ArithmeticError(("Fourier relation",c,v,err))
    return err


def main():
    print(f"NumPy {np.__version__}, SciPy {scipy.__version__}. Floating-point diagnostics only.")
    print("    C      v*       log size coefficient    shortened I0")
    for C in [.51,.6,.75,1,1.5,2,4,8]:
        v=sqrt(1-1/(4*C*C))
        value=C*action(v)/2
        if not pi/(32*C) < value < 1/(8*C):
            raise ArithmeticError("Action constant")
        print(f"{C:5.2f}  {v:.6f}           {value:.8f}        {1/(8*C):.8f}")
    print(" v      c    v_c      D(v_c)    log y(turn)/c   log y(edge) - log I0")
    for v in (.4,.75,.95):
        for c in (128,512,2048,8192):
            vc,cap,observed,err=interior(c,v)
            print(f"{v:.2f} {c:5d}  {vc:.6f}  {cap:.6f}      {observed:.6f}       {err: .6e}")
    print("Exterior max of sqrt(c)*x*hypot(y,y'/c), grid 2..5")
    for v in (.4,.75,.95):
        print(f"v={v:.2f}", " ".join(f"c={c}: {exterior(c,v):.6f}" for c in (32,128,512)))
    print("Largest endpoint-scaled Fourier residual at c=8,16 and v=.6,.85")
    print(f"{max(fourier(c,v) for c in (8,16) for v in (.6,.85)):.4g}")


if __name__=="__main__":
    main()
