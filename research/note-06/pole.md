# A test using ordinary integer scores and zeta zeros

[Transfer theorem](cover.md) · [Finite experiments](pole-check.txt) · [Script](../../scripts/check_pole_spectrum.py) · [Related height rates](rates.md)

The problem with a sum indexed by the primes is that it can be supplied with the very list one wishes to study. Here is a version that accepts **any** list of scores on ordinary integers and uses a single linear combination of zeta zeros. Its purpose is to state a criterion for a rational definition, with costs exposed. The method uses many zeros and makes no speedup claim.

## 1. The criterion, including the order of the quantifiers

Let $F(x,y)=0$ be one fixed polynomial system over $\mathbb Q$ with $S_F\subseteq\mathbb Z$. This means that no noninteger rational input has a solution of any height. No agreement with primality is assumed. Use the common height $h_F$ of [the covering argument](cover.md). For integers $X\to\infty$ put

$$
 T=\log X,\quad \sigma=1+1/T,\quad I_X=[\sqrt X,X],\quad
 B_X=\lfloor\exp(C T^A)\rfloor,\qquad A\ge1,\quad C>0 .
$$

At ordinary integers $m$ in $I_X$ form scores $s_m$ by either convention below, and put them equal to zero off that interval.

* **Hard cutoff.** Use $\mathbf1_{\{h_F(m)\le B_X\}}$. This is a finite operation, for example by [the projective test](lifting.md) with $n$ chosen to satisfy its two strict size inequalities uniformly. At fixed equations and $\ell$ a sufficiently large constant times $T^A$ digits suffices.
* **Soft cutoff.** Use $1/(1+(h_F(m)/B_X)^2)$, zero on an empty fiber. To make this a finite test, set it to zero when the minimum exceeds $B_X T$. This changes the eventual statistic by $o(1)$.

Define $\mathcal Z_X(s)$ by the **zero-only** expression (4) below. The following two statements are equivalent for each fixed $A\ge1$.

1. There is a rational definition of $\mathbb Z$ with $\log(2h(n))=O((\log(2+|n|))^A)$ on the integers.
2. There are $F,C$ as above for which $\liminf_{X\to\infty}\mathcal Z_X(s)>0$.

Either convention gives the equivalence. In fact the supremum over such $F,C$ of the lower limits is either zero or $e^{-1/2}-e^{-1}$. No conjecture on the locations of the zeros is assumed. The proof is independent of the flag model and the recent Diophantine preprints.

This is an existence criterion. It does not produce the required $F$, prove soundness on noninteger inputs, or certify a limit from finite data.

## 2. Why a positive share suffices

We will show that uniformly in all $0\le s_m\le1$,

$$
 \mathcal Z_X(s)=
 \frac1T\sum_{\sqrt X\le p\le X}\frac{\log p}{p^{1+1/T}}s_p+o(1),
 \tag{1}
$$

where $p$ runs over positive primes. This prime sum occurs in the **proof**. It is not used in the definition (4). The choice of $\sigma$ is tied to the pole of zeta. The total mass $-\zeta'(\sigma)/\zeta(\sigma)$ is asymptotic to $T$. On the displayed interval the prime number theorem and partial summation give

$$
 \frac1T\sum_{\sqrt X\le p\le X}\frac{\log p}{p^{1+1/T}}
 =\int_{1/2}^1 e^{-u}\,du+o(1)=e^{-1/2}-e^{-1}+o(1).
 \tag{2}
$$

Indeed the integrand comes from $x^{-1-1/T}\,dx/T$ with $u=\log x/T$. The prime number theorem error is uniform beyond $\sqrt X$. One could include all the higher powers of each prime as in [Note 04](../note-04/rational-spectrum.md) at a cost $O(1/T)$, since $\sum_{p,k\ge2}\log p/p^k$ with $p$ prime and $k\ge2$ converges. Below we correct the higher powers exactly even at finite $X$.

Suppose first that statement 1 holds. Use that system as $F$ and take $C$ a little larger than its growth constant. Then uniformly on the primes in $I_X$ the hard scores equal 1 eventually and the soft scores tend to 1. Equations (1) and (2) give the maximal limit.

Conversely suppose statement 2 holds. With the soft scores, choose a large fixed $K$ so that inputs with $h_F(p)>K B_X$ contribute less than half the positive lower bound, by (2). In the hard case take $K=1$. In both cases the unnormalized weight of primes with $h_F(p)\le K B_X$ is $\gg T$. Partition $I_X$ into $O(T)$ dyadic pieces, with a possibly truncated end piece. At least one piece with upper endpoint $Y$ has such weight $\gg1$. All its primes are between $Y/2$ and $Y$, with individual weights $O((\log Y)/Y)$. Thus $\gg Y/\log Y$ primes through $Y$ have the required witnesses. Their logarithmic budget is $O((\log Y)^A)$ since $Y\ge\sqrt X$.

To cover any sufficiently large integer $n$ in absolute value, use $X=|n|^2$. The good piece gives a scale $Y$ between $|n|$ and $|n|^2$. Round its upper endpoint up if needed. Apply the [bounded-sum proof](cover.md) at $Y$. Its number of copies of the original system is constant, and the resulting logarithmic height is $O((\log(2+|n|))^A)$. This proves statement 1. Equation (2) bounds every lower limit from above, proving the dichotomy.

## 3. The finite spectral expression

For any real weights $v_m$ on the integers $2\le m\le X$, define

$$
 b_a=\sum_{j\ge1:\ a^j\le X}\mu(j)v_{a^j}.
$$

Here $\mu$ is the Möbius function on the small **exponents**. It can be evaluated using just $\mu(1)=1$ and $\sum_{j\mid n}\mu(j)=0$ for $n>1$. Then

$$
 \sum_{a=2}^{X}\Lambda(a)b_a=\sum_{p\le X}\log p\,v_p.
 \tag{3}
$$

Indeed for $p^k$ the left coefficient is $\log p\sum_{j\mid k}\mu(j)$. In the criterion set $v_m=m^{-\sigma}s_m$. Then $|b_a|\le 1/(a-1)$. To **count** accepted primes without weights instead use $v_m=s_m/\log m$ and keep all the finite terms below.

Set $H=X+1$, $k=\max(4,\lceil2\log X\rceil)$, $Y_0=4Hk$. Let $\psi_k$ be the probability density of the sum of $k$ independent variables uniform on $[-1/k,1/k]$. It is supported on $[-1,1]$, symmetric and maximal at zero, so $\psi_k(0)\ge1/2$. Unimodality follows inductively by integrating a symmetric decreasing density on a sliding interval. Put

$$
 F_X(s)=\frac1{H\psi_k(0)}
 \left(\frac{\sinh(s/(Hk))}{s/(Hk)}\right)^k
 \sum_{a=2}^X b_a a^s,\qquad
 \boxed{\mathcal Z_X(s_\bullet)=-\frac1T
 \Re\sum_{|\Im\rho|\le Y_0} F_X(\rho).}
 \tag{4}
$$

The quotient has value 1 at zero. The sum includes both conjugates of every nontrivial zeta zero, with multiplicities. The score vector $s_\bullet$ and the complex argument of $F_X$ play different roles.

In logarithmic coordinates define

$$
 f(u)=\sum_{a=2}^X b_a\frac{\psi_k(H(u-\log a))}{\psi_k(0)} .
$$

Each translated bump equals one at its center before weighting and vanishes at every other integer logarithm. Indeed $\log(1+1/X)>1/(X+1)$. Overlap elsewhere causes no problem. The support stays strictly above zero and $F_X(s)=\int f(u)e^{su}\,du$. The [smoothed explicit formula](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/) in the normalization of [Note 03, equation (1)](../note-03/sequential.md) gives

$$
 \sum_{p\le X}\log p\,v_p=F_X(1)-\sum_\rho F_X(\rho)-\sum_{j\ge1} F_X(-2j).
 \tag{5}
$$

The compactly supported splines have more than the regularity required by the mollification argument there.

## 4. Why only the nontrivial zeros survive in (1)

Write $W=1/(H\psi_k(0))$ and $R_a=e^{1/H}/a$. The bounds below also hold for the counting weights. Direct integration gives

$$
 |F_X(1)|\le W e^{1/H}\sum_a a|b_a|,\qquad
 \sum_{j>J}|F_X(-2j)|\le W\sum_a |b_a|\frac{R_a^{2J+2}}{1-R_a^2}.
$$

For the pole weights these are $O(1)$ and $O(1/H)$ respectively even with $J=0$.

Let $S_Y$ be an upper bound for $\sum_{|\Im\rho|>Y}|\Im\rho|^{-2}$. As shown by [Note 03's Hadamard estimate](../note-03/sequential.md), one may take $(1+Y^{-2})(2+\gamma_{\rm E}-\log(4\pi))$, or subtract the contributions of known zeros inside the final parenthesis. Since $|\sinh(x+iy)|\le e^{|x|}$, we have for any $Y>0$

$$
 \sum_{|\Im\rho|>Y}|F_X(\rho)|\le
 W e^{1/H}\left(\sum_a a|b_a|\right)Y^2
 \left(\frac{Hk}{Y}\right)^k S_Y .
 \tag{6}
$$

For the pole weights at $Y=Y_0$ this is $O(X^2 k^2 4^{-k})=o(1)$ since $2\log 4>2$. Divide (5) by $T$ to obtain (1). The omitted pole term before division is bounded, and can matter at small $X$. The finite experiment **includes** it.

The zero height is $O(X\log X)$. This method uses $O(X(\log X)^2)$ zeros by the [Riemann–von Mangoldt count](https://dlmf.nist.gov/25.10). For the asymptotic test even the crude $O(Y_0^2)$ count from the Hadamard sum suffices. If a complete multiset is supplied, individual absolute coordinate errors $O(X^{-3})$ suffice for the pole statistic. Indeed after clipping real parts to $[0,1]$ we have $|F_X'(s)|\ll\log X$ throughout that strip by integrating $|u f(u)|e^u$. Multiply by the crude count and the input errors. This estimate concerns perturbations of the zeros only. Finding them, obtaining a sound $F$, computing its scores, and controlling arithmetic precision are separate expenses.

## 5. A finite control, with interval arithmetic

[Reproduction](../../scripts/check_pole_spectrum.py) · [Enclosures](pole-check.txt). Use $X=64$, $I_X=[8,64]$, $H=65$, $k=10$ (rounded up a little further), $Y=2600$ and 12 trivial terms. Arb checks the count of 2,080 positive ordinates and their disjoint critical-line enclosures in this finite range. Equation (6) bounds omitted zeros without any critical-line assumption. The script uses (5), includes the pole and trivial terms, and only then compares to independent trial division. Its integer scores are controls. None is claimed to be an honest integer definition over $\mathbb Q$.

| Ordinary input rule | Unique prime count in enclosure |
| --- | ---: |
| All inputs | 14 |
| A square modulo $3^8$ | 6 |
| An integer square | 0 |
| One more than an integer square | 2 |
| $my=1$ with a witness of height at most 20 | 4 |

For the integer squares the **uncorrected** pole statistic using $\Lambda$ directly (with $b_a=v_a$) lies near 0.0345 because of prime powers. The corrected enclosure has center zero to the displayed precision and radius below 0.000033. The count enclosure contains exactly the integer 0.

The more efficient [sequential recovery construction](../note-03/README.md) has a different goal and a different precision budget. Here the same supplied zeros are used for all masks in one direct linear calculation. The sharp-cutoff criterion in §1 could equally be evaluated by a sieve if the arithmetic data are available. Its content is the connection between a positive limiting spectral share and a short **integer** definition.

## 6. One interval calculation covers every subset

[Exporter and verifier](../../scripts/export_witness_counts.py) · [Integer endpoints](cells.json) · [Transcript](subset-check.txt)

For each $a=2,\ldots,64$ let $L_a$ be the enclosure obtained by setting just the coefficient $b_a$ to one in (5). This encloses $\Lambda(a)$. Apply (3) one output coordinate at a time. For $8\le m\le64$ form

$$
 C_m=\sum_{a^j=m}\mu(j)L_a,\qquad
 D_m=C_m/\log m,\qquad W_m=m^{-\sigma}/T.
$$

The three stored intervals for $m$ enclose $D_m$, $W_m C_m$ and $W_m L_m$, respectively. The first contains the indicator of primality. The other two compare the corrected and uncorrected pole statistics. Each pair of integer endpoints is rounded outwards at scale $10^{12}$. Adding separately evaluated intervals can be less sharp than combining weights first as in §5. No independence assumption on their errors is needed.

Across all 57 rows the widths of the first intervals sum to **0.046559461951**. The corresponding sum over any subset has width at most this much. Its enclosure contains an integer by (3) and (5), so it contains precisely one. This proves uniqueness for every one of the $2^{57}$ choices without iterating over those choices. The 14 primes in the whole interval and the labels on all singletons agree with trial division, performed after the spectral calculation.

To reproduce this certificate, the exporter recomputes the zeros, the finite terms and the error bounds before comparing with the stored endpoints. It also checks that the sum of absolute values in any endpoint column is below $2^{52}$. Thus the browser can add the scaled endpoints, and even the sum of the two count endpoints, exactly as binary64 integers. Its displayed intervals are widened to five decimal places. The offline page contains enough information to recover the entire small table. It neither estimates any zero afresh nor provides evidence for a positive limiting share of an unknown rational definition.
