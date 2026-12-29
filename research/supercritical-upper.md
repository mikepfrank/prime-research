# Interpolation bound above critical width

Part II of the [proposed supercritical theorem](supercritical-tail.md). Fix $\alpha>1$, $\rho=1/\alpha$ and $p\in(0,1/2)$ with $a(-p)=\alpha$. We prove
$$
 \liminf_{s\downarrow0}\frac{\log\mu_\alpha([0,s])}{\log s}\ge p.
$$
The circle has length $m$, and $n/m\to\rho$ as in Part I. The large circle limit comes before all large-radius estimates. The key construction below prescribes some roots of a sine product and places the others by maximizing a product of distances. It controls the whole spectrum through an average of individual interpolation costs.

## 1. Reverse the slit inequality

Fix $0<r<p$. Use a finite union $D$ and Green function $G=G_D$ with pole 0, extended by zero on the rest of the real axis, as in [the subcritical upper bound, §1](subcritical-upper.md). Now
$$
 \int_D(e^{2rG(x)}-1)\,dx\le 2r\,a(-r)\int_D G(x)\,dx .
 \tag{1}
$$
Here and below $a(z)=(2/\pi)\int_0^\infty e^{-2zv}\operatorname{sech}v\,dv$. To verify (1), replace the half-strip boundary data there by $e^{2rv}-1$. The Poisson integral $V$ via $\cosh(v+i\theta)$ exists since $2r<1$, the data growing as $O(1+|x|^{2r})$ on the line after mapping. Convexity gives $V(v,\theta)\ge e^{2rv}-1$. For the comparison at large $v$ add $\epsilon e^{cv}\cos(c(\theta-\pi/2))$ to $V$, with $2r<c<1$. This positive harmonic barrier dominates the data on the far edge, and $\epsilon$ can then go to zero.

The same derivative computation gives $V_v(0,\theta)=2r\int e^{2rs}w_\theta(s)ds$. The average of this increasing function is now largest at $\theta=\pi/2$, giving $V_v(0,\theta)\le2r\,a(-r)$. For the nonnegative harmonic composition $V(G,\Theta)$ its boundary integral is at most $\liminf_{y\to\infty}\pi y V(G(iy),\Theta(iy))$. Indeed apply the Poisson formula above a fixed small positive height, then Fatou's lemma at the boundary and again at infinity. The integral of $e^{2rG}-1$ is finite at zero. This proves (1).

## 2. A product with optional roots

Choose
$$
 \rho a(-r)<b_0<b<1 .
$$
Fix a large $A$ depending on $b$, to be specified in §6. On the line prescribe at most $Cu$ distinct roots in $[-Au,Au]$, none at 0, for a large scale $u$. The constant $C$ will be fixed after $A$. Use an auxiliary circle of length $L\in[Ku,2Ku]$, where $K$ is sufficiently large depending on $A,C,b,b_0$. Set $d=\lfloor bL\rfloor$, $b'=d/L$. There is room for additional roots to make $d$ in all.

Keep the prescribed roots and the marked point 0 fixed. Choose the additional roots to maximize
$$
 \prod_{i<j}|\sin(\pi(y_i-y_j)/L)|
$$
over the $d$ roots **together with** 0. The maximum is positive and attained by compactness. Call the additional roots free. Let
$$
 P(z)=c_0\prod_{j=1}^d\sin(\pi(z-y_j)/L),\qquad
 \sup_{\mathbb R}|P|=1 .
$$
The marked point is omitted from $P$. We need the cost $-\log|P(0)|$ of normalizing there.

For a free root $y_j$ one can replace it by any real $t$. Maximality says that the following cardinal function has real supremum one:
$$
 L_j(t)=
 \frac{P(t)\sin(\pi t/L)}
 {(L/\pi)P'(y_j)\sin(\pi(t-y_j)/L)\sin(\pi y_j/L)} .
$$
It has modulus one at $y_j$ and vanishes at the other roots and at 0. Both $P$ and $L_j$ have type $\pi b'$ and are bounded by $e^{\pi b'|\Im z|}$ by the half-plane bound for finite exponential sums. Hence their real derivatives are absolutely bounded by Cauchy's estimate. It follows that each free root is separated from all other roots and the marked point by an absolute positive constant in circular distance. Also $|P'(y_j)|\gg L^{-2}$. To see this, within a short interval around a real maximum of $|P|$ we have $|P(t)|\ge1/2$, and can choose $t$ there with $|\sin(\pi t/L)|\gg1/L$. Use $|L_j(t)|\le1$ and bound the two denominator sines by one.

For real $x$ and $y\ge0$ put
$$
 U(x+iy)=\pi b'(1+y)-\log |P(x+i(1+y))|.
$$
Extend evenly across the real line. This function is bounded for each fixed configuration, periodic in $x$, nonnegative and harmonic in the upper half-plane. Boundedness at large height follows from the leading exponential in each sine. Its trace $U(x)$ is real analytic. At every free root $U(y_j)=O(\log L)$, since $|P(y_j+i)|\ge |P'(y_j)|$ by the sine product. For fixed $\epsilon>0$, any real $x$ with $U(x)>\epsilon u$ is therefore at distance $\gg_\epsilon\sqrt{u/\log L}$ from all free roots. Indeed apply Harnack to the nonnegative harmonic function $\pi b'y-\log|P(x+iy)|$ in $y>0$ at height one. The ratio at two points a distance $h$ apart is at most $O(1+h^2)$ by the disk Harnack inequality after mapping the half-plane to the disk.

Write $\mathcal P_h(t)=h/(\pi(t^2+h^2))$ for the line Poisson kernel of height $h>0$. The upper normal derivative of $U$ is
$$
 \frac1\pi \partial_y U(x+i0)=
 b'-\sum_{j=1}^{d}\sum_{k\in\mathbb Z}\mathcal P_1(x-y_j-kL).
 \tag{2}
$$
This follows by logarithmic differentiation of the sine product, or by summing the Cauchy kernels of all translates of one zero. At points where $U(x)>\epsilon u$ the free-root contribution is $o(1)$ uniformly, by separation and the distance bound just proved.

## 3. Localize the region of high cost

We need the following uniform fact. There is a fixed $B>A$ such that for large $K$ and $u$, within the central period,
$$
 U(x)\le\epsilon u \qquad (Bu\le |x|\le L/2).
 \tag{3}
$$
A bound involving an uncontrolled number of periods would not suffice for the probability estimate.

### 3.1. Build a comparison function

Let $\sigma(x)=\sum_{\rm prescribed}\mathcal P_1(x-y_j)$ use just the central copies. Form an even smooth nonnegative density $q_0(x)$ by multiplying $\sigma(x)+\sigma(-x)$ by an even smooth cutoff equal to 1 on $[-2Au,2Au]$ and zero outside $[-3Au,3Au]$, between 0 and 1. Then $\int q_0\le2Cu$ and $\sigma\le q_0+O_{A,C}(1/u)$ everywhere. Take $R=Bu$ with $B$ large enough that $3A/B\le1/4$. Define
$$
 \pi c R=\int\frac{q_0(t)}{\sqrt{1-(t/R)^2}}\,dt ,
 \qquad
 W(z)=\int G_R(z,t)q_0(t)\,dt-
 \pi c\left(\Re\sqrt{R^2-z^2}-|\Im z|\right).
$$
Here $G_R(z,t)=G_{(-1,1)}(z/R,t/R)$ uses the explicit slit formula in [the subcritical construction, §2](subcritical-lower.md). The square root is positive at 0. Increase $B$ so that $c<b/4$. This $W$ is bounded harmonic above the line and tends to zero at infinity. Its real trace vanishes outside $[-R,R]$ and is nonnegative inside. In fact put $s=\sqrt{1-(x/R)^2}$, $v=\sqrt{1-(t/R)^2}$. The average of $G_R(x,t)$ and $G_R(x,-t)$ equals
$$
 \tfrac12\log\left|\frac{s+v}{s-v}\right|\ \ge\ s/v.
$$
For $s<v$ this is $\operatorname{arctanh}(s/v)\ge s/v$. For $s>v$ it follows from $\operatorname{arctanh}(v/s)\ge v_*^{-1}$ with $v/s\ge v_*=\sqrt{15/16}$. At equality of $s,v$ the log is infinite. Now integrate and use the definition of $c$.

The inward normal derivative from the upper half-plane, here meaning differentiation in the positive $y$ direction at the real line, satisfies
$$
 \frac1\pi\partial_y W(x+i0)\le c-q_0(x).
 \tag{4}
$$
There is equality inside the interval, by the logarithmic pole of $G_R$ and smoothness of the density. Outside, the normal derivative of the first term divided by $\pi$ is
$$
 \int \frac{\sqrt{R^2-t^2}}{\pi|x-t|\sqrt{x^2-R^2}}\,q_0(t)\,dt
 \ \le\ c\frac{|x|}{\sqrt{x^2-R^2}}
$$
by evenness and $x^2-t^2\ge R^2-t^2$, as in the proof of (4) of the subcritical construction. The second term contributes $c(1-|x|/\sqrt{x^2-R^2})$. This proves (4), including the edge by continuity. For detail, near either edge the analytic square-root expansion of the symmetric Green pair starts with $\Re(\sqrt{1-(z/R)^2}/v)$, followed by terms of order $|1-(z/R)^2|^{3/2}$, uniformly in the support of $q_0$. The leading term cancels, leaving upper derivative $\pi c$ at the edge.

### 3.2. Compare normal derivatives

Periodize the boundary trace of $W$ with period $L>4R$, and let $W_L$ denote its bounded harmonic extension above the line. For $|x|\le L/2$, contributions to the derivative from all other copies are $O(CB/K^2)$. Indeed $\|W|_{\mathbb R}\|_1\ll R\int q_0\ll CB u^2$, since the integral of $G_R(x,t)$ in $x$ is $O(R)$ uniformly for $|t|/R\le1/4$ by the slit formula. For the other copies differentiate the Poisson kernel at height zero and sum the inverse squared distances. Thus by increasing $K$ we can take
$$
 \frac1\pi\partial_y W_L(x+i0)\le b/2-q_0(x)
$$
in the central period.

At any point of this period with $U(x)>\epsilon u$, (2) gives $\pi^{-1}\partial_yU(x+i0)\ge b'-q_0(x)-o(1)$. We used the free-root bound and the fact that the other copies of prescribed roots cost $O(Cu/L^2)$. The bounded periodic harmonic function $U-W_L$ cannot have real maximum greater than $\epsilon u$. Otherwise a maximizing point, where $U>\epsilon u$, would have strictly positive derivative into the upper half-plane. This contradicts the Poisson bound by its real supremum. Since $W_L$ vanishes on the real part outside the central support in this period, (3) follows.

## 4. Bound the cost at the marked point

Choose a regular level of $U$ on the line between $\epsilon u$ and $2\epsilon u$. Within the central period let $uD$ be the superlevel set. By (3) it lies inside $[-Bu,Bu]$. It is a finite union of intervals with separated closures by analyticity and the regular level choice. If it includes 0, take $G=G_D$ with pole zero. Otherwise take $G=0$.

Applying Green's identity to $U$ gives
$$
 U(0)\le 2\epsilon u+
 \sum_{\rm prescribed} (\mathcal P_{1/u}*G)(y_j/u)
 - b_0 u\int_D G .
 \tag{5}
$$
To see this, use the pole at 0 on the plane cut along $\mathbb R\setminus uD$. The scaled Green function is $G(z/u)$. The signed source $-\Delta U/(2\pi)$ there is $(\sum_{j,k}\mathcal P_1(x-y_j-kL)-b')\,dx$ on $uD$ by (2). On that set free roots and remote copies cost $o(1)$, absorbed by $b'-b_0$. The boundary bound $2\epsilon u$ is valid within the central period, but **the periodic function can be large on other real periods**. To apply this argument one must also bound the harmonic measure of those periods.

Here is that correction. By §3 we have $U\le \epsilon u+W_L$ on the entire line. For the single central copy of the barrier write $W$ as in §3.1. Then $W_L-W$ is nonnegative bounded harmonic above the line, with zero boundary trace throughout $[-L/2,L/2]$, and extends by even reflection as a continuous function. Replace $U$ in the Green identity by $U-(W_L-W)$, using even extensions. On the central real period this does not change the value, and on the real line outside it the difference is at most $\epsilon u$. In the central period its negative Laplacian divided by $2\pi$ has an additional real density bounded by $O(CB/K^2)$ by §3.2. Choose $K$ large enough that this also fits within $b'-b_0$. The superlevel-domain exhaustion and logarithmic barrier at infinity from [the subcritical upper bound, §2.3](subcritical-upper.md) now prove (5). If $G=0$, (5) is immediate.

For the value on the unshifted real axis we have
$$
 -\log|P(0)|\le U(0)
 +\tfrac12\sum_{\rm prescribed}\log(1+y_j^{-2})+O(1).
 \tag{6}
$$
Indeed $\log|P(i)|-\log|P(0)|$ is the sum of $\tfrac12\log(1+1/(y_j+kL)^2)$ over all roots and periods, by integrating the sine derivative from height 0 to 1. The free roots cost $O(1)$ by separation from each other and 0. The remote prescribed roots cost $O(Cu/L^2)$. The constant subtracted in passing from $\log|P(i)|$ to $U(0)$ only helps.

### Remove the dependence on microscopic scales

For $0<d_1<d_2$ and $t\ne0$ the following monotonicity holds:
$$
 (\mathcal P_{d_1}*G)(t)+\tfrac12\log(1+d_1^2/t^2)
 \le (\mathcal P_{d_2}*G)(t)+\tfrac12\log(1+d_2^2/t^2).
 \tag{7}
$$
For $G=0$ it is immediate. Otherwise $G(z)+\log|z|$ has no pole and is subharmonic in the plane. Its Laplacian divided by $2\pi$ is a nonnegative measure on the slits, given by $\pi^{-1}\partial_y G(x+i0)$ there, with integrable inverse square-root behavior at the endpoints and $O(|x|^{-2})$ tails by [the explicit derivative construction](subcritical-upper.md). Its mass is one by the flux at infinity. Thus $G(z)+\log|z|$ is its logarithmic potential, by the same Laplacian and growth argument as for (5) in [the subcritical construction](subcritical-lower.md). This potential increases with height above the real line, term by term. Since $G$ is the upper half-plane Poisson extension of its trace, evaluating at $z=t+id_j$ and subtracting $\log|t|$ proves (7).

For a fixed $0<d_*<1$ put
$$
 h_G(t)=(\mathcal P_{d_*}*G)(t),\qquad
 \psi(t)=\tfrac12\log(1+d_*^2/t^2).
$$
Combine (5)–(7) with $d_1=1/u$, $d_2=d_*$ to get for the cost
$$
 -\log|P(0)|\le 2\epsilon u+O(1)
 +\sum_{\rm prescribed}(h_G+\psi)(y_j/u)-b_0 u\int G .
 \tag{8}
$$
The only unbounded test function, $\psi$, is common to all configurations. It has a finite exponential integral on the sampling interval at exponent $2r<1$.

## 5. Probability of a large cost

Take the prescribed roots to be all other samples within radius $Au$ of the designated point, shifted to 0. For each fixed $u$ these approach the rate-$\rho$ Poisson process in total variation. First choose $C$ large enough that the count exceeds $Cu$ with limiting probability $\le e^{-3u}$ by the Poisson exponential moment. The choices of $B,K$ above then apply. We claim
$$
 \int_{-A}^{A}(e^{2r(h_G+\psi)}-1)\,dt
 \le 2r a(-r)\int G+o_{d_*\downarrow0}(1)
 \tag{9}
$$
uniformly in $G$. In fact Jensen's inequality bounds $e^{2r h_G}-1$ above by $\mathcal P_{d_*}*(e^{2rG}-1)$. Integrate on the entire line and use (1). To include $\psi$, first omit a small interval about zero. On the remainder $\psi\to0$ uniformly, and the previous integrals are bounded since $0\le G\le G_{(-B,B)}$. Near zero the same domination and the explicit formula for the larger slit give
$$
 h_G(t)+\psi(t)\le G_{(-B,B)}(t+id_*)+\log|t+id_*|-\log|t|
 \le C_B-\log|t|.
$$
The integrable bound by a constant times $|t|^{-2r}$ proves (9).

For fixed $d_*$ the pairs $(h_G|_{[-A,A]},\int G)$ have compact closure in the uniform norm times the ordinary real norm. This follows from $\int G\le\pi B$ and the bounded derivative of the fixed Poisson kernel. A finite net of representatives from the family with mesh $\epsilon/(1+C+b_0)$ changes the last two terms of (8) by at most $\epsilon u$ on our count event. This removes any adaptivity of the test in the probability bound.

Indeed for one fixed representative the Poisson exponential formula, obtained by conditioning on the count, gives log moment at exponent $2r$ of $\sum(h_G+\psi)(y_j/u)-b_0 u\int G$ equal to
$$
 u\rho\int_{-A}^A(e^{2r(h_G+\psi)}-1)\,dt-2r b_0 u\int G
 \le \epsilon u
$$
if $d_*$ is small enough, by (9) and $\rho a(-r)<b_0$. The finite net is fixed before $u\to\infty$. Markov's inequality and the union bound show that the cost in (8) is at most $u$ except with probability
$$
 \le \exp[-(2r-O(\epsilon))u+o(u)]
 \tag{10}
$$
in the large circle limit. The discarded large-count probability is included. Only counts and finitely many tests of the samples occur in this bound. It guarantees existence of the claimed product on their common good event, without any measurability choice of a maximizer.

## 6. Convert the local product into a spectral bound

For each fixed $u$, let $N=\lfloor m/(Ku)\rfloor$ and $L=m/N$ for large $m$, so that $Ku\le L\le2Ku$. Now the previous product repeats up to sign on the original circle. Define
$$
 F(x)=e^{\pi i d x/L}\frac{P(x)}{P(0)}
 \left(\frac1k\sum_{j=0}^{k-1}e^{2\pi i jx/m}\right)^l ,
 \quad
 l=\lceil u\rceil,\qquad k=\left\lfloor\frac{(1-b)m}{2l}\right\rfloor .
$$
The original frequencies in cycles per circle are nonnegative integers at most $dN+l(k-1)<m$. We have $F(0)=1$ and zeros at every other sample within $Au$. On the good event of (10), $|P(x)/P(0)|\le e^u$ on the real line, so $\int_0^m |F|^2\le e^{2u}m/k\ll_b ue^{2u}$. The parenthesized sum in modulus is bounded by $\min(1,m/(2k\|x\|_m))$. Taking $A$ sufficiently large depending on $b$ at the beginning, we have the deterministic envelope
$$
 |F(x)|\le e^u\left(\frac{C_b u}{\|x\|_m}\right)^l\qquad(\|x\|_m>Au),
$$
whose squared integral outside $Au$ is $O_b(e^{-24u})$ by increasing $A$. The mean sum of that squared envelope at the other samples is $\le(n/m)$ times its integral, without conditioning on anything except the central position. By Markov we can therefore require the sum of the squared values of $F$ at all other samples to be at most $e^{-10u}$ at additional exceptional probability $O_b(e^{-14u})$.

Let $P_s$ project onto eigenvalues of $V^*V$ at most $s$. The coefficient vector $c$ giving $(V^*c)_j=F(x_j)$ in centered spatial coordinates has squared norm $(n/m)\int_0^m|F|^2$. On the good event for column $i$ we have $\|V^*c-e_i\|_2^2\le e^{-10u}$. Therefore
$$
 (P_s)_{ii}\le 2s\|c\|^2+2e^{-10u}\ll_b su e^{2u}+e^{-10u}.
 \tag{11}
$$

Using only one cost threshold would lose part of the exponent. For $s=e^{-2v}$ try the integer thresholds $\lceil v/4\rceil\le u\le\lceil v\rceil$ in increasing order. Use (11) at the first success, bounding the diagonal by one if there is none. The probability of first success at $u$ above the initial threshold is at most the probability of failure at $u-1$. For any $0<r'<r$ choose $\epsilon$ sufficiently small in (10). For all large $u$ the limiting upper bound on the failure probability is then $e^{-2r'u}$. Summing, the limiting upper bound on the expected diagonal is
$$
 \ll_{b,r'} v e^{-3v/2}+e^{-10v/4}
 + \sum_{u=\lceil v/4\rceil+1}^{\lceil v\rceil}
    e^{-2r'(u-1)}\,su e^{2u} + e^{-2r'\lceil v\rceil}
 \ll_{b,r'} v e^{-2r'v}.
$$
All limits in $m,n$ here precede $v\to\infty$, so each list of thresholds is finite. By exchangeability this diagonal expectation equals the expected normalized count. Apply weak convergence to $(-s,s)$ to bound $\mu_\alpha([0,s/2])$, then let $r'\uparrow r$ and $r\uparrow p$. This proves the claimed lower bound on the logarithmic ratio. The [crowding argument](supercritical-tail.md) gives the opposite bound.
