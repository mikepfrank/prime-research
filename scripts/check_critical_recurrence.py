"""Cross-check L_510510 and go one prime further by propagating correlations.

Run with python -B scripts/check_critical_recurrence.py. All multiplication
and division on polynomial coefficients is exact. The final step holds only
one nonnegative-lag correlation list and small stride convolutions.
"""
import decimal
from fractions import Fraction
from itertools import accumulate
import platform

import numpy as np

from check_critical_cost import polynomials, correlations, cost
from check_energy import factors


def conv(x,y,first,last):
    """Plain convolution entries first..last via carry-free decimal packing."""
    a,b = max(map(abs,x)),max(map(abs,y))
    n,m = len(x),len(y)
    assert 0<=first<=last<n+m-1
    width = len(str(4*a*b*min(n,m)))
    spec = "0"+str(width)+"d"
    with decimal.localcontext() as ctx:
        ctx.prec = ctx.Emax = (n+m)*width + 1
        ctx.traps[decimal.Inexact] = ctx.traps[decimal.Rounded] = True
        def pack(seq,add):
            return decimal.Decimal("".join(format(t+add,spec) for t in seq))
        raw = format(pack(x,a)*pack(y,b),"f").zfill(width*(n+m-1))
        assert len(raw)==width*(n+m-1)
    sx = list(accumulate(x,initial=0))
    sy = list(accumulate(y,initial=0))
    for k in range(first,last+1):
        lo,hi = max(0,k+1-m), min(k+1,n)
        digit = int(raw[k*width:(k+1)*width])
        yield (digit-a*(sy[k+1-lo]-sy[k+1-hi])-b*(sx[hi]-sx[lo])-a*b*(hi-lo))


def dilated_lags(x,y,p,left,right):
    """Yield (h, sum_i x[abs(i)] y[abs(h-p*i)]) for left<=h<=right."""
    dx,dy = len(x)-1,len(y)-1
    for r in range(p):
        start,end = (left-r+p-1)//p,(right-r)//p
        if start>end:
            continue
        j0,j1 = max((-dy-r+p-1)//p, start-dx),min((dy-r)//p,end+dx)
        i0,i1 = max(-dx,start-j1),min(dx,end-j0)
        if j0>j1 or i0>i1:
            for k in range(start,end+1):
                yield r+p*k,0
            continue
        a = [x[abs(i)] for i in range(i0,i1+1)]
        b = [y[abs(r+p*j)] for j in range(j0,j1+1)]
        # The union of attainable k is a single interval.
        mn,mx = max(start,i0+j0),min(end,i1+j1)
        for k in range(start,mn):
            yield r+p*k,0
        for k,v in enumerate(conv(a,b,mn-i0-j0,mx-i0-j0),mn):
            yield r+p*k,v
        for k in range(mx+1,end+1):
            yield r+p*k,0


def step(n,p):
    primes = factors(n)
    assert p not in primes and factors(p)==[p]
    f,g = polynomials(primes)
    d = (len(f)-1)*(p-1)
    assert n*p-d>=d, "This check is for even primorials"
    x = correlations(f,len(f)-1)
    y = correlations(g,len(g)-1)
    assert x[0]*y[0]+2*sum(a*b for a,b in zip(x[1:],y[1:]))==2
    cf = [None]*(d+1)
    for h,t in dilated_lags(x,y,p,n,n+d):
        cf[h-n] = -t
    for j in range(d-n,-1,-1):
        cf[j] += 2*cf[j+n]-(cf[j+2*n] if j+2*n<=d else 0)
    assert cf[0]>0 and cf[-1]==1
    for h,t in dilated_lags(x,y,p,0,min(9,d)):
        assert t==2*cf[h]-(cf[abs(h-n)] if abs(h-n)<=d else 0)-(cf[h+n] if h+n<=d else 0)
    norm,total,terms = 0,d,0
    for h,t in dilated_lags(y,x,p,0,d):
        if h==0:
            cg0 = t
        term = t*cf[h]
        norm += (2 if h else 1)*term
        total -= h*term
        terms += 1
    assert terms==d+1 and norm==2
    assert min(cf[0],cg0)>0 and 4*total>=cf[0]*cg0 and total<=d*d*cf[0]*cg0
    return d,Fraction(total,d),cf[0],cg0


def main():
    print(f"Python {platform.python_version()}  NumPy {np.__version__}  "
          f"libmpdec {getattr(decimal, '__libmpdec_version__', 'unknown')}")
    print("W  phi(W)  norm2(Phi)^2  norm2(Psi)^2  L_W  scaled L_W")
    n = 1
    for p in (2,3,5,7,11,13,17,19):
        w = n*p
        d,val,nf,ng = step(n,p)
        print(w,d,nf,ng,val,val*d/w,flush=True)
        if p<=17:
            old = cost(factors(w))
            assert (d,val,nf,ng)==(old[0],old[1],old[4],old[5])
        n = w
    print("Matched direct correlation computation through 510510.")
    alt = step(570570,17)
    assert alt==(d,val,nf,ng)
    print("Final row agrees via 510510 x 19 and 570570 x 17.")
    print("Final row in scientific notation (unscaled, scaled):",
          f"{float(val):.12e}", f"{float(val*d/w):.12e}")


if __name__ == "__main__":
    main()
