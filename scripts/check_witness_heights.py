"""Exact checks for the JSWW height argument in research/note-04.

Python 3.11+, standard library only. No huge witness is materialized.
All displayed integer digit counts use rational enclosures for logarithms.
"""
from decimal import Decimal, localcontext
from math import factorial, isqrt


def require(condition, explanation):
    if not condition:
        raise ArithmeticError(explanation)


def pell(a, j, modulus=None):
    """Return X_j(a), Y_j(a) by multiplication of pairs in Z[sqrt(a^2-1)]."""
    def multiply(v, w):
        x, y = v
        u, r = w
        pair = (x*u+(a*a-1)*y*r, x*r+y*u)
        if modulus is None:
            return pair
        return pair[0] % modulus, pair[1] % modulus

    if a < 2 or j < 0:
        raise ValueError("positive Pell base and nonnegative index required")
    answer, step = (1, 0), (a, 1)
    while j:
        if j & 1:
            answer = multiply(answer, step)
        j >>= 1
        if j:
            step = multiply(step, step)
    return answer


def pell_linear(a, j):
    x0, x1, y0, y1 = 1, a, 0, 1
    for _ in range(j):
        x0, x1 = x1, 2*a*x1-x0
        y0, y1 = y1, 2*a*y1-y0
    return x0, y0


def first_gate(d):
    x, y = pell(d+1,d)
    require(y%d==0 and x*x-d*(d+2)*y*y==1,("gate",d))
    return y//d-1, x


def check_gate_indices():
    # Compare the divisibility law with the recurrence on a finite grid.
    pairs=0
    for a in range(2,14):
        for N in range(2,10):
            X,Y = pell(a,N)
            require((X,Y)==pell_linear(a,N),("recurrence",a,N))
            period=N*Y*(4 if X%2 else 2)
            for j in list(range(1,61))+[period-1,period,period+1,2*period]:
                _, r=pell(a,j,4*Y*Y)
                require((r==0)==(j%period==0),("index",a,N,j))
                pairs+=1
            # Check l=N for the change of base in equation (8).
            mod=4*Y
            u=pell(a,period,mod)[0]
            B=(a+u*u*(u*u-a))%mod
            require(B==1 and pell(B+mod,N,mod)[1]==N%mod,"B congruence")
    return pairs


def log_reduced(n, d, scale, terms):
    """Integer lower/upper bounds on scale*ln(n/d), 1 <= n/d <= 2."""
    require(d<=n<=2*d,"log reduction")
    a,b=n-d,n+d
    u,v=a,b
    total=0
    for j in range(terms):
        total+=(2*scale*u)//((2*j+1)*v)
        u*=a*a
        v*=b*b
    # 2 sum_{j>=terms} z^(2j+1)/(2j+1), z <= 1/3.
    tail=3*scale//(3**(2*terms+1))+1
    return total,total+terms+tail


def digits_two(a):
    # Put L=ln((2a)^(7K)/64), K=16a. The proof encloses c between
    # exp(L)*99/100 and exp(L). All logarithm bounds below are rational.
    K=16*a
    scale=10**100
    def bounds(n):
        j=n.bit_length()-1
        u,v=log_reduced(n,1<<j,scale,116)
        s,t=log_reduced(2,1,scale,116)
        return u+j*s, v+j*t
    s,t=bounds(2)
    u,v=bounds(2*a)
    q,r=bounds(10)
    lo,hi=7*K*u-6*t,7*K*v-6*s
    guess=lo//r
    require(a>5800 and (lo-guess*r)*99>scale and hi<(guess+1)*q,"decimal count")
    return guess+1


def witness_two():
    k=1
    N,f=first_gate(2*k)
    P=(N+1)**k
    Q=(P+1)**N
    Z=P**(k+1)
    e=P+Q+Z+2*N
    a,o=first_gate(e)
    require((N,P,Q,Z,e)==(2,3,16,9,32),"small core")
    require(pell_linear(e+1,e)==(o,e*(a+1)),"second gate")
    x,y=pell(a,N)
    m,ell=pell(a,k)
    K=4*N*y
    require(K==16*a and x%2==1,"fourth index")
    g,w,h,j=0,1,2,5
    i,v=0,y-N-ell
    b,s,t=0,1,0
    # Recover u and r modulo M with exact division by 4*y^2 before
    # reduction. Use polynomial formulas for c and d, avoiding inverses.
    moduli=[2,3,4,5,7,8,9,11,13,16,17,25,32,37,49,64,81,97,101,125,169,
            256,361,625,729,1000,1331,2026,4096,6561,99991,100003,1000000,
            1000003,10000019,123456789]
    for M in moduli:
        den=4*y*y
        u0,z=pell(a,K,M*den)
        require(z%den==0,"r division")
        u,r=u0%M,z//den
        B=a+u*u*(u*u-a)
        c=2*u*(u*u-a)*(B+a)
        d=8*(a*a-1)*r*r*y**3*(u*u+1-a)
        checks=(
            Q-w*Z-h-j,
            Z-(g*k+g+k)*(h+j)-h,
            f*f-1-(2*k)**3*(2*k+2)*(N+1)**2,
            e-P-Q-Z-2*N,
            o*o-1-e**3*(e+2)*(a+1)**2,
            x*x-(a*a-1)*y*y-1,
            u*u-16*(a*a-1)*r*r*y**4-1,
            (x+c*u)**2-(B*B-1)*(N+4*d*y)**2-1,
            m*m-(a*a-1)*ell*ell-1,
            ell-k-i*(a-1),
            N+ell+v-y,
            m-P-ell*(a-N-1)-b*(2*a*(N+1)-(N+1)**2-1),
            x-Q-y*(a-P-1)-s*(2*a*(P+1)-(P+1)**2-1),
            P*m-Z-P*ell*(a-P)-t*(2*a*P-P**2-1))
        for index,value in enumerate(checks,1):
            require(value%M==0,("JSWW",M,index))
    print(f"Prime 2: N={N}, P={P}, Q={Q}, Z={Z}, e={e}")
    print("a =",a)
    print("K =",K)
    print(f"All 14 residuals vanish modulo {len(moduli)} test moduli.")
    print("Decimal digits of the proposed minimum maximum coordinate c:")
    print(digits_two(a))


def factorial_test(k):
    N,f=first_gate(2*k)
    P=(N+1)**k
    Z=P**(k+1)
    term,total,choose=1,1,1
    for i in range(1,k+1):
        choose=choose*(N-i+1)//i
        term*=P
        total+=choose*term
    require(total==pow(P+1,N,Z),"binomial truncation")
    require(Z//total==factorial(k) and Z%total>0,"factorial window")
    return ((Z//total+1)%(k+1)==0)


def height_range(p):
    # Rounded diagnostics. The analytic inequalities, not floating-point
    # rounding, justify the enclosure proved in pell-height.md.
    k=p-1
    N,_=first_gate(2*k)
    require(pell_linear(2*k+1,2*k)==pell(2*k+1,2*k),"independent first gate")
    require(N%2==0 and N+1>(factorial(k)+1)*k*(k+1)//2,"size and parity")
    with localcontext() as ctx:
        ctx.prec=64
        M=Decimal(k*N)*Decimal(N+1).ln()
        lo=M.ln()
        hi=(M+2+(8*N*(M+2)).ln()).ln()
        D=Decimal(2*k)
        approx=D*(2*D).ln()+(2*D).ln().ln()+1-Decimal(4).ln()
        print(f"{p:3} {N.bit_length():6} {lo:19.10f} {hi:19.10f} {approx:19.10f}")


def main():
    print("Pell index comparisons:",check_gate_indices())
    witness_two()
    computed=[k+1 for k in range(1,21) if factorial_test(k)]
    reference=[n for n in range(2,22) if all(n%d for d in range(2,isqrt(n)+1))]
    require(computed==reference,"arithmetic check")
    print("Factorial quotient and Wilson check for 2..21:",computed)
    print("Fourth natural logarithm of the minimum core height, rounded estimates")
    print("  p N bits         lower bound         upper bound         asymptotic")
    for p in (2,3,5,7,11,17,31,61,127,251,499):
        height_range(p)


if __name__=="__main__":
    main()
