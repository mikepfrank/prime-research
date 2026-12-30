# What changes when the field grows?

Conditional deductions, 30 December 2026. The field, its ramification and the excluded primes may change with the search window. We derive a uniform precision bound for [the product of class measures](fixed-fields.md) and a cost for [the adaptive quadratic construction](quadratic.md). Neither deduction proves the required uniform estimate.

## 1. The specific input from the adjacent directories

A fixed-field asymptotic cannot by itself justify this step. We take as hypotheses the following two precise statements from [constantterm/gln](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties) at commit `9924a35`, interpreted with its arithmetic Frobenius.

* The [quarter-window upper bound](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Comparison/Chebotarev/Defs.lean#L6-L19) is `ModelBaseHypothesis.WindowBounds`. Its [proof path](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Comparison/Chebotarev/IntervalBounds.lean#L6-L11) invokes `GaussianFoundations.Fourth.main` and [windowBounds_of](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Comparison/Chebotarev/NumberFieldBound.lean#L43-L61). It supplies a finite quotient with the specified kernel and weights of total one, supported on the Frobenius class and constant on conjugates outside the bad set.
* The [prime interval sum](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Galois/PrimeIntervalSum.lean#L19-L28) is `sum_pWeight`. It supplies a two-sided bound for the total mass, allowing omitted primes. The [weight](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Primes.lean#L6-L12) is $\log p/p$.

The library combines them in [chebotarev_of](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Comparison/Chebotarev/StepanovComplement.lean#L72-L110), installed via [Comparison/Chebotarev](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Comparison/Chebotarev.lean#L1-L8) for the [Shtukas/Galois interface](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Galois/Defs.lean#L25-L30). We keep the earlier exponent in the special case of normal kernels. This deduction uses neither the full Langlands correspondence nor a claim about the status of the rest of the corpus.

Let $G$ be a Galois quotient of order $d$, $S$ an exceptional set of primes containing ramification, and put

$$
 B=1+\log d+\sum_{p\in S}\log p,\qquad
 W_A(y)=\sum_{\substack{y\le p\le\sqrt e\,y,\ p\notin S\\ C_p\subseteq A}}\frac{\log p}{p}
$$

for a conjugacy-invariant subset $A$ of $G$. The two inputs imply, with an absolute constant,

$$
 \left|W_A(y)-\frac{|A|}{2d}\right|
 \ \ll\ B d^{2/5} y^{-1/5},\qquad y\ge2 .
 \tag{1}
$$

**Proof.** Use the open normal kernel of the quotient. The surjection in `WindowBounds` has the same kernel, so the quotient can be identified with $G$. For $A$ a union of classes its sum of the supplied weights at $p$ is exactly the required indicator. Take the auxiliary set called $H$ in `Upper` to be $\{1\}$, the height parameter $L$ to be a sufficiently large constant times $B$ and $\eta=(d^2/y)^{1/5}$ for the parameter called $\delta$ there. When $\eta\le1/4$, its size condition $d^{-2}\eta^5\exp u\ge1$ holds at both $u=\log y$ and $u=\log y+1/4$. Cut the half-unit logarithmic window into two disjoint pieces, assigning the common endpoint once. The bound allows arbitrary subsets of the good primes in each piece. The upper estimate is $|A|/(2d)+60 L\eta$.

For the lower estimate apply this to the complement and subtract from the total. The total differs from $1/2$ by at most $C y^{-1/5}+(\sum_{p\in S}\log p)/y$ by `sum_pWeight`. When $\eta>1/4$, bound the total from above with no excluded primes and enlarge the constant. This proves (1).

## 2. How many composites must still pass?

At each $x$ let a single field and set $S$ be used for all integers in the window. Restrict to squarefree inputs with no factors in $S$, and let $\rho=|Z(G)|/d$. Under (1), any rule based on the distribution (1) in the [fixed-field note](fixed-fields.md) satisfies

$$
 \mathrm{precision}\ \ll\
 \min\left(1,\left(\frac{\log(2dB)}{\log x}\right)^\rho\right)
 \tag{2}
$$

with an absolute implicit constant, even if the rule changes with the window. Any additional local tests as in that note may be included on their common domain by enlarging $S$.

**Proof.** Choose an absolute constant $K_0$ large enough and put $Y_0=K_0 B^5 d^7$. For $y\ge Y_0$ the error in (1) is at most $1/(4d)$. Thus every class $C$ has between constant multiples of $(|C|/d)y/\log y$ primes in that window. This follows since each weight is between constant multiples of $\log y/y$. Also $\log Y_0\asymp\log(2dB)$.

Take $T=x^{1/32}$. We may assume $T\ge Y_0$ since otherwise the assertion follows after enlarging the absolute constant. Use the *same* field and excluded set on all the smaller windows here. Write $\mathcal Q$ for primes in $[Y_0,T]$ outside $S$ whose Frobenius is central. Then

$$
 \sum_{q\in\mathcal Q} \frac1q
 \ \ge\ \rho\log\frac{\log T}{\log Y_0}-O(1).
 \tag{3}
$$

Indeed sum (1) over whole consecutive log intervals of length $1/2$, dividing each lower estimate by the upper log endpoint. The main sum is the right-endpoint sum for $\rho\int du/u$. The errors are bounded by a constant times $\sum_{j\ge0}Bd^{2/5}Y_0^{-1/5}e^{-j/10}$, which is bounded absolutely. Double-counted endpoints cost at most a geometric sum of reciprocals, and the final incomplete interval costs $O(1)$.

Form all squarefree products $a$ of primes in $\mathcal Q$, including 1, with weights $1/a$. Their total weight is $\prod(1+1/q)\gg(\log T/\log Y_0)^\rho$ by (3). Under the normalized weights the expectation of $\log a$ is

$$
 \sum_{q\in\mathcal Q}\frac{\log q}{q+1}
 \le\sum_{p\le T}\frac{\log p}{p}
 \le \log T+O(1).
$$

For the last inequality, sum `sum_pWeight` with no exclusions over consecutive half-unit log intervals. Markov's inequality leaves at least half the weight on $a\le x^{1/3}$ for large $x$. Bounded $x$ is absorbed into the constant.

For each retained $a$ let $z_a$ be the product of its central elements. For any accepted prime class $C$, use primes $p$ in $[x/a,\sqrt e\,x/a]$ of class $z_a^{-1}C$, a conjugacy class of equal size. All $ap$ have signature $u_C$. There are at least a constant times $(|C|/d)x/(a\log x)$ such $p$. The large prime is unique since $p\ge x^{2/3}$, so these counts are disjoint as $a$ varies. Only $a=1$ yields primes. Comparing with the upper bound for prime counts and summing over accepted classes gives (2).

**Example.** At the repository's centers $x_n=\exp((\log n)^2)$, if $d$ and $B$ are at most fixed powers of $n$ and $\rho\ge\rho_0>0$, (2) is $O((\log n)^{-\rho_0})$. For abelian quotients $\rho=1$. More generally the right side tends to zero when $\rho\log(\log x/\log(2dB))\to+\infty$. The bound can become silent for groups with small centers. The polynomial bound on $d$ in the example is a separate assumption for this comparison. It does not follow just from the index of the open subgroup in `GalRep`.

## 3. The price of a list-dependent quadratic field

Take a nontrivial quadratic field unramified on $I_x$ and $x>3$. In this paragraph choose $S$ to be precisely the ramified primes together with 2 and 3, with no exclusions from the window. Formula (1) for the two classes gives

$$
 \left|\sum_{p\in I_x}w_p\chi(p)\right|\ll Bx^{-1/5}.
$$

For large $x$ the total mass tends to $1/2$. Thus a sign pattern with normalized bias $|r_+-r_-|\ge b>0$ forces

$$
 1+\log|\operatorname{disc} L|\gg b\,x^{1/5}.
 \tag{4}
$$

Indeed the product of the ramified primes divides the absolute discriminant. This argument charges genuine ramification, independently of surplus square factors in a representative $D$. If the raw Jacobi character is used, it must have no zero at a prime in the window, as ensured in [the construction](quadratic.md). On the window its signs then equal those of the underlying field.

At $x_n$, a fixed bias therefore requires a sum of log ramified primes growing faster than every fixed power of $n$. Taking the limiting scale $U=n$, this violates [Small.ramified](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean#L102-L112). Finite tests with two coordinates can distinguish a strongly unbalanced pattern while lying outside this uniform hypothesis. This is consistent with [the loss of the diagonal in the limiting metric](flags.md).

### Even two nearly balanced height thresholds can conflict

Take two candidate sets on the primes of the same window, with indicators $h_1\le h_2$. This holds in particular for two increasing bounds on rational witness height. Normalize $\log p/p$ to a probability. Let $\alpha=\Pr(h_1<h_2)$, and try to represent each indicator by $g_i=\mathbf1_{\chi_i=-1}$ for a quadratic field unramified on the window. Write $e_i=\Pr(g_i\ne h_i)$, and let $B$ use the union of ramified sets, 2 and 3, and the degree of the compositum. If the two nontrivial fields agree, then $e_1+e_2\ge\alpha$. If they are distinct, their compositum has group $C_2\times C_2$. The class $(-1,+1)$ has probability $1/4+O(Bx^{-1/5})$ by (1), and every prime there must have at least one incorrect prediction. Consequently

$$
 e_1+e_2\ \ge\ \min\{\alpha,\ 1/4-O(Bx^{-1/5})\}.
 \tag{5}
$$

In particular, if $B=o(x^{1/5})$ then two different exactly nested patterns cannot both be realized by these single signs for all sufficiently large windows. Even changing the answer on a single prime would require a different field, which forces the forbidden class to appear. This concerns two *single-sign* descriptions. A Boolean combination of several signs can encode nesting.

## 4. How many bits suffice in principle?

For comparison, take $N$ distinct odd primes $p_i$ and put $B_0=2+\sum_i\log p_i$. We ask for a positive prime $q$ outside $\{2,p_1,\ldots,p_N\}$ with prescribed signs $(q/p_i)=b_i$. This **existence** question knows which primes are being labeled. It is different from constructing a test from the candidates alone.

For every nonempty $J\subseteq\{1,\ldots,N\}$ the product $\prod_{i\in J}(q/p_i)$ is a nontrivial quadratic character. Indeed by [quadratic reciprocity](https://dlmf.nist.gov/27.9.E3) it equals $(D_J/q)$ with $D_J=\prod_{i\in J}(-1)^{(p_i-1)/2}p_i$ squarefree and nontrivial. Use (1) in this *quadratic* quotient with the same excluded set for every $J$. In $[Y,\sqrt e\,Y]$ each such signed sum has magnitude $O(B_0Y^{-1/5})$. The total mass $M_Y$ is $1/2+O(B_0Y^{-1/5})$.

Write $d_0=2^N$. Expanding $d_0^{-1}\prod_i(1+b_i(q/p_i))$ shows that the weight of each desired pattern is

$$
 M_Y/d_0 + O(B_0Y^{-1/5}).
$$

Thus $Y$ a sufficiently large absolute constant times $(B_0 d_0)^5$ suffices simultaneously for all patterns. The primes $q$ are positive nonsquares with a description of at most

$$
 5N+5\log_2 B_0+O(1)\quad\text{bits}.
 \tag{6}
$$

For a typical pattern, orthogonality gives a better estimate. With $M_Y\ge1/4$, the normalized pattern law $\nu$ has all nonconstant Walsh coefficients bounded by $O(B_0Y^{-1/5})$. Expanding the square and summing over signs gives $\sum_b(\nu(b)-1/d_0)^2\ll B_0^2Y^{-2/5}$. Every empty cell contributes $1/d_0^2$, so the fraction of missing patterns is $O(d_0B_0^2Y^{-2/5})$. For $0<\epsilon<1$, all but an $\epsilon$ fraction therefore occur with descriptions of at most

$$
 \tfrac52 N+5\log_2 B_0+\tfrac52\log_2(1/\epsilon)+O(1)\quad\text{bits}.
$$

An encoding of all $2^N$ patterns by one positive integer requires at least $N$ bits in the worst case by counting. These inequalities show linear size up to constant factors for the primes in a large fixed-ratio interval, conditional on (1). The constants in (6) reflect the particular estimate used. No optimality or effective search time is claimed. The elementary construction from candidates in (2) of the [quadratic note](quadratic.md) still serves a different computational purpose.
