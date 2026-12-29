# How much spectral weight lies near zero?

**Research checkpoint · 29 December 2026.** These are candidate proofs and numerical stress tests for independent review. They concern the linear filter problem. The [separate nonlinear estimator](note-02/zero-only.md) is outside this model.

## Why a second threshold appears

After the sieve, let $\delta$ be the fraction of residue classes left. Write $\alpha=c/(\pi\delta)$ for the ratio of the filter's width to critical width. The [finite problem](audit-02.md) has a rank-imposed mean-square error floor $(1-\alpha)_+$. To get down to this floor one must invert all the positive modes. Modes with exceptionally small positive eigenvalues may therefore decide how much energy is needed, even if their total fraction is tiny.

The [comparison theorem](spectral-limit.md) proposes that the sparse arithmetic limit has the same spectral law as a rectangular Vandermonde matrix with independent uniform phases. Let $\mu_\alpha$ be that law and $M_\alpha(s)=\mu_\alpha((0,s])$. The candidate formulas are
$$
 a(z)=\frac2\pi\int_0^\infty e^{-2zv}\operatorname{sech}v\,dv,\quad z>-1/2,\qquad
 a(z_\alpha)=\alpha .
$$

| Relative width | Proposed positive spectral mass as $s\downarrow0$ | Mechanism |
| --- | --- | --- |
| $0<\alpha<1$ | $s^{z_\alpha+o(1)}$ | A sparsely sampled interval admits a localized polynomial. |
| $\alpha=1$ | $\asymp1/\log(1/s)$ | Count fluctuations force interpolation costs on many scales. |
| $\alpha>1$ | $s^{-z_\alpha+o(1)}$ | A crowded interval forces nearly dependent columns. |

The integral is strictly decreasing. The exponents describe a logarithmic limit, without determining a power-law prefactor. In particular the positive first inverse moment changes behavior at
$$
 \alpha_* = a(1)=\frac4\pi\int_0^1\frac{t^2}{1+t^2}\,dt=\frac4\pi-1\approx0.27323954.
$$
Below $\alpha_*$, the limiting error floor should be attainable with a finite scaled budget. Above it, every finite budget leaves excess error. **The case $\alpha=\alpha_*$ remains undecided.** For the prime model this means a second width coefficient $(4-\pi)\delta$, below the rank transition $\pi\delta$. The first limit in the prime-model mean-square calculation is always taken with the modulus fixed. The energy conclusions pertain to the subsequent sparse limit. They would not justify replacing a finite inverse trace by a limiting one.

For a numerical example, at half critical width the proposed floor is $1/2$. The positive inverse moment still diverges, so the best error with bounded energy remains strictly greater than $1/2$. At one quarter of critical width the floor rises to $3/4$, but the proposed limiting budget needed to attain it is finite.

## What to scrutinize

1. [Below critical width](subcritical-tail.md) gives the statement and budget implications. The [upper estimate on mass](subcritical-upper.md) proves a Green function inequality on a finite union of intervals, passes from small sample values to nearby complex zeros, and translates that constraint to a probability bound. Its [reverse estimate](subcritical-lower.md) transfers roots of an extremal polynomial to the surviving samples. The available density of exterior roots is just sufficient at the proposed exponent.
2. [At critical width](critical-energy.md) the proof uses dyadic replacements and principal minors. This proof is independent of the proposed exponents at other widths. Substituting $\alpha=1$ into the power formula would lose the logarithmic rate.
3. [Above critical width](supercritical-tail.md) the lower estimate comes from a localized nearly dependent vector. The [upper estimate](supercritical-upper.md) adds freely chosen roots, controls their effect and treats the repeated copies in the auxiliary period. The correction in §4 is needed because the other periods can have large boundary values.
4. The [earlier bounds](off-critical-energy.md) have simpler proofs and weaker exponents. In particular, requiring a completely empty interval below critical width gives only $1/(\pi\alpha)$. The tilted density in the new construction allows some samples, reducing the probability cost enough to change the threshold.

Throughout, the common random model has $m$ consecutive Fourier frequencies, $n$ independent phases, $m/n\to\alpha$, and entries of modulus $1/\sqrt n$. The eigenvalue distribution counts all $n$ column modes. Computations below remove the $n-m$ exact zero modes when $m<n$. The scripts and tables are diagnostic. They cannot decide the logarithmic limits.

For the separate question of the smallest positive eigenvalue and the unregularized trace at finite dimensions, see the [random-matrix estimates](random-extremes.md) and the [primorial cost calculation](primorial-energy.md). Their different scales at critical width illustrate why the comparison of weak limits cannot answer that question.

## Numerical checks

Run the following commands from the project root with [the Python dependencies](../requirements.txt) installed.

```sh
python -B scripts/check_subcritical.py
python -B scripts/check_slits.py
python -B scripts/check_deep_tail.py
```

* [Integral and root tests](subcritical-check.txt) from [check_subcritical.py](../scripts/check_subcritical.py) compare quadrature with the digamma formula for $a$, check the entropy identity and test 205 half-strip normal derivatives. A deterministic example moves up to 1,282 polynomial roots. At $R=1024$ and exterior cutoff $A=32$, the log growth per unit radius was 1.88976 against the infinite-cutoff prediction 1.83455. The independently integrated truncation correction was 0.05575, leaving a residual of $-0.00055$. At $A=512$ the correction fell to 0.00620. The maximum outside is tested only on a mesh.
* [Slit and interpolation diagnostics](slit-check.txt) from [check_slits.py](../scripts/check_slits.py) integrate the real Green derivative on four disconnected sets at three powers. They test the signs of both inequalities, compare 15 normal-derivative corrections from distant periods using two formulas, and check 840 finite slit Jensen bounds. Coordinate exchanges on a grid provide a diagnostic for the free roots, without certifying a global maximizing configuration.
* The initial Monte Carlo comparison in [the first report](subcritical-check.txt) gave larger slopes than predicted at $\alpha=0.6$ and $0.8$. The [follow-up](deep-tail-check.txt) from [check_deep_tail.py](../scripts/check_deep_tail.py) uses a new seed and direct singular values down to $10^{-12}$, corresponding to eigenvalue cutoffs down to $10^{-24}$. Each slope is a log count ratio divided by the log cutoff ratio. Parentheses in the report give paired sampling standard errors. They exclude finite-size, finite-scale and numerical errors.

| $\alpha$ | $n$ | Predicted exponent | $10^{-3}$ to $10^{-6}$ | $10^{-6}$ to $10^{-12}$ | $10^{-12}$ to $10^{-18}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.80 | 1200 | 0.1049 | 0.1474 | 0.1284 | 0.1265 |
| 0.90 | 600 | 0.0472 | 0.1021 | 0.0784 | 0.0676 |
| 1.25 | 1200 | 0.0875 | 0.1257 | 0.1042 | 0.0942 |
| 1.60 | 600 | 0.1674 | 0.1914 | 0.1827 | Too few observations |

The observed slopes on these ranges remain above the proposed limits. For example, the $\alpha=0.9$ gap on the third range is much larger than the reported sampling standard error. The decrease across scales is compatible with a slow approach, but there is no proved finite-scale correction here. Only nine observations remained at $10^{-24}$ for $\alpha=0.8$, $n=1200$. Those counts do not support a precise fit. The full files include the additional sample sizes and the sparsest bins.
