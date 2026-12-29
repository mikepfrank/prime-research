"""Exact critical inverse traces via complementary polynomial correlations.

Run with python -B scripts/check_critical_cost.py. Coefficients are generated
with checked integer convolutions. Products for the longer correlations use
the standard Decimal module at enough precision to keep every digit.
"""
import decimal
from fractions import Fraction
from math import prod
import platform

import numpy as np

from check_energy import exact_trace, factors


def poly_dilated(a, b, p):
    """Product a(z^p)b(z), exploiting its residue classes."""
    size = p*(len(a)-1)+len(b)
    arr = np.zeros(size,dtype=np.int64)
    bound = int(np.max(abs(a)))*int(np.max(abs(b)))*min(len(a),(len(b)+p-1)//p)
    assert bound < 2**63
    for r in range(min(p,len(b))):
        arr[r::p] = np.convolve(a,b[r::p])
    return arr


def polynomials(primes):
    """Phi_n and (z^n-1)/Phi_n, ascending coefficients."""
    f = np.array([-1,1],dtype=np.int64)
    g = np.array([1],dtype=np.int64)
    n = 1
    for p in primes:
        assert n % p
        numerator = poly_dilated(f,g,p)
        ng = poly_dilated(g,f,p)
        # Phi_{np}=Phi_n(z^p)Psi_n(z)/(z^n-1).
        assert (1+len(numerator)//n)*int(np.max(abs(numerator))) < 2**63
        for i in range(n,len(numerator),n):
            length = min(n,len(numerator)-i)
            numerator[i:i+length] += numerator[i-n:i-n+length]
        assert not np.any(numerator[-n:])
        f,g = -numerator[:-n],ng
        n *= p
        assert f[0]==f[-1]==g[-1]==1 and g[0]==-1
        assert np.array_equal(f,f[::-1]) and np.array_equal(g,-g[::-1])
    return f,g


def correlations(a, maxlag):
    """Exact C[h]=sum_j a[j]a[j+h] for 0 <= h <= maxlag."""
    n = len(a)
    c = max(abs(int(v)) for v in a)
    # Shift to nonnegative coefficients. Base exceeds every convolution digit.
    width = len(str(4*n*c*c))
    spec = "0"+str(width)+"d"
    with decimal.localcontext() as ctx:
        ctx.prec = ctx.Emax = 2*width*n+1
        ctx.traps[decimal.Inexact] = ctx.traps[decimal.Rounded] = True
        def pack(arr):
            return decimal.Decimal("".join(format(int(x)+c,spec) for x in arr))
        raw = format(pack(a)*pack(a[::-1]),"f").zfill(width*(2*n-1))
        assert len(raw)==width*(2*n-1)
    end = min(maxlag+1,n)
    twice = 2*sum(map(int,a))
    result = [0]*(maxlag+1)
    for h in range(end):
        k = (n-1+h)*width
        result[h] = int(raw[k:k+width])-c*twice-(n-h)*c*c
        twice -= int(a[h])+int(a[n-1-h])
    assert result[0]==sum(int(x)**2 for x in a)
    # Direct exact comparisons at selected lags, including both ends.
    for h in {0,1,2,7,end//2,end-1,end-2}:
        if 0<=h<end:
            assert result[h]==sum(int(x)*int(y) for x,y in zip(a,a[h:]))
    return result


def cost(ps):
    w = prod(ps)
    f,g = polynomials(ps)
    d = len(f)-1
    assert d == prod(p-1 for p in ps) and len(g)==w-d+1
    F,G = correlations(f,d),correlations(g,d)
    # Norm of the product Phi*Psi. Its two end coefficients already use 2.
    assert F[0]*G[0]+2*sum(x*y for x,y in zip(F[1:],G[1:]))==2
    numerator = d-sum(h*x*y for h,(x,y) in enumerate(zip(F,G)))
    assert 4*numerator >= F[0]*G[0] and numerator <= d*d*F[0]*G[0]
    return d,Fraction(numerator,d),max(map(abs,f)),max(map(abs,g)),F[0],G[0]


def main():
    print(f"Python {platform.python_version()}  NumPy {np.__version__}  "
          f"libmpdec {getattr(decimal, '__libmpdec_version__', 'unknown')}")
    tested = 0
    for w in range(1,151):
        if any(w%(p*p)==0 for p in range(2,13)):
            continue
        d,val,*_ = cost(factors(w))
        assert (d,val)==exact_trace(w)[:2]
        tested += 1
    print(f"Matched polynomial remainders at all {tested} squarefree moduli through 150.")
    print("W  phi(W)  max|Phi coeff|  max|Psi coeff|  norm2(Phi)^2  norm2(Psi)^2  L_W  scaled L_W")
    for w in [1,2,6,30,210,2310,30030,510510]:
        d,val,af,ag,sf,sg = cost(factors(w))
        if w<=30030:
            assert (d,val)==exact_trace(w)[:2]
        print(w,d,af,ag,sf,sg,val,val*d/w,flush=True)
    print("Last row, scientific notation (unscaled, scaled):",
          f"{float(val):.12e}",f"{float(val*d/w):.12e}")


if __name__ == "__main__":
    main()
