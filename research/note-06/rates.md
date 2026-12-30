# Reading worst-case witness growth from positive spectral errors

The [near-pole criterion](pole.md) allows composites and missing primes. Here assume instead a **fixed exact** rational definition of the positive primes, with minimum [common height](cover.md) $h(p)$. We isolate what the convergence rate of [Note 04's spectrum](../note-04/rational-spectrum.md) can determine about that particular definition. No assumption on the zeros of zeta is used.

## 1. Which scale detects polynomial bit length?

Use $T=\log(1/\eta)>0$, $L_p=\log h(p)$ and $\sigma>1$. Define

$$
 W_\sigma(p)=\frac{\log p}{p^\sigma-1},\qquad
 E_T(p)=\frac1{1+\exp(2(T-L_p))},\qquad
 D_{\sigma,k}(T)=\sum_p W_\sigma(p)E_T(p)^k
$$

for any fixed positive integer $k$. At $k=1$ this is exactly $D_\sigma(e^{-T})$ from Note 04. At higher orders it is a positive moment of the same pointwise error. For each $A\ge1$,

$$
 \log(2h(p))\ll(\log(2p))^A
 \quad\Longleftrightarrow\quad
 D_{\sigma,1}(T)=O\big(\exp(-c T^{1/A})\big)
 \quad\text{for some }c>0.
 \tag{1}
$$

The same holds with the positive weights $1/(\pi^2(p-1/2)^2)$, giving the error of the entire function at $1/2$. Thus even **one real sample** of the convergence error suffices, provided its entire tail in $T$ is known.

**Proof.** In the forward direction split at $L_p=T/2$. Below this value $E_T(p)\le e^{-T}$. Above it $p\ge\exp(c' T^{1/A})$ for large $T$. Both weight choices have tails bounded by a fixed negative power of this cutoff, even by summation over integers. For the reverse direction evaluate at $T=L_p$ when large. One term gives $D_{\sigma,1}(L_p)\ge W_\sigma(p)/2$. Both choices of weight are bounded below by a fixed negative power of $p$, so $L_p^{1/A}\ll\log p$.

For a fixed system with integer-valued rational projection, an elementary height bound also gives $p\le C h(p)^D$ on its prime outputs, for some fixed $C,D$. Substitute the witness tuple and clear its common denominator in each equation. At least one resulting polynomial in the input is nonzero, since otherwise the same tuple would work at every rational input. Its integer coefficients are $O(h^D)$ for $D$ the maximum auxiliary degree. Apply the elementary polynomial root bound. This explains the baseline $A=1$. Polynomial magnitude is strictly stronger as a requirement than polynomial bit length.

## 2. An exact rate formula, including rare large costs

For $0<\beta\le1$ let

$$
 c_{\sigma,k}(\beta)=
 \liminf_{T\to\infty}\frac{-\log D_{\sigma,k}(T)}{T^\beta},\qquad
 a_\sigma(\beta)=\sup\left\{a\ge0:\sum_p W_\sigma(p)e^{aL_p^\beta}<\infty\right\}.
$$

Then

$$
 c_{\sigma,k}(\beta)=
 \begin{cases}
 a_\sigma(\beta),&\beta<1,\\
 \min(2k,a_\sigma(1)),&\beta=1 .
 \end{cases}
 \tag{2}
$$

**Proof.** If the moment at $a$ is finite, use $T^\beta\le L_p^\beta+(T-L_p)_+^\beta$ and $E_T(p)^k\le e^{-2k(T-L_p)_+}$. The factor $\exp(a u^\beta-2ku)$ is bounded on $u\ge0$ for $\beta<1$, or for $\beta=1$ and $a\le2k$. This gives one direction. Conversely, if $0<a<b<c_{\sigma,k}$, then for large $T$

$$
 \sum_{L_p\ge T}W_\sigma(p)\le2^k D_{\sigma,k}(T)\le2^k e^{-b T^\beta}.
$$

Integrate this tail against $a\beta T^{\beta-1}e^{aT^\beta}$ to get a finite moment at $a$. A single fixed prime gives the ceiling $2k$ at $\beta=1$. The argument takes suprema and requires no assertion at the endpoint. $\square$

## 3. Recovering the worst-case coefficient

Let $R_\beta=\limsup_{p\to\infty} L_p^\beta/\log p$, in the extended nonnegative reals. Then

$$
 \frac{\sigma-1}{R_\beta}\le a_\sigma(\beta)\le\frac{\sigma}{R_\beta},
 \qquad
 \boxed{\lim_{\sigma\to\infty}
 \frac{c_{\sigma,\lceil \sigma^2\rceil}(\beta)}{\sigma}
 =\frac1{R_\beta}.}
 \tag{3}
$$

Use $1/0=\infty$, $1/\infty=0$. If $a R_\beta<\sigma-1$, compare the moment to a convergent series over the integers. If $aR_\beta>\sigma$, infinitely many individual terms fail even to tend to zero. These arguments give the bounds, also in the extreme cases by direct comparison for $a>0$. Equation (2) gives the limit. The higher moments remove the fixed-prime ceiling for $\beta=1$. For $\beta<1$, $k=1$ already suffices. This is an iterated limit, first in $T$ for fixed parameters and then in $\sigma$.

For example a family with $L_p\sim C(\log p)^A$ for **all** large primes, $A\ge1$, has $a_\sigma(1/A)=(\sigma-1)/C^{1/A}$ by the prime number theorem. In contrast, a sparse sequence of exceptional prime heights can affect the limsup in (3) while barely affecting typical windows. A finite plot of decay cannot distinguish these asymptotic possibilities.

## 4. How slow is the spectrum with the elliptic endpoints?

Suppose the exact prime presentation retains the two [Bhargava–Burungale endpoints](endpoints.md) guarding the input. For $T$ sufficiently large set

$$
 X=\left\lceil(2\log T)^{1/288}\right\rceil .
$$

For all but a vanishing fraction of primes $p\in[X,2X)$ the [inert-prime bound](inert.md) with a constant multiplier of 2 gives $\log h(p)\ge\exp(X^{288})\ge T^2$. Hence $E_T(p)\ge1/2$. By the prime number theorem

$$
 D_{\sigma,1}(T)\gg_{\sigma} X^{1-\sigma},
 \qquad
 \mathcal A_{e^{-T}}(1/2)-\mathcal A_0(1/2)
 \gg \frac1{X\log X}.
$$

In particular neither error has a stretched-exponential bound in $T$ of any positive exponent. This conclusion is a lower bound on the errors of the indicated presentation. It gives no upper bound for the additional Diophantine variables. Even the elementary single-exponential obstruction in [§1 of the endpoint note](endpoints.md) suffices to rule out (1) for every fixed $A$.

## 5. How the two spectral questions differ

The positive deficit here follows from exact prime support. With spurious positive outputs, subtracting a sum over all certified integers from $-\zeta'/\zeta$ can cancel missed prime weight. In [the near-pole test](pole.md), the explicit formula instead **selects the overlap with primes** and permits spurious integer outputs. The transfer argument then needs only a positive share, while (1) measures the worst case for a specified prime definition. These two formulations require different input hypotheses.
