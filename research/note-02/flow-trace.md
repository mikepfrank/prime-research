# Can the point model reproduce our zero sums?

Reading note and conditional deduction, 29 December 2026. The references below use [constantterm/gln at 2e2c0bf](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474). See [Andrew Sutherland's verification record](https://math.mit.edu/~drew/gln/) for the changing state of the checks. I read selected statements and proof entry points. I have not rebuilt the project or audited the full proofs. The argument here takes the indicated statements as hypotheses.

## Which declarations matter?

* [Results.Definitions](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Definitions.lean#L59-L60) gives the proof entry point for `points_are_zeros_definition`. The [points](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L18877-L18901) live in the author's model. For instance the [dense family in PairsSpan](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L18988-L18996) uses commuting endomorphisms satisfying $y^2=x^3-x$. We have no identification of these points with the rational witnesses of the [first paper](../../source/proof.tex).
* [Results.Main](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L132-L137) includes Mathlib's ordinary Riemann hypothesis as a separate conjunct. It calls [GaussianFoundations.Main.riemann](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/Foundations/RiemannHypothesisAndCodes.lean#L9-L17). A [smaller matrix](shorter-window.md) already follows from a finite portion of this hypothesis.
* The [pair statement](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L22069-L22073) tensors local parameters at a common place. The [prime sum estimate](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L19933-L19939) sums over one place at a time. I see no direct estimate here for the fixed additive shift in [§8, equation (4)](../../source/proof.tex#L280-L294).

## Extracting the zeta component

Assume the [existence and implication clauses](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L19015-L19042). Choose the hard example and its data. `PointsAreZeros` gives `RationalPointsTheorem.exists_H1` and, for that Hilbert space, `TheoremB.discrete`. The characteristic-zero and hardness clauses allow `ZerosArePoints` to give [the multiplicity equality](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L19008-L19010).

Write $p$ for the position homomorphism on the [flow group](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L10684-L10730), $r$ for its central real section, $K=\ker p$ and $U$ for the unitary action. Average over the compact group $K$ with probability Haar measure. This gives the orthogonal projection $P_K$ onto the fixed vectors. It commutes with $U_{r(t)}$.

**Why project first?** The [copies in the discrete decomposition](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L18904-L18916) have a compact factor and a real frequency. On $r(t)$ the compact factor is the identity, so each vector in a copy transforms by $e^{i\gamma t}$ for some real $\gamma$. By [the density clause and the definition of eigen](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L18959-L18996), projecting their span gives a dense span in $H^K$. Since $z=r(p(z))k$ for some $k\in K$, the frequency space in $H^K$ is exactly the joint eigenspace

$$
 e^{p(z)/2}U_z v=e^{(1/2+i\gamma)p(z)}v\qquad(z\in Z).
$$

Its dimension equals the order of the completed zeta function at $1/2+i\gamma$. Distinct frequencies are orthogonal. Taking the full space without $P_K$ could include other compact types.

## The Gaussian operator

Use $L,a,h,l,F_l$ from [the estimator](zero-only.md). On vectors define

$$
 A_l=\int_{\mathbb R}
 e^{-h((t-L)/a)^2+i\pi l(t-L)/a+t/2}\,U_{r(t)}P_K\,dt .
$$

The absolute scalar weight is integrable, so this strong integral defines a bounded operator. On a frequency space it is multiplication by $F_l(1/2+i\gamma)$, by the change of variable $x=e^t$ in the Mellin integral. It vanishes on the orthogonal complement of $H^K$. Gaussian decay in $\gamma$ and the usual $O(Y\log(2+Y))$ zero count make the diagonal absolutely summable. Thus $A_l$ is trace class. Under ordinary RH,

$$
 \operatorname{Tr} A_l=\sum_{\rho}F_l(\rho),\qquad
 \operatorname{Tr}(Q_T A_l)=\sum_{|\Im\rho|\le T}F_l(\rho),
$$

where $Q_T$ selects the indicated frequencies in $H^K$, with multiplicity. The integral was diagonalized before taking traces. No trace of an individual unitary is required.

## What accuracy would point data need?

Take independent projected point vectors spanning a finite space $V$, with orthogonal projection $P_V$. Let $G$ be their Gram matrix and $D_l$ the matrix of pairings with $A_l$, using the inner product linear in its second argument. The trace of the compression is $\operatorname{tr}(G^{-1}D_l)$, by orthonormalizing. For an orthonormal frequency basis $u_j$ of $H^K$, put $\rho_j=1/2+i\gamma_j$ and

$$
 \Delta_T(V)=\sum_{|\gamma_j|\le T}\|(1-P_V)u_j\|^2 .
$$

The difference between full and compressed traces is exactly $\sum_j F_l(\rho_j)\|(1-P_V)u_j\|^2$ by expanding the diagonal. Consequently, uniformly over $|l|\le d$,

$$
 |\operatorname{Tr} A_l-\operatorname{tr}(G^{-1}D_l)|
 \le a\sqrt{\pi n/h}\,e^{a^2/(16h)}\Delta_T(V)+n^{O(1)}e^{-4h}
$$

by the Gaussian tail estimate in §2 of the longer proof. For the parameters of its §1, $\Delta_T(V)\le e^{-h}$ would suffice for the moment tolerance. This sufficient condition is demanding. If $m_T$ is the rank of $Q_T$, Bessel's inequality gives $\Delta_T(V)\ge m_T-\dim V$, so this route already requires $\dim V\ge m_T$ for a deficit below one. Cancellation in the signed trace error could allow a different criterion.

Dense point spans allow arbitrarily small deficits at a fixed cutoff. We still need effective point data, access to the averaged pairings and a way to certify accuracy as the cutoff grows. The identity alone gives no algorithm for dispensing with the zeros.

## Finite check

Run `python -B scripts/check_flow_trace.py` from the repository root. The [script](../../scripts/check_flow_trace.py) selects 12 positive ordinates and their negatives at each of 101, 251, 348 and 500, assuming real part $1/2$. A synthetic odd character of a two-element group tests the compact projection. For every $0\le l\le d$ it compares numerical integration with the Gaussian formula and checks the trace difference on a seeded nine-dimensional span. Maximum absolute errors in one run were $7.68\times10^{-13}$ for the integral and $3.86\times10^{-13}$ for the trace identity. This tests algebra and normalization only. The vectors are synthetic and the script does not construct the model.
