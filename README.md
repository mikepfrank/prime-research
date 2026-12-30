# Prime spectra

How much can we learn about an integer's primality from local arithmetic tests and a finite list of zeros of the Riemann zeta function?

This repository follows a question posed by Michael P. Frank. It began with polynomial equations over the rationals that define the positive primes by the existence of auxiliary rational solutions. Passing to the reals and the $p$-adic fields leaves composite candidates. That observation motivates a second question. After removing specified residue classes, how much spectral information is needed to separate the remaining integers?

[Explore the original experiment](https://prime-spectra.netlify.app/) · [First paper](site/files/Prime-Detection-and-Spectral-Resolution.pdf) · [Second note](research/note-02/prime-moments.pdf) · [A prime table from 79 zeta zeros](research/note-03/prime-table.pdf)

**[How short is a witness?](research/note-06/output/pdf/how-short-is-a-witness.pdf)** The [sixth note](research/note-06/README.md) gives a smaller target for defining the integers with short rational solutions. A fixed system that excludes every noninteger only needs short solutions for a fixed positive fraction of the primes at all large scales. It may admit composites. The note relates this condition to a sum over zeta zeros and studies how the choice of equations affects the cost of a witness. The required short definition remains open in this study.

**[Download the third website edition](https://github.com/mikepfrank/prime-research/raw/main/releases/prime-spectra-netlify-v3.zip)** and open `index.html` after extraction. Look for repeated remainders, compare real, modular and rational square roots, or choose any subset of 8 through 64 and inspect its certified prime count. The earlier experiments are included. [Build instructions, checks and proof status](research/note-06/README.md)

**[Download the second website edition](https://github.com/mikepfrank/prime-research/raw/main/releases/prime-spectra-netlify-v2.zip)** and open `index.html` after extraction. Inspect each recovered weight, vary the precision across 19 saved runs or return to the original interactive sieve. The package works offline. [Build and browser tests](web/README.md)

**[Can a shtuka check a prime list?](research/note-05/output/pdf/frobenius-and-primes.pdf)** The [fifth note](research/note-05/README.md) finds all six errors in a proposed list that matches the prime count, sum and sum of squares. It also explains why a fixed set of normalized Frobenius labels can admit increasingly many composites. The finite arithmetic and fixed-field arguments stand independently of the conditional deductions from the Lean project `constantterm/gln`.

**[Which zeros identify primes?](research/note-04/output/pdf/which-zeros.pdf)** The [fourth note](research/note-04/README.md) returns to the original rational equations. Why does choosing the shortest real solution eventually miss even genuine prime witnesses? How much can a periodic constraint help? The note constructs an analytic function whose real zeros are precisely the primes, connects its coefficients to zeta values, and relates the speed of convergence to the smallest rational witness.

**[Can we evaluate the function without a prime list?](research/note-04/no-prime-list.md)** The displayed sum needs the primes. The follow-up obtains its coefficients from ordinary sums over integers. Two high-precision moments recover all 95 primes through 500 and then 503, starting from an empty list. A separate experiment removes each of the 95 entries in turn and identifies the missing one. The recovery can work directly with the moments.

**A table from zeta zeros.** The [third note](research/note-03/README.md) recovers all 499 von Mangoldt weights from 2 through 500 using 79 positive zero ordinates, their conjugates and a verified count. It uses 740 fractional bits per ordinate and works in order, retaining each exact decision. The result requires high precision and considerable arithmetic. Two interval calculations agree, with a shared dependency on FLINT.

**How many digits matter?** The [follow-up calculation](research/note-03/precision-threshold.md) narrows the cutoff to **715 fractional bits per ordinate** for this filter with independent input intervals. Even given all previous correct labels, at 714 bits the last estimate can cross four candidate weights. A [separate proposed theorem](research/note-03/amplification.md) concerns the size of a filter when the error model charges the continuous absolute Fourier tail. It gives matching leading coefficients using a comparison in the complex plane and prolate spheroidal functions.

**Research status.** These are exploratory manuscripts and experiments developed with ChatGPT and Codex. The new arguments are candidate proofs for independent scrutiny. No peer review or priority is claimed. In particular, detecting a given pair of primes would not prove there are infinitely many such pairs. None of these results establishes the Riemann hypothesis.

## Where to start

| Question | Reading |
| --- | --- |
| How can a fraction of the primes suffice? | [Covering proof](research/note-06/cover.md), [spectral criterion](research/note-06/pole.md) and [finite counts](research/note-06/subset-check.txt) |
| How costly are the elliptic witnesses? | [Original lower bound](research/note-06/endpoints.md), [two tests](research/note-06/two-tests.md) and [a variant using both coordinates](research/note-06/three-tests.md) |
| Can a flag measure the cost of a rational solution? | [Finite lifts](research/note-06/lifting.md), [rank curves](research/note-06/full-curve.md) and [conditional analysis of averaged flags](research/note-06/orientations.md) |
| Why can tests over every completion miss composites? | [Original paper, §§1–3](site/files/Prime-Detection-and-Spectral-Resolution.pdf) and [LaTeX](source/proof.tex) |
| What can Frobenius classes tell us about missing rational witnesses? | [Shtuka construction](research/note-05/flags.md), [checking a candidate list](research/note-05/quadratic.md), [fixed fields](research/note-05/fixed-fields.md) and [conditional bounds for growing fields](research/note-05/moving-fields.md) |
| Can we select better real roots or use a periodic constraint? | [Rational points on real branches](research/note-04/real-branches.md), [one periodic argument](research/note-04/one-phase.md) and [counts through ten million](research/note-04/one-phase-check.txt) |
| How does the size of a witness affect the analytic function? | [Minimum for the classical 14 equations](research/note-04/pell-height.md), [spectral construction and convergence](research/note-04/rational-spectrum.md) and [independent arithmetic checks](research/note-04/independent-check.txt) |
| What can a fixed smooth linear filter reconstruct? | [Original paper, §§4–8](site/files/Prime-Detection-and-Spectral-Resolution.pdf) and [interactive example](https://prime-spectra.netlify.app/#experiment) |
| What changes if the sieve grows with the input? | [First audit](research/audit-01.md), [false-positive analysis](research/audit-01-extension.md) and [adaptive variant](research/note-02/moving-window.md) |
| How much energy does spectral interpolation require? | [Second audit](research/audit-02.md), [limiting law](research/spectral-limit.md), [critical width](research/critical-energy.md) and [other widths](research/off-critical-energy.md) |
| At what bandwidth does the limiting energy needed to reach the error floor become infinite? | [Proposed spectral exponents, proof map and numerical tests](research/spectral-tails.md) |
| How big is the exact interpolation cost for a sieve using the first few primes? | [Exact arithmetic costs and growth law](research/primorial-energy.md), [integer calculations](research/critical-recurrence-check.txt) and [comparison with random matrices](research/random-extremes.md) |
| Can a nonlinear rule recover prime weights from zeros without a sieve? | [Five-page note](research/note-02/prime-moments.pdf), [detailed argument and variants](research/note-02/zero-only.md) and [scores for 251–500](research/note-02/scores-251-500.csv) |
| How would a critical-line hypothesis affect the nonlinear rule? | [Smaller matrix under finite RH](research/note-02/shorter-window.md) and [Gaussian traces in the point model of constantterm/gln](research/note-02/flow-trace.md) |
| What changes if each step can reuse earlier recovered weights? | [Finite proof and error budget](research/note-03/sequential.md), [proposed asymptotic height and its limits](research/note-03/height.md) and [precision sweep](research/note-03/precision.csv) |
| Why do small changes in the zeros matter? | [715-bit cutoff and counterexample](research/note-03/precision-threshold.md), [interval checks](research/note-03/cell-threshold.txt) and [optimal growth in a continuous error model](research/note-03/amplification.md) |
| Could point heights replace a zero list? | [Conditional trace calculation and an obstruction to using finitely many noisy samples](research/note-03/point-heights.md) |

The [initial continuation draft](research/next-results.md) is preserved as written, including its original working-draft label. The audits identify which statements were checked and specify the order of limits. The [website snapshot](site/) preserves the first edition. The [second](web/) and [third](research/note-06/edition/) editions reuse its assets. Updating this research archive does not deploy the website.

## Why the bandwidth and the error tolerance both matter

Suppose the sieve leaves a fraction $\delta$ of the residue classes. In the linear model, the critical bandwidth coefficient is $\pi\delta$. At this width, how much energy must the filter use?

* **Allow a small mean-square error.** The [critical-width argument](research/critical-energy.md) proposes that the best error decreases on the order of $1/\log B$ for large scaled budgets $B$, both in the sparse limit and in the worst case over squarefree moduli.
* **Require exact interpolation in a finite matrix.** For $W=9699690$, the product of the primes through 19, the [exact computation](research/primorial-energy.md) gives $L_W\approx1.95315\times10^{29}$ in the paper's units, or $B_W=\delta L_W\approx3.34036\times10^{28}$. Two different prime orders give the same fraction. The computation uses polynomial coefficients and avoids a dense matrix of dimension 1,658,880.

Below critical width the matrix rank already forces a positive error floor. The [working proof of a second threshold](research/spectral-tails.md) proposes that the energy required to reach that floor in the sparse limit changes from finite to infinite at $4/\pi-1$ of critical width. The behavior exactly at that fraction remains open in these notes.

## What the experiments show

In the original example, the sieve with modulus 210 misses two primes at the default threshold on 101–250. Changing a threshold after inspecting those scores gives an in-sample fit.

The second note uses a different estimator. It forms Gaussian moments from zeros and solves a regularized linear system. On the separate interval 251–500 it identified all 42 primes and also accepted **eight composites** at the stated threshold. At 348 the contributions from nearby primes are particularly difficult to separate. The eventual mathematical claim gives no usable starting point for this small experiment.

The first two experiments reuse 520 rounded positive ordinates and assume the corresponding real parts are $1/2$. The third checks all 79 ordinates below height 200 independently of the earlier rounding. The new verifier checks disjoint sign changes and the total count. Its tail bound permits off-line zeros above 200. The sequential method passed every step through 500, including 348. At reduced precision of 512 fractional bits it first became ambiguous at 120.

## Reproduce a result

From the repository root, use Python 3.11 or 3.12 in a virtual environment. These commands work with an activated environment.

```sh
python -m pip install -r requirements.txt
python -B site/files/prime_sampling.py --details
python -B scripts/check_energy.py
python -B scripts/check_christoffel.py
python -B scripts/verify_christoffel.py
python -B scripts/check_witness_heights.py
python -B scripts/check_rational_spectrum.py
python -B scripts/check_one_phase.py
python -B scripts/check_shtuka_windows.py
python -B scripts/audit_shtuka_windows.py
python -B scripts/check_frobenius_filters.py
python -m pip install --only-binary=:all: python-flint==0.9.0
python -B scripts/audit_witness_spectrum.py
python -B scripts/recover_table.py --ordinates research/note-03/ordinates-740.txt
python -B scripts/audit_table.py
python -B scripts/cell_threshold.py
python -B scripts/check_two_tests.py
python -B scripts/export_witness_counts.py
```

The [earlier calculation guide](research/note-02/README.md), [table verification guide](research/note-03/README.md) and [rational witness guide](research/note-04/README.md) give expected outputs and rebuild instructions. The original site works by opening `site/index.html` locally. With Node.js 18 or later, `node scripts/smoke.js site` checks the bundled assets and simulated page controls.

The bundled fonts have their own licenses in [site/assets](site/assets/) and [source/fonts](source/fonts/).
