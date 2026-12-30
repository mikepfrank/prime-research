# How expensive are the endpoints in the elliptic construction?

**Result for one specific presentation.** Consider the two rational endpoints in [Bhargava and Burungale, Definition 1.1 and Theorem A, version 2](https://arxiv.org/html/2611.16130v2#S1). For each fixed $0<\epsilon<288$, for almost every prime $q\in[X,2X)$, every admissible pair of endpoints has ordinary height

$$
 H_{\rm end}\ \ge\ \exp\big(\exp(X^{288-\epsilon})\big).
 \tag{1}
$$

The exceptional count is $O_\epsilon(X^{1-c_\epsilon})$ for some $c_\epsilon>0$. This is a lower bound for a system **retaining these coordinates**. It cannot be transferred to other definitions of the same set of integers. A separate upper estimate below controls only the endpoints. It does not bound the additional variables implementing the Diophantine relations.

We give two levels of argument. The elementary part, given the authors' square-denominator implication, already forces a single exponential and excludes short bit lengths on a dense set. The second exponential uses a published lower bound for nonzero linear forms in elliptic logarithms. All estimates below are asymptotic. Their constants are not practical numerical bounds. A [modified definition](two-tests.md) has much smaller bounds on the exposed variables.

## 1. The precise variables and the width

Use $F=\mathbb Q(\sqrt{13})$, $d=(1+\sqrt{13})/2$, $E:y^2=x^3-d^2x$. By [Lemmas 4.1–4.2](https://arxiv.org/html/2611.16130v2#S4) the group $\Gamma=2E(F)$ is infinite cyclic. Fix a generator $P_0$. On nonidentity points the authors use

$$
 u(P)=N_{F/\mathbb Q}(1/x(P)),\qquad
 y(P')=a+b\sqrt{13},\qquad P,P'\in\Gamma .
$$

The two points are independent choices. For input $q$ put $g=G(16q+8)$, $N=|\operatorname{num}(u(P))|$ in lowest terms, and fix $C_0$ as in Theorem A. Necessary conditions are

$$
 a\le q\le b,\qquad b-a<e^{-L},\quad L=(\log C_0)N^{24},\qquad
 M_q^2\mid N .
 \tag{2}
$$

Here $M_q$ is the product of primes above 25 with odd valuation in $g$. By the [§6 substitution](https://arxiv.org/html/2611.16130v2#S6) and [Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2), the rational $u^2/g$ must have square denominator. At a prime contributing to $M_q$, its valuation is odd, hence positive, forcing that prime into the numerator of $u$ with exponent at least $(v_p(g)+1)/2$.

**The extra factor of two.** The group used here consists of doubles. If $P=[2]\,(x,y)$ is not the identity, the tangent slope $(3x^2-d^2)/(2y)$ gives

$$
 x(P)=\left(\frac{x^2+d^2}{2y}\right)^2 .
$$

Thus $u(P)$ is the **square of a rational norm**, and its reduced numerator $N$ is a perfect square. This proves the last part of (2). In fact put $I_q=\prod_{p\mid M_q,\ (13/p)=-1}p$, with $(13/p)$ the Legendre symbol. At an inert prime, the valuation of a norm from $F$ is even since the residue degree is two. Consequently $(M_q I_q)^2\mid N$. Cancellation between the two places at a split prime does not affect the square argument.

Let $H_{\rm end}$ be the largest of 1 and the absolute numerators and positive denominators of $a,b$ in lowest terms. For $3\nmid q$ the interval cannot have zero width. If $a=b=q$ then $y(P')=2dq$. Substitution of $x(P')=dZ$ gives

$$
 Z^3-Z=4q^2/d .
$$

Since $d$ has norm $-3$, the ideal $(d)$ above 3 has valuation 1 on $d$. The right side has valuation $-1$. On the left a negative valuation must be a multiple of 3. This is impossible. Thus one endpoint differs from the integer $q$, by at least the reciprocal of its denominator, giving

$$
 H_{\rm end}> e^L .
 \tag{3}
$$

By [the elementary sextic estimate](sextic.md), $M_q\ge X^{6-\eta}$ outside $O_\eta(X^{1-\eta/12})$ integer exceptions for any $0<\eta<6$. This proves the single-exponential obstruction for primes greater than 3. The power $288$ is $6\cdot 2\cdot24$.

## 2. A quantitative elliptic logarithm input

We record the dependency since using qualitative density alone here would give no bound. Use [S. David, Théorème 2.1](https://www.numdam.org/item/10.24033/msmf.376.pdf#page=11) on a fixed real elliptic curve, identity component, with at most two point logarithms and a real period. Compare also the formulation with periods in [Bosser and Surroca, Theorem 4.2](https://arxiv.org/pdf/1208.2693#page=6). We use the following consequence.

Let $\Omega$ be a positive real period and $u_1,u_2$ bounded real elliptic logarithms of two algebraic points on the identity component. Suppose the joint field degree is bounded, the first point is fixed, and the second has canonical height $O(A)$ with $A\ge1$. For integer coefficients of magnitude at most $B\ge2$, if $\Lambda=m_1 u_1+m_2 u_2+m_3\Omega\ne0$, then

$$
 -\log|\Lambda| \ \ll\ A T\, [\log(2+T)]^4,\qquad
 T=A+\log B .
 \tag{4}
$$

For clarity, the number of logarithms in David's statement can be taken to be three, including a period as a logarithm of the identity. The constant coordinate has coefficient zero. Use $y\mapsto2y$ to pass to the $4x^3-g_2x-g_3$ normalization. Curve data and the bounded field degree contribute constants. Choose the auxiliary parameter $\mathcal E=e$, the three logarithmic height parameters sufficiently large constant multiples of $1,A,1$ (reorder if needed), and the logarithm of the coefficient parameter a sufficiently large multiple of $T$. Bounded representatives make the period-size requirements uniform. The product of height parameters on the logarithmic scale is $O(A)$. The exponent on the log-log factor is $k+1=4$ for $k=3$ on printed page 10. A zero representative can be replaced by a period, adjusting the integer period coefficient by at most a constant times $B$. The use of a fixed number of logarithms is independent of the Mordell–Weil rank of an auxiliary field.

## 3. Lower bound for any admissible endpoint pair

Write $P'=[j]P_0$ and $A=1+\log(2q)$. At the positive embedding put $y_0=(1+\sqrt{13})q$. There is a unique real point $Q_q$ on the identity branch with $y=y_0$, since $x^3-d^2x$ is strictly increasing for $x\ge d$. The point has degree at most 6 over $\mathbb Q$. Its canonical height is $O(A)$ by the cubic and the fixed-curve height comparison. The same comparison gives

$$
 h_{\rm Weil}(y([j]P_0))=3j^2\widehat h(P_0)+O(1),\qquad
 \log(2H_{\rm end})\asymp 1+j^2 .
 \tag{5}
$$

Indeed $h_{\rm Weil}(x)=2\widehat h+O(1)$ and $2h_{\rm Weil}(y)=3h_{\rm Weil}(x)+O(1)$ on the fixed curve. The sum and difference of the conjugates of $y$ recover $a,b$, and conversely $y=a+b\sqrt{13}$. The height inequalities in both directions give (5). Here $h_{\rm Weil}$ is the absolute **logarithmic** height. We use the standard quadraticity and comparison theorems in [Silverman, *The Arithmetic of Elliptic Curves*, Chapter VIII](https://www.math.brown.edu/johsilve/AECHome.html).

Now $|y(P')-y_0|\le(1+\sqrt{13})e^{-L}$. The two points on the identity branch are distinct for $3\nmid q$, by §1 and linear independence of $1,\sqrt{13}$ over $\mathbb Q$. On this branch

$$
 \frac{dx}{2y}=\frac{dy}{3x^2-d^2}.
$$

Hence the difference in real elliptic logarithms, modulo the period, has a nonzero representative of absolute value $O(e^{-L})$. It has the form $j \ell_E(P_0)-\ell_E(Q_q)+k\Omega$ with $|k|\ll 1+|j|$, where $\ell_E$ denotes a bounded real logarithm. Applying (4) with $B\asymp 2+|j|$ gives

$$
 L\ll A(A+\log(2+|j|))[\log(2+A+\log(2+|j|))]^4.
$$

If $L\ge A^3$ and $A$ is sufficiently large, either $\log(2+|j|)\ge L$ already or the logarithmic factor is $O((\log L)^4)$. In the latter case $L/(A(\log L)^4)$ dominates $A$ uniformly in this range. By (5),

$$
 \boxed{\displaystyle
 \log\log(e^e H_{\rm end})\gg\frac{L}{A(\log L)^4}.}
 \tag{6}
$$

This is uniform over all possible $P,P'$ satisfying (2), with $3\nmid q$ and the stated sizes. The right side increases with $L$ for large $L$. Take $\eta=\epsilon/96$ in the sextic estimate. Then $L\gg X^{288-\epsilon/2}$ off the exceptional set, so the fixed powers of $\log X$ are absorbed and (1) follows. The [inert-prime refinement](inert.md) shows that for every prescribed $B(X)\ge1$ with $\log B(X)=o(\log X)$ the double logarithm exceeds $X^{288}B(X)$ for a proportion tending to one, without the same power-saving exceptional estimate.

The zero-width exception on general integer inputs can be bounded without the valuation test. If $a=b=q$, equation (5) permits only $O(\sqrt{\log X})$ indices for $q\le2X$, hence that many inputs. Thus the power-saving exceptional estimate extends to the integers.

## 4. An upper bound when the first point is fixed

For $q$ and $N$ let $H_0(q,N)$ be the least endpoint height in (2) with the bracketing and width requirements alone, from points $P'\in\Gamma$. Put $A=1+\log(2q)$ as above. We claim

$$
 \log\log(e^e H_0(q,N))\ll (L+A)[\log(2+L+A)]^4 .
 \tag{7}
$$

Let $\sigma$ conjugate $\sqrt{13}$ and $\lambda=\sqrt3/d$. The map $\varphi(x,y)=(\lambda^2 x,\lambda^3 y)$ identifies $E$ with $E^\sigma$ over $F(\sqrt3)$ because $\lambda^2d=-d^\sigma$. The two fixed points $\varphi(P_0),P_0^\sigma$ are in the real identity component of $E^\sigma$ and are independent modulo torsion. Indeed changing the sign of $\sqrt3$ negates only the first point. Subtract the conjugated relation to see that the first coefficient must vanish, then the second. This is [the argument of Lemma 4.2](https://arxiv.org/html/2611.16130v2#S4).

Let $\alpha,\beta$ be their real elliptic logarithms divided by the common period, taken modulo 1. For any nonzero integer pair of sup norm at most $D\ge2$, (4) with both points fixed gives

$$
 \|h_1\alpha+h_2\beta\|_{\mathbb R/\mathbb Z}
 \ge \exp\{-C\log(2D)[\log(2+\log(2D))]^4\}.
 \tag{8}
$$

The nearest period coefficient is $O(D)$ and the form is nonzero by independence.

Write $\delta=e^{-L}$. Aim at $(a_*,b_*)=(q-\delta/4,q+\delta/4)$. On the two real circles specify the $y$-coordinates $\lambda^3(a_*+\sqrt{13}\,b_*)$ and $a_*-\sqrt{13}\,b_*$. If both are approximated to within $c\delta$ with sufficiently small fixed $c>0$, the inverse linear transformation yields $a<q<b$ and $b-a<\delta$. The indicated $y$-intervals contain images of circle intervals of radius

$$
 \rho=c'\delta/(2+q)^2
$$

about the target logarithms. This follows by integrating the invariant differential on the identity branch of $E^\sigma$, where $x=O((2+q)^{2/3})$ throughout the indicated intervals, so the logarithmic lengths on **each** side are $\gg\delta/(2+q)^{4/3}$. Decrease $c'$ if needed to have $\rho<1/4$.

Here is an explicit hitting argument. Translate two triangular functions $(1-\|v\|/\rho)_+$ on the unit circle to the desired centers and multiply them in the two variables. Each untranslated function has Fourier coefficients $\rho\,\operatorname{sinc}^2(\pi k\rho)$, with $\operatorname{sinc}(t)=\sin(t)/t$ continued at 0. Their absolute sum is 1 and the tail beyond $D$ is $O(1/(\rho D))$. The product has constant coefficient $\rho^2$ and absolute coefficient sum 1. Take $D=\lceil C_1\rho^{-3}\rceil$ so the discarded two-dimensional tail costs at most $\rho^2/4$.

For the first $J$ positive iterates of $(\alpha,\beta)$ every remaining nonconstant mode has average at most $1/(2J\|h_1\alpha+h_2\beta\|)$ in magnitude by a geometric sum. Use (8) and choose $J$ large enough for this to be at most $\rho^2/4$. This is possible with

$$
 \log J\ll (L+A)[\log(2+L+A)]^4 .
$$

The average of the product is positive, giving the required $1\le j\le J$. Equation (5) proves (7).

In particular for $3\nmid q$ along any sequence with $N\to\infty$ and $\log(2q)=N^{o(1)}$, (6) and (7) imply

$$
 \frac{\log\log\log(e^{e^e}H_0(q,N))}{\log N}\ \longrightarrow\ 24 .
 \tag{9}
$$

This matches the leading exponent **in $N$**. It does not give $N$ as a function of $q$.

## 5. How much freedom is there in $N$?

For a given integer $q$ let $N_*(q)$ be the least absolute numerator of $u(P)$ for which the rational equation (1.3) in [Theorem A](https://arxiv.org/html/2611.16130v2#S1) is soluble in the three remaining variables $s,t,z$. Existence follows from the authors' converse. Because the endpoint choices are independent of that equation and the width bound decreases with $N$, the minimum endpoint height among all their certificates is exactly $H_0(q,N_*(q))$.

We get a very loose effective order of growth on one side,

$$
 (M_q I_q)^2\le N_*(q),\qquad \log(2N_*(q))\le q^{24+o(1)}.
 \tag{10}
$$

Here is the argument for the upper bound. It suffices by [§6 of the paper](https://arxiv.org/html/2611.16130v2#S6) to take a nonzero multiple $P=[k]P_0$ with $v_2(u(P))\ge2$ and $v_p(u(P))\ge v_p(g)$ for all $p\mid g$. Indeed $0<u(P)<1/3$, $g$ is positive and $7\bmod8$, and $u^2/g$ then satisfies their sufficient square-denominator conditions.

At each place $v$ of $F$ over an odd prime $p\mid g$ of good reduction, first multiply by the order of the reduction group to reach the formal group. Its order is at most $2p^{f_v}+1$ by counting possible $x$-coordinates, with $f_v$ the residue degree. The product of these bounds over $v\mid p$ is at most $9p^2$. At the fixed bad primes and at 2 take a fixed multiplier reaching a sufficiently small formal neighborhood, using compactness. This can be done once for the point $P_0$, with the original integral equation. Ordinary multiplication preserves the neighborhood.

Normalize $v$ to have value group $\mathbb Z$. In the formal parameter $t=-x/y$, $v(1/x)=2v(t)$ and $[p]\,(t)=pt+O(t^2)$ with integral coefficients, so multiplication by $p$ raises a positive valuation by at least one. These are the usual [formal group and reduction facts, Silverman, Chapters IV and VII](https://www.math.brown.edu/johsilve/AECHome.html). For $a=v_p(g)>0$ further multiply by $p^{a-1}$. Now $v(t)\ge a$ above $p$. For the norm use $v_p(u)=\sum_{v\mid p}f_v v(1/x)$, so this more than suffices. The fixed multiplier at 2 already suffices there. Combining the multipliers gives

$$
 1\le k\ll \prod_{p^a\parallel g}9p^{a+1}
 \le 9^{\omega(g)}g^2=q^{12+o(1)}
$$

as an upper bound, since $g\asymp q^6$ and $\omega(g)=o(\log g)$ by the factorial lower bound on the product of distinct primes. Finally $h_{\rm Weil}(u([k]P_0))=O(k^2)$ by the norm and the fixed-curve comparison. This proves (10). Equations (7) and (10) give the loose upper bound $\exp(\exp(\exp(q^{24+o(1)})))$ for the least endpoint height. In particular the two exponents 288 and 24 occur at **different numbers of logarithms** in bounds as functions of $q$.

## 6. Other presentations and what the bound misses

The lower bound (1) applies to the common rational height of a polynomial system that explicitly retains these endpoints when guarding the input. It also survives fixed rational decoding of these endpoints by height inequalities, with an arbitrarily small loss in $\epsilon$. The upper bound (7) omits witnesses for the square-denominator equation, the arithmetic of indices and the Diophantine encoding of the decidable relation. We have no comparable upper bound on the full presentation.

There is a more general counting obstruction independent of David's theorem. Suppose a certificate of height $H$ decodes a fixed tuple of points in fixed finitely generated elliptic-curve groups, of total rank $r$, and the tuple pins the integer output to at most a fixed number of possibilities. Assume each point has canonical height $O(\log(2H))$, as under fixed rational coordinate decoding. Then at most $O((\log(2H))^{r/2})$ integers can occur. Indeed the canonical height on each free part is a positive definite quadratic form, and torsion is finite. Count lattice points in a ball of radius $O(\sqrt{\log(2H)})$. A polynomial bit budget covers only a power of $\log X$ such integers through $X$, too few for the [positive-density transfer](cover.md). In the endpoint example one point $P'$ already pins at most one integer because the interval has length less than one.

A related warning applies to the separate [number-field construction, Proposition 4.2](https://arxiv.org/html/2612.08971v2#S4). It requires $V=[p^m]W$ for a fixed non-torsion $W$, fixed rational prime $p$, and $m\ge|n|$ on integer input $n$. Thus $\widehat h(V)=p^{2m}\widehat h(W)$. Retaining $V$ in fixed field coordinates gives $\log H\gg p^{2|n|}$ for large $|n|$. This observation concerns the displayed variables only. Neither argument rules out a presentation with a different way to enforce integrality.

See [the rate calculation](rates.md) for what (1) forces in the positive spectral sums.
