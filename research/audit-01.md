# First checkpoint · Moving sieve and one spectral score

Research note, 29 December 2026. This audits [the candidate in §1](next-results.md) and the uniform version of [Lemma 2](../source/proof.tex) it needs. The energy and interpolation arguments in §2 remain for separate review.

**Verdict.** The stated theorem survives the audit. The cutoff can be made unambiguous, and all implied constants can be taken independent of the moving shift and of the permitted choice of $v$. No RH assumption is needed. A closer count gives a stronger result using exactly the same test.

Write $L=\log X$, $v\to\infty$, $v\le\sqrt L$, $b=v/L$, $u=v^{1/(2(k+1))}$ and $y=X^{1/u}$. For fixed distinct integer shifts $H$ of size $k\ge1$, keep $X<n\le2X$ only if no $n+h$ has a prime factor $\le y$. Apply the strict threshold $R_{g_X}(n)/\log n>k-1/2$.

- Every true tuple passes for all sufficiently large $X$.
- For the false positives the original bound is $O_{H,B}(X L^{-k}v^{-1/2})$. The [sharper count](audit-01-extension.md) gives **$O_{H,B}(X L^{-k}u/v)$**, including a separate bound for each number of missing targets. For twins this replaces $v^{-1/2}$ by $v^{-5/6}$.
- For $H=\{0\}$ the sharper order is exact. The leading multiplier of $Xu/(Lv)$ is $e^{-\gamma_{\rm E}}|\{t:B(t)>1/2\}|$. Almost all errors in this case come from a single nearby prime.

These are deductions for this classifier, subject to further review. No priority claim. All errors are absolute counts. Even $o(X/L^k)$ errors can swamp an unknown true count. Evaluating the number of accepted twins to main-term precision would still require a new estimate.

## Independent proof of the draft bound

**1. Pass from the zeros to an additive sum.** Normalize the fixed even nonnegative bump $q\in C_c^\infty((-1/2,1/2))$ to integral one. Then

$$
 B(t)=\left(\int q(s)e^{-its}\,ds\right)^2,\qquad g=2\pi(q*q),
 \qquad g_X(s)=b^{-1}g(s/b),\qquad K_X(t)=B(bt).
$$

Thus $0\le B\le1$, $B(0)=1$ and $B$ is Schwartz. Use both signs and multiplicities of $\rho=\beta+i\gamma$, with the actual real parts, in $R_{g_X}(n)=g_X(0)-\sum_\rho n^{\rho-1}g_X(\gamma/n)$. Put $\Lambda(m)=0$ for $m\le0$. Uniformly for $1/L\le b\le1$ and $X<n\le2X$,

$$
 R_{g_X}(n)=\sum_{j\in\mathbb Z}\Lambda(n+j) B(bj)
             +O_B(b^{-3}X^{-1/4}L^5). \tag{1}
$$

Take $f(x)=K_X(x-n)\chi(x/n)$ with fixed smooth $\chi$ supported in $(1/2,3/2)$ and equal to one near 1. Put $T(s)=\int f(x)x^{s-1}\,dx$. In the [smoothed explicit formula, Exercise 22(iii)](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/), the pole gives $T(1)=g_X(0)+O_A(X^{-A})$ and the trivial-zero integral is $O_B(n^{-3}/b)$. Removing $\chi$ on the arithmetic side costs $O_A(X^{-A})$ for any fixed $A$. Indeed on the omitted tails $|t|=|x-n|\gg n$ one can sum or integrate $(1+b|t|)^{-N}$ against $1+\log(2+n+|t|)$, with $b^{-1}\le L$.

For $|\gamma|\le4n$, replacing $(1+t/n)^{\rho-1}$ by $e^{i\gamma t/n}$ on the cutoff costs $O((|t|+t^2)/n)$ by Taylor's theorem. The corresponding absolute moments of $K_X$ sum to $O_B(b^{-3})$. Fourier inversion, with the same tail estimate, gives $T(\rho)=n^{\rho-1}g_X(\gamma/n)+O_B(b^{-3}n^{\beta-2})$. For $\beta\le3/4$ sum over $O(n\log n)$ zeros by [Riemann–von Mangoldt, Exercise 17](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/). For $\beta>3/4$, [Ingham's estimate as stated by Chourasiya and Simonič](https://arxiv.org/abs/2507.15184) gives $O(n^{3/5}\log^5 n)$ zeros since $3(1-3/4)/(2-3/4)=3/5$. The errors are $O_B(b^{-3}(n^{-1/4}\log n+n^{-2/5}\log^5 n))$.

For $|\gamma|>4n$, insert the Fourier integral and set $x=nw$. On the supports,
$|\gamma/w-ns|\ge(2/3-1/4)|\gamma|$. All higher phase derivatives are $O_j(|\gamma|)$ and the amplitude $w^{\beta-1}\chi(w)$ has bounded derivatives. Repeated integration by parts in $w$ gives $|T(\rho)|\ll_{A,B} n^\beta|\gamma|^{-A}$ because $\|g_X\|_1=\|g\|_1$. The tail is $O_{A,B}(n^{2-A}\log n)$. This proves (1) without differentiating a narrowing profile.

**2. Separate the targets.** Eventually $y=o(X)$, so all true tuples survive. Each true target contributes $B(bh)\log(n+h)/\log n=1+o(1)$ as $b\to0$. All other arithmetic terms are nonnegative. This proves the one-sided claim before removing any exceptional inputs.

Put $J=\lfloor L^2\rfloor$, eventually containing $H$ in $[-J,J]$. Beyond $J$, dyadic shells of radius $T$ contribute $\ll_{N,B} T(bT)^{-N}(1+\log(2+T)/L)$ after normalization. Their sum is $O_{M,B}(L^{-M})$ for every fixed $M$. Proper powers $p^a\le3X$, $a\ge2$, number at most $O(\sqrt X L)$ by summing over exponents. At most $O(\sqrt X L^3)$ centers see any in the window. Count all these as possible errors. Elsewhere each shift in the window contributes $B(bj)\mathbf1_{n+j\ {\rm prime}}$ after normalization, with total log-ratio error $O(J^2/(XL))$.

Thus at a false acceptance outside the exceptional set the off-target prime weights sum to at least $1/2-o(1)$. Bound the indicator by three times their sum. Every contributing prime exceeds $y$, so for an upper bound we may impose roughness on all shifts $H\cup\{j\}$.

**3. Uniform upper sieve.** For $m=k+1$, let $\nu_p$ count distinct residues of these $m$ shifts. If $\nu_p=p$, then $p\le m\le y$ eventually and the count is zero. Otherwise $a(p)=\nu_p/p\le m/p$ and $a(p)\le m/(m+1)$. These give the dimension condition (22) of [Tao, Notes 4, Lemma 17 and Corollary 19](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) with constants depending only on $m$, by [Mertens' product, Theorem 26](https://terrytao.wordpress.com/2014/11/23/254a-notes-1-elementary-multiplicative-number-theory/). Take **$z=\lfloor y\rfloor+1/2$** so $p<z$ and $p\le y$ coincide, including prime endpoints. With $D=X^{1/3}$, $s=\log D/\log z\sim u/3\to\infty$. For squarefree $d$ the CRT gives $\prod_{p\mid d}\nu_p$ forbidden residue combinations, each counted to within one. Their total remainder through $D$ is $\ll\sum_{d\le D}m^{\omega(d)}\le D(1+\log D)^{m-1}$ by comparison with the ordered $m$-fold divisor function.

With no collision, $(1-m/p)/(1-1/p)^m\le1$. At a collision the ratio is at most $(1-1/p)^{-m}\le1+C_m/p$ with $C_m=m2^{m+1}$. Absorb primes dividing fixed target differences into the constant. With $F(t)=\prod_{p\mid |t|}(1+C_m/p)$ for nonzero $t$, the count for each $j\notin H$ is therefore

$$
 \ll_H \frac{X}{(\log y)^{k+1}}\prod_{h\in H}F(j-h)
       +X^{1/3}(1+L)^k .
$$

**4. Average before summing the weights.** For fixed positive integer $a$, expand $F(t)^a$ over squarefree divisors. The coefficients are nonnegative and at most $C_{m,a}^{\omega(d)}/d$. Consequently $\sum_{1\le t\le T} F(t)^a\le T\prod_p(1+C_{m,a}/p^2)$. Hölder with $a=k$ bounds the product sum over $|j|\le T$, $j\notin H$, by $O_H(1+T)$. On $|j|\le1/b$ and successive dyadic shells, Schwartz decay then gives weighted sum $O_{H,B}(1/b)$. All remainders, even summed over $2J+1$ shifts, are negligible. The main bound is $X/(b(\log y)^{k+1})=Xu^{k+1}/(vL^k)=X/(L^k\sqrt v)$.

## Cost and controls

For admissible $H$ the same two-sided sieve gives survivor count
$S\sim\mathfrak S(H)e^{-k\gamma_{\rm E}}u^k X/L^k$,
where $\mathfrak S(H)=\prod_p(1-\nu_p(H)/p)(1-1/p)^{-k}$.
This converges to a positive number since the factors are $1+O_H(p^{-2})$ outside finitely many primes. A fixed-dimensional upper sieve to $X^{1/6}$ gives $O_H(X/L^k)$ true tuples. Thus accepting all survivors gives $\sim S$ false positives. If $H$ is inadmissible, eventually there are no survivors or true tuples.

The nominal height $2Xb$ covers $\sim Xv/\pi$ positive zero entries counted with multiplicity. Conjugates can be reused. A narrower support reduces the list. A direct implementation costs $O(SXv)$ summands plus profile evaluations and zero acquisition. A segmented sieve can mark $k$ shifted intervals in $O(k(X\log\log y+\pi(y)))$ marking work after generating primes through $y$ for large $y$. These are different resources. Even ordinary sieving through $\sqrt{2X+\max H}$ would already give exact labels for large $X$. This result concerns resolution under a specified cutoff, with no computational speedup claimed.

[Reproduction script](../scripts/moving_sieve.py) · [Full output](moving-sieve-results.txt). Run `python -B scripts/moving_sieve.py` from the project root. The fixed bump is proportional to $\exp(-1/(1-(s/0.49)^2))$ on $|s|<0.49$. In each row below $H=\{0,2\}$, the threshold is 1.5 and no true pair was missed.

| $X$ | $b$ | $y$ (floored) | True | False after sieve | False after score | Score source |
|---:|---:|---:|---:|---:|---:|:---|
| 420 | $1/\sqrt L$ | 7 | 11 | 19 | 19 | zeros |
| 420 | 0.95 | 7 | 11 | 19 | 6 | zeros, wider stress test |
| 1024 | $1/\sqrt L$ | 364 | 26 | 0 | 0 | zeros, draft cutoff |
| 1024 | $1/\sqrt L$ | 7 | 26 | 47 | 47 | zeros |
| 524288 | $1/\sqrt L$ | 127 | 3785 | 5362 | 4452 | additive only |

**Finite-scale warning.** Every tested draft cutoff already exceeds $\sqrt{2X+2}$. Its perfect separation is entirely explained by the sieve. The lighter cutoffs expose substantial contamination by nearby primes. The $b=0.95$ runs exceed the draft bandwidth range. The arithmetic control at $2^{19}$ uses the prime and prime-power labels themselves. None of these runs establishes an asymptotic rate.

The spectral runs use the original 520 rounded positive ordinates with $\beta=1/2$ assumed and require at most 476 of them. Direct 96- and 192-node Gauss–Legendre evaluations differed by less than $1.5\times10^{-13}$ in normalized score. The maximum spectral versus truncated additive difference was approximately 0.0203122, with no decision changes in the tested spectral runs. Doubling the approximate additive radius from $128/b$ to $256/b$ while doubling quadrature order changed scores by less than $6.1\times10^{-8}$. These are numerical comparisons without certification of the ordinates or truncation.

The [independent checker](../scripts/check_moving_sieve.py) reproduced all 38 rows with a uniform frequency grid, FFT convolution for $g$, direct summation for the additive convolution and a least-divisor table for the labels. It also checked the conditional factors in (5) of the companion proof by exact enumeration modulo $1,2,6,30,210$. Run `python -B scripts/check_moving_sieve.py` against the saved output. Both codes read the same ordinate list.

## Context and scope

The two principal inputs are a smoothed explicit formula and a classical sieve for forbidden residues. [Sakhr, Bhaduri and van Zyl, pp. 5–7](https://arxiv.org/pdf/nlin/0212042#page=5) study numerical reconstruction of prime-power peaks with Gaussian smoothing. I found no direct statement of this moving-sieve threshold theorem in the sources checked. This was a targeted comparison. The [Bhargava–Burungale record](https://arxiv.org/abs/2611.16130) still lists v2, dated 19 November 2026. Neither its Diophantine construction nor any proposed GRH proof is an input here. The sieve is additional arithmetic information chosen by the classifier. The original local-solvability proposition supplies only a fixed modulus.
