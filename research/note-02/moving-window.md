# A moving sieve at the local sampling width

Candidate theorem, 29 December 2026. This combines the explicit formula of [audit 01](../audit-01.md) with the conditional moments and product construction of [audit 02](../audit-02.md). All estimates here vary the sieve with $X$. The proof uses no distribution theorem for prime tuples.

## Result and change of model

Fix an admissible set $H$ of $k\ge1$ distinct integer shifts containing 0. Write
$$
 L=\log X,\qquad u=u(X)\to\infty,\qquad u\le L^{1/(64k)},\qquad
 y=X^{1/u},\qquad \delta=\prod_{p\le y}(1-1/p).
$$
An integer is rough if it has no prime divisor $\le y$. The rule uses the roughness mask throughout $[X-L^2,2X+L^2]$ and flags powers $p^a$ for $p\le y$, $a\ge2$ in that interval. It uses nontrivial zeta zeros with their actual real parts and multiplicities. Its profile depends on the nearby mask.

**Claim.** For all sufficiently large $X$, the rule below accepts all true tuples with $X<n\le2X$ and has at most
$$
 O_H\!\left(\frac{X}{L^k u^k}\right)
$$
false positives. In fact all decisions outside an explicitly designated set of this size are correct. The bandwidth at $n$ is at most $(\pi+u^{-k})\delta$, so the common zero height is at most $2X(\pi+u^{-k})\delta$. This covers $(e^{-\gamma_{\rm E}}+o(1))Xu$ positive entries counted with multiplicity by Mertens and Riemann–von Mangoldt. The scaled energy of each profile is at most $\exp(O_H(u^{26k}\log(2u)))=X^{o(1)}$. This last bound permits large weights.

The mask extends beyond the targets, and the kernel can have either sign. This is a different classifier from the fixed nonnegative bump of §1 of [the draft](../next-results.md). At the same bandwidth $b=(\pi+u^{-k})\delta$, that rule for $H=\{0\}$ has asymptotically $|\{t:B(t)>1/2\}| X/(\pi L)$ false positives by [the first extension, (4)](../audit-01-extension.md). The present claim has no optimality assertion for adaptive rules.

## The rule

Set
$$
 D=u^{2k},\quad r=D^{-1},\quad R=\lceil u^{32k}\rceil,\quad J_0=\lfloor L^2\rfloor,\quad \eta=u^{-k}.
$$
Here $R/\delta<J_0$ eventually since $\delta\asymp u/L$ and $R\ll L^{1/2}$. Discard $n$ if any $n+h$ fails the sieve. For survivors, mark the following cases as **exceptional** and accept them without claiming an exact label.

1. A flagged power occurs within $J_0$ of $n$.
2. Form $\Lambda_n=\{\delta j:|j|\le J_0,\ j\notin H,\ n+j\text{ rough}\}$. There is a point within distance $r$ of zero, or for some $0<T\le R$ on either side the count $N_\pm(T)$ of points with $0<\pm\delta j\le T$ fails
$$
 |N_\pm(T)-T|\le D(1+T^{3/4}). \tag{1}
$$
This check is finite. Test both sides of each jump and the endpoint.

For the other survivors define $\Lambda_n^0=\Lambda_n\cap[-R,R]$. Complete it beyond that interval by the integers of absolute value greater than $R$. Its symmetric canonical product is explicitly
$$
 P_n(z)=\operatorname{sinc}(\pi z)
 \frac{\prod_{\lambda\in\Lambda_n^0}(1-z/\lambda)}
      {\prod_{j=1}^R(1-z^2/j^2)},\qquad \operatorname{sinc} w=\frac{\sin w}{w},
$$
with removable singularities filled in. Set
$$
 a_l=\frac{\eta l^{-8/7}}{2\sum_{j\ge1}j^{-8/7}},\quad
 J_n(z)=P_n(z)\prod_{l\ge1}\operatorname{sinc}(a_l z),\quad
 K_n(t)=J_n(\delta t),\quad
 g_n(s)=\int_{\mathbb R}K_n(t)e^{its}\,dt.
$$

**Third exception.** Mark the center exceptional also if $\sum_{\lambda\in\Lambda_n,\ |\lambda|>R}|J_n(\lambda)|>1/16$.

At every remaining survivor accept precisely when
$$
 \frac{g_n(0)-\sum_\rho n^{\rho-1}g_n(\Im\rho/n)}{\log n}>k-\tfrac14 .
$$
The score is real by conjugation. This is an analytic rule with exact data. Fast finite-precision construction of the profiles is a separate question.

## 1. How often can the mask be bad?

Let $S_H$ be the number of survivors and take a uniformly random survivor. Then $S_H\asymp_H X\delta^k$. The distribution of a small number of additional rough shifts can be controlled over the **actual input interval** even if the primorial is much larger than $X$.

For any set $F$ of at most $k+2$ shifts in $[-J_0,J_0]$, apply the fundamental lemma with level $X^{1/3}$ and cutoff $\lfloor y\rfloor+1/2$ as in [audit 01, step 3](../audit-01.md). The count for $F$ is
$$
 X\prod_{p\le y}(1-\nu_p(F)/p)\,(1+O_k(e^{-u/4}))
 +O_k(X^{1/3}(1+L)^{k+1}).
$$
A full obstruction has count zero. The exponential uses $\log(X^{1/3})/\log(\lfloor y\rfloor+1/2)\sim u/3$. Since $H$ is admissible, its product is comparable to $\delta^k$. Dividing by the estimate for $H$ gives the conditional CRT probability times $1+O_H(e^{-u/4})$ plus $O_H(X^{-1/2})$ for one or two distinct added shifts. This additive error remains negligible after summing over $O(L^4)$ pairs.

In particular for $1\le T\le R$, applying (2) of audit 02 with $\ell=1,2$ gives
$$
 \mathbb E |N_\pm(T)-T|^2
 \ll_H 1+T^{1+1/8}+e^{-u/4}(1+T)^2.
$$
The last term is bounded uniformly since $R$ is polynomial in $u$. On each dyadic $[S,2S]$ place $O(S^{1/4})$ grid points with spacing at most $S^{3/4}$, including the final truncated endpoint. A Chebyshev bound at threshold $(D/4)S^{3/4}$, followed by monotonicity, costs $O_H(D^{-2}S^{-1/8})$. Summing and controlling $T<1$ by $N_\pm(1)$ gives probability $O_H(D^{-2})$ of failure of (1). The first moment gives probability $O_H(r)$ of the short gap, and also
$$
 \mathbb E N_\pm(T)\ll_H T\quad(T\ge1)
$$
up to the end of the mask and thereafter by saturation. Thus far the exceptional fraction is $O_H(u^{-2k})$ apart from the flagged powers.

## 2. Uniform bounds on the changing profiles

The completion by integers preserves the discrepancy bound with $2D$ at all larger radii. In the proof of [audit 02, §3](../audit-02.md), keeping track of the constants gives, with $s=|z|$,
$$
 \log |P_n(z)|\le\pi|\Im z|+
 C D\left(\log(2/r)+(1+s)^{3/4}\log(2+s)\right).
 \tag{2}
$$
Indeed at height at least one the integral from 0 to $r$ is bounded using the exact empty interval, and that from $r$ to 1 costs $O(D\log(2/r))$. The three remaining regions carry one factor $D$ each. At smaller heights compare the finite products at height one. The multiplier contributes at most
$$
 (\eta/2)|\Im z|-c(\eta s)^{7/8}+O(1)
$$
to the log, by counting sinc factors whose arguments have modulus at least 2. For $s\ge R$ the negative term dominates the error in (2), uniformly for large $X$. At $R$ its magnitude is of order $u^{217k/8}$ while the positive error is $O_H(u^{26k}\log(2u))$, and $s^{1/8}/\log(2+s)$ increases for large $s$. Consequently
$$
 |J_n(s)|\le e^{-c'(\eta |s|)^{7/8}}\quad (s\in\mathbb R,\ |s|\ge R).
 \tag{3}
$$
On the inner interval the bound is $\exp(O_H(u^{26k}\log(2u)))$. The entire-function bound gives a smooth transform supported in $[-\pi-\eta/2,\pi+\eta/2]$ for $J_n$ by the same contour shift as before. Scaling gives the stated bandwidth for $K_n$. Plancherel gives $\delta(2\pi)^{-1}\int |g_n|^2=\|J_n\|_2^2$ and the claimed energy bound.

The third exceptional condition has probability $o_H(u^{-2k})$. On nonexceptional masks from steps 1–2 majorize its sum by (3) before taking expectations. The first-moment bound gives
$$
 \ll_H\sum_{j\ge0} 2^jR\,\exp[-c'(\eta\, 2^j R)^{7/8}]=o_H(u^{-2k})
$$
for the expected majorant. Apply Markov's inequality. There are at most $O(\sqrt X L^3)$ centers near any proper power by the union bound of audit 01, even before limiting the base prime. In total the exceptional count is
$$
 O_H\big(S_H u^{-2k}+\sqrt X L^3\big)=O_H(X/(L^k u^k)).
$$

## 3. Exact decisions off the exceptions

The global energy estimate alone is too large to ensure $J_n(\delta h)\to1$ by a crude derivative bound. Instead, dyadic summation of (1) gives
$$
 \sum_{\lambda\in\Lambda_n^0}\frac1{|\lambda|}
 \ll D/r+D+\log(2R).
$$
Use $D/r$ on the inner unit interval and integrate $T+O(D(1+T^{3/4}))$ against $T^{-2}$ beyond one. Since $\delta\ll u/L$, $\delta(D/r+D+\log(2R))\ll_H u^{4k+1}/L=o(1)$. At $z=\delta h$ each finite factor is positive eventually and the absolute log sum is $o(1)$. The paired exterior factors and sinc multiplier cost $O_H(\delta^2)$ there since the squared reciprocal and squared bandwidth sums are bounded. This proves $J_n(\delta h)=1+o_H(1)$ uniformly.

For clarity, the fixed-profile error term of the original paper cannot simply be used with $g_n$. For each fixed integer $j\ge0$ the estimates above give
$$
 \int (1+|t|^j)|K_n(t)|\,dt \le X^{o(1)},\qquad
 \|g_n\|_1\ll\delta\|K_n\|_1\le X^{o(1)}.
$$
Here $\delta^{-1}=O(L)$ and $u^{26k}\log(2u)=o(L)$. On $|t|>J_0$, $\delta |t|\gg uL$ at the start of the tail, and $\eta\delta L^2\gg L u^{1-k}\ge L^{1-(k-1)/(64k)}$. Thus (3) makes both integral and sampled tails negligible against logarithmic weights by dyadic summation. At distance $\gg X$ they are smaller than any inverse power of $X$. Repeating [the uniform explicit-formula proof](../audit-01.md) now costs $X^{-1/4+o(1)}$ for low zeros by the absolute moments, and $X^{2-N+o(1)}$ above $4n$ by $N$ integrations by parts at fixed Fourier frequency. The actual bandwidth is eventually below one. This gives a uniform additive $o(1)$ error before normalization.

In the window a nonrough shift with nonzero $\Lambda$ must be a flagged proper power, since all numbers there exceed $y$ eventually. The other nontargets within scaled radius $R$ have weight zero. The surviving outer nontargets contribute in absolute value at most $(1+o(1))/16$ after normalization by the third test. A true tuple contributes $k+o(1)$ on the targets. If a target is composite, their sum is at most $k-1/2+o(1)$ because a proper power contributes at most half a normalized prime. Both cases clear the threshold in the required direction. True tuples always pass the initial sieve for large $X$, and exceptional survivors are accepted by convention. This proves the claim.

## Resource interpretation

The width approaches the critical density coefficient of the fixed linear model from above. Here the rule is adaptive, makes explicit exceptions, and the energy can grow. The side data can be generated on a single extended interval by marking multiples of primes through $y$ and their powers. Per-center use of a window of length $O(L^2)$, the frequency profile, and a direct sum of up to $O(Xu)$ terms are additional work. No primality labels are consulted to decide a rough nontarget's weight. The result does not count the true tuples, and it gives no relative-error guarantee for a pattern with an unknown main term.
