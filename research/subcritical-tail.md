# The positive spectral tail below critical width

**Proposed theorem for independent review · 29 December 2026.** The argument gives an exponent, with no claim to a prefactor or to convergence of any particular finite inverse trace. It sharpens the estimates in [the first off-critical argument](off-critical-energy.md). The [comparison theorem](spectral-limit.md) is the only input needed to transfer it to reduced residues. The random-matrix proof can be read on its own.

## Statement

Let $0<\alpha<1$. Put $\rho=1/\alpha$ and let $p=p(\alpha)>0$ be the unique solution of
$$
 \alpha=a(p),\qquad
 a(p)=\frac2\pi\int_0^\infty \frac{e^{-2pv}}{\cosh v}\,dv
     =\frac4\pi\int_0^1\frac{t^{2p}}{1+t^2}\,dt .
 \tag{1}
$$
The function decreases continuously from 1 to 0. For the spectral law $\mu_\alpha$ of the comparison theorem, write $M_\alpha(s)=\mu_\alpha((0,s])$. Then
$$
 \boxed{\displaystyle\lim_{s\downarrow0}\frac{\log M_\alpha(s)}{\log s}=p(\alpha).}
 \tag{2}
$$
The positive spectrum excludes the atom $1-\alpha$ at zero. In the linear model, $\alpha=c/(\pi\delta)$ is the fraction of critical bandwidth. The limits defining the law are taken **before** $s$ goes to zero.

The following consequences explain the relevance to the prime filters.

* On $(0,\infty)$ the limiting inverse moment of order $r>0$ is finite if $\alpha<a(r)$ and infinite if $\alpha>a(r)$. Equality is undecided by (2).
* In particular the threshold for the first inverse moment is
  $$
   \alpha_* = a(1)=4/\pi-1=0.27323954\ldots .
  $$
  Below $\alpha_*$ a finite scaled budget suffices to reach the limiting infimal error $1-\alpha$. Above $\alpha_*$ and below 1, every finite budget costs strictly more error.
* For $\alpha_*<\alpha<1$ the excess error at scaled budget $B$ satisfies
  $$
     E_\alpha(B)-(1-\alpha)=B^{-p/(1-p)+o(1)}\qquad (B\to\infty).
  $$
  The critical-width law itself is [logarithmic](critical-energy.md).

The first claim follows by integrating the distribution function near zero. For the second use [the dual formula](spectral-limit.md). The right slope of $J_\alpha$ at zero is $\int_{x>0}x^{-1}d\mu_\alpha(x)$ by monotone convergence. The error equals the floor exactly when $B$ is at least this slope. For $0<p<1$, splitting the integral of $t/(x+t)$ into $x\le t$ and doubling intervals above $t$ gives $J_\alpha(t)-(1-\alpha)=t^{p+o(1)}$. Bound it above and below by constant multiples of $t^{p-\epsilon}$ and $t^{p+\epsilon}$ respectively, with $0<p-\epsilon<p+\epsilon<1$. Optimizing after subtracting $tB$ and then taking $\epsilon\downarrow0$ gives the third claim.

## Proof map and normalization

Let $n$ independent uniform points $x_i$ lie on a circle of length $m$, with $m/n\to\alpha$. Use the $m$ rows $0\le k<m$ of $V_{ki}=n^{-1/2}e^{-2\pi i k x_i/m}$. The $m$ eigenvalues of $S=VV^*$ are the positive eigenvalues of $V^*V$ almost surely. Their expected counting measure divided by **$n$** tends weakly to the positive part of $\mu_\alpha$, by subtracting the known nullity. A unit vector of coefficients represents a function
$$
 f(x)=m^{-1/2}\sum_{k=0}^{m-1}c_k e^{2\pi i(k-(m-1)/2)x/m}
$$
of squared integral one over a period. The centering phase allows antiperiodicity, which does not affect absolute values. Evaluation has norm one. Its Rayleigh quotient for $S$ is $(m/n)\sum_i |f(x_i)|^2$.

There are two estimates, in opposite directions because $\log s<0$.

1. [The upper bound on mass](subcritical-upper.md) shows $\liminf\log M_\alpha(s)/\log s\ge p$. A function small at every local sample has to have many actual zeros where its logarithm is large. A slit-domain inequality turns this constraint into a probability bound. A local trace argument applies it to all low eigenvalues at once.
2. [The lower bound on mass](subcritical-lower.md) shows $\limsup\log M_\alpha(s)/\log s\le p$. A deficient interval with a specific nonuniform density gives the matching probability. We move some roots of a Chebyshev polynomial into the interval to annihilate all samples there. The remaining roots still control its size outside.

The same function $g(t)=\operatorname{arccosh}(1/|t|)$ for $|t|<1$ enters both arguments. It is the Green function with pole zero in the plane cut along the real rays outside $(-1,1)$. The rare density in the second argument is
$$
 q(t)=\rho e^{-2p g(t)}.
$$
It is strongly depleted at zero and approaches the ordinary density at either edge. Forcing the entire interval to be empty would give only the exponent $1/(\pi\alpha)$ of the earlier bound. The gain from allowing some points is strict because $\operatorname{sech}v<1$ for $v>0$ in (1).

## Scope

The proposed value $\alpha_*$ concerns the limiting positive inverse moment. Weak convergence alone is insufficient for convergence of unregularized finite inverse moments. The distinction is important for moduli with exceptionally small eigenvalues. All assertions about finite budgets use the bounded transforms at fixed $t>0$ before optimizing. Neither argument averages the original prime spectrum over a growing modulus during the $X\to\infty$ step.
