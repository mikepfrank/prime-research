# Second checkpoint · Reading and reproducing the results

Start with [Recovering prime weights from zeta zeros](prime-moments.pdf). The [longer proof](zero-only.md) includes a tradeoff between precision and height. The work below is exploratory. The checks exercise formulas and particular examples. They cannot validate asymptotic arguments.

## Three different questions

**A nonlinear estimator without a sieve.** For an integer $n$, the von Mangoldt function $\Lambda(n)$ is $\log p$ if $n=p^j$ with $p$ prime and $j\ge1$, and zero otherwise. The object of the [second note](zero-only.md) is a one-sided estimate of this weight. A polynomial that knows the locations of the neighboring powers is used only to prove an upper bound on a minimum. The estimator computes the minimum from a Toeplitz matrix formed from the zeros.

The proposed height is $(2\pi+o(1))n/\log n$, or about $n$ positive entries. With $h=n^{3/5}/(\log n)^{3/2}$ the proposed eventual error is at most $e^{-h/3}$. A sufficient precision scale is $O(h)$ bits per zero if the input list is complete and correctly selected. Counting entries leaves out both precision and the cost of computing moments and solving the system. No optimality is asserted.

Two follow-ups explore the role of the critical line. A [conditional smaller matrix](shorter-window.md) uses a finite RH hypothesis in the local counting argument and keeps the same leading zero height. A [reading note on the point model in constantterm/gln](flow-trace.md) derives the Gaussian zero sum as a projected trace under selected hypotheses and identifies what would be needed to compute it from point data.

**A moving sieve with side information.** The [adaptive rule](moving-window.md) uses a short window of sieve outcomes, flags for certain prime powers, and a different frequency profile at each center. It approaches the density-based bandwidth of the first paper, with an explicit set of possible false positives. Compare the [audit of the nonnegative kernel](../audit-01.md) and [its error analysis](../audit-01-extension.md). These are different assumptions from the zero-only rule.

**A fixed linear model and an energy budget.** The [second audit](../audit-02.md) checks §§2.1–2.6 of the [continuation draft](../next-results.md) and derives an exact inverse trace identity. The [spectral comparison](../spectral-limit.md) gives the limiting law of the reduced-residue matrices as their density tends to zero. The [critical-width argument](../critical-energy.md) proposes that the optimal leading mean-square error at scaled energy $B$ has order $1/\log B$ for large $B$ in this limit, and in the worst case over squarefree moduli. A fixed finite modulus need not follow that lower bound. See also the [bounds on either side](../off-critical-energy.md). The mean-square limit in the input size comes first.

## Numerical record

Run the scripts below from the repository root after installing [requirements.txt](../../requirements.txt). Each is a stand-alone check or report. Run without Python's `-O` option so that assertions remain enabled. The reports include version or seed information where applicable. Small differences in final digits are possible with different numerical libraries.

| Command after `python -B` | Expected result or saved output |
| --- | --- |
| `scripts/moving_sieve.py` | [38 rows](../moving-sieve-results.txt), including sieve-only controls and a stress test. The largest range uses the arithmetic convolution only. |
| `scripts/check_moving_sieve.py` | Checks all 38 rows with a separate sieve, convolution and quadrature, plus exact local factors. |
| `scripts/check_energy.py` | [All 18 ridge rows](../energy-check.txt) agree to printed precision. The inverse trace at $W=30030$ is $22033315123/360$ in the first paper's normalization. |
| `scripts/check_spectral_limit.py` | [Seeded comparison](../spectral-check.txt), including all 256 principal subsets of one small matrix and 5,120 Jensen checks. |
| `scripts/check_christoffel.py` | [Score report](../christoffel-check.txt) for 251–500 and 101–250, including a separate least-squares calculation from arithmetic moments. |
| `scripts/verify_christoffel.py` | [Ten higher-precision checks](../christoffel-precision.txt) by a recurrence at 45 decimal digits. |
| `scripts/check_flow_trace.py` | [Trace normalization](flow-trace.md) on four finite examples with synthetic vectors, and 15 checks of the smoothing cutoff. |

The [per-integer CSV](scores-251-500.csv) records 250 decisions using a strict threshold of 0.75. The eight false positives are 270, 282, 312, 348, 352, 360, 432 and 462. None of the 42 primes was missed. Six of these composites have prime neighbors on both sides. No parity rule is applied. The maximum difference in estimated mass between arithmetic and zero inputs was under 0.000220, much smaller than the error of about 9.798 at 348. This is a finite-resolution failure even when the moments are highly accurate. The observed pair results do not imply a counting theorem.

## Rebuild the second note

With pdfLaTeX on PATH, these PowerShell commands regenerate the CSV, chart and PDF. The [figure script](figure.py) reads the CSV, checks the interval and counts, and uses the Lato fonts in the repository. The TeX source is [prime-moments.tex](prime-moments.tex). Only generated files in this note's directory are replaced.

```powershell
python -B scripts/check_christoffel.py --csv research/note-02/scores-251-500.csv
python -B research/note-02/figure.py
Push-Location research/note-02
try {
    foreach ($pass in 1,2) {
        pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs prime-moments.tex
        if ($LASTEXITCODE -ne 0) { throw "TeX pass $pass failed" }
    }
    Copy-Item -LiteralPath tmp/pdfs/prime-moments.pdf -Destination prime-moments.pdf
} finally {
    Pop-Location
}
```

The expected result has five bookmarked pages. Differences in PDF metadata and TeX distributions can affect file bytes and layout.

## First-paper checks

The original arithmetic and spectral data are under [site/files](../../site/files/). From the root, `python -B scripts/export_data.py` writes independent exports under `checks/` and compares them to the original files. Use `python -B scripts/check_quad.py` for alternative quadrature and `python -B scripts/ridge.py` for the original finite matrices. The existing graphics under [source](../../source/) suffice for `python -B source/build.py`, which creates `source/rebuilt.pdf` without replacing the original paper.
