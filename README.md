# Prime spectra

How much can we learn about an integer's primality from local arithmetic tests and a finite list of zeros of the Riemann zeta function?

This repository follows a question posed by Michael P. Frank. It began with polynomial equations over the rationals that define the positive primes by the existence of auxiliary rational solutions. Passing to the reals and the $p$-adic fields leaves composite candidates. That observation motivates a second question. After removing specified residue classes, how much spectral information is needed to separate the remaining integers?

[Explore the original experiment](https://prime-spectra.netlify.app/) · [Read the first paper](site/files/Prime-Detection-and-Spectral-Resolution.pdf) · [Read the second note](research/note-02/prime-moments.pdf) · [Check the calculations](research/note-02/README.md)

**Research status.** These are exploratory manuscripts and experiments developed with ChatGPT and Codex. The new arguments are candidate proofs for independent scrutiny. No peer review or priority is claimed. In particular, detecting a given pair of primes would not prove there are infinitely many such pairs. None of these results establishes the Riemann hypothesis.

## Where to start

| Question | Reading |
| --- | --- |
| Why can tests over every completion miss composites? | [Original paper, §§1–3](site/files/Prime-Detection-and-Spectral-Resolution.pdf) and [LaTeX](source/proof.tex) |
| What can a fixed smooth linear filter reconstruct? | [Original paper, §§4–8](site/files/Prime-Detection-and-Spectral-Resolution.pdf) and [interactive example](https://prime-spectra.netlify.app/#experiment) |
| What changes if the sieve grows with the input? | [First audit](research/audit-01.md), [false-positive analysis](research/audit-01-extension.md) and [adaptive variant](research/note-02/moving-window.md) |
| How much energy does spectral interpolation require? | [Second audit](research/audit-02.md), [limiting law](research/spectral-limit.md), [critical width](research/critical-energy.md) and [other widths](research/off-critical-energy.md) |
| At what bandwidth does the limiting energy needed to reach the error floor become infinite? | [Proposed spectral exponents, proof map and numerical tests](research/spectral-tails.md) |
| How big is the exact interpolation cost for a sieve using the first few primes? | [Exact arithmetic costs and growth law](research/primorial-energy.md), [integer calculations](research/critical-recurrence-check.txt) and [comparison with random matrices](research/random-extremes.md) |
| Can a nonlinear rule recover prime weights from zeros without a sieve? | [Five-page note](research/note-02/prime-moments.pdf), [detailed argument and variants](research/note-02/zero-only.md) and [scores for 251–500](research/note-02/scores-251-500.csv) |
| How would a critical-line hypothesis affect the nonlinear rule? | [Smaller matrix under finite RH](research/note-02/shorter-window.md) and [Gaussian traces in the point model of constantterm/gln](research/note-02/flow-trace.md) |

The [initial continuation draft](research/next-results.md) is preserved as written, including its original working-draft label. The audits identify which statements were checked and specify the order of limits. The [website snapshot](site/) contains the original experiment only. Updating this research archive does not deploy the website.

## Why the bandwidth and the error tolerance both matter

Suppose the sieve leaves a fraction $\delta$ of the residue classes. In the linear model, the critical bandwidth coefficient is $\pi\delta$. At this width, how much energy must the filter use?

* **Allow a small mean-square error.** The [critical-width argument](research/critical-energy.md) proposes that the best error decreases on the order of $1/\log B$ for large scaled budgets $B$, both in the sparse limit and in the worst case over squarefree moduli.
* **Require exact interpolation in a finite matrix.** For $W=9699690$, the product of the primes through 19, the [exact computation](research/primorial-energy.md) gives $L_W\approx1.95315\times10^{29}$ in the paper's units, or $B_W=\delta L_W\approx3.34036\times10^{28}$. Two different prime orders give the same fraction. The computation uses polynomial coefficients and avoids a dense matrix of dimension 1,658,880.

Below critical width the matrix rank already forces a positive error floor. The [working proof of a second threshold](research/spectral-tails.md) proposes that the energy required to reach that floor in the sparse limit changes from finite to infinite at $4/\pi-1$ of critical width. The behavior exactly at that fraction remains open in these notes.

## What the experiments show

In the original example, the sieve with modulus 210 misses two primes at the default threshold on 101–250. Changing a threshold after inspecting those scores gives an in-sample fit.

The second note uses a different estimator. It forms Gaussian moments from zeros and solves a regularized linear system. On the separate interval 251–500 it identified all 42 primes and also accepted **eight composites** at the stated threshold. At 348 the contributions from nearby primes are particularly difficult to separate. The eventual mathematical claim gives no usable starting point for this small experiment.

The numerical scripts reuse a table of 520 rounded positive ordinates and assume the corresponding real parts are $1/2$. The proposed asymptotic formulas use the actual zeros, including their real parts and multiplicities. Precision checks against the same table do not certify those inputs.

## Reproduce a result

From the repository root, use Python 3.11 or 3.12 in a virtual environment. These commands work with an activated environment.

```sh
python -m pip install -r requirements.txt
python -B site/files/prime_sampling.py --details
python -B scripts/check_energy.py
python -B scripts/check_christoffel.py
python -B scripts/verify_christoffel.py
```

The [calculation guide](research/note-02/README.md) gives the full set of checks, expected outputs and rebuild instructions. The original site works by opening `site/index.html` locally. With Node.js 18 or later, `node scripts/smoke.js site` checks the bundled assets and simulated page controls.

The bundled fonts have their own licenses in [site/assets](site/assets/) and [source/fonts](source/fonts/).
