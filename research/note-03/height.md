# How much height does a sequential explicit formula need?

Candidate proof, 29 December 2026. This refines [the finite calculation](sequential.md). The added convolutions are used only for the asymptotic result.

The [companion on amplification](amplification.md) gives a shorter proof of the lower bound in §6, including a finite constant. It also studies the best possible peak magnitude at a prescribed height.

## 1. Claim and scope

For each fixed $C>1/2$, a complete list of the actual nontrivial zeta zeros through height

$$
 T_X=C\sqrt{X\log X}
$$

suffices at high precision to recover all $\Lambda(n)$ for $2\le n\le X$ by the triangular procedure, for sufficiently large $X$. Riemann–von Mangoldt gives asymptotically

$$
 \frac{C}{4\pi}\sqrt X(\log X)^{3/2}
$$

positive entries. A sufficient number of bits after the binary point per coordinate is $O_C(\sqrt X(\log X)^{3/2})$. Both real and imaginary parts are inputs. RH is unnecessary. Counting entries leaves out precision and arithmetic cost. The product of the two stated budget scales is of order $X(\log X)^3$.

Section 6 gives a lower bound with the same leading constant $1/2$ for a specified type of absolute tail estimate. It assumes compact support in $[0,\log(n+1)]$ and an error budget that pays at least a constant times the continuous integral of the absolute transform beyond the cutoff. The actual discrete sum can behave differently. No lower bound on arbitrary recovery procedures follows.

## 2. The simpler kernel already gives the order

In (1)–(4) of [the finite argument](sequential.md) write $L=\log n$, $R=\log(n+1)$, $\delta=R-L$. Set $T=C\sqrt{nL}$, $\omega=T/2$, $\ell=\log(3/2)$ and $q=\sqrt3/2$. At the last unknown,

$$
 r=\sqrt{\delta(L-\ell)}\sim\sqrt{L/n},\qquad
 \omega r=(C/2+o(1))L .
$$

The [fixed-order Bessel asymptotic](https://dlmf.nist.gov/10.40#i) gives $c_n=r I_1(\omega r)/(\omega\sqrt n)=n^{C/2-3/2+o(1)}$. Even using the entire Hadamard mass in (3) gives $E_{\rm zeros}\le n^{(1+1/q)/4+o(1)}$. Taking $C=5$ gives error after division $o(1/L)$. The trivial tail can be made arbitrarily small. This proves the order of the height bound.

To improve the constant we start with $I_0$, suppress a band of frequencies by one-sided convolution and use a classical zero-density estimate at higher frequencies.

## 3. Construction for every fixed $C>1/2$

Use the log coordinate $t$ directly. For continuous $k$ supported in $(0,R]$, vanishing at $R$ with derivative of bounded variation, put

$$
 G(z)=\int k(t)e^{zt}\,dt .
$$

Then (1) of the finite argument holds with $F(s)=G(s-1/2)$ and arithmetic weights $k(\log m)/\sqrt m$. For large $n$ set

$$
 \begin{aligned}
 T&=C\sqrt{nL},& \omega&=(1-1/L)T,& U&=n/L^4,& m&=\lceil L^2\rceil,\\
 h&=1/(nL),& d&=4L/U,& a&=(R-1)/2,& b&=(R+1)/2 .
 \end{aligned}
$$

Start with

$$
 k_0(t)=\mathbf 1_{[1,R]}(t)\, I_0\left(\omega\sqrt{(t-1)(R-t)}\right),
$$

interpreted as zero outside the indicated interval. Let $\mu,\nu$ be the pushforwards under $v\mapsto-v$ of the densities $h^{-1}\mathbf 1_{[0,h]}(v)$ and $Ue^{-Uv}\mathbf 1_{[0,d]}(v)$ respectively. Put

$$
 k=k_0*\mu*(\delta_0-\nu)^{*m}
$$

where $\delta_0$ is a unit mass at zero. A shift contributes $k_0(t+v)$. The support lies in $[1-h-md,R]\subset[1/2,R]$ eventually. The box removes the jumps, giving a continuous function whose derivative has bounded variation. Further convolution by finite measures preserves this regularity. The kernel can change sign.

**Value at the last integer.** Near the right endpoint $k_0$ decreases towards 1 before dropping to zero. On $[L,L+h]$ its Bessel argument is at least $\omega\sqrt{(L-1)(\delta-h)}=(C+o(1))L$. Its change over this interval is $O(1)$, since $h/\delta=O(1/L)$. Averaging $e^{x\cos\theta}$ shows $0\le I_0'(x)\le I_0(x)$ for $x\ge0$. Hence $(k_0*\mu)(L)\gg k_0(L)$. The absolute contribution of all nonconstant terms in the binomial convolution is at most

$$
 k_0(L)\sum_{j=1}^m {m\choose j}(U\delta)^j
 \le k_0(L)\big(e^{mU\delta}-1\big)=o(k_0(L)).
$$

Every shift must individually be at most $\delta$ to contribute. Thus $k(L)=n^{C+o(1)}$ and $k(L)>0$ eventually.


## 4. The omitted spectrum

For $z=x+i\gamma$ with $|x|\le1/2$ put $\lambda^2=\omega^2+z^2$. The sphere integral of the finite argument and the convolution give

$$
 G(z)= e^{bz}\frac{2\sinh(a\lambda)}{\lambda}
       \frac{1-e^{-hz}}{hz}
       \left(\frac{z+U e^{-(U+z)d}}{U+z}\right)^m .
 \tag{5}
$$

Use removable limits where necessary. Denote the box factor by $J$ and the factor inside the power by $P$. We have $|J|\ll\min(1,1/(h|\gamma|))$. Also $|U+z|^2-|z|^2=U^2+2Ux>0$, so $|P|\le 1+O(n^{-4})$ uniformly, and $|P|\le 4/5$ on $|\gamma|\le U$ eventually. These estimates include the truncation at $d$.

**From $T$ to $U$.** For $T<|\gamma|\le U$ the bounds on $\lambda$ in §3 of the finite argument give $|\Re\lambda|=O(\sqrt L)$ and $|\lambda|\gg T/\sqrt L$. Thus the size before $P^m$ is at most $\exp(O_C(L^{3/2}))$. Multiplication by $(4/5)^m$ beats every power of $n$, even after summing $O(U\log U)$ zeros.

**Above $U$.** Now $|\lambda|\gg|\gamma|$ and $|\Re\lambda|\le |x|(1+O(T^2/U^2))$. Since $L T^2/U^2=o(1)$, $b-a=1$ and $b+a=R$, equation (5) implies

$$
 |G(\rho-1/2)|\ll
 \frac{n^{(\beta-1/2)_+}}{|\gamma|}
 \min\big(1,1/(h|\gamma|)\big),\qquad \beta=\Re\rho .
 \tag{6}
$$

For $Y\ge U$, the sum of the numerator over $Y<|\gamma|\le2Y$ is $O_\epsilon(Y^{1+\epsilon})$ for every $\epsilon>0$, uniformly in $n$. For a fixed $\sigma\in(1/2,1)$, [Ingham's bound as stated in Guth–Maynard (1.2)](https://arxiv.org/pdf/2405.20552#page=2) has exponent

$$
 3(1-\sigma)/(2-\sigma)\le1-\tfrac43(\sigma-1/2).
$$

Split $[1/2,1]$ into a fixed finite mesh of size at most $\epsilon/8$ and use the left endpoints in the count. At $1/2$ use the total zero count. As $n\le Y^{1+\epsilon/8}$ eventually, the largest weight in a bin is at most $Y^{(1+\epsilon/8)(\sigma-1/2+\epsilon/8)}$. For $0<\epsilon<1$ the exponent saving absorbs this up to $Y^{\epsilon/2}$. Only finitely many fixed-$\sigma$ estimates are needed. Zeros to the left of the line have weight 1.

Summing (6) dyadically first up to $1/h$ and then above it gives $O_\epsilon((1/h)^\epsilon)$ for $0<\epsilon<1$. The omitted sum of absolute values is therefore bounded by $n^{o(1)}$. The same bound holds for $\int_{|\gamma|>T}|G(i\gamma)|\,d\gamma$ by the real-axis estimates. The error in $\Lambda(n)$ is at most $n^{1/2-C+o(1)}=o(1/L)$, small enough to choose the unique member of the allowed set.

## 5. Precision and quantifiers

The absolute integral of $k$ is at most $2a\,e^{a\omega}2^m$ by total variation of the convolution factors. On $|\Re z|\le1$, $G$ and its first derivative are consequently bounded by $(1+R)e^R\,2a e^{a\omega}2^m$. Since $t\ge1/2$ on the support, the trivial tail after $J_0$ terms is $O(e^{-J_0}\|k\|_1)$. Choosing $J_0$ and the number of bits after the binary point sufficiently large multiples of $\sqrt n L^{3/2}$ controls both this tail and the accumulated input perturbations from a polynomial number of zeros. Arithmetic operations and evaluating the time-side convolutions require their own precision. They involve finite integrals with known endpoints and smooth pieces. No bit-complexity bound is asserted.

For the initial finite segment one may choose larger cutoffs and higher precision independent of $X$. For example, for fixed $n$ use the positive kernel in §2 with fixed $\omega$ and increase $T$ and $J$ until (3)–(4) of the finite argument are small, using the subtracted Hadamard mass which tends to zero. This requires no prime labels as seeds. For sufficiently large $X$ the common budget at $X$ absorbs that finite cost. One may use the entire supplied list at each step and bound the subset still omitted by the estimate at $T_n$. This avoids ambiguity at inner cutoffs. The theorem supplies no operational starting value for the sharpened filter.


## 6. An obstruction for absolute tail estimates

Let $k$ be any continuous, piecewise smooth test supported on $[0,R]$ with derivative of bounded variation. Put $A=R/2$, $s=L-A=A-\delta$, $r=\sqrt{A^2-s^2}=\sqrt{L\delta}$ and

$$
 H(z)=\int_{-A}^A k(A+u)e^{izu}\,du,\qquad
 M_T=\int_{|x|>T}|H(x)|\,dx .
$$

For all sufficiently large $n$ and every $T>0$, with an absolute implied constant,

$$
 |k(L)|\ll e^{Tr} M_T .
 \tag{7}
$$

**Proof.** In the plane slit along the two real rays $|x|\ge T$, let $p(z)=\sqrt{T^2-z^2}$ with positive real part. Then $\Re p(z)\ge|\Im z|$ by squaring. Set $B(z)=H(z)e^{-A p(z)}$. Integration by parts twice gives $B(z)=O_k(|z|^{-2})$ at infinity. The endpoints of the slits are bounded. On each ray the jump of $B$ has modulus at most $2|H|$. Cauchy's formula on the slit plane, letting the large circle and the two endpoint circles disappear, gives for $y>0$

$$
 \sup_x |B(x-iy)|\le M_T/(\pi y),\qquad
 \int_{\mathbb R}|B'(x-iy)|\,dx\le M_T/y .
$$

The second bound uses $\int_{\mathbb R} ((x-u)^2+y^2)^{-1}dx=\pi/y$.

Move the inverse Fourier integral to $z=x-iy$. Its integrand is $e^{i\delta z} e^{A(p(z)-iz)} B(z)$. Choose $y=\max(1/\delta, Ts/r)$. Eventually $y\ge2T$, $|p|\gg |z|$ and $|p+iz|\ge |z|$ on this line because the real and imaginary components of the two summands have matching signs. Thus

$$
 |p'-i|=\frac{T^2}{|p||p+iz|}\ll \frac{T^2}{x^2+y^2}.
$$

Also $\Re p\le\sqrt{T^2+y^2}$, directly from $|T^2-z^2|\le T^2+|z|^2$. Integration by parts against $e^{i\delta x}$ now bounds the inverse by

$$
 \ll M_T e^{A\sqrt{T^2+y^2}-sy}
      \frac{1+A T^2/y}{\delta y}.
$$

When $y=Ts/r$ the exponent is exactly $Tr$. When $y=1/\delta\ge Ts/r$, it is at most $1+AT^2/(2y)=O(1)$, since $AT^2/(\delta y^2)\le A(A+s)/s^2=O(1)$. This last inequality holds in both cases, and $\delta y\ge1$. This proves (7).

**Consequence.** Suppose a step at $n$ has $k(L)\ne0$ and uses a raw error allowance $E\ge c M_T$ for some absolute $c>0$. To have $\sqrt n E/|k(L)|=O(\log n)$ it is necessary that

$$
 Tr\ge \tfrac12\log n-\log\log n-O(1),\qquad
 T\ge(1/2-o(1))\sqrt{n\log n}.
$$

One can charge both the continuous integral and the discrete absolute sum in §§3–4, so the leading constant is sharp within this class. This argument assumes a local budget at the last coefficient. It allows arbitrary signs but does not exclude improvements using cancellation on the actual zeros, several tests together, a different support constraint or other arithmetic information.
