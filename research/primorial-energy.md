# Exact interpolation energy for primorial sieves

**Proposed deductions · 29 December 2026.** At critical width the sparse reduced-residue matrices and the uniform random Vandermonde matrices have the same [limiting spectral distribution](spectral-limit.md), according to the comparison argument. Their *smallest* eigenvalues can nevertheless have quite different scales. This note treats the actual residue sets. See the [companion random-matrix argument](random-extremes.md) for the other side.

## 1. The result in the original normalization

Take $W$ squarefree, $d=\varphi(W)$, $\delta=d/W$, $Q=V^*V$ for
$$
 V_{ja}=d^{-1/2}e^{-2\pi i ja/W},\qquad
 0\le j<d,\quad a\in(\mathbb Z/W\mathbb Z)^\times .
$$
Let $L_W$ be the inverse trace statistic of the [original paper](../source/proof.tex). In [the scaled convention](audit-02.md) the energy needed for exact interpolation in the relaxed problem is
$$
 B_W=\delta L_W=\frac1d\mathrm{tr}\,Q^{-1}.
$$
At the critical width the corresponding smooth-profile statement concerns infima. The exact interpolating profile can have jumps.

For $W$ the product of the first $k$ primes and $k\to\infty$, we obtain
$$
 \boxed{\log B_W=2^{k+o(k)},\quad \log L_W=2^{k+o(k)},\quad
        \log(1/\lambda_{\min}(Q))=2^{k+o(k)}.}
 \tag{1}
$$
Equivalently $\log\log B_W\sim(\log2)\log W/\log\log W$. The budget eventually grows faster than every fixed power of $W$. Its **logarithm** is smaller than $d^\epsilon$ for every fixed $\epsilon>0$. For independent uniform phases at the same square dimensions the typical log cost is of order $\sqrt d$.

This involves a different limit from [critical energy at bounded budget](critical-energy.md). There the modulus can grow before the desired error is sent to zero. Here we take exact recovery in the finite matrix first.

## 2. Two complementary polynomials

Write
$$
 F(z)=\Phi_W(z),\quad G(z)=\frac{z^W-1}{F(z)},\qquad
 F(z)=\sum_{i=0}^d f_i z^i .
$$
Use coefficient $\ell^2$ norms, equivalently circle $L^2$ norms for probability measure. Let $C_F(h)=\sum_j f_j f_{j+h}$ with zero extension, and similarly $C_G$. Then
$$
 \boxed{\displaystyle L_W=1-\frac1d\sum_{h=1}^{d}h C_F(h)C_G(h).}
 \tag{2}
$$
Only two polynomial autocorrelations are needed. In particular the size of the exact answer does not force computation with a dense matrix or an approximate inverse.

To prove this, let $\zeta$ run over the primitive $W$th roots of unity. The cardinal polynomials
$$
 \ell_\zeta(z)=\frac{F(z)}{(z-\zeta)F'(\zeta)}
$$
give the inverse evaluation matrix. The normalization by $1/\sqrt d$ therefore gives $B_W=\sum_\zeta\|\ell_\zeta\|_2^2$. Differentiating $FG=z^W-1$ gives $1/|F'(\zeta)|=|G(\zeta)|/W$. The coefficient at $z^j$ of $F(z)/(z-\zeta)$ is $-\zeta^{-j-1}F_{\le j}(\zeta)$, where $F_{\le j}$ is the partial polynomial through $j$. Since $G$ vanishes on the other $W$th roots, discrete Parseval applied to $F_{\le j}G$ of degree at most $W-1$ gives
$$
 d L_W=\sum_{j=0}^{d-1}\|F_{\le j}G\|_2^2 .
 \tag{3}
$$
On expansion the coefficient of $f_i f_k C_G(i-k)$ is $d-\max(i,k)$. Simultaneously reversing both indices leaves the coefficient product unchanged by reciprocity, also for $F=z-1$ up to sign. Average the two weights to get $(d-|i-k|)/2$. Finally $\sum_{h\in\mathbb Z} C_F(h)C_G(h)=\|FG\|_2^2=2$. Substitution proves (2).

A useful comparison from the same proof is
$$
 \frac{\|F\|_2^2\|G\|_2^2}{4d}\le L_W\le d\,\|F\|_2^2\|G\|_2^2 .
 \tag{4}
$$
Indeed $\|F/(z-\zeta)\|_2$ lies between $\|F\|_2/2$ and $d\|F\|_2$, by multiplication by $z-\zeta$ and the partial-sum formula respectively. Also $\sum_\zeta|F'(\zeta)|^{-2}=\|G\|_2^2/W$ by discrete Parseval. This proves (4).

## 3. The scale of the polynomial heights

Large coefficients of cyclotomic polynomials are a classical topic. See [Bateman, Pomerance and Vaughan, *On the size of the coefficients of the cyclotomic polynomial*, Theorem 3](https://math.dartmouth.edu/~carlp/cyclo.pdf#page=3) for lower bounds including primorials and the use of a transform of the cyclotomic product. We only need the leading double-log scale. The following short version records how the scale enters the interpolation cost. No priority claim is made for the polynomial bounds.

For the upper bound, on $|z|=e^{-1/W}$ each factor $1-z^j$, $1\le j\le W$, has modulus between $1/(2W)$ and 2. The product
$$
 \Phi_W(z)=\prod_{j\mid W}(1-z^j)^{\mu(W/j)}
$$
for $W>1$ and the analogous expression for $G$ give
$$
 \log\|F\|_2+\log\|G\|_2\ll 2^k\log(2W)
$$
by Parseval on that circle, since the degree is at most $W$ and the radius to power $W$ is $e^{-1}$. This part holds for every squarefree $W$ with $k$ prime factors.

For the lower bound take $W=\prod_{p\le y}p$, $k=\pi(y)\ge3$. Define
$$
 f(t)=\log(1-e^{-e^t}),\qquad
 U(t)=\log F(e^{-e^t})=\sum_{j\mid W}\mu(W/j) f(t+\log j).
$$
Here $F$ is positive on $(0,1)$. At negative infinity $f(t)=t+O(e^t)$, $f'(t)=1+O(e^t)$ and $f''(t)=O(e^t)$. The positive tails decay faster than any exponential. Thus $f''$ is integrable with integral $-1$. The constant and linear terms cancel in $U$ for $k\ge2$. With $\widehat h(\xi)=\int h(t)e^{-it\xi}dt$, two integrations by parts give
$$
 \xi^2|\widehat U(\xi)|=|\widehat{f''}(\xi)|\prod_{p\le y}|1-p^{i\xi}|.
 \tag{5}
$$
In particular $\int U=0$ for $k\ge3$ by letting $\xi$ tend to zero at fixed $W$.

Take $\xi=\pi/\log y$. The first factor on the right of (5) tends to one. Each prime factor is $2\sin(\pi\log p/(2\log y))$. For $p\ge y/(\log y)^2$ this is $2(1-o(1))$ uniformly. For the remaining primes each factor is $\gg1/\log y$ and there are at most $y/(\log y)^2$ of them. Since $k\sim y/\log y$ by the prime number theorem, the product is $2^{k+o(k)}$. Therefore $\int |U|\ge|\widehat U(\xi)|\ge 2^{k-o(k)}$, and the positive part gets half the integral of $|U|$.

For $t<-2\log W$ the cancelled linear terms give $|U(t)|\ll 2^k W e^t$. For $t>\log W$ one has $|U(t)|\ll 2^k\exp(-e^t)$. Both tails have negligible integral. Thus some $t$ in the intervening interval has $U(t)\ge 2^{k-o(k)}$ because $\log W\sim y$ grows only polynomially in $k$. The bound $|F(x)|\le\sqrt{d+1}\|F\|_2$ for $0<x<1$ now gives $\log\|F\|_2\ge2^{k-o(k)}$. Since $G$ is monic, (4) proves the assertion about $L_W$. Passing to $B_W$ and to $1/\lambda_{\min}$ changes the logarithm by at most $O(\log W)$, since $B_W\le1/\lambda_{\min}\le d B_W$. This proves (1).

## 4. Exact calculations

Run `python -B scripts/check_critical_cost.py` from the project root for [the direct table](critical-cost-check.txt). The [script](../scripts/check_critical_cost.py) matches polynomial remainders for all 92 squarefree moduli through 150 and the earlier exact rows through $30030$. It checks selected lags by direct dot products and the identity $\|FG\|_2^2=2$ over all lags. In view of the two known end coefficients this last identity tests all the internal coefficients of the product at once.

For the larger table run `python -B scripts/check_critical_recurrence.py`. The [recurrence script](../scripts/check_critical_recurrence.py) propagates the shorter correlations from the preceding modulus $N$ to $W=Np$ for a new prime $p$. It agrees with the direct method through $510510$. It obtains the last row twice, via $510510\cdot19$ and $570570\cdot17$. The two paths share the same formulas and arithmetic routines. See [the exact output](critical-recurrence-check.txt).

| $W$ | $d$ | $L_W$ exactly | $B_W=\delta L_W$ approximately |
| ---: | ---: | ---: | ---: |
| 30 | 8 | $9$ | $2.40$ |
| 210 | 48 | $145/3$ | $11.05$ |
| 2310 | 480 | $9997/2$ | $1.039\times10^3$ |
| 30030 | 5760 | $22033315123/360$ | $1.174\times10^7$ |
| 510510 | 92160 | $149029415301301807/2880$ | $9.342\times10^{12}$ |
| 9699690 | 1658880 | $20250276120045401961273833109839153/103680$ | $3.340\times10^{28}$ |

Here is the recurrence used to avoid forming the last matrix. In Laurent-polynomial notation write $C_F(z)=F(z)F(z^{-1})$. Since
$$
 \Phi_{Np}(z)=\Phi_N(z^p)G_N(z)/(z^N-1),\qquad
 G_{Np}(z)=G_N(z^p)\Phi_N(z),
$$
we have
$$
 (2-z^N-z^{-N})C_{\Phi_{Np}}(z)=C_{\Phi_N}(z^p) C_{G_N}(z),\qquad
 C_{G_{Np}}(z)=C_{G_N}(z^p) C_{\Phi_N}(z).
$$
Split each convolution into ordinary convolutions by index modulo $p$. In the first identity use the coefficients at $N+h$, $h=d,d-1,\ldots,0$, to solve backward for lag $h$, treating out-of-range values as zero. In the second identity only lags through $d$ enter (2). The norm test and extra low-lag checks on the first identity are done with exact integers.

Both implementations use ordinary decimal multiplication as an exact polynomial operation. Shift each coefficient array to nonnegative values, then pack it as blocks of digits wide enough that no coefficient in the product can carry into its neighbor. If the shifted maxima are $a,b$ and the input lengths are $m,n$, the block base must exceed $ab\min(m,n)$. Precision covers every digit and both rounding and inexactness raise exceptions. Subtract the terms introduced by the shifts using partial sums. The reported fractions have no floating-point rounding. The printed scientific notation is for orientation only.
