# What point heights would have to tell us

Conditional results and a limitation, 29 December 2026. This continues [the first trace calculation](../note-02/flow-trace.md). The [79-zero calculation](sequential.md) stands independently of these hypotheses. No model points were constructed in the numerical experiment.

The main observation is that the particular Bessel weight in the decoder is a **difference of positive operators**. We can measure the loss of a finite compression using their sum. Its full trace only involves prime weights already recovered. This supplies the error test missing from the first trace calculation.

## 1. A real-line model and its inputs

Take the selected statements of [constantterm/gln at 2e2c0bf](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474) as hypotheses, including ordinary RH. We inspected the proof connections and definitions below. We have not independently checked the full library. [Andrew Sutherland's page](https://math.mit.edu/~drew/gln/) tracks formal verification.

* The proof of [hardExampleExists](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/Arakelov/Spectrum/Points/HardSubspaces/Main.lean#L13-L22) invokes [isExample](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/RationalPoints/Curves/Example.lean#L7-L16), which constructs the example with the theta cover and [Flow.line](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L12222-L12232). To retain this information take the witnesses in the construction before packaging them existentially. The position map has trivial kernel. No compact averaging is needed here.
* [Points.main](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/RationalPoints/Main.lean) combines [the point and duality results](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/RationalPoints/Duality/Main.lean) with [the converse](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/RationalPoints/Isotropic/Main.lean). Use the hypotheses traced in the [earlier note](../note-02/flow-trace.md). They supply a Hilbert space, unitary action $U_t$ and orthonormal frequency basis $u_j$ with $U_tu_j=e^{i\gamma_jt}u_j$, where $1/2+i\gamma_j$ runs through the nontrivial zeros with multiplicity. Write $D u_j=\gamma_j u_j$.
* A [model point](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L18752-L18805) is specified by pullbacks of bundles. Rationality refers to a field inside this model. The ambient [theta data](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L11768-L11783) already involve prime divisors. We have no identification with ordinary rational tuples in the original Diophantine definition of primes.

Write $v_P$ for a rational point class and $h(P)$ for its canonical height. By the [translation, copy, sum and turn clauses](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L18877-L18901), one can represent $e^{t/2}U_t v_Q$ by a translated point $Q_t$. For a sum with $P$ one must arrange independence. The [site axioms](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L10565-L10585) give countable supports in a copy of the reals. Move the support of $Q_t$ off that of $P$ by swapping it with a fresh countable set. Conjugating the fixing permutations shows the new support works. The copy $Q'_t$ is [independent](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L11303-L11306) and has the same class. With the model sum $S$ the height identity becomes

$$
 \Re\langle v_P,U_t v_Q\rangle
 =\tfrac12 e^{-t/2}\big(h(S)-h(P)-h(Q'_t)\big).
$$

One turn on the first argument supplies the imaginary part in the convention linear in the second argument. This works also at $t=0$, including diagonal Gram entries. Different times may use different copies.

**Access assumed below.** We need enclosures for Gram entries and for specified integrals of these pairings. Pointwise heights with a known modulus of continuity for the pairings on each compact interval would suffice. The model's limiting heights, existence statements and density do not by themselves give that numerical access. An effective search also needs a way to enumerate a dense supply of classes. None of this is claimed to follow algorithmically from the Lean files.

## 2. A general error test

For a trace-class spectral multiplier $A$, write its diagonal entries as $A_j$. If $W$ is a positive trace-class multiplier with $|A_j|\le W_j$, then for any finite-dimensional span $V$ with orthogonal projection $P$,

$$
 \left|\operatorname{Tr} A-\operatorname{Tr}(P A)\right|
 \le \operatorname{Tr} W-\operatorname{Tr}(P W)
 =\sum_j W_j\|(1-P)u_j\|^2 .
 \tag{1}
$$

This follows by expanding in the frequency basis. $P$ need not commute with the action. For independent vectors $v_i$ spanning $V$, put $G_{ik}=\langle v_i,v_k\rangle$ and $(B_A)_{ik}=\langle v_i,A v_k\rangle$. Then $\operatorname{Tr}(P A)=\operatorname{tr}(G^{-1}B_A)$ by orthonormalization.

One universal choice is $Q=(1/4+D^2)^{-1}=\int_{\mathbb R} e^{-|t|/2}U_t\,dt$ in the strong sense. Its trace is the Hadamard mass $2+\gamma_{\rm E}-\log(4\pi)$ in [§3 of the sequential proof](sequential.md). If $|A_j|(1/4+\gamma_j^2)\le B$ then $W=B Q$ works. The best residual trace of $Q$ at complex dimension $d$ has order $(\log d)^2/d$. Indeed the capture weights $\|Pu_j\|^2$ lie in $[0,1]$ and sum to $d$, so the first $d$ largest eigenvalues are optimal. In increasing absolute value $|\gamma_j|\asymp j/\log j$ by Riemann–von Mangoldt. This algebraic tail makes $Q$ expensive when $B$ is large.


## 3. A positive weight tailored to the Bessel kernel

Use the notation of [the sequential formula](sequential.md). For $0\le s\le a$ let

$$
 f_s(t)=\mathbf 1_{|t|\le s/2} I_0\left(\omega\sqrt{s^2/4-t^2}\right),\qquad
 p_s=f_s*\widetilde f_s,\qquad \widetilde f_s(t)=f_s(-t).
$$

Outside the support set $f_s=0$. With $\widehat f(\gamma)=\int f(t)e^{i\gamma t}dt$ and $\lambda^2=\omega^2-\gamma^2$, the sphere identity gives

$$
 W_s(\gamma)=\widehat p_s(\gamma)=|\widehat f_s(\gamma)|^2
 =2\frac{\cosh(s\lambda)-1}{\lambda^2}\ge0 .
$$

Use continuous limits at $\lambda=0$. Direct integration gives the signed transform of the original kernel and a positive majorant,

$$
 H(i\gamma)=aW_a(\gamma)-\int_0^a W_s(\gamma)\,ds,\qquad
 M(\gamma)=aW_a(\gamma)+\int_0^a W_s(\gamma)\,ds .
$$

Thus $M$ is the transform of $p=2a p_a-k$, supported in $[-a,a]$. Apply (1) with $A=U_b H(iD)$ and $W=M(D)$. The two compressed matrices need only integrals on $[\ell,\log(n+1)]$ and $[-a,a]$ respectively, by the Fourier formulas. There is no need to diagonalize $D$ to calculate them from integrated pairings.

**How to get the full trace of the majorant.** For real even $p$ as above define

$$
 {\cal B}(p)=2\int_{\mathbb R}\cosh(t/2)p(t)\,dt
 +(\psi(1/4)-\log\pi)p(0)
 +2\int_0^\infty\frac{e^{-t/2}(p(0)-p(t))}{1-e^{-2t}}\,dt ,
$$

where $\psi$ is the logarithmic derivative of gamma. The [Guinand–Weil formula, Lemma 5](https://arxiv.org/pdf/1309.1526#page=6) gives

$$
 \operatorname{Tr}M(D)={\cal B}(p)
   -2\sum_{2\le m\le e^a}\frac{\Lambda(m)}{\sqrt m}p(\log m).
 \tag{2}
$$

For normalization, its frequency test is $M$, so its Fourier transform in cycles is $2\pi p(2\pi x)$. Subtract $\psi(1/4)$ in the gamma integral and apply [DLMF 5.9.16](https://dlmf.nist.gov/5.9#E16), changing the integration variable to $2t$. The interchange follows from $M\ge0$ and $1-\cos(\gamma t)\ge0$. Compact support, continuity, a bounded-variation derivative and the resulting quadratic transform decay on fixed horizontal strips justify the formula. In particular the apparent singularity at $t=0$ is integrable. Since $e^a=\sqrt{(n+1)e^{-\ell}}<n$ for $n\ge2$, the sum uses only earlier decisions. This strict inequality is what makes (2) usable in order.

Compute the right side of (2), subtract the compressed trace and use this deficit as the raw error bound for replacing the full nontrivial zero sum by the compressed trace of $A$. Include the trivial-zero and numerical errors separately. The same rounding rule then applies. In particular, on nested finite point spans with dense union, the deficit tends to zero by dominated convergence. All that is required for a successful step is a sufficiently small **measured** deficit together with sufficiently accurate arithmetic. With the access in §1, one can dovetail finite selections and increasing precisions, certifying positive definiteness of the Gram matrix before inversion. No rate of density is needed for eventual success.

## 4. What size span could suffice?

For $|\gamma|>T>\omega$, $W_s\le 4/(\gamma^2-\omega^2)$ and hence

$$
 M(\gamma)\le\frac{8a}{(1-\omega^2/T^2)\gamma^2}.
$$

For the 499-step calculation $a<3$, $1-\omega^2/T^2=0.2256$ and $S_T<1/20$ even with the full Hadamard bound. The space of all 158 frequencies through $|\gamma|\le200$ therefore has deficit **below 6 at every step**. By the uniform gap calculation, even a raw deficit of 10 suffices with room for numerical error. Approximate this one orthonormal family sufficiently closely by point vectors. The projections converge in norm and the finitely many deficits converge. The [sharpness clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L18969-L19001) gives actual rational classes approximating each vector, since convergence along a proper ultrafilter puts some term in any neighborhood. Thus a common span of 158 model points exists under the hypotheses. This dimension bound is existential. The spectral vectors certify existence only and are unnecessary for the deficit test.

More generally let $T=C\sqrt{n\log n}$ and $\omega=c\sqrt{n\log n}$ for fixed $C>c>1$. The full discarded mass of this majorant is $O_C(a\log T/T)$ with a constant also depending on $c$, by summing the zero count dyadically. The diagonal in §2 of [the height note](height.md) is $n^{c-3/2+o(1)}$. The resulting error in $\Lambda(n)$ is $n^{1-c+o(1)}=o(1/\log n)$. Taking the frequency space for the largest cutoff works for all preceding sufficiently large steps. A fixed finite prefix can be accommodated by increasing the cutoff. Approximation by rational classes then gives a common span of order $\sqrt X(\log X)^{3/2}$ for $n\le X$. This argument uses the line model and RH. The sharper constant in the independent zero-list result uses a different filter.


## 5. Why finitely many noisy point samples do not suffice for this trace test

Fix any finite times $t_1,\ldots,t_s$ and any tolerances strictly larger than zero. Even under the model hypotheses and with a known spectrum, sampled pairings alone cannot in general certify that a given span captures a substantial fraction of a positive trace. We allow no extra information about the tested vectors.

First, for any real $\lambda$ there are arbitrarily large $|\gamma_j|$ such that $e^{i\gamma_j t_k}$ is simultaneously as close as desired to $e^{i\lambda t_k}$ for every $k$. This follows from the classical uniform distribution of scaled zeta ordinates, applied to each integral combination of times. See [Ford–Zaharescu, introduction](https://arxiv.org/pdf/math/0405459#page=2). Here is a direct proof under our hypotheses.

Choose a real smooth compact bump $\phi$ with nonzero integral and let $w=|\widehat\phi|^2$. Put $K=\phi*\widetilde\phi$. Average the phase tuples with positive weights $w(\gamma_j/Y)$ normalized by their sum. The sum is $\gg Y\log Y$ by Riemann–von Mangoldt and continuity near zero. For fixed $\tau>0$ the explicit formula applied to $Y K(Y(t-\tau))$ in log coordinates gives

$$
 \sum_j w(\gamma_j/Y)e^{i\gamma_j\tau}=O_\tau(Y).
$$

Indeed the support is eventually compactly inside the positive half-line, the pole and trivial terms are bounded by the fixed integral norm times a constant depending on $\tau$, and only a bounded number of integer terms of size $O_\tau(Y)$ can occur. Negative times follow by conjugation. Thus the average of every torus character tends to 0 unless $\tau=\sum m_k t_k=0$, in which case it is 1. These are exactly the character averages of Haar probability on the closure of the phase orbit of the real line. Trigonometric approximation gives weak convergence to that measure. Every relatively open neighborhood of the prescribed tuple has positive Haar measure, while any bounded set of frequencies has vanishing normalized weight. This proves the assertion, including when the sample times have rational relations.

Now take a finite orthonormal family of frequency vectors capturing nearly all of a nonzero positive trace-class multiplier $W$. Replace each by a different frequency vector arbitrarily far out, chosen to match its finite phase tuple within tolerance. The off-diagonal samples are zero for both families and their Gram matrices are identical. Yet the second family captures arbitrarily little trace. By the sharpness clause both families may in turn be approximated by model point classes with arbitrarily small perturbations of the observations and of the captured traces.

This is an obstruction to a uniform guarantee from inexact samples at finitely many times. It leaves open recovery from additional information about the points, a proved continuity bound or integrated data. In particular it does not prevent evaluation from a complete table of zero enclosures. A useful further target is an effective bound on the small-time increments of a dense, specified family of point classes.
