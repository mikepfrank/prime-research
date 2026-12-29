# When do the rounded ordinates determine every step?

Finite interval calculation, 29 December 2026. [Decoder and assumptions](sequential.md) · [Saved output](cell-threshold.txt) · [Script](../../scripts/cell_threshold.py) · [Filter growth](amplification.md)

**715 bits after the binary point in each ordinate suffice, and 714 do not**, for the independent intervals and the single-step decision rule defined below. A direct run of the original decoder succeeds at 715. At 714 the first genuinely ambiguous step is 498. There is also a direct obstruction at 500 even if all 498 earlier labels are supplied.

This statement concerns a fixed filter, the full candidate set and a particular use of errors. It gives no minimum number of digits for reconstructing primes from zeta zeros in general. In particular, the points of a dyadic box are possible **measurement inputs** to this calculation. They need not be zeros of any function.

## 1. Define the uncertainty set

Use the same parameters as the [79-zero computation](sequential.md). In particular $T=200$, $\omega=176$, $\ell=\log(3/2)$, $J=352$ and $c_n=k(\log n-b)/\sqrt n$ in the centered notation of that note. For a precision $p$ let $\mathcal D_p$ be the product of the 79 closed intervals

$$
 [2^{-p}m_i,2^{-p}(m_i+1)],\qquad
 m_i=\lfloor2^p\gamma_i\rfloor .
$$

Use the known critical-line real parts and conjugates. The list, count and cell indices come from the separately checked input. Do not impose correlations among the 79 coordinates, re-evaluate zeta inside a cell, use divisibility, exclude impossible exponents by another method or propagate constraints backwards from later steps.

Fix the true earlier labels. Write $A_n(g)$ for the right side of the explicit formula after subtracting the 352 trivial terms and earlier weights, using the 79 input coordinates $g_i$ with conjugates, and dividing by $c_n$. This is the truncated estimate. For each $g$ use the original analytic allowance

$$
 E_n(g)=\frac{E_{\rm triv}+P_n\left(B_0-\sum_i 2/(g_i^2+1/4)\right)}{c_n},
 \qquad B_0=2+\gamma_{\rm E}-\log(4\pi),
$$

where $E_{\rm triv}$ is (4) in the finite argument and $P_n$ is the multiplier in (3) there times $1+1/T^2$. The [uniform check](../../scripts/audit_table.py) gives $P_n<2884$. The relevant boxes have positive allowance throughout. The model charges the **entire** residual interval $[-E_n(g),E_n(g)]$ at each step. This is a guarantee against any error within the allowance. The actual omitted terms are more structured.

The set to check at step $n$ is

$$
 \mathcal I_n(p)=\{A_n(g)+u E_n(g)\mid g\in\mathcal D_p,\ -1\le u\le1\}.
$$

It is a compact interval by continuity and connectedness. Accept a label only if exactly one element of $\{0\}\cup\{\log(n)/j:1\le j\le\lfloor\log_2 n\rfloor\}$ lies in it. Pass that label on exactly. Since each finer dyadic box lies inside the preceding one, exact uncertainty sets shrink at fixed earlier labels. Thus one successful precision and one failure immediately below it settle the threshold. For even coarser reports, the same two 714-bit input vectors of §3 remain possible and the obstruction persists.

## 2. Check the entire box without sampling

The only terms of $c_n A_n$ that depend on the ordinates are
$f_i(g_i)=-2\cos(bg_i)H(ig_i)$. Here $H$ is the centered Bessel transform. For $d=\omega^2-g^2$ and $\lambda^2=d$, differentiating (2) of the finite argument gives

$$
 \frac{d}{dg}H(ig)=\frac{g}{d}
 \left(3H(ig)-2a^2\frac{\sinh(a\lambda)}{\lambda}\right).
$$

The program uses sines when $d<0$. None of the centers used here is at the transition. For the second derivative, the original integral and positivity of the time kernel give $|f_i''|\le2R^2 H(0)$ with $R=\log(n+1)$ and $H(0)\le2a\exp(a\omega)/\omega^2$. Also the derivative of $2/(g^2+1/4)$ has modulus at most 4 on $g\ge1$.

Use the midpoints $y$ of the archived 740-bit cells as convenient expansion points. Write $s_i=f_i'(y_i)/c_n$ and let $[l_i,r_i]$ be the allowed interval for $g_i-y_i$. For $h=2^{-p}$ and $704\le p\le715$, define

$$
 \begin{aligned}
 L_0&=A_n(y)-E_n(y)+\sum_i\min(s_i l_i,s_i r_i),\\
 U_0&=A_n(y)+E_n(y)+\sum_i\max(s_i l_i,s_i r_i),\\
 \Delta&=\frac{79}{c_n}
 \left(R^2 H(0) h^2+4\cdot2884 h\right).
 \end{aligned}
$$

Taylor's theorem and the Lipschitz estimate give both inclusions

$$
 [L_0+\Delta,U_0-\Delta]\subseteq\mathcal I_n(p)
 \subseteq[L_0-\Delta,U_0+\Delta].
$$

For the inner inclusion evaluate at the two corners realizing the linear extrema, with opposite choices of residual sign. The exact range fills the interval between those outputs. The error bound is below $2^{-620}$ in all checked cases. Numerical evaluation errors are enclosed separately using FLINT at 960 bits.

The outer interval at 715 excludes every rival on every row. The least certified separation is about $0.09898$, at 256. At 714, the first 496 steps (2 through 497) are unique under the tighter test. For 498 the range extends from about $-0.316049$ to $0.818032$. The inner interval contains both zero and $\log(498)/8\approx0.776325$. The model therefore stops there.

A second run truncates the stored cell indices to 715 bits **before** doing any arithmetic with the ordinates. The ordinary 832-bit decoder finishes all 499 rows. With 714 bits it stops at 497, one step earlier than the exact interval criterion. Evaluating repeated occurrences of an uncertain input separately can enlarge an enclosure. This also accounts for the earlier 704-bit run stopping at 459 where the tighter model first becomes ambiguous at 460. The original [19-setting sweep](precision.csv) remains unchanged.

## 3. An obstruction even with the preceding answers given

Give the calculation all previous labels through 499. At 500 the sum of the absolute derivatives of the truncated estimate with respect to the 79 coordinates has binary logarithm about $714.52818$ at the chosen expansion point. This suggests testing the corners where all linear changes have the same sign.

Construct one 714-bit input vector by choosing the upper endpoint in each coordinate with positive derivative and the lower endpoint for every negative derivative. Construct a second by reversing those choices. Now discard the derivative approximations and evaluate $A_{500}$ at the two exact dyadic vectors. The check uses the hypergeometric transform and Bessel time kernel of the alternate verifier. It includes all 352 retained trivial terms and adds **no residual**.

The two enclosures give, in increasing order,

$$
 -0.39309600396667\pm 3.40\cdot10^{-15},\qquad
 1.0490131687216\pm 3.79\cdot10^{-14}.
$$

By continuity, $A_{500}$ on the line segment between the two corners takes all four values $0,\log(500)/8,\log(500)/7,\log(500)/6$. These are strict crossings and persist if endpoints are excluded. Even perfect evaluation of the truncated sum cannot remove this ambiguity from the independent input cells. The obstruction does not require a wide bound on the omitted spectrum.

The positive alternatives include exponents for which 500 is plainly not a prime power. They occur because the specified decoder intentionally uses the same full candidate list at every step. The example says nothing against removing such candidates with arithmetic side information. Nor does the proof show that false labels could fit all earlier equations simultaneously with one common vector.

## 4. How to check the claim

Use the [reproduction instructions](README.md) and run the following from the repository root.

```sh
python -B scripts/audit_table.py
python -B scripts/cell_threshold.py
```

The audit establishes the true cells and reference labels. The second program checks the [finite amplification comparison](amplification.md), computes inner and outer bounds, evaluates both corners, then repeats the ordinary decoder at 715 and 714 bits. See the [recorded output](cell-threshold.txt). The analytic estimates and implementation are open to independent review. Both programs rely on FLINT.
