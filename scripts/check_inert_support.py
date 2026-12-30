"""Exact small Selberg identities and window checks for inert.md."""

from fractions import Fraction
from math import gcd, isqrt, lcm, prod
from statistics import median_low

from check_prime_cover import primes
from check_sextic_windows import SHIFTS, direct, penalties, sextic


def inert(p):
    # The six nonsquares modulo 13. Check reciprocity on small inputs below.
    return p%13 in {2,5,6,7,8,11}


def weights_test():
    # Use small illustrative cutoffs, not the very small asymptotic z.
    ps = [p for p in primes(59) if p>25]
    for p in ps:
        assert inert(p)==(pow(13,(p-1)//2,p)==p-1)
    controls = 0
    for y in (27,35,48,60):
        nu = {p:7 if p>y and inert(p) else 1 for p in ps}
        f,h,mu = {1:Fraction(1)},{1:Fraction(1)},{1:1}
        for p in ps:
            for d in list(f):
                f[p*d]=f[d]*Fraction(nu[p],p)
                h[p*d]=h[d]*Fraction(nu[p],p-nu[p])
                mu[p*d]=-mu[d]
        for cap in (1,40,65,1100,2300):
            ds = [d for d in f if d<=cap]
            J = sum(h[r] for r in ds)
            w = {d:mu[d]*sum(h[r] for r in ds if r%d==0)/(f[d]*J) for d in ds}
            assert w[1]==1 and all(abs(t)<=1 for t in w.values())
            for r in ds:
                assert sum(w[d]*f[d] for d in ds if d%r==0)==mu[r]*h[r]/J
            assert sum(w[d]*w[e]*f[lcm(d,e)] for d in ds for e in ds)==1/J
            controls += 1
    print("Exact Selberg coefficient, inversion and main term checks:",controls)


def window(X,P):
    # Track the six affine sequences by sieving their parameter q.
    Q = [q for q in P if X<=q<2*X]
    partial = dict.fromkeys(Q,1)
    small = [p for p in P if p<=isqrt(32*X+13)]
    for c in SHIFTS:
        rest = {q:16*q+c for q in Q}
        for p in small:
            if p==2:
                continue
            start = X+(-c*pow(16,-1,p)-X)%p
            for q in range(start,2*X,p):
                if q not in rest:
                    continue
                parity = False
                while rest[q]%p==0:
                    rest[q] //= p
                    parity = not parity
                if p>25 and parity and inert(p):
                    partial[q] *= p
        for q,r in rest.items():
            if r>25 and inert(r):
                partial[q] *= r
    losses,_ = penalties(X,P)
    for q,v in partial.items():
        M = sextic(q)//losses[q]
        assert M%v==0
        if X<=10000:
            assert direct(q)==M
            # Independent simultaneous division of the squarefree part M.
            rem = M
            test = 1
            for p in small:
                if rem%p==0:
                    rem //= p
                    if pow(13,(p-1)//2,p)==p-1:
                        test *= p
            # There may be many distinct primes larger than the affine sqrt.
            for c in SHIFTS:
                r = gcd(rem,16*q+c)
                if r>1:
                    rem //= r
                    if pow(13,(r-1)//2,r)==r-1:
                        test *= r
            assert rem==1 and test==v
    I = list(partial.values())
    print("%8d %7d %7d %9d %11d %20d" %
          (X,len(I),I.count(1),sum(i<=X for i in I),sum(i<=X**2 for i in I),median_low(I)))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    weights_test()
    P = primes(2_000_000)
    print("Observed inert product I on prime windows [X,2X)")
    print("       X  primes     I=1      I<=X      I<=X^2      lower median I")
    for X in (1000,10000,100000,1000000):
        window(X,P)
    print("Independent inert controls through X=10000 passed.")
    print("The finite windows do not test the asymptotic cutoff.")


if __name__=="__main__":
    main()
