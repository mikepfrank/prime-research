# From rational witnesses to a function with prime zeros

Candidate constructions and proofs for review, 29 December 2026. [Overview](README.md) · [Real roots](real-branches.md) · [Witness sizes](pell-height.md) · [Numerical checks](spectrum-check.txt)

There are three different zero sets in this project. A polynomial in many variables may have real zeros above a composite integer. The entire function constructed below has real zeros exactly at the positive primes. The complex zeros of the Riemann zeta function enter through an explicit formula for the same prime weights. These statements refer to three different functions.

The [follow-up on circularity](no-prime-list.md) evaluates the function beyond its initial Taylor disk without reading a prime list. It also tests which conclusions survive when the interpolation is removed.

**Main point.** One can pass from a rational representation to an entire function without losing the rationality condition. All representations give the same limiting function. The speed of convergence can depend enormously on the chosen equations. In particular we obtain a fourfold logarithm for the [classical integer system](pell-height.md). This construction gives no quick way to decide that a rational fiber is empty.

## 1. Select rational solutions by an exact Fourier projection

Clear coefficient denominators in a finite system $F_j(n,x)=0$. Index modes by $q\in\mathbb Z_{>0}$, $a\in\mathbb Z^m$. Write $d_j$ for the degree in the auxiliary variables and set

$$
 E_n(q,a)=\sum_j\left(q^{d_j}F_j(n,a/q)\right)^2,\qquad
 H(q,a)=\max(q,|a_1|,\ldots,|a_m|).
$$

The first expression is a polynomial with nonnegative integer values. On the corresponding Fourier modes of an $(m+1)$-torus, let $E_n$ and $H$ also denote the diagonal operators with those entries. One can work entirely with the following scalar identity on each mode.

$$
 \Pi_n=\int_0^1 \exp(2\pi i\theta E_n)\,d\theta
      =\mathbf 1_{\{E_n=0\}} .
$$

The operator integral can be taken in the strong sense by bounded convergence. Its range is spanned precisely by the modes representing rational solutions. The idea of a polynomial energy for Diophantine equations has precedents, for example [Kieu, §5](https://arxiv.org/pdf/quant-ph/0203034#page=20). Here we use an ordinary diagonal operator and make no physical computation assumption.

Let $h(n)$ be the least $H$ of a solution, with $\infty$ for an empty fiber. Allowing common multiples of a mode leaves this minimum unchanged. Define
$$
 w_n=\|\Pi_n H^{-2}\|=h(n)^{-2}.
$$
An empty fiber gives 0. Searching only $H\le B$ gives $w_{n,B}$ with $0\le w_n-w_{n,B}\le(B+1)^{-2}$ for integer $B\ge1$. So a real number encoding existence can be approximated with a known absolute error. Deciding whether that number is exactly zero is an additional step.

For $\eta>0$ put
$$
 S_\eta(n)=\frac{w_n}{w_n+\eta^2}=\frac{1}{1+\eta^2 h(n)^2},
 \qquad S_0(n)=\mathbf 1_{\{h(n)<\infty\}} .
 \tag{1}
$$
We set $S_\eta(n)=0$ for $n<2$ throughout. For integer systems one can simply index by admissible integer tuples without denominators. These two versions will be distinguished in §6.

## 2. An entire function and its real zeros

Let $b(z)=\sin(\pi z)/\pi$ and $K(z)=(b(z)/z)^2$ with $K(0)=1$. Define

$$
 \mathcal A_\eta(z)=1-\sum_{n\ge2}S_\eta(n)K(z-n).
 \tag{2}
$$

The series converges normally on compact sets uniformly in $\eta\ge0$, since $K(z-n)=b(z)^2/(z-n)^2$ away from $z=n$. Hence $\mathcal A_\eta$ is entire and $\mathcal A_\eta\to\mathcal A_0$ locally uniformly as $\eta\downarrow0$. By the [partial fractions for the squared cosecant](https://dlmf.nist.gov/4.22.E4),
$$
 \sum_{j\in\mathbb Z}K(z-j)=1 .
$$
On the real axis these summands are nonnegative. Thus $0\le\mathcal A_\eta\le1$, with $\mathcal A_\eta(n)=1-S_\eta(n)$ at integers. At a real noninteger even the omitted $j=0$ term is strictly positive in the complementary sum. This gives three conclusions.

* For $\eta>0$ there are **no** real zeros. At a represented integer, $\mathcal A_\eta(n)=\eta^2 h(n)^2/(1+\eta^2 h(n)^2)$.
* For $\eta=0$ and a prime representation, **the real zeros are exactly the positive primes**. They are double zeros by the complementary sum over unrepresented integers, whose quadratic coefficient at $p$ is $\sum_{j\notin\mathbb P}(p-j)^{-2}>0$ with $j\in\mathbb Z$.
* At every other integer $\mathcal A_0(n)=1$. Every sufficiently large composite has real polynomial witnesses for the fixed presentation and still receives the value 1. Only rational solutions enter (1).

Here and below $\mathbb P$ denotes the positive primes. The formula is valid for any support, with the corresponding change of zero set.

**Truncation and resolution.** Using $w_{n,B}$ in (1) changes (2) on the real axis by at most $(1+\eta^2(B+1)^2)^{-1}$ for $\eta>0$. To compute on $|x|\le R$, also truncating to $n\le L>R$ costs at most $1/(\pi^2(L-R))$. Uniform convergence to $\mathcal A_0$ on the entire real axis fails whenever the finite heights are unbounded. The supremum error is then 1, seen already on the represented integers. On inputs $2\le n\le X$, error at most $1/2$ at every integer is equivalent to $\eta\max_{p\le X}h(p)\le1$ for a prime representation.

## 3. A sharp bandwidth and a normalization

Here bandwidth is measured in angular frequency, using the bound $|f(x+iy)|\le C\exp(\tau |y|)$. This is a different problem from the height of zeta zeros in the [linear reconstruction model](../../site/files/Prime-Detection-and-Spectral-Resolution.pdf). The independent variable in (2) is the input itself.

**Claim.** Among entire functions in this class that take values in $[0,1]$ on the real line and take the values 0 on primes and 1 on all other integers, the least $\tau$ is $2\pi$. At that bandwidth the extra normalization $f(x)\to1$ as $x\to-\infty$ gives exactly $\mathcal A_0$.

For attainment, separate the nearest integer to $x$ and bound the other terms of (2) by a multiple of $\exp(2\pi|y|)$ times a summable inverse-square sequence. The nearest term has the same bound by the integral for $\sin(\pi z)/(\pi z)$ as the average of $\exp(iuz)$ over $[-\pi,\pi]$. The left-hand normalization follows from the tail bound $\sum_{n\ge2}(n-x)^{-2}=O(1/|x|)$ for $x\to-\infty$.

For necessity put $g=1-f$ and center [Jensen's formula](https://terrytao.wordpress.com/2020/12/23/246b-notes-1-zeroes-poles-and-factorisation-of-meromorphic-functions/) at 2, where $g(2)=1$. Every nonprime integer is a zero of order at least two of $g$, by nonnegativity. Since primes have density zero, the number of zeros counted with multiplicity in radius $r$ about 2 is at least $(4-o(1))r$. Jensen's integrated count is therefore at least $(4-o(1))R$ at radius $R$. The angular mean of $\log|g(2+R\exp(i\theta))|$ is at most $\log(1+C)+2\tau R/\pi$. This proves the lower bound.

For uniqueness the difference of two functions satisfying the interpolation and range conditions vanishes to order at least two at **every** integer. Divide by $\sin^2(\pi z)$. At bandwidth $2\pi$ the quotient is bounded away from fixed small disks about the integers, then everywhere by the maximum modulus principle. It is constant by Liouville's theorem. Evaluate along negative half-integers and use the normalization to get zero.

The range restriction and the values at the other integers matter. This lower bound says nothing about a function required only to vanish at the primes.


## 4. Reach the same function from zeta

For $\Re s>1$ write $P_\eta(s)=\sum_{n\ge2} S_\eta(n)n^{-s}$. Along the negative real axis (2) gives a Mellin transform for $1<\Re s<2$,
$$
 P_\eta(s)=\frac{1}{\Gamma(s)\Gamma(2-s)}
  \int_0^\infty x^{1-s}
  \frac{1-\mathcal A_\eta(-x)}{b(x)^2}\,dx .
 \tag{3}
$$
Take continuous limits at integers in the integrand. Indeed the quotient equals $\sum_n S_\eta(n)/(x+n)^2$. Integrate term by term using the [beta integral](https://dlmf.nist.gov/5.12.E3). Absolute convergence follows by the same calculation with $\Re s$.

For a prime representation $P_0=P$ is the prime zeta function. Conversely its positive integer moments give the Taylor expansion
$$
 \frac{1-\mathcal A_0(z)}{b(z)^2}
    =\sum_{j\ge0}(j+1)P(j+2)z^j,\qquad |z|<2.
 \tag{4}
$$
The [Euler product](https://dlmf.nist.gov/25.2.E11) gives, on the half-plane $\Re s>1$ with the logarithm tending to zero to the right,
$$
 \log\zeta(s)=\sum_{k\ge1}\frac{P(ks)}k,\qquad
 P(s)=\sum_{k\ge1}\frac{\mu(k)}k\log\zeta(ks).
 \tag{5}
$$
Both series converge absolutely. One can also use the first relation backwards from large integer $s$ with an explicit error bound. Thus the limiting function can be specified by zeta values alone. In particular $-\mathcal A_0''(0)/2=P(2)$. No prime list is needed to compute this derivative.

**Where the complex zeros enter.** Use the notation $k,b_0,F$ of the [third note, equation (1)](../note-03/sequential.md), renaming its shift $b_0$. In that compactly supported window put
$$
 W_k(n)=\sum_{j\ge1}\frac{\log n}{n^{j/2}}k(j\log n-b_0).
$$
Then
$$
 \lim_{\eta\downarrow0}\sum_{n\ge2}W_k(n)S_\eta(n)
 =F(1)-\sum_\rho F(\rho)-\sum_{j\ge1}F(-2j).
 \tag{6}
$$
Only finitely many pairs $(n,j)$ contribute on the left. After taking the limit, group by $n^j$ to recover the von Mangoldt weights and apply the [smoothed explicit formula](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/). Neither side needs a critical-line assumption. This is a consistency identity. It gives no map taking an individual polynomial solution to a zero $\rho$ of $\zeta$.

## 5. The rate detects the size of rational witnesses

Here is a precise way to measure what a presentation contributes beyond its support. Let $\sigma>1$ be real. Put
$$
 W_\sigma(n)=\frac{\log n}{n^\sigma-1},\qquad
 D_\sigma(\eta)=-\frac{\zeta'(\sigma)}{\zeta(\sigma)}
                  -\sum_{n\ge2}W_\sigma(n)S_\eta(n).
$$
For a prime representation the Euler product gives the **positive** error
$$
 D_\sigma(\eta)=\sum_p W_\sigma(p)
                  \frac{\eta^2h(p)^2}{1+\eta^2h(p)^2}.
$$
For $0<r<2$, substitute $u=\eta h(p)$ and apply Tonelli and the beta integral to obtain, allowing infinity,
$$
 \int_0^\infty D_\sigma(\eta)\eta^{-r-1}\,d\eta
   =\frac{\pi}{2\sin(\pi r/2)}\sum_p W_\sigma(p)h(p)^r .
 \tag{7}
$$

Exactly the same identity holds with any summable positive weights on primes and the corresponding weighted error. For example the pointwise error $\mathcal A_\eta(1/2)-\mathcal A_0(1/2)$ uses $W(p)=1/(\pi^2(p-1/2)^2)$. For either choice the supremum of attainable exponents $\alpha\ge0$ in $D(\eta)=O(\eta^\alpha)$ as $\eta\downarrow0$ equals
$$
 \min\left(2,\ \sup\{r\ge0:\ \sum_p W(p)h(p)^r<\infty\}\right).
$$
For the lower bound on the supremum use $u^2/(1+u^2)\le u^r$ for $0\le r\le2$. For the other direction a power estimate implies convergence in (7) for every smaller positive exponent below 2, and one fixed prime precludes an exponent above 2. The supremum need not be attained.

**In particular, a positive power rate at just one such test is equivalent to a polynomial height bound for all prime witnesses of minimum height.** Indeed, finiteness of a positive moment bounds each $h(p)^r$ by a constant times $1/W(p)$, a polynomial bound in these examples. Conversely a polynomial bound allows a sufficiently small positive moment.

There is no general bound of this kind independent of presentation. For any integer-valued computable function $g(n)\ge1$ on positive integers, append equations enforcing $y=g(n)$ to the rational system. Its graph has a Diophantine definition by [Bhargava and Burungale, Corollary 1.2](https://arxiv.org/html/2611.16130v2). The represented primes are unchanged and the new height is at least $g(p)$. This observation alone cannot tell us the best height achievable for primes among all possible systems.

## 6. A sharp asymptotic for the 14 integer equations

Use the nonnegative integer system of Jones, Sato, Wada and Wiens, with height the maximum of its integer coordinates and 1. Equivalently, use a rational encoding that forces these integer coordinates and minimize their maximum, ignoring the heights of the extra witnesses. This latter projection need not be implementable by a finite search through the original coordinates. Use the [minimum calculation](pell-height.md) as a premise.

Let $\log_j$ denote $j$ iterated natural logarithms. For $\eta\to0^+$ set
$$
 L=\log_4(1/\eta),\qquad Y=\frac{L}{2\log L}.
$$
The proposed height asymptotic gives $\log_4 h_J(p)\sim2p\log p$. We obtain
$$
 \boxed{D_\sigma(\eta)\sim\frac{Y^{1-\sigma}}{\sigma-1},\qquad
 \mathcal A_\eta(z)-\mathcal A_0(z)
       =\frac{2b(z)^2}{L}+o(1/L).}
 \tag{8}
$$
The second formula is locally uniform for complex $z$. At an integer the displayed leading term vanishes. For instance the error at $1/2$ is asymptotic to $2/(\pi^2 L)$.

**Proof.** Fix $0<\delta<1$. Uniformly for primes up to $(1-\delta)Y$, $\log_4 h_J(p)\le(1-\delta/2)L$ for sufficiently small $\eta$, treating a fixed finite initial segment separately. Above $(1+\delta)Y$ it is at least $(1+\delta/2)L$. The fourfold logarithms of $\eta^{-1/2}$ and $\eta^{-2}$ both equal $L+o(1)$. Hence below the first cutoff $h_J(p)\le\eta^{-1/2}$, and above the second $h_J(p)\ge\eta^{-2}$. The factors $1-S_\eta(p)$ are at most $\eta$ in the first range and at least $1-\eta^2$ in the second.

By partial summation from the [prime number theorem](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/),
$$
 \sum_{p>v}\frac{\log p}{p^\sigma-1}\sim\frac{v^{1-\sigma}}{\sigma-1},
 \qquad
 \sum_{p>v}p^{-2}\sim\frac1{v\log v}.
$$
Squeezing between the two cutoffs and taking $\delta\downarrow0$ proves the first formula and $\sum_p(1-S_\eta(p))/p^2\sim1/(Y\log Y)\sim 2/L$. For $z$ in a fixed compact set and $p$ sufficiently large,
$$
 K(z-p)=b(z)^2 p^{-2}+O_{\rm compact}(p^{-3}).
$$
The finitely many excluded primes contribute $O_{\rm compact}(\eta^2)$ to the error. The sum of the weighted remainders is $O_{\rm compact}(\eta+Y^{-2})=o(1/L)$, by the lower cutoff and the integer tail. This proves (8).

For the **full rational height** of the same presentation we know only $h(p)\ge h_J(p)$. Therefore the right sides in (8) give asymptotic lower bounds for the positive error tests, including the value at $1/2$. One cannot infer a matching upper bound for the additional coordinates, or a lower bound of that size for a different representation.


## 7. Reproducible numerical tests

The [standard-library program](../../scripts/check_rational_spectrum.py) first bounds the two constants below using integer arithmetic. The digits shown are truncated.
$$
 \begin{aligned}
 P(2)&=0.452247420041065498506543364832247934\ldots,\\
 \mathcal A_0(1/2)&=0.928048003082660887049230230801568338\ldots .
 \end{aligned}
$$

Here are the error controls for the [60-place calculation](spectrum-check.txt).

1. Compute $s=2,\ldots,R$ with $R=256$. For $a_j=(j+1)^{-s}$ and $\Delta a_j=a_j-a_{j+1}$, transforming the [alternating zeta series](https://dlmf.nist.gov/25.2.E3) gives

   $$
   (1-2^{1-s})\zeta(s)=\sum_{k\ge0}2^{-k-1}\Delta^k a_0.
   $$

   Indeed $a_j$ is the integral of $x^j$ against the probability density $(-\log x)^{s-1}/\Gamma(s)$ on $(0,1)$. The finite differences integrate $(1-x)^k$, so they lie in $[0,1]$, and the geometric sum integrates $1/(1+x)$. The tail from $k=R$ is at most $2^{-R}$. Work in units of $10^{-108}$, allowing $2^k$ units of error at level $k$ before applying its weight.
2. Bound $\log\zeta(s)$ by the odd series for $2\operatorname{arctanh}((v-1)/(v+1))$ at both endpoints $v$, with positive argument at most $1/3$ or zero. Round outwards. Use (5) in descending order. The omitted terms with $ks>R$ total at most $3\cdot2^{-R}$ since $P(u)\le\zeta(u)-1\le3\cdot2^{-u}$ for $u\ge2$ by the integral test.
3. Apply (4) at $1/2$ through $j=R-2$. The omitted sum is at most $(R+1)4^{-(R-1)}$ by the same estimate. The program encloses $\pi$ by the alternating arctangent series in Machin's identity.
4. Only then read [the 79-zero table](../note-03/recovered.csv). Subtracting its 95 prime contributions leaves $0.000027712857216155\ldots$ in $1-\mathcal A_0(1/2)$, within the upper bound $2/(999\pi^2)$ obtained by allowing all integers above 500. This is an aggregate comparison. It cannot validate each table entry. A separate midpoint integration of (3) restricted to that table agrees with the direct finite sum at $s=3/2$ to 12 displayed places. The quadrature is a floating-point diagnostic.
5. An [independent implementation](../../scripts/audit_witness_spectrum.py) uses Arb balls at 480 bits, Möbius inversion in (5) through $ks=320$ and the same tail inequalities. It [agrees at all 60 places](independent-check.txt). It also evaluates the closed Pell formulas directly with ball arithmetic and checks the integer digit count at 2.

**A test family with tractable heights.** For rational $x,y$ consider $x^2=n$, $y=x^A$ for $A=2,3,6$. Real witnesses exist for every $n\ge2$. A rational $x$ must be integral, and $h(j^2)=j^A$. The script enumerates finite mode boxes in 288 cases and checks those heights. All three presentations have the same limiting entire function for the squares. They approach it at different rates.

Take $\eta=J^{-A}$. Then
$$
 J^3\big(\mathcal A_\eta(1/2)-\mathcal A_0(1/2)\big)
 \longrightarrow\frac1{\pi^2}\int_0^\infty\frac{v^{2A-4}}{1+v^{2A}}\,dv
 =\frac1{2\pi A\sin(3\pi/(2A))}.
$$
This is a Riemann sum with $v=j/J$. Replacing $(j^2-1/2)^{-2}$ by $j^{-4}$ changes the limit by zero since the ratio is bounded and tends to 1, and any fixed initial segment vanishes after scaling. At the two ends the Riemann sums are controlled by a constant times $v^{2A-4}$ and $v^{-4}$, respectively. The numerical test uses $2\le j\le 2^{18}$. The missing normalized tail is bounded by $4(J/2^{18})^3/(3\pi^2)$. These tests exercise the transform and rates on a small family. They do not sample the enormous witnesses in (8).
