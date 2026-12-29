import mpmath as mp
mp.mp.dps=45
import numpy as np,sys,math
from scipy.special import roots_legendre
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent / 'site' / 'files'))
import prime_sampling as ps
nodes,weights=roots_legendre(96)
def raw(u):
    return np.exp(-1/np.maximum(1e-14,1-u*u))
normalizer=raw(nodes)@weights
def cum(x):
    y=np.clip(x/.2,-1,1)
    out=np.array((y>=1),float)
    m=abs(y)<1
    a=0.5*(y[m]+1)
    out[m]=a*(raw(a[:,None]*(nodes+1)-1)@weights)/normalizer
    return out
z=np.fromstring(ps.ORDINATES,sep=' ')
cdf=ps.make_cdf(50000)
for W in [1,2,6,30,210]:
 U=ps.units(W)
 d=len(U)
 def check(n):
    a=n%W
    p=[mp.mpc(1)]
    for b in U:
        if b==a: continue
        angle=mp.pi*(a-b)/W
        m=-mp.exp(-1j*angle)/(2j*mp.sin(angle))
        p=[m*x+mp.conj(m)*y for x,y in zip(p+[0],[0]+p)]
    coefs=np.array(p,dtype=complex)
    j=np.arange(1-d,d,2)
    u=np.r_[0,z/n]
    args=u[:,None]+j*np.pi/W
    g=W*((cum(args+np.pi/W)-cum(args-np.pi/W))@coefs)
    return (g[0]-2*np.sum(g[1:]*np.exp(1j*z*np.log(n))/math.sqrt(n))).real/np.log(n)
 errors=[abs(check(n)-ps.score(n,W,.2,z,cdf)) for n in range(101,251) if math.gcd(n,W)==1]
 print('W =',W,'max diff',max(errors))
