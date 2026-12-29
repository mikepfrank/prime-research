"""Finite W checks. Energy is G, scaled energy is B=delta*G."""
import math
import numpy as np
from functools import lru_cache

@lru_cache(None)
def spectrum(W, m):
    U = np.array([b for b in range(W) if math.gcd(W, b)==1])
    M = (np.arange(m)[:,None]*U[None,:]) % W
    a = np.exp(-2j*np.pi*M/W)/math.sqrt(W)
    s = np.linalg.svd(a,compute_uv=False)
    return np.pad(s*s,(0,len(U)-len(s)))

def trial(W, ratio=1., t=0.02):
    d = sum(math.gcd(W,b)==1 for b in range(W))
    delta = d/W
    tau = t*delta
    x=ratio*d
    m=math.floor(x)
    w=x-m
    E=B=J=0.
    for size, weight in ((m,1-w),(m+1,w)):
        if weight==0: continue
        lam=spectrum(W,size)
        E+=weight*np.mean((tau/(lam+tau))**2)
        B+=weight*delta*np.mean(lam/(lam+tau)**2)
        J+=weight*np.mean(tau/(lam+tau))
    assert np.isclose(E+t*B,J,rtol=1.e-12,atol=1.e-14)
    assert E>=max(1-ratio,0)-1.e-12
    return E,B,J

if __name__=='__main__':
    print('    W    d        L_W    c/(pi*delta)   E          B          J     (t=0.02)')
    for W,ref in zip([1,2,6,30,210,2310],[1,2,4,9,48.33,4998.50]):
        d=sum(math.gcd(W,b)==1 for b in range(W))
        lw=np.mean(1/spectrum(W,d))
        assert abs(lw-ref)<.006, (W,lw,ref)
        old=1.
        last=0.
        for ratio in (.8,1.,1.2):
            e,b,j=trial(W,ratio)
            assert -1.e-10<=old-j<=ratio-last+1.e-10
            old,last=j,ratio
            print(f'{W:5d} {d:4d} {lw:11.4f}    {ratio:6.2f}       {e:.7f}  {b:.7f}  {j:.7f}')
