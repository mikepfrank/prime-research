# The limiting spectrum of the reduced-residue Fourier matrices

Proposed result, 29 December 2026. See [audit 02](audit-02.md) for the filter model and [critical energy](critical-energy.md) for the behavior at zero.

## Statement

Put $\alpha=A/\pi>0$. Let $W$ range over squarefree moduli with $\delta=\varphi(W)/W\to0$, $d=\varphi(W)$, and let $m/d\to\alpha$. For $a$ running over the units modulo $W$, take

$$
 V_{ja}=d^{-1/2}e^{-2\pi ija/W},\qquad 0\le j<m.
$$

The empirical distribution of the $d$ eigenvalues of $V^*V$ converges weakly to a probability law $\mu_\alpha$ depending only on $\alpha$. **It is the same law as for $d$ independent uniform phases** in place of $a/W$. This is a statement about normalized spectral counts, without any assertion that the extreme eigenvalues agree. It also applies to the mixture in (1) of audit 02.

The uniform random matrix literature often divides entries by $\sqrt m$ and uses the reciprocal aspect ratio $d/m$. Thus multiply its Gram eigenvalues by $m/d$ here. See [Ryan–Debbah, §§II–III](https://arxiv.org/pdf/0802.3570#page=2) and [Tucci–Whiting, Theorem 1](https://arxiv.org/pdf/1010.0624#page=3) on the random model. The argument below proves the comparison and existence together, without needing identification by high spectral moments.

### Local expression for the law

On $[0,R)$ let $\Pi_R$ be a rate-one Poisson process, equivalently a Poisson($R$) number of independent uniform points. For these points form the positive matrix
$$
 H_R(x,y)=h_\alpha(x-y),\qquad
 h_\alpha(s)=\frac{\sin(\pi\alpha s)}{\pi s},\qquad h_\alpha(0)=\alpha .
$$
Positivity follows by integrating exponential outer products over $[-\alpha/2,\alpha/2]$ in frequency measured in cycles. For every bounded Lipschitz function $f$ and $R\ge2$,
$$
 \left|\int f\,d\mu_\alpha-\frac{1}{R}\mathbb E\,\mathrm{tr}\, f(H_R)\right|
 \ll_\alpha \operatorname{Lip}(f)\sqrt{\frac{1+\log R}{R}}. \tag{1}
$$
The normalization is by expected block size. Empty blocks have trace zero.

## Proof

Use a circle of circumference $n=d$ with points $x=\delta a$ or $x=nU_i$ for independent uniform $U_i\in[0,1)$. Denote the Gram matrix by $Q$. Let $\|s\|_n$ be circular distance to zero. The geometric sum gives
$$
 |Q(x,y)|\le\min\{m/n,\ 1/(2\|x-y\|_n)\}\quad(x\ne y).
$$
On an arc unwrapped into a line, conjugation by diagonal phases reduces the block to the real kernel
$$
 \frac{\sin(\pi m(x-y)/n)}{n\sin(\pi(x-y)/n)}
$$
with removable value $m/n$ at zero. For fixed bounded arcs this tends uniformly to $h_\alpha(x-y)$.

**Mean pair bound.** For $0<T\le n/2$ the average number of other points within circular distance $T$ is at most $2T$ in the arithmetic model and in expectation in the random model. To see this for units, the conditional probability that $a+j$ is a unit given $a$ a unit is
$$
 \delta\, C_W(j),\qquad
 C_W(j)=\prod_{p\mid W}\frac{1-\mathbf1_{p\nmid j}/(p-1)}{1-1/p}.
$$
Expand each factor into a nonnegative constant plus a nonnegative multiple of $\mathbf1_{p\mid j}$, also valid at 2. Thus $C_W(j)=\sum_{q\mid W}c_q\mathbf1_{q\mid j}$ with $c_q\ge0$, $\sum c_q/q=1$ by the complete mean. Therefore $\sum_{j=1}^{M}C_W(j)\le M$ even for short ranges. Use both signs and $M=\lfloor T/\delta\rfloor$. At the antipode this may overcount, which is harmless.

**Cut into blocks.** Fix $R\ge2$ and partition the circle into $\lfloor n/R\rfloor$ equal arcs of length $\ell_n\to R$ with a common random rotation. Let $Q_0$ erase entries between distinct arcs, retaining all principal blocks. A pair at distance $s$ is cut with probability at most $\min(1,s/\ell_n)$. Consequently
$$
 \frac1n\mathbb E\|Q-Q_0\|_F^2
 \ll_\alpha\frac{1+\log R}{R}. \tag{2}
$$
For $s\le1$ use bounded entries and the pair bound. Each doubling shell from $1$ to $R$ costs $O(1/R)$ by multiplying $O(s)$ neighbors, $O(s^{-2})$ squared size and $O(s/R)$ probability. Beyond $R$ sum $O(1/s)$ over doubling shells. Constants here apply once $n$ is sufficiently large with $m/n$ bounded. For Hermitian matrices the squared differences of the ordered eigenvalues sum to at most the squared Frobenius difference. Indeed the trace of the product is a sum of eigenvalue products with the doubly stochastic weights of squared eigenbasis overlaps, bounded by the same-order pairing by rearrangement. Cauchy–Schwarz now bounds the expected normalized trace difference by the right side of (1).

**A typical arc.** The block selected by a uniform origin has local counts converging to $\Pi_R$. For units apply (2) of [audit 02](audit-02.md) with empty $H$ to disjoint subintervals, conditioning on the fractional position within a lattice cell. The integer part is uniform modulo $W$. Endpoints moving by $o(1)$ in scaled coordinates change a count with probability $o(1)$ by the intensity-one rotation. In the independent model the multinomial factorial moments have the same limit. These facts give convergence of expected traces on a fixed arc. In detail, second moments of the block size are bounded by the pair bound or the factorial moments. Truncate at a large fixed count, replace locations by a sufficiently fine interval mesh and use continuity of the kernel and finite matrix eigenvalues. Then remove the truncation using $|\mathrm{tr}\, f|\le \|f\|_\infty\,\#\mathrm{points}$. Summing the expected block traces and dividing by $n$ gives the expression with $1/R$.

**Uniqueness.** All empirical laws have mean $m/n$, so the arithmetic laws and expected random laws are tight. Every subsequential limit satisfies (1), owing to (2). Two such limits agree on every bounded Lipschitz function by sending $R\to\infty$. This proves the assertion. For an almost sure random version, changing one phase changes the Gram matrix by rank at most two, hence the empirical distribution function at any fixed threshold by at most $2/n$ by interlacing. The bounded-differences inequality gives exponentially small deviation probabilities at fixed positive tolerance. Sum over $n$ and use a countable dense set of continuity points.

## What the limit gives for optimal filters

For $t>0$ set $J_\alpha(t)=\int t/(x+t)\,d\mu_\alpha(x)$. This is the limit of $J_W(\pi\alpha,t)$. The individual error and scaled energy in (1) of audit 02 converge by bounded continuity as well. Interlacing gives
$$
 0\le J_\alpha(t)-J_{\alpha'}(t)\le \alpha'-\alpha\qquad (\alpha'\ge\alpha).
$$
At each $W$ the same bound holds for the linearly mixed values.

Let $E_{W,\alpha}(B)$ be the infimal normalized error at scaled energy at most $B$, and $B>0$. Then
$$
 E_{W,\alpha}(B)\ \longrightarrow\
 E_\alpha(B)=\sup_{t>0}\{J_\alpha(t)-tB\}. \tag{3}
$$
For each $W$ the exact dual identity follows by choosing $t$ so $B_t=B$ when possible, or taking $t\downarrow0$ if the minimum-error solution fits the budget. Smooth approximations can be rescaled slightly to respect the constraint since $B>0$. For the limit first note that
$$
 \mu_\alpha(\{0\})=\lim_{t\downarrow0}J_\alpha(t)=(1-\alpha)_+ . \tag{4}
$$
Indeed rank gives the lower bound, and the uniform approximation proof of audit 02 gives $J_W\le(1-\alpha)_++\epsilon+t C(\alpha,\epsilon)$ for every $W$. Now extend the increasing functions of $t$ to $t=0$ by the common floor. Convergence is uniform on compact intervals by monotonicity and continuity of the limit, as seen by bracketing on a finite grid. Since $J_W\le1$, it suffices to optimize on $[0,1/B]$. This proves (3).

[Tucci and Whiting, §6, p. 29](https://arxiv.org/pdf/1202.3184#page=29) ask whether the square uniform-phase law has an atom at zero. Formula (4) answers that question in the negative if the argument here stands. Their paper also discusses the behavior of the least eigenvalue. Its decay alone would not determine (4). I have not established whether the zero-atom question has since been settled elsewhere.

The [critical-width proof](critical-energy.md) quantifies how rapidly the limiting spectral mass near zero vanishes. None of (1)–(4) interchanges the arithmetic input limit $X\to\infty$ with growth of a sieve modulus.
