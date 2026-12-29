# Crowding above critical width

**Proposed theorem · 29 December 2026.** This is the counterpart of the [subcritical sampling law](subcritical-tail.md). It improves the cluster bound in [audit 02](audit-02.md). In the normalization of the [comparison theorem](spectral-limit.md), let $\alpha>1$ and $\rho=1/\alpha$. Write
$$
 a(z)=\frac2\pi\int_0^\infty e^{-2zv}\operatorname{sech}v\,dv
 \qquad(z>-1/2).
$$
There is a unique $p\in(0,1/2)$ satisfying $a(-p)=\alpha$, by strict monotonicity and the divergent integral at $z=-1/2$. Then
$$
 \lim_{s\downarrow0}\frac{\log\mu_\alpha([0,s])}{\log s}=p,\qquad
 E_\alpha(B)=B^{-p/(1-p)+o(1)}\quad(B\to\infty).
 \tag{1}
$$
There is no atom at zero here. The deduction of the energy statement from the first limit is the same dual argument as [below critical width](subcritical-tail.md), with zero floor. In particular the budget exponent is strictly smaller than one for every fixed finite $\alpha>1$. It approaches one as $\alpha\to\infty$.

The simpler direction is proved below. The [upper bound on mass](supercritical-upper.md) is a separate interpolation argument. It uses a product with prescribed roots, several extra roots chosen by a determinant maximum, and a Green function estimate. The two directions meet in the density $q(t)=\rho e^{2p g(t)}$ with $g(t)=\operatorname{arccosh}(1/|t|)$ for $|t|<1$. Here the density grows towards the center. In the other regime the sign in the exponential is reversed.

## 1. The local configuration

On a circle of circumference $m$ take $n$ independent uniform points, $m/n\to\alpha$. The matrix $V$ has columns $n^{-1/2}(e^{-2\pi i kx_i/m})_{k=0}^{m-1}$. Fix a designated column and shift its location to 0. This only changes row phases. The remaining points in $[-R,R]$ converge in total variation to a Poisson process of intensity $\rho$ for each fixed $R$ as in [the subcritical construction, §3](subcritical-lower.md).

With $I(q)=\int_{-1}^1(\rho-q+q\log(q/\rho))dt$ we have
$$
 H=\int_{-1}^1g(t)q(t)\,dt-\pi>0,\qquad I(q)=2pH .
$$
Indeed the change $t=\operatorname{sech}v$ on the positive side and integration by parts give $\int_{-1}^1(e^{2pg}-1)dt=2\pi p a(-p)$ since $2p<1$. Substitute into the entropy and use strict positivity. Both $g$ and $g^2$ are integrable against $q\,dt$ even at 0.

For every small $\epsilon>0$, a designated point has, in the large circle limit and for all sufficiently large $R$, probability at least $\tfrac12 e^{-R(I(q)+\epsilon)}$ of
$$
 \sum_{j\ne i:\,\|x_j-x_i\|_m<R}g\!\left(\frac{\|x_j-x_i\|_m}{R}\right)
 \ge (\pi+H-\epsilon)R .
 \tag{2}
$$
Change the intensity on the scaled interval to $R q(t)$. The log likelihood relative to the ordinary process has mean $RI(q)$ and variance $O(R)$, and the sum in (2) has mean $R(\pi+H)$ and variance $O(R)$. Chebyshev's inequality gives new probability at least $1/2$ for (2) and log likelihood at most $R(I(q)+\epsilon)$ together. This proves the estimate.

## 2. A local small singular vector

Let $J_i$ contain the designated point and those within radius $R$. Write $d_i$ for the distance of its column from the span of the other columns in $J_i$. The columns are independent almost surely for $m\ge n$. For a unit vector perpendicular to these other columns and realizing the distance, evaluation against a column at $z$, with a centering phase, is an entire function $f$ such that
$$
 |f(0)|=d_i,\qquad |f(x+iy)|\le\sqrt{m/n}\ e^{\pi |y|}.
$$
It vanishes at the neighboring locations in $(-R,R)$, in signed coordinates relative to the designated point. Apply the Green function argument of [Part I, §2.3](subcritical-upper.md) to $\log |f|-\pi|\Im z|$ with $D=(-R,R)$. The boundary upper bound is $\frac12\log(m/n)$, and $\int_{-R}^R g(x/R)dx=\pi R$. Keeping just the indicated zeros yields
$$
 \log d_i\le\tfrac12\log(m/n)+\pi R-
 \sum_{j\in J_i\setminus\{i\}} g\!\left(\frac{\|x_j-x_i\|_m}{R}\right).
$$
On (2) we get $d_i^2\le(m/n)e^{-2(H-\epsilon)R}$. Subtract the least-squares projection onto the other local columns. The resulting coefficient vector has central entry 1 and norm at least one. Upon normalizing, this is a unit vector supported on $J_i$ of Rayleigh quotient at most $d_i^2$ for $V^*V$.

## 3. A spectral fraction from local witnesses

Set $s_R=e^{-2(H-2\epsilon)R}$, $0<\epsilon<H/2$. Let $P$ be the spectral projector of $V^*V$ on $[0,s_R]$. The witness of §2 has at least half its squared norm in the range of $P$ for large $R$, so $\sum_{j\in J_i}P_{jj}\ge1/2$ on (2). Sum over designated points. Each diagonal occurs in exactly $|J_j|$ neighborhoods. For any $C>0$,
$$
 \sum_{i=1}^n\sum_{j\in J_i}P_{jj}
 \le CR\,\mathrm{tr}\,P+\sum_{j=1}^n |J_j|\mathbf1_{|J_j|>CR}.
$$
The expected second term divided by $n$ is $\le e^{-(I(q)+2\epsilon)R}$ for $C$ sufficiently large and $R$ large. Indeed $|J_j|-1$ is binomial of mean at most $3\rho R$ for large $m,n$, with exponential moment at 2 bounded by $\exp(3\rho R(e^2-1))$. Use $k\mathbf1_{k>CR}\le e^{2k-CR}$.

Divide by $n$, take expectations and then the large circle limit. Weak convergence on $[0,s_R]$ gives
$$
 \mu_\alpha([0,s_R])\ge(8CR)^{-1}\exp[-(I(q)+\epsilon)R]
$$
for sufficiently large $R$. Let $R$ grow through real values and then $\epsilon\downarrow0$. This proves $\limsup\log\mu_\alpha([0,s])/\log s\le I(q)/(2H)=p$. No independence between the selected neighborhoods was assumed.
