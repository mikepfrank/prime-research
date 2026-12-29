# Away from the critical width

Companion argument, 29 December 2026. We use the [spectral comparison](spectral-limit.md) and the finite circle techniques of [critical energy](critical-energy.md). The statements here concern the **limiting** law for fixed $\alpha=A/\pi\ne1$.

**Later development.** The [spectral tail notes](spectral-tails.md) propose matching exponents. This earlier argument gives simpler bounds and an independent check on the direction of the estimates.

Write $f_\alpha=(1-\alpha)_+$ and $M_\alpha(s)=\mu_\alpha((0,s])$. The exclusion of zero matters when $\alpha<1$.

**Upper bound.** There exists $\beta_\alpha>0$ such that for small $s,t>0$,
$$
 M_\alpha(s)\ll_\alpha s^{\beta_\alpha},\qquad
 J_\alpha(t)-f_\alpha\ll_\alpha t^{\beta_\alpha}.
 \tag{1}
$$
In particular $E_\alpha(B)-f_\alpha\ll_\alpha B^{-\beta_\alpha}$ for large $B$ by the dual formula. These exponents are not asserted to be optimal. The change from logarithmic decay exactly at $\alpha=1$ to at least power decay on either side is qualitative.

**Lower bounds.** Above critical width the cluster argument in [audit 02, §4](audit-02.md) gives $E_\alpha(B)\gg_\alpha B^{-p_\alpha}/\log(2+B)$ for some $p_\alpha<1$. Below critical width we obtain for every $\eta>0$
$$
 M_\alpha(s)\gg_{\alpha,\eta}s^{1/(\pi\alpha)+\eta}. \tag{2}
$$
Thus for $1/\pi<\alpha<1$ the positive part of the limiting law still has divergent inverse moment. Even its rank floor is unattainable with a fixed scaled budget. Whether $1/\pi$ is a true second threshold is left open.

## 1. Proof of the upper bound

Use $n$ independent uniform points on a circle of circumference $m$, $m/n\to\alpha$. Normalize the $m$ Fourier rows by $1/\sqrt n$ as before. We may choose $m$ a multiple of a large integer $K$ and take $n\to\infty$ first; the limiting law is sequence independent. All constants in this argument may depend on $\alpha$. Let $\rho=n/m$, bounded above and below and separated from 1.

Partition the circle into cells of length $K$. We construct $m$ auxiliary zeros $Y$, exactly $K$ in each cell, with the following properties.

- All but an expected $O(n e^{-cK})$ of the $\min(m,n)$ desired points can be taken from the original configuration.
- Measuring locations from each cell's left end, the cumulative sum of the errors in first moments relative to $K^2/2$ is bounded by $K$ at every cell boundary.

For $\rho<1$ a cell typically contains $N\le(1-\xi)K$ points for some fixed $\xi>0$. Also $\left|\sum(x_i-K/2)\right|\le\xi K^2/8$ with all but exponentially small probability. Here and below use binomial large deviations for the count and the exponential bound for a sum of bounded independent variables conditional on the count. A cell failing either test is replaced by unit midpoints. Its expected number of lost points is $O(K e^{-cK})$ by Cauchy–Schwarz and the second moment. Otherwise set $D=K-N\ge\xi K$. Add $D$ equally spaced midpoints on an interval of length $K/2$ centered at $K/2-\sum(x_i-K/2)/D$. These correct the first moment exactly.

The added points can be made separated by at least $1/4$ and at least $e^{-K}$ from every original in a good cell. For large $K$ we have $D\ge2$. Shift their positions by multiples of one scalar in $[-1/32,1/32]$, using coefficients $1,-1$ in pairs and, for an odd leftover triple, $1,1,-2$. This preserves their sum. The forbidden parameter length is $O(K^2e^{-K})$ by a union bound. Cell margins also separate the fillers from points in adjacent cells.

For $\rho>1$ we need $K$ original points per cell. With probability $1-O(e^{-cK})$ the $K$ leftmost have sum at most $K^2/2-c'K^2$ and the $K$ rightmost have sum at least $K^2/2+c'K^2$ for some $c'>0$. Indeed choose $\xi>0$ with $\rho(1-\xi)>1$ uniformly. The left portion of length $(1-\xi)K$ contains at least $K$ points with exponentially high probability. Select the first $K$ by original labels there, whose conditional locations are independent uniform in that portion. Their sum is below $K^2/2-\xi K^2/4$ except with exponentially small probability. Reflect for the right portion. The extreme sums are at least as favorable. On failure use unit midpoints. On success move a window of $K$ consecutive ordered points from left to right. Its sum increases in steps at most $K$. Choose the first sum crossing $K^2/2$ minus the accumulated previous moment error. This keeps the cumulative error in $[0,K]$ by induction. Failing cells do not change that error. Only the $K$ slots of a failing cell count as losses here.

**Potential and interpolation.** Use $L_h,P_h$ of §1.3 of the critical note with circumference $m$ and height $h=K$. The cumulative discrepancy vanishes at all cell boundaries, has magnitude at most $K$, and has a primitive of magnitude $O(K^2)$ by the cumulative moment bound. Two integrations by parts give
$$
 P_K(x)=\pi K+O(K)
$$
uniformly. Indeed $\int|L_K''|\ll1/K$ and any endpoint term from the primitive is $O(K^2\sup|L_K'|)=O(K)$. The primitive need not be periodic.

For every original point $x_i$ the sum over all *other originals* of
$$
 L_K(x_i-x_j)-L_0(x_i-x_j)
 \le \tfrac12\log(1+C K^2/\|x_i-x_j\|_m^2)
$$
exceeds $C'K$ with probability $O(e^{-cK})$ for sufficiently large $C'$. In fact for fixed $0<\theta<1$ the exponential moment of the sum is bounded by $(1+C_\theta K/m)^{n-1}\le e^{C''K}$, by conditioning on $x_i$ and integrating $(1+C/s^2)^{\theta/2}-1$ over positive $s$. The integral converges at both ends. The contribution from all fillers at any retained original is $O(K)$ deterministically by separation, the $e^{-K}$ exclusion and the same decreasing log bound summed over shells. In the case $\rho>1$, fillers occur only in failed cells, at distance at least $1/2$ from any retained original.

Omit originals that fail the log bound from the interpolated subset, leaving them in $Y$ if present. The expected shortfall from $\min(m,n)$ is still $O(n e^{-cK})$. The sine quotient in §1.4 of the critical note, now with $m$ factors before removing the central one, is bounded by $e^{C K}K/(K+\|x-x_i\|_m)$. Its squared integral times $n/m$ bounds the inverse diagonal under the current normalization, giving $e^{C_1K}$ after increasing the constant. Applying (2) of that note to the $n$-column Gram matrix gives
$$
 J_\alpha(t)\le f_\alpha+C e^{-cK}+t e^{C_1K}.
$$
Choose $K$ comparable to a sufficiently small multiple of $\log(1/t)$. The positive-part tail is at most $2(J_\alpha(s)-f_\alpha)$, proving (1).

## 2. Empty intervals below critical width

Take $\alpha<1$. Here the row Gram $VV^*$ has exactly the positive eigenvalues of $V^*V$ almost surely. Fix $0<\xi<1/2$, a large radius $R$, and take $m,n\to\infty$ before letting $R$ grow. We construct a unit coefficient vector giving a small Rayleigh quotient when a prescribed interval of length $2R$ contains no sample points. Translated copies count the resulting eigenvalues.

Let $l=\lfloor(1-\xi)m\rfloor$, $b=\lfloor\xi m/3\rfloor$, and $T_l$ be the Chebyshev polynomial given by $T_l(\cos u)=\cos(lu)$. Define
$$
 p(x)=e^{\pi ilx/m}
 \frac{T_l(\cos(\pi x/m)/\cos(\pi R/m))}
      {T_l(1/\cos(\pi R/m))}
 \left(\frac1b\sum_{j=0}^{b-1}e^{2\pi i jx/m}\right)^2.
$$
By parity the frequencies in cycles per circle range from 0 to $l+2(b-1)<m$. The modulus of the Chebyshev quotient is at most one everywhere and at most $C e^{-\pi(1-\xi)R}$ for $R\le\|x\|_m\le m/2$, once $m$ is sufficiently large at fixed $R$. Indeed $\operatorname{arccosh}(\sec u)\sim u$ at zero, and the denominator tends to $\cosh(\pi(1-\xi)R)$. Also $p(0)=1$ and $\int_0^m|p|\le m/b=O_\xi(1)$ by orthogonality. Put $p=m^{-1/2}\sum c_j e^{2\pi i jx/m}$. Then $1\le\|c\|_2=\|p\|_2$ by the evaluation bound, and $|c_j|\ll_\xi m^{-1/2}$ by the integral bound.

For translates $p(x-a)$, $a=0,\ldots,m-1$, let $u_a$ be their unit coefficient vectors. Summing $u_au_a^*$ over $a$ gives a diagonal matrix bounded by $C_\xi I$, by discrete orthogonality. Conditional on an empty radius-$R$ interval at $a$, all samples are independently uniform outside it. The expected Rayleigh quotient of $VV^*$ at $u_a$ is at most
$$
 \frac{m}{m-2R}\int_{\|x\|_m\ge R}|p(x)|^2\,dx
 \ll_\xi e^{-2\pi(1-\xi)R},
$$
using the squared normalized exponential sum to keep the integral bounded independently of $m$. The empty interval has probability $(1-2R/m)^n\to e^{-2R/\alpha}$.

Choose $s=C_\xi' e^{-2\pi(1-\xi)R}$ large enough in its constant that, conditionally, the quotient is at most $s/2$ with probability at least $1/2$. Then the spectral projector onto $[0,s]$ has quadratic form at least $1/2$ at $u_a$. Sum over translates and use the diagonal bound. The expected count divided by $n$ is $\gg_{\alpha,\xi} e^{-2R/\alpha}$. No independence of empty intervals is required. Weak convergence on the closed interval $[0,s]$ passes the lower bound to the limit after subtracting the known nullity $1-\alpha$ of the column law. Varying $R$ yields $M_\alpha(s)\gg_{\alpha,\xi}s^{1/(\pi\alpha(1-\xi))}$, which gives (2).

If $1/\pi<\alpha<1$, take $p=1/(\pi\alpha)+\eta<1$. Then $J_\alpha(t)-f_\alpha\gg t^p$. Choosing $t$ a small constant times $B^{-1/(1-p)}$ in the dual lower bound proves $E_\alpha(B)-f_\alpha\gg_{\alpha,\eta} B^{-p/(1-p)}$ for large $B$. These bounds leave a gap between exponents. All uses of sparse arithmetic here go through the fixed-penalty limit.
