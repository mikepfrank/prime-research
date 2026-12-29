# Matching lower bound from a sparsely sampled interval

Part II of the [proposed tail theorem](subcritical-tail.md). This gives a construction independent of the upper bound. It also explains why the empty-interval exponent is too large. Throughout, $0<\alpha<1$, $\rho=1/\alpha$, and $a(p)=\alpha$. We use the circle of length $m$ and $n$ uniform points with $n/m\to\rho$. The large circle limit always comes first.

## 1. The density and its cost

For $|t|<1$ set
$$
 g(t)=\log\frac{1+\sqrt{1-t^2}}{|t|},\qquad
 q(t)=\rho e^{-2p g(t)},\qquad
 I(q)=\int_{-1}^1\left(\rho-q+q\log(q/\rho)\right)dt ,
$$
with $q(0)=0$ and $0\log0=0$. The substitution $t=\operatorname{sech}v$ on the positive half and integration by parts give
$$
 \int_{-1}^1g(t)\,dt=\pi,\qquad
 \int_{-1}^1(1-e^{-2pg(t)})\,dt=2\pi p\,a(p),\qquad
 \int_{-1}^1\frac{q(t)}{\sqrt{1-t^2}}\,dt=\pi .
 \tag{1}
$$
In particular, writing $H=\pi-\int_{-1}^1gq$, we get
$$
 I(q)=2pH,\qquad H>0 ,
 \tag{2}
$$
since the integrand in the entropy is nonnegative and not identically zero.

For room in the polynomial construction take $0<\eta<1/4$ small, put $b=1-\eta$, $Q=(1-2\eta)q$, and
$$
 H_\eta=\pi b-\int_{-1}^1 gQ>0 .
$$
At the end we let $\eta\downarrow0$. We will realize a sample density $Q$ at cost $I(Q)$ per unit of the large radius $R$. The resulting polynomial has amplitude at least $\exp((H_\eta-o(1))R)$ at 0 on a scale where its outside amplitude costs only $\exp(o(R))$.

## 2. How many exterior roots can be moved?

Write $E=(-\infty,-1)\cup(1,\infty)$. Define the exterior density
$$
 w(y)=\int_{-1}^1 Q(t)\,\frac{\sqrt{1-t^2}}{\pi |y-t|\sqrt{y^2-1}}\,dt
 \qquad(y\in E).
 \tag{3}
$$
It has total mass $\int Q$ and obeys
$$
 w(y)\le(1-2\eta)\frac{|y|}{\sqrt{y^2-1}},\qquad
 w(y)\ll |y|^{-2}\quad (|y|\ge2).
 \tag{4}
$$
Indeed by evenness the integral defining $w(y)\sqrt{y^2-1}/|y|$ reduces to $\pi^{-1}\int Q(t)\sqrt{1-t^2}/(y^2-t^2)\,dt$. Its maximum as $|y|\downarrow1$ is $1-2\eta$ by (1).

The key logarithmic identity, with all integrals over their respective supports, is
$$
 D(x):=\int Q(t)\log|x-t|\,dt-\int w(y)\log|x-y|\,dy
 =\begin{cases}
 0,&|x|\ge1,\\
 -\int Q(t)g(t)\,dt,&x=0 .
 \end{cases}
 \tag{5}
$$
Here is a verification including the mass assertion. For fixed $|t|<1$ on the slit plane use
$$
 G(z,t)=\log\left|\frac{1-tz+\sqrt{1-t^2}\sqrt{1-z^2}}{z-t}\right|,
$$
with the square root positive at 0. The numerator cannot vanish there or elsewhere in the domain, since squaring the putative equation forces $z=t$, where the numerator is positive. This is the Green function with pole $t$. It is zero on the slits, has singularity $-\log|z-t|$, and tends to zero at infinity. Its upper normal derivative into the domain on $E$ is $\sqrt{1-t^2}/(|y-t|\sqrt{y^2-1})$, by direct differentiation. Extend by zero to the slits. The distributional Laplacian divided by $2\pi$ is the density in (3) for a unit mass at $t$, minus $\delta_t$. This follows by integrating by parts on both sides of the slits. The inverse square-root endpoint singularities of the derivatives contribute no point masses. The flux at infinity is zero by the $O_t(|z|^{-2})$ derivative, proving total mass one. Thus the log potential of the exterior density minus $\log|z-t|$ agrees with $G(z,t)$. Their difference is entire harmonic with limit zero, using the $O_t(|y|^{-2})$ tail to take the log-potential limit. For example, split at $|y|=|z|/2$ and rescale the outer integral, using local integrability of $\log$ also near the real axis. Now integrate in $t$. All log singularities in (5) are integrable by boundedness of $Q$ and (4).

### A compactly supported version

Fix a small tolerance $\epsilon>0$ with $10\epsilon<H_\eta$. We may take a large fixed $A>4$, truncate $w$ at $|y|\le A$ and redistribute the omitted mass uniformly on $2\le |y|\le3$. Denote the resulting density by $w_A$. Choose $A$ so large that
$$
 w_A(y)\le (b-\eta/2)\frac{|y|}{\sqrt{y^2-1}},
 \qquad
 \sup_{x\in\mathbb R}\left|\int(w_A-w)(y)\log|x-y|\,dy\right|<\epsilon .
 \tag{6}
$$
To see uniformity, subtract $\log(1+|x|)$ from the kernel since the change has mass zero. Its positive part is bounded by $\log(1+|y|)$. Its negative part is bounded by $\log(2+|y|)+\log^+(1/|x-y|)$ by the triangle inequality. On the removed tail the cost is $O((1+\log A)/A)$ by (4), and on the redistribution intervals it is $O(1/A)$. The slack in (4) gives the first inequality.

## 3. A rare event of controlled density

Fix the radius $R$, eventually large. First in a Poisson process of rate $\rho$ in $[-R,R]$, write $t_i=x_i/R$ for the scaled points there. There are events of probability at least
$$
 \tfrac12\exp[-(I(Q)+\epsilon)R]
 \tag{7}
$$
on which, as $R\to\infty$,
$$
 R^{-1}\sum_i\delta_{t_i}\ \longrightarrow\ Q(t)\,dt,\qquad
 R^{-1}\sum_i\log|t_i|\ \longrightarrow\ \int Q(t)\log|t|\,dt .
 \tag{8}
$$
The conditions may be taken to hold uniformly over configurations on the events, with no point exactly at zero or an endpoint.

In fact change the Poisson intensity in scaled coordinates from $R\rho$ to $R Q(t)$. The log likelihood of the new law relative to the old is $R\int(\rho-Q)+\sum_i\log(Q(t_i)/\rho)$ by the Poisson count and conditional location densities. Its mean is $R I(Q)$ and its variance is $O(R)$. The log functions in this and (8) are square integrable against $Q\,dt$ since $Q$ vanishes like a positive power at 0. For each continuous test in (8) the variance of the normalized sum is $O(1/R)$ as well. Use a countable dense set of tests including the constant one, with the number of tests tending to infinity and tolerances tending to zero sufficiently slowly, by a diagonal choice. The resulting events including the likelihood upper bound have new probability at least $1/2$, proving (7).

For each fixed $R$ the uniform circle sample restricted to this interval converges in total variation to that Poisson model as $m,n\to\infty$. Its binomial count converges to the Poisson count, with both tails controlled by the bounded mean, and the conditional positions given the count are exactly the same. Thus (7) transfers in the limit. Conditional on the inside configuration and count, the remaining locations are independent uniform on the complement.

## 4. Move the roots of a Chebyshev polynomial

Let $l=\lfloor bm\rfloor$, and use
$$
 C_m(x)=T_l\!\left(\frac{\cos(\pi x/m)}{\cos(\pi R/m)}\right),
 \qquad T_l(\cos t)=\cos(lt).
$$
All $l$ roots in a period up to sign are real and outside $(-R,R)$. Up to the phase $e^{\pi i l x/m}$ it is an ordinary polynomial of degree $l$ in $e^{2\pi i x/m}$ by parity. Hence $C_m$ is a nonzero constant times the product of $l$ sine factors $\sin(\pi(x-y)/m)$ over the roots in that period.

Write $y$ now for **scaled** root coordinates, so the original roots are $Ry$. The positive ones on $[1,A]$ have counting function, divided by $R$,
$$
 \frac{l}{\pi R}\arccos\left(\frac{\cos(\pi R y/m)}{\cos(\pi R/m)}\right)+O(1/R)
 = b\sqrt{y^2-1}+O(1/R)+o_{m\to\infty}(1)
 \tag{9}
$$
uniformly at fixed $R,A$ by the half-integer grid of Chebyshev angles. The negative side reflects this. The available density is thus $b|y|/\sqrt{y^2-1}$, with strictly more than the amount in (6). Also $C_m(0)\to\cosh(\pi bR)$ as $m\to\infty$.

We can select exactly as many of these roots as there are inside samples so that the selected locations $y_j$ satisfy
$$
 R^{-1}\sum_j\delta_{y_j}\ \longrightarrow\ w_A(y)\,dy.
 \tag{10}
$$
All two-parameter approximations here and below are uniform on the events (8), for $R$ large and then $m$ sufficiently large depending on $R$. To verify (10), divide $[1,A]$ and its reflection into a slowly increasing number of equal bins, for example $\lfloor\sqrt R\rfloor$ each. In each bin take the floor of $R$ times its desired mass. The slack in (6) exceeds the bounded rounding error in (9) on every bin for large $R$. The difference from the required total is $o(R)$ by (8) and mass equality. Delete or add that many roots arbitrarily within the available supply, whose total slack is of order $R$. Use a deterministic order, independent of the outside samples. Moreover any scaled interval of length $0<d\le1$ contains $O_A(1+R\sqrt d)$ selected roots by (9).

Replace the selected roots by the inside samples. In unscaled coordinates the result is
$$
 B_m(x)=C_m(x)
 \frac{\prod_i\sin(\pi(x-Rt_i)/m)}{\prod_j\sin(\pi(x-Ry_j)/m)} .
 \tag{11}
$$
The quotient is understood by cancellation. $B_m$ remains a product of $l$ real-root sine factors, times the original constant. It vanishes on every inside sample. From (5), (6), (8), (10) and the count equality cancelling the common sine scale,
$$
 R^{-1}\log|B_m(0)|\ge H_\eta-\epsilon-o(1).
 \tag{12}
$$

### 4.1. Outside control, including near the cancelled roots

We claim
$$
 \limsup_{R\to\infty}\limsup_{m\to\infty}
 \sup_{R\le|x|\le m/2} R^{-1}\log|B_m(x)|\le\epsilon ,
 \tag{13}
$$
also taking the supremum over the allowed inside configurations. Use $|B_m(x)|\le |B_m(x+i)|$ by the real-root product. This vertical translation keeps every denominator in (11) away from zero without paying an exponential cost in $R$.

First, on this range $|C_m(x+i)|\le\exp(O(\sqrt R))$ for large $m$ at each $R$. Write $a=\pi R/m$, $h=\pi/m$, $\kappa=4\pi\sqrt R/m$ and $v=\pi x/m$. The point $\cos(v+ih)/\cos a$ lies inside the ellipse with semiaxes $\cosh\kappa,\sinh\kappa$. Indeed the sum of squared coordinates divided by squared semiaxes is largest at $|v|=a$ for large $R,m$ and is then
$$
 \frac{\cosh^2 h}{\cosh^2\kappa}
 +\frac{\tan^2 a\,\sinh^2h}{\sinh^2\kappa}\le1 .
$$
For fixed $R$ the coefficient of $h^2$ in this expression about 0 is $1-16R+R/16<0$. On the ellipse boundary the argument is $\cos(t+i\kappa)$, so the maximum principle gives $|T_l|\le e^{l\kappa}$ inside.

For the log ratio in (11) at $x+i$, first let $v=x/R$ stay bounded. After subtracting the same $\log(\pi R/m)$ from each log sine, the kernel is
$$
 \log|v-z+i/R|+o_{m\to\infty}(1)
$$
for scaled root or sample location $z$. Along any subsequence with $v\to v_0$ the normalized numerator log has upper limit at most $\int Q(t)\log|v_0-t|dt$, by truncation from below and (8). For the denominator we have convergence to $\int w_A(y)\log|v_0-y|dy$. Indeed truncating at $\log d$ costs
$$
 \ll_A \int_{1/R}^d (1/R+\sqrt t)\,\frac{dt}{t}
 \ll_A (\log R)/R+\sqrt d
$$
for $d>1/R$, by the interval count after (10). Use (10) at fixed truncation and then let $d\downarrow0$. These arguments apply also at the gap edges. By (5)–(6) the upper limit of the difference is at most $\epsilon$ when $|v_0|\ge1$.

For $|x|/R\to\infty$ with $|x|\le m/2$, subtract the common log sine at $x+i$ instead. Varying the real argument by at most $AR$ costs $O(AR/|x|)$ per log, by the cotangent derivative and distance from the nearest multiple of $m$. This gives a vanishing normalized difference. The two alternatives prove (13).

## 5. Convert the witness into a positive spectral count

Let $k=\lfloor\eta m/3\rfloor$ and set
$$
 P_m(x)=e^{\pi i l x/m}B_m(x)
 \left(\frac1k\sum_{j=0}^{k-1} e^{2\pi i jx/m}\right)^2 .
$$
Its frequencies are among $0,\ldots,m-1$ in cycles per circle, since $l+2(k-1)<m$. The common centering phase of the [theorem](subcritical-tail.md) can now be applied without affecting any real absolute values. We have $\|P_m\|_2\ge|P_m(0)|$ by the norm of evaluation. The sum in parentheses has modulus at most one and squared integral $m/k=O_\eta(1)$ on the whole circle. Therefore with $f=P_m/\|P_m\|_2$, (12)–(13) imply, for large $R$ and sufficiently large $m$,
$$
 \int_{R\le|x|\le m/2}|f(x)|^2dx
 \le \exp[-2R(H_\eta-4\epsilon)] .
 \tag{14}
$$
This use of the short extra frequency band removes any factor of the circle length from the bound.

All inside samples give zero, and the choice of $f$ uses only the inside information. The conditional mean of its Rayleigh quotient for $S$ is bounded by $m/(m-2R)$ times (14), by uniformity outside. With conditional probability at least $1/2$ the quotient is at most $s_R/16$, where
$$
 s_R=\exp[-2R(H_\eta-5\epsilon)] .
$$
On this event the spectral projection onto eigenvalues $\le s_R$ removes at most $1/4$ in function norm from $f$. By (14) the projection has norm at least $1/2$ on $[-R,R]$. If $P_{s_R}(x)$ denotes the sum of squared absolute values of an orthonormal basis of this spectral subspace, Cauchy–Schwarz gives
$$
 \int_{-R}^R P_{s_R}(x)dx\ge1/4 .
$$
The expectation of this integral is $(2R/m)$ times the expected dimension by rotation invariance. This step counts a positive fraction of eigenvalues without assuming that witnesses for neighboring intervals are independent or orthogonal.

Combining with (7), dividing the dimension by $n$, and taking $m,n\to\infty$ gives
$$
 M_\alpha(s_R)\ \ge\ \frac{\alpha}{32R}e^{-(I(Q)+\epsilon)R}.
$$
We used weak convergence of the positive-spectrum measures on the closed interval $[0,s_R]$ after removing the exact column nullity. Let $R\to\infty$ through real values, then $\epsilon\downarrow0$ and $\eta\downarrow0$. By (2),
$$
 \limsup_{s\downarrow0}\frac{\log M_\alpha(s)}{\log s}
 \le\frac{I(q)}{2H}=p .
$$
Together with the [upper bound on mass](subcritical-upper.md) this gives the proposed exponent.
