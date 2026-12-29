# How large is the smallest Jones–Sato–Wada–Wiens witness?

Candidate calculation for review, 29 December 2026. [Overview](README.md) · [Spectral consequence](rational-spectrum.md) · [Checks](height-check.txt)

For the **specific 14 equations** in [Jones, Sato, Wada and Wiens, Theorem 2.12, pp. 454–455](https://math.umd.edu/~laskow/Pubs/713/Diorepofprimes.pdf#page=7), the smallest possible maximum coordinate has an explicit formula in Pell sequences. In particular, even at the prime 2 its largest required integer has

$$
 48850304235680990179682901929442642830656478934632538805069
$$

decimal **digits**. For a growing prime $p$, if $h_J(p)$ denotes this minimum, $D=2(p-1)$ and $\log_j$ denotes $j$ iterated natural logarithms, we obtain

$$
 \boxed{\log_4 h_J(p)=D\log(2D)+\log\log(2D)+1-\log 4+o(1).}
 \tag{1}
$$

The prime polynomial is classical. [Gupta's 2003 thesis, Chapter 6](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/PrimeThesis.pdf#page=37) analyzes the size of the remaining Pell coordinates after earlier choices at 2. [Zheng](https://www.ericzheng.org/files/pdf/prime.pdf) gives an explicit construction at 2. The question here is a minimum over **all** witnesses and how the minimum varies with the prime. No priority claim is intended.

This note concerns the nonnegative integer variables in Theorem 2.12 with $k=p-1\ge1$. The authors shift $k$ by one elsewhere to make a prime-valued polynomial. We use the unshifted system. In a rational presentation that retains these variables and enforces their nonnegative integrality, the same minimum holds for their largest value. The height including **all** additional rational coordinates can only go up.

## 1. Formula for the minimum

Write

$$
 X_j(b)+Y_j(b)\sqrt{b^2-1}=(b+\sqrt{b^2-1})^j,\qquad
 R(d)=Y_d(d+1)/d-1 .
$$

In the original equations rename $n,p,q,z$ as $N,P,Q,Z$ and $l$ as $\ell$. Lowercase $p$ here is exclusively the prime being represented. Form the following integers in order.

$$
\begin{aligned}
 k&=p-1,& N&=R(2k),\\
 P&=(N+1)^k,& Q&=(P+1)^N,\qquad Z=P^{k+1},\\
 e&=P+Q+Z+2N,& a&=R(e),\\
 x&=X_N(a),& y&=Y_N(a),\\
 K&=4Ny,& u&=X_K(a),\\
 B&=a+u^2(u^2-a),&
 c&=\frac{X_N(B)-x}{u}.
\end{aligned}
\tag{2}
$$

**Claim.** The minimum is $h_J(p)=c$. There is a unique minimizing nonnegative integer tuple in the original 14 equations. The proof first forces the inner coordinates, then compares the outer ones. It is important that a witness for a given prime need not be the one constructed in the original existence proof.

## 2. Two Pell equations force fast growth

We use $b\ge2$ and integer indices. All nonnegative solutions of $X^2-(b^2-1)Y^2=1$ are $(X_j(b),Y_j(b))$ for $j\ge0$. Indeed the smallest positive unit of norm 1 above 1 with these integral coordinates is $b+\sqrt{b^2-1}$, since $Y\ge1$ forces $X\ge b$. Divide repeatedly by it until the unit is in the interval from 1 up to that smallest unit. The integral coordinates are preserved and the conjugate is the reciprocal.

Both sequences satisfy $T_{j+2}=2bT_{j+1}-T_j$ with $(X_0,X_1)=(1,b)$ and $(Y_0,Y_1)=(0,1)$. In particular

$$
 (2b-1)^{j-1}\le Y_j(b)\le(2b)^{j-1},\qquad
 b^j\le X_j(b)\le(2b)^j\quad(j\ge1).
$$

The recurrence gives the first two bounds and the binomial expansion gives the others. For $j\ge1$, $X_{j+1}>2X_j$. Both sequences are nondecreasing in the base by the binomial expansion.

The equation
$$
 d^3(d+2)(V+1)^2+1=W^2
$$
requires $d(V+1)=Y_j(d+1)$ with $j>0$. Modulo $d$ the recurrence gives $Y_j(d+1)\equiv j$. Thus $d\mid j$ and the least possible $V$ is $R(d)$, attained at $j=d$. For $d\ge2$, $R(d)$ is strictly increasing. Indeed
$$
 \frac{(2d+1)^{d-1}}{d}\le R(d)+1\le\frac{(2d+2)^{d-1}}{d}
 <\frac{(2d+3)^d}{d+1}.
$$
When $d$ is even, $R(d)$ is even. In the binomial expansion of $Y_d(d+1)$ all terms after $d(d+1)^{d-1}$ are multiples of $d(d+2)$, hence of $2d$.

Apply this to equations (3) and (5) of the source. Every solution has

$$
 N\ge R(2k),\qquad e=P+Q+Z+2N\ge2N,\qquad a\ge R(e).
$$

In particular $N>k$, $N\ge2$, and $a>e^{N+1}$. For the last inequality use $e\ge5$ and $e-2\ge N+1$ in the lower bound for $R(e)$, treating $e=4,N=2$ directly. Here $e$ is an integer variable.

## 3. Why the Pell indices cannot be shortened

This section details the index argument behind [Lemma 2.5 and Corollary 2.6 of the source](https://math.umd.edu/~laskow/Pubs/713/Diorepofprimes.pdf#page=5). In the following equations $d$ now denotes the original auxiliary coordinate. Equations (6)–(8) give
$$
 \begin{aligned}
 x&=X_j(a),& y&=Y_j(a),\\
 u&=X_K(a),& 4r y^2&=Y_K(a),\\
 x+cu&=X_L(B),& N+4dy&=Y_L(B),\qquad B=a+u^2(u^2-a).
 \end{aligned}
$$
Here $y\ge N$ by (11). The possibility $r=0$ would force $u=B=1$ and $x+c=1$, impossible since $x>1$. Hence $K\ge1$, $u\ge a$, $B\ge2$, and all three indices are positive.

**Divisibility.** Since $y\mid Y_K(a)$, $j\mid K$. In fact writing $K=qj+s$, $0\le s<j$, the addition formula gives $Y_K(a)\equiv x^q Y_s(a)\pmod y$. The factor $x$ is a unit modulo $y$ and $0\le Y_s(a)<y$. Now set $K=j b$. We need
$$
 4y\mid Y_b(x),\qquad Y_{jb}(a)=yY_b(x).
$$
Modulo $y$, $Y_b(x)\equiv b x^{b-1}$ by the binomial expansion and $x^2\equiv1\pmod y$, so $y\mid b$. If $x$ is odd, the exponent of 2 in $Y_b(x)$ equals that in $b$. The recurrence gives odd $Y_b$ for odd $b$, every $X_m(x)$ is odd, and $Y_{2m}=2X_mY_m$. Thus $4y\mid b$. If $x$ is even, $y$ is odd and $b$ must be even by the same parity recurrence. In either case $2y\mid b$, so $4y\mid2K$ and $j<K$.

**Recover the first index.** The identities $B\equiv1\pmod{4y}$ and $B\equiv a\pmod u$ follow from $B-1=(u^2-1)(u^2+1-a)$ and the formula for $B$. Therefore $L\equiv N\pmod{4y}$ and $X_L(a)\equiv X_j(a)\pmod u$. Since $X_K(a)=u$, the Pell unit to power $2K$ is $-1$ modulo $u$ in both-coordinate arithmetic, meaning the pair $(-1,0)$. Extend $X$ by $X_{-i}=X_i$. Reducing $L$ by multiples of $2K$ and reflecting leaves $\pm X_s(a)$ with $0\le s\le K$. Index $K$ would give 0 modulo $u$. For smaller indices the values are positive and less than $u/2$ since $K\ge2$. A match therefore requires $s=j$ and the positive sign. In particular $L\equiv\pm j\pmod{2K}$. Hence $N\equiv\pm j\pmod{4y}$. Since $1\le N,j\le y$ this forces $j=N$.

**Recover the other index.** Equations (9)–(11) say $m=X_i(a)$, $\ell=Y_i(a)$ for some index $i$, with $\ell\equiv k\pmod{a-1}$ and $N+\ell\le y$. Here $i$ is temporarily an index, distinct from the quotient coordinate in (10). Thus $i<N<a-1$. The recurrence gives $\ell\equiv i\pmod{a-1}$ and $0<k<N$, so $i=k$.

In particular, at the smallest $N=R(2k)$, which is even, $x=X_N(a)$ is odd for either parity of $a$ by $X_{2m}=2X_m^2-1$. Consequently $K$ must be a multiple of $4Ny$. This factor of 4 is needed for the exact minimum.


## 4. Reconstruct the powers and the factorial

For $1\le v\le e$ put

$$
 D_a(v)=2av-v^2-1,\qquad W_j(v)=X_j(a)-(a-v)Y_j(a).
$$

The initial values of $W$ are $1,v$. The recurrence gives $W_j(v)\equiv v^j\pmod{D_a(v)}$. Also $W_j(v)\ge v^j$ since $W_{j+1}\ge vW_j$ propagates by $2a-1/v\ge v$. Here $D_a(v)\ge 2a-2\ge a$.

Use (12), (13) and (14) in that order, in the forms

$$
 W_k(N+1)=P+bD_a(N+1),\qquad
 W_N(P+1)=Q+sD_a(P+1),\qquad
 P W_k(P)=Z+tD_a(P).
$$

The first identity gives $P=(N+1)^k>0$. The next two give $Q=(P+1)^N$ and $Z=P^{k+1}$. Indeed at each step the base lies in $[1,e]$, and the reported value and the power to which it is congruent are both below $a>e^{N+1}$. Conversely, these choices give nonnegative integer quotients $b,s,t$ by the inequality for $W$.

Here is a check on the narrow factorial interval that makes (1)–(2) of the source work. Put

$$
 T=\sum_{i=0}^k\binom Ni P^i,\qquad S=k(k+1)/2 .
$$

We have $N+1>S(k!+1)$. For $k=1,2,3$ use the lower bound $(4k+1)^{2k-1}/(2k)$ directly. For $k\ge4$ that bound exceeds $2^{4k-3}k^{2k-2}>2k^{k+2}\ge S(k!+1)$. Now
$$
 k!< Z/T < k!+1 .
$$

For the lower inequality, $T/P^k-\binom Nk\le kN^{k-1}/P<1$ while
$$
 P/k!-\binom Nk\ge (P-N^k)/k!\ge kN^{k-1}/k!\ge1.
$$
For the upper one,
$$
 \frac ZT\le\frac{P}{\binom Nk}
 =k!\prod_{j=1}^k(1-j/(N+1))^{-1}
 \le\frac{k!}{1-S/(N+1)}<k!+1 .
$$

Thus $0<T<Z$ and $Q\bmod Z=T$ by binomial expansion. The equations $Q=wZ+h+j$ and $Z=(g(k+1)+k)(h+j)+h$ imply $0<h+j\le Z$, then $h+j=T$. Since $Z/T$ is nonintegral, $g(k+1)+k=k!$. Conversely, when $k+1$ is prime, Wilson's theorem gives the nonnegative integer $g=(k!+1)/(k+1)-1$. The rest are forced as $h=Z-k!T$, $j=T-h$, $w=(Q-T)/Z$.

## 5. Attainment, dominance and uniqueness

Use (2) of this note. The two square roots $f,o$ from equations (3),(5) of the source are the corresponding positive Pell coordinates $X_{2k}(2k+1)$ and $X_e(e+1)$. Take $m=X_k(a)$, $\ell=Y_k(a)$, $i=(\ell-k)/(a-1)$ and $v=y-N-\ell$. The last two are nonnegative integers by the recurrence and
$$
 Y_N(a)-Y_{N-1}(a)\ge(2a-2)Y_{N-1}(a)\ge N .
$$

The choice $K=4Ny$ works. Indeed $Y_K(a)=yY_{4y}(x)$, and $y\mid Y_y(x)$ by $x^2\equiv1\pmod y$. Doubling twice supplies a factor 4, so $r=Y_K(a)/(4y^2)$ is integral. Since $B\equiv1\pmod{4y}$ and $B\equiv a\pmod u$, take $L=N$ and
$$
 c=\frac{X_N(B)-x}{u},\qquad d=\frac{Y_N(B)-N}{4y}.
$$
Both quotients are nonnegative integers. This supplies all the coordinates.

Use a subscript 0 for the choices in (2). Every solution has $N\ge N_0$. The forced $P,Q,Z,e$ are increasing functions of $N$ and $a\ge a_0$. If $N=N_0$, §3 gives $K\ge 4Ny\ge K_0$ with a strict increase when $a>a_0$. If $N>N_0$, then $y\ge(2a_0-1)y_0>4y_0$ and already $K\ge Ny>K_0$. Therefore any departure in $N,a,K$ gives $u\ge2u_0$.

In all cases $L\equiv N\pmod{4y}$ forces $L\ge N$. Since $u^4/2<B<u^4$ we have
$$
 c>u^{4N-1}/2^N-1,\qquad c_0<2^{N_0}u_0^{4N_0-1}.
$$
For $u\ge2u_0$ the lower bound exceeds the latter upper bound even at $N=N_0\ge2$. Increasing $L$ alone strictly increases $c$ as well.

Finally $c_0$ actually is the largest coordinate of the constructed tuple. Drop subscripts. We have $c>u^3$, $u>x>y$, $m\le x$, $\ell\le y$, and $P,Q,Z,N,k\le e<a\le u$. The first equations give $g,h,j,w\le e$, and $i,v\le y$. The Pell equations give $f< (2k+1)2k(N+1)+1$ and $o<(e+1)e(a+1)+1$, both below $u^3$ by $a>e^{N+1}$ and $u\ge a^2$. Also $r\le u$ and $b,s,t\le\max(m,x,Pm)<u^2$. Lastly
$$
 d\le\frac{X_N(B)}{4y\sqrt{B^2-1}}=\frac{x+cu}{4y\sqrt{B^2-1}}<c.
$$
The last inequality uses $x<u$, $B>u^4/2$. This proves minimality. Equality forces all indices just chosen, after which the equations determine every other variable uniquely.

## 6. Four logarithms

Here all quantities refer to the minimum. Put $M=Nk\log(N+1)$ and write $\exp$ for the exponential, reserving $e$ for the coordinate. The following bounds are useful even for finite primes.

$$
 \boxed{\log M\le\log_4 h_J(p)\le\log\big(M+2+\log(8N(M+2))\big).}
 \tag{3}
$$

First $M\le\log e<M+2$, since $\log Q=M+N\log(1+1/P)<M+1$ and $P+Z+2N\le Q$. The latter holds with equality at $k=1,N=2$, and for $k\ge2$ follows from $N\ge k+2$ and $Q>PZ$. In particular $e\ge32$. From §§2 and 5,
$$
 \begin{aligned}
 (e/2)\log e&\le\log a\le2e\log e,\\
 (N-1)\log a&\le\log y\le2N\log a,\\
 K\log a&\le\log u\le2K\log a,\\
 N\log u&\le\log c\le5N\log u.
 \end{aligned}
$$
As $K=4Ny$, this gives
$$
 e\le\log y\le\log_2 c\le\log(40N^2 y\log a)
 \le4N\log a\le8Ne\log e .
$$
For the penultimate bound use $40N^2\log a\le a^{2N}$, immediate from $a>e^{N+1}$ and $e\ge2N,32$. Taking two further logarithms proves (3).

With $D=2k$, put $\alpha=D+1+\sqrt{D(D+2)}$. Then
$$
 N+1=\frac{\alpha^D-\alpha^{-D}}{2D\sqrt{D(D+2)}},\qquad
 \log\alpha=\log(2D)+1/D+O(D^{-2}).
$$
Consequently
$$
 \log N=D\log(2D)-2\log D+1-\log 2+O(1/D).
$$
The difference of the bounds in (3) tends to zero. Substitute this expansion into $\log M=\log N+\log k+\log\log(N+1)$ to obtain (1).

## 7. A digit count without writing the integer down

At $p=2$, $N=2$, $P=3$, $Q=16$, $Z=9$, $e=32$, $a=R(32)$ and $K=16a$. This agrees with the inner coordinates of [Zheng, Claim 1](https://www.ericzheng.org/files/pdf/prime.pdf#page=4), whose outer index $4aY_{4a}(a)$ is larger. The minimum uses the much smaller index $16a$.

For $U=(2a)^K/2$, one has $(1-8/a)U<u<U$. The lower bound follows by raising $a+\sqrt{a^2-1}>2a(1-1/(2a^2))$ to power $K$ and using Bernoulli's inequality. For the upper one expand the $K$th power of the sum of this unit and its reciprocal. Also
$$
 c=2u(u^2-a)(B+a)
   =2u^7(1-a/u^2)(1-a/u^2+2a/u^4).
$$
Both final factors lie between $1-1/a$ and 1. Hence
$$
 \frac{99}{100}\cdot\frac{(2a)^{7K}}{64}<c<\frac{(2a)^{7K}}{64}
$$
because $1-58/a>99/100$. The [script](../../scripts/check_witness_heights.py) uses rational bounds for both endpoints to locate their common decimal digit count. It reduces logarithms to $1\le v\le2$ and sums 116 terms of the odd series for $2\operatorname{arctanh}((v-1)/(v+1))$. The argument is at most $1/3$, so a geometric bound controls the remainder. For the lower endpoint it uses $\log(100/99)<1/99$.

The [transcript](height-check.txt) also records 6,144 finite index comparisons, evaluation of all 14 residuals modulo 36 moduli at $p=2$, and factorial checks through $k+1=21$. The final fourth-log table uses rounded decimals. Its inequalities come from (3). The checks alone cannot certify the minimum or the asymptotic.
