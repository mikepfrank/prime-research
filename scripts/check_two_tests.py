"""Small exact controls for research/note-06/two-tests.md.

No implementation of the imported Diophantine definitions is needed here.
The ranges below test identities at toy sizes and selected places only.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, prod


class Quad:
    """(a+b*d)/c with d^2=d+3, using one positive common denominator."""

    def __init__(self, a, b=0, c=1):
        if not c:
            raise ZeroDivisionError
        h = gcd(a,b,c) * (1 if c>0 else -1)
        self.a, self.b, self.c = a//h, b//h, c//h

    def pair(self):
        return F(self.a,self.c), F(self.b,self.c)

    def __eq__(self, z):
        return (self.a,self.b,self.c)==(z.a,z.b,z.c)

    def __neg__(self):
        return Quad(-self.a,-self.b,self.c)

    def __add__(self, z):
        if isinstance(z,int):
            return Quad(self.a+z*self.c,self.b,self.c)
        return Quad(self.a*z.c+self.c*z.a,self.b*z.c+self.c*z.b,self.c*z.c)

    def __sub__(self, z):
        return self+(-z)

    def __mul__(self, z):
        if isinstance(z,int):
            return Quad(self.a*z,self.b*z,self.c)
        return Quad(self.a*z.a+3*self.b*z.b,
                    self.a*z.b+self.b*(z.a+z.b),self.c*z.c)

    def inv(self):
        return Quad(self.c*(self.a+self.b),-self.b*self.c,
                    self.a*(self.a+self.b)-3*self.b*self.b)

    def __truediv__(self,z):
        return self*z.inv()

    def norm(self):
        return F(self.a*(self.a+self.b)-3*self.b*self.b,self.c*self.c)


D = Quad(0,1)
BASE = D+1, D+2
DD = D*D


def add(P,Q):
    x,y = P
    X,Y = Q
    slope = (x*x*3-DD)/(y*2) if P==Q else (Y-y)/(X-x)
    u = slope*slope-x-X
    return u, slope*(x-u)-y


@lru_cache(None)
def point(n):
    """[n](d+1,d+2) for n positive. Even indices lie in the required group."""
    if n==1:
        return BASE
    P = point(n//2)
    A = add(P,P)
    return add(A,BASE) if n%2 else A


def t(n):
    x,y = point(n)
    return -x/y


def val(z,p):
    if not z:
        return float("inf")
    a,b = abs(z.numerator),z.denominator
    e = 0
    while a%p==0:
        a //= p
        e += 1
    while b%p==0:
        b //= p
        e -= 1
    return e


def g(q):
    return prod(16*q+c for c in (3,5,7,9,11,13))


def square(x):
    return x>=0 and isqrt(x)**2==x


def three_square_test(r):
    """Solubility of 4+7r^2 by the integer theorem after clearing squares."""
    z = 4*r.denominator**2 + 7*r.numerator**2
    while z%4==0:
        z //= 4
    return z%8!=7


def doubling_and_formal():
    # Check the group law and the independent tangent-square formula.
    for n in range(1,19):
        x,y = point(n)
        assert y*y==x*x*x-DD*x
        X,Y = point(2*n)
        assert Y*Y==X*X*X-DD*X
        z = (x*x+DD)/(y*2)
        assert X==z*z
        u = X.inv().norm()
        assert 0<u<F(1,3) and square(u.numerator) and square(u.denominator)
        assert u==z.inv().norm()**2
        for p in [5,7,11,19,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]:
            if pow(13,(p-1)//2,p)==p-1:
                assert val(u,p)%4==0
    print("18 exact doublings in Q(d), norm squares and inert-prime checks passed.")
    count = 0
    for j in range(2,17,2):
        v = min(val(a,2) for a in t(j).pair())
        assert v==val(j,2)
        for m in (1,2,3,4,5):
            diff = t(m*j)/t(j)-m
            assert all(val(a,2)>=4*v for a in diff.pair())
            count += 1
    print("Formal parameter quotients at 2:", count)


def gates():
    # The required precision L is relaxed to test individual calculations.
    k = 1
    fixed = g(k)
    p = point(120)
    assert p[1]*p[1]==p[0]*p[0]*p[0]-DD*p[0]
    w1 = p[0].inv().norm()
    assert w1.numerator%(4*fixed)==0
    print("k=1, g(k)=",fixed,"first numerator bits:",w1.numerator.bit_length())
    for j,coef,excess in [(60,0,101),(40,-2,1)]:
        a,b = (t(2*j)/t(j)).pair()
        Y = a+coef*b-1
        V = 4*g(Y)
        w2 = V/(1+V**2)
        assert 0<abs(w2)<1 and w2.numerator%(4*fixed)==0
        for w in [w1,w2]:
            c = w*w/fixed
            assert 0<c<1 and val(c,2)>=3 and square(c.denominator)
            # Its square class is that of g(k), an odd integer = 7 mod 8.
            assert c*fixed==w*w and fixed%8==7
        common = gcd(w1.numerator,w2.numerator)
        assert common==4*fixed*excess
        T = min(t(j).pair(),key=lambda a: val(a,2))
        r = (k-Y)/T
        assert val(k-Y,2)>=2*val(T,2)
        print("  R index",j,"coefficient",coef,"common numerator gcd",common,
              "ratio to 4g",common//(4*fixed))
        if excess==1:
            assert val(T,2)==3 and val(r,2)>=3 and three_square_test(r)
            print("  v2(T), v2(Y-k), v2((k-Y)/T):",val(T,2),val(k-Y,2),val(r,2))
            # Distinct choices with v2(q-k)>=3 remain at this toy precision.
            assert three_square_test((k+64-Y)/T)
    print("The extra factor 101 survives the first trial, and none survives the second.")


def excess_part(n,h):
    """Keep only primes over 25 outside h. No reference labels."""
    small = 2*3*5*7*11*13*17*19*23
    n = abs(n)
    while (d := gcd(n,h*small))>1:
        n //= d
    return n


def three_gates():
    cases = one = other = shared = 0
    example = None
    for j in range(2,21,2):
        num = point(j)[0].inv().norm().numerator
        for k in range(1,6):
            Z = t((k+1)*j)/t(j)-1
            G = prod((Z*16+c for c in (3,5,7,9,11,13)),start=Quad(1))
            a,b = G.pair()
            first = gcd(num,a.numerator)
            second = gcd(num,(a+b).numerator)
            common = gcd(first,second)
            assert excess_part(common,g(k))==1
            one += excess_part(first,g(k))!=1
            other += excess_part(second,g(k))!=1
            if excess_part(first,g(k))!=1 and not example:
                example = j,k,excess_part(first,g(k))
            shared += excess_part(common,1)!=1
            if (j,k)==(10,5):
                assert [val(v,419) for v in (num,a,a+b,g(k))]==[2,1,0,0]
            cases += 1
    print("Three-probe support checks:",cases,"nonempty shared supports above 25:",shared)
    print("Spurious support with a alone, a+b alone:",one,other)
    assert example==(10,5,419) and [one,other,shared]==[2,2,8]
    print("First extraneous part for a alone (index, k, excess):",example)
    assert [x for x in range(419) if (x*x-x-3)%419==0]==[36,384]
    for p in [3,5,7,11,13,17,19,23,29,31,37]:
        for a in range(1,31):
            for b in (1,p,p*p):
                v = F(a,b)
                h = (4*v)**2
                assert (val(h/(1+h),p)>0)==(val(v,p)>0)
    for k in range(1,1001):
        for c in (3,5,7,9,11,13):
            m = (7*c)%8
            assert (m*(16*k+c))%8==7


def finite_three_squares():
    # Verify the test by direct enumeration on small cleared integers.
    cap = 4*16**2+7*16**2
    sq = [j*j for j in range(isqrt(cap)+1)]
    sums = {a+b+c for a in sq for b in sq for c in sq if a+b+c<=cap}
    rationals = {F(a,b) for b in range(1,17) for a in range(-16,17)}
    for r in rationals:
        ok = three_square_test(r)
        assert ok==((4*r.denominator**2+7*r.numerator**2) in sums)
        assert not ok or val(r,2)>=0
        assert ok or val(r,2)<3
    print("Three-square test vs enumeration:",len(rationals),"distinct rationals.")
    # An artificial Y congruent to k deep enough for a height-16 box.
    # Check every candidate. The earlier example tests insufficient precision.
    rejected = 0
    for k in range(17):
        T = 2**11
        Y = k+T**2
        accepted = {q for q in rationals if three_square_test((q-Y)/T)}
        assert accepted=={F(k)}
        rejected += len(rationals)-len(accepted)
    print("Small separation boxes:",rejected,"wrong readings excluded.")
    print("No solution of the imported Diophantine equations is claimed here.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run this check.")
    doubling_and_formal()
    gates()
    three_gates()
    finite_three_squares()
