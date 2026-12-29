# Upper bound on the subcritical spectral mass

Part I of the [proposed tail theorem](subcritical-tail.md). Here $0<\alpha<1$, $\rho=1/\alpha$, and $p$ solves $a(p)=\alpha$. We show that the mass of eigenvalues near zero, excluding the nullity, is at most $s^{p-o(1)}$ in the sense of the logarithmic limit. The proof is independent of the lower bound.

## 1. A Green function inequality

Let $D$ be a bounded union of finitely many disjoint open intervals with disjoint closures, containing 0. Write $\Omega=\mathbb C\setminus(\mathbb R\setminus D)$. Let $G$ be its positive Green function with pole 0, normalized by $G(z)=-\log|z|+O(1)$ there and zero at the boundary and infinity. For $r>0$,
$$
 \int_D(1-e^{-2rG(x)})\,dx\ \ge\ 2r\,a(r)\int_D G(x)\,dx .
 \tag{1}
$$
There is equality for $D=(-1,1)$, where $G(x)=\operatorname{arccosh}(1/|x|)$ on $D$. The inequality for a union is needed even though a single interval suffices in the construction of the reverse bound.

### 1.1. The half-strip geometry

Here are details to avoid assuming a mapping theorem for multiply connected domains. For a broader account of slit mappings see [Eremenko and Yuditskii, *Comb functions*](https://arxiv.org/abs/1109.1464). We give the construction for this finite set of slits.

Write the endpoints as $a_j,b_j$, $1\le j\le l$, and take the square root $R(z)$ of $\prod_j(z-a_j)(z-b_j)$ in the upper half-plane, asymptotic to $z^l$. On $D$ the boundary value is purely imaginary, elsewhere on the line it is real. Take the derivative
$$
 \frac{iP(z)}{zR(z)}
$$
with $P$ real of degree $\le l-1$, chosen to give residue $-1$ at 0 and integral zero on every interval of $D$ except the one containing 0. These are $l$ real linear equations. The homogeneous system forces a root at 0 and at least one in each other interval by the constant sign of the weight there, hence only the zero polynomial. The real part of the primitive, normalized to vanish at infinity, then vanishes on the whole real complement. Indeed the derivative is purely imaginary there and $O(1/z^2)$ at infinity. Starting at either infinity deals with the two sides of the interval containing the pole.

The real part extends evenly across $D$ since the derivative there is real. The finite endpoints are continuous by the inverse square-root bound on the derivative. The maximum principle gives positivity after reflection and identifies this function as $G$. If $\Theta$ denotes the imaginary part of the primitive, then on the real complement $\Theta'=-\partial_yG\le0$, taking the derivative from above. On the intervals it is constant apart from a jump of $+\pi$ at 0. Its limits at the two infinities coincide. Set $\Theta(0-)=0$. Then $\Theta(0+)=\pi$ and $0<\Theta<\pi$ throughout the upper half-plane by the maximum principle, also using the local form $-\log z+\mathrm{constant}+O(z)$ at the pole. The common limit $\theta_\infty$ is strictly inside $(0,\pi)$ because the normal derivative on each exterior ray is positive into the domain. Thus $G+i\Theta$ takes values in a half-strip. Injectivity is unnecessary.

### 1.2. Compare normal derivatives

In $w=v+i\theta$ with $v>0$, $0<\theta<\pi$, let $V$ be the bounded harmonic function with values $1-e^{-2rv}$ on the two horizontal edges and 0 on $v=0$. It is the Poisson extension via $\cosh w$, which maps the half-strip to the upper half-plane. It satisfies
$$
 0\le V(v,\theta)\le 1-e^{-2rv}.
$$
For the upper bound, the right-hand side is superharmonic and the comparison on $v=M$ needs only an additional $e^{-2rM}$. Let $M\to\infty$.

On the vertical edge, differentiating the Poisson integral and changing variables from $\pm\cosh s$ gives, with $c=\cos\theta$,
$$
 \begin{aligned}
 V_v(0,\theta)
 &=\frac{\sin\theta}{\pi}\int_0^\infty (1-e^{-2rs})\sinh s
 \left((\cosh s-c)^{-2}+(\cosh s+c)^{-2}\right)ds\\
 &=2r\int_0^\infty e^{-2rs}w_\theta(s)\,ds,\qquad
 w_\theta(s)=\frac{\sin\theta}{\pi}
 \left(\frac1{\cosh s-c}+\frac1{\cosh s+c}\right).
 \end{aligned}
$$
The second line is integration by parts. The weights have integral one by $u=\sinh s$. Their ratio to $w_{\pi/2}$ is $\sin\theta/(1-c^2\operatorname{sech}^2s)$, decreasing in $s$. Thus the average of the decreasing function $e^{-2rs}$ is minimized at $\theta=\pi/2$, by splitting at the single crossing of the densities. We have
$$
 V_v(0,\theta)\ge V_v(0,\pi/2)=2r\,a(r).
$$

The function $V(G,\Theta)$ is bounded harmonic in the upper half-plane. Its boundary values vanish outside $D$ and are at most $1-e^{-2rG}$ inside. For $G$ itself the Poisson formula is also valid. One can first take the boundary at height $\epsilon$, then let $\epsilon\downarrow0$, using the integrable logarithm near zero and the $O(1/|z|)$ bound at infinity against the Poisson kernel. Consequently $\pi yG(iy)\to\int_D G$ as $y\to\infty$. Apply the same formula to the composition, whose ratio to $G$ at $iy$ tends to $V_v(0,\theta_\infty)$. This proves (1). For the symmetric interval the two traces of $\Theta$ on $D$ are the two horizontal edges and $\theta_\infty=\pi/2$, giving equality.

## 2. Turn small sample values into a constraint on zeros

Fix $0<r<p$. Since $\rho a(r)>1$, choose a small $\eta>0$ and then a small bin length $h\in(0,1/2)$ so that
$$
 b=1+\eta/\pi,\qquad
 \rho_h=\frac{1-\exp(-\rho h(1-h))}{h},\qquad
 \rho_h a(r)>b .
 \tag{2}
$$
Fix a sufficiently large $A$ depending only on $\eta$. For a scale $u\to\infty$ let the samples in $[-Au,Au]$ be separated by at least $h^2$. Suppose there is a centered trigonometric polynomial $f$ of frequencies in $[-\pi,\pi]$ (radians per unit length), of any period up to a sign, with
$$
 |f(0)|=e^u,\qquad
 |f(x)|\le C e^u(1+|x|)\quad(x\in\mathbb R),\qquad
 |f(x_i)|\le1
 \tag{3}
$$
at these samples. Here $C$ is fixed. Write $\nu_u=u^{-1}\sum_i\delta_{x_i/u}$. Every weak limit along such a sequence has the form $q(x)\,dx$ with $0\le q\le h^{-2}$ by separation. We prove that for every such limit,
$$
 \sup_{\substack{\phi\ge0\\ \phi\ {\rm continuous}}}
 \left(\rho_h\int_{-A}^A(1-e^{-\phi})\,dx-\int_{-A}^A\phi q\,dx\right)
 \ge 2r.
 \tag{4}
$$

### 2.1. Localize and take a logarithmic limit

Use $k=\lceil u\rceil$ and
$$
 F(z)=f(z)\operatorname{sinc}(\eta z/k)^k,\qquad
 v_u(z)=u^{-1}\log|F(uz)|,\qquad \operatorname{sinc}z=\sin(z)/z .
$$
We have $v_u(0)=1$ and $v_u\le0$ at scaled samples. The sinc bound $\min(1,1/|t|)$ on the real line gives $\sup_{\mathbb R}|F|\ll e^u(1+u)$, and $v_u(x)\le-1$ on $|x|\ge A/2$ for large $u$ if $A$ is large enough. On the two complex half-planes
$$
 v_u(z)\le 1+o(1)+\pi b|\Im z|.
 \tag{5}
$$
Indeed $F(z)e^{i(\pi+\eta) z}$ is bounded analytic on the upper half-plane, by the finite exponential sum and the sinc integral representation. Apply the half-plane maximum bound to its real boundary values. Use the opposite sign below.

We describe the needed subsequence explicitly. Jensen's formula at the origin, using (5) on a disk of radius $4A$, bounds the number of zeros in $|z|\le 2A$ of $F(uz)$ by $O_A(u)$. Take the measure $\lambda_u$ of these zeros with mass $1/u$ each and multiplicities. Pass to a weak limit $\lambda$. In $|z|<2A$ write
$$
 v_u(z)=H_u(z)+\int \log|z-w|\,d\lambda_u(w),
$$
with $H_u$ harmonic, removing singularities by division before taking logs. On $|z|\le 3A/2$ the $H_u$ are uniformly bounded above by taking averages on circles of radius $A/4$ about $z$. The averaged log kernel is bounded below by $\log(A/4)$. Also $H_u(0)$ is bounded below by normalization and the bounded total zero mass. Harnack's inequality and the interior derivative bounds for harmonic functions now give a further subsequence converging locally uniformly on $|z|<3A/2$ to $H$. Set
$$
 v(z)=H(z)+\int\log|z-w|\,d\lambda(w).
$$
Truncating the log from below at $\log d$, then sending $d\downarrow0$, shows that $v$ is upper semicontinuous and $\limsup v_u(z_u)\le v(z)$ whenever $z_u\to z$ on this smaller disk. The submean inequality also gives $v(z)\le1+\pi b|\Im z|$, since $v_u\to v$ in local area mean by truncation and local integrability of the log. In particular $v(0)=1$. The bound $v(x)\le-1$ for $A/2<|x|\le A$ follows by the same submean argument, taking $A$ large enough for the sinc estimate in a small complex neighborhood. Indeed the exponential sum satisfies $|f(z)|\ll e^u(1+|z|) e^{\pi|\Im z|}$ by dividing by $1-iz$ above and $1+iz$ below before applying the half-plane bound.

### 2.2. Distinct samples require distinct nearby zeros

Remove a sample if its scaled location is within $h^2/(3u)$ of a zero. No zero serves two removed samples, since the scaled separation is at least $h^2/u$. For large $u$ the relevant zeros are all in $\lambda_u$. Pass to a subsequence for the residual sample measures, with limit $\sigma$. The removed measures have limit $q\,dx-\sigma\le\lambda$ as measures in the plane, by matching to zeros at distances tending to zero.

On the residual samples the truncated logarithm gives an accurate average upper bound. For each fixed zero $w$ and $0<d<1$,
$$
 \frac1u\sum_{\text{residual }i}\log^+\frac d{|x_i/u-w|}
 \ll d/h^2 .
$$
Indeed the counting function in radius $t$ is zero up to $h^2/(3u)$ and then $O(ut/h^2)$ by separation. Integrate against $dt/t$ up to $d$. Integrate the estimate over $\lambda_u$, whose mass is bounded. Since the untruncated $v_u$ is nonpositive at these samples, the integral of the positive part of its truncated version against the residual measure is $O_A(d/h^2)$. For fixed $d$ the truncated potentials converge uniformly on the sample interval by continuity on compact sets. Sending $d\downarrow0$ gives $\int v^+\,d\sigma=0$. Consequently
$$
 \lambda\ \ge\ \mathbf1_{\{v>0\}}q(x)\,dx
 \quad\hbox{on }[-A,A].
 \tag{6}
$$
This argument permits complex roots and multiple roots. Counting zeros simply by interpolating sign changes would be insufficient here.

### 2.3. Apply the Green function

For $0<\epsilon<1$ put $K=\{x\in[-A,A]:v(x)\ge\epsilon\}$. This compact set contains 0 and stays away from the ends. Cover it by a finite union $D$ as in §1 with closure in $(-A,A)$. On the real complement $v_u<\epsilon$ eventually, by the upper limit property, compactness and the outer sinc bound.

Use $G=G_D$ from §1. For the zeros $z_j$ of $F(uz)$ in $\Omega$ we have
$$
 1\le\epsilon+b\int_D G(x)\,dx-\frac1u\sum_j G(z_j).
 \tag{7}
$$
To justify the boundary at infinity, apply Green's identity to $w=v_u-\pi b|\Im z|$ on a regular superlevel domain $\{G>\tau\}$ containing 0. Its Green function at zero is $G-\tau$. The signed Laplacian of $w$ divided by $2\pi$ is a point mass $1/u$ at each root counted with multiplicity, minus $b\,dx$ on the real line. Thus the identity has the indicated signs. Equivalently, excise tiny circles about roots and integrate separately above and below the line, where the normal derivative jump of $|\Im z|$ is 2. Take regular levels avoiding roots. The boundary average is at most $\epsilon+o(1)$ as $\tau\downarrow0$. In detail, $w$ is bounded above globally by (5). For an interval $[c-1,c+1]$ in the real complement the positive harmonic barrier
$$
 \Psi(z)=\log|z-c+\sqrt{(z-c)^2-1}|
$$
on $\Omega$, with the branch asymptotic to $z-c$, grows like $\log|z|$. For every $\xi>0$, $\epsilon+\xi(1+\Psi)$ dominates $w$ on sufficiently small level boundaries, by its growth and upper semicontinuity on bounded sets near the slits. Its boundary average is its value at 0. Let first $\tau$ and then $\xi$ decrease to zero, using monotone convergence for the nonnegative potential terms. This proves (7).

Extend $G$ by zero to the slits, retaining its infinite value at 0. In (7) use only the roots counted by $\lambda_u$. Lower semicontinuity and (6) give
$$
 1-\epsilon\le b\int_D G-\int_K Gq .
$$
Choose the cover so that $\int_{D\setminus K}Gq\le\epsilon$. This is possible since $G_D\le G_{(-A,A)}$ by the maximum principle, the latter has an integrable logarithmic singularity, and $q$ is bounded. Hence $b\int_D G-\int_D Gq\ge1-2\epsilon$. Use $\phi=\min(2rG,M)$, extended by zero, in (4) and let $M\to\infty$. By (1) and (2) the supremum in (4) is at least
$$
 2r\left(\rho_h a(r)\int_D G-\int_D Gq\right)\ge 2r(1-2\epsilon).
$$
Let $\epsilon\downarrow0$ to finish (4).

## 3. The probability cost

Retain at most one point in each complete length-$h$ bin of $[-Au,Au]$, choosing the leftmost point in the concentric subinterval of length $h(1-h)$ if occupied. These points have the required separation. For a Poisson process of rate $\rho$, bin occupancies are independent Bernoulli variables of mean $\rho_h h$. For any fixed continuous $\phi\ge0$, the Riemann sum and $\log(1-x)\le-x$ give
$$
 \limsup_{u\to\infty}\frac1u\log
 \mathbb E\exp\left(-u\int\phi\,d\nu_u\right)
 \le-\rho_h\int_{-A}^{A}(1-e^{-\phi})\,dx.
 \tag{8}
$$
The choice of position inside a bin changes the log bound by $o(u)$ before division. The same inequality holds with a limit in $m,n$ taken **first** at each fixed $u$ for the uniform sample model. In fact the finitely many bin counts converge to independent Poisson counts by the multinomial formula, with the usual independent uniform positions conditional on counts. One may also use the minimum of $\phi$ on each scaled bin in the exponential, so only occupancy convergence is needed.

For precision about uniformity in the witness, take the compact set of all weak limit points of measures with (3) along $u\to\infty$. It is the intersection of closed tail sets in the compact space of bounded-mass measures on $[-A,A]$, the mass bound following from separation. For any $\epsilon>0$, (4) gives an open cover of this set by strict inequalities
$$
 \rho_h\int(1-e^{-\phi})-\int\phi\,d\nu>2r-\epsilon
$$
with individual fixed continuous functions $\phi\ge0$. A finite subcover contains all the relevant measures for large $u$, by compactness. An empty limit set just means no witnesses eventually. Applying Markov's inequality with (8) to this finite list bounds the probability of the union by $\exp[-(2r-\epsilon)u+o(u)]$ after taking the sample-size limit. This bound uses ordinary measurable events on the binned points and does not require a union over polynomial degrees. A witness small at **all** samples also satisfies the constraints on the retained ones.

## 4. From local witnesses to a spectral count

Use the [circle and normalization of the theorem](subcritical-tail.md). Let the row spectral subspace at eigenvalues $\le s$ have dimension $d_s$ and let $f_j$ be the orthonormal functions of any orthonormal basis of that subspace. Put $P(x)=\sum_j |f_j(x)|^2$. We have $0\le P\le1$ by the norm of evaluation,
$$
 \int_0^m P=d_s,\qquad \sum_i P(x_i)\le(n/m)s\,d_s.
$$
Set
$$
 U(x)=\sum_{k\in\mathbb Z}(1+|k|)^{-2}\sup_{t\in[k,k+1]}P(x+t).
$$
Then $\int_0^m U\le C_0 d_s$ for an absolute constant. Indeed on a unit interval the supremum of $|f|^2$ is bounded by $2\int(|f|^2+|f'|^2)$, by starting at a point below the mean and using the fundamental theorem of calculus. Sum over the basis, integrate in $x$, and use $\|f'_j\|_2\le\pi$ by the frequency bound. At least half the mass of $P$ is on centers with $P(x)>0$ and $U(x)\le2C_0 P(x)$.

At such a center there is a unit function $F_x$ in the subspace with $|F_x(x)|=\sqrt{P(x)}$, by equality in Cauchy–Schwarz. Hence
$$
 f(t)=e^u F_x(x+t)/\sqrt{P(x)}
$$
has the first two properties of (3) with an absolute $C$. If the last one fails, then
$$
 P(x)\le e^{2u}\sum_{\|x_i-x\|_m\le Au}P(x_i),
$$
since $|F_x(y)|^2\le P(y)$. If it holds, the finite union of events from §3 occurs at center $x$. Write $\mathcal B_u$ for the set of such union-event centers. Integrating, for $m>2Au$,
$$
 \tfrac12 d_s\le |\mathcal B_u|+2Au e^{2u}(n/m)s\,d_s .
$$
Take $s=e^{-2u}/u^2$. The last term is absorbed for large $u$. By rotation invariance, $\mathbb E|\mathcal B_u|/m$ is the probability estimated in §3. Divide by $n$, let $m,n\to\infty$ at fixed $u$, then use weak convergence of the expected positive-spectrum measures on the open interval $(-s,s)$. In particular
$$
 M_\alpha(s/2)\le 4\alpha\exp[-(2r-\epsilon)u+o(u)] .
$$
The use of $s/2$ avoids any assumption about positive atoms. As $u$ varies continuously these scales cover all sufficiently small positive values. Let $\epsilon\downarrow0$ and $r\uparrow p$ to get the claimed lower bound $p$ on the logarithmic ratio.
