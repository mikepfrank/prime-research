# A prime table from 79 zeta zeros

[Six-page paper](prime-table.pdf) · [Finite argument](sequential.md) · [Proposed height law](height.md) · [Conditional geometric interpretation](point-heights.md)

We recovered all the von Mangoldt weights at 2 through 500, using the 79 positive zeta zeros through height 200 together with their conjugates. The calculation starts at 2. Each step determines one exact label and reuses only earlier labels. It never tests the target for divisibility. A separate sieve matched all 95 primes, 19 proper prime powers and 385 other composites after recovery.

**Cost and status.** This is a computer-assisted argument for review. It uses high precision, sequential evaluation and a verified complete input through a finite height. The tail bound allows zeros off the critical line. There is no global RH assumption in the decoder, no claimed efficiency advantage over sieving and no claim that 79 is minimal. The separate arguments on general cutoffs and model points are candidates for mathematical review. We have no implementation of the model points.

## Reproduce the calculation

From the repository root with Python 3.12, install the binary package used for the interval calculations. The first command creates or updates packages in the active Python environment. The following commands only read the archive unless an output path is requested.

```powershell
python -m pip install --only-binary=:all: python-flint==0.9.0
python -B scripts/recover_table.py --ordinates research/note-03/ordinates-740.txt
python -B scripts/audit_table.py
python -B scripts/table_precision.py
```

* [recover_table.py](../../scripts/recover_table.py) accepts the [published cells](ordinates-740.txt). Each line is $\lfloor 2^{740}\gamma\rfloor$, in order, one positive ordinate per line. The input is interpreted as an interval, with the upper endpoint also allowed. Supplying the file assumes the provenance checked by the verifier. Without `--ordinates`, the program asks FLINT for the count and zero enclosures instead. Its working precision defaults to 832 bits. Add `--csv checks/recovered.csv` to write a fresh copy after creating `checks/`.
* [audit_table.py](../../scripts/audit_table.py) checks 79 disjoint Hardy sign changes using the earlier [rounded data](../../site/files/prime_sampling.py) only as guesses, proves the count by the argument principle, checks the published cells and the uniform inequality, then verifies the proposed exponents in order with a cruder global remainder. It uses its own formulas and calls neither the decoder nor a reference sieve. Both programs rely on the same underlying FLINT library.
* [table_precision.py](../../scripts/table_precision.py) reruns the decoder with 19 deliberately coarsened input precisions at fixed working precision. Add `--csv checks/precision.csv` for a fresh report. The first tested setting to finish all rows has 720 fractional bits per ordinate. At 704 bits the run stops before 459 with exponents 0 and 8 still possible. There is no guess or restart from a known label.
* [check_height_trace.py](../../scripts/check_height_trace.py) needs NumPy and SciPy. Run `python -B scripts/check_height_trace.py` for a floating-point check of the geometric formulas. Seven low-parameter examples compare a real-space integral and a sum over 520 rounded ordinates. This check also drops every seventh positive mode and its conjugate and compares the induced trace error with the lost positive weight. It tests the formulas, without constructing any model points.

## Reading the files

[Saved output](verification.txt) · [All 499 enclosures](recovered.csv) · [19 precision runs](precision.csv) · [Trace checks](trace-check.txt)

In `recovered.csv` the exponent is 0 for a zero weight, 1 for a prime and $j>1$ for a proper power $p^j$. The center is the numerical estimate of $\Lambda(n)$. The radius includes the analytic bounds for omitted zeros and trivial terms after division by the diagonal coefficient. The tail columns are in raw units before division. The exclusion margin measures the remaining distance to the closest alternative after allowing errors. Those columns are for display. The last two decimal endpoints include the arithmetic enclosure and are rounded outwards. A negative lower endpoint is allowed even though the true weight is nonnegative.

In `precision.csv` a blank first ambiguous entry means the selected run reached 500. The entries use an integer number of bits **after** the binary point. The precision sweep is a separate study from the published 740-bit cells. In the trace check, the error in column three compares the two expressions for the signed transform at low modes. The deficit compares the full trace to the first 520 positive modes with conjugates. The final pair of columns refers to the removed subset of those finite modes.

## Rebuild the PDF

Use ReportLab, the included fonts and a pdfLaTeX installation with Latin Modern. From the repository root, the following regenerates the figures and replaces only this note's PDF.

```powershell
python -B research/note-03/figure.py
Push-Location research/note-03
try {
    foreach ($pass in 1,2) {
        pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs prime-table.tex
        if ($LASTEXITCODE -ne 0) { throw "TeX pass $pass failed" }
    }
    Copy-Item -LiteralPath tmp/pdfs/prime-table.pdf -Destination prime-table.pdf
} finally {
    Pop-Location
}
```

The [chart script](figure.py) reads the archived CSVs. The [TeX source](prime-table.tex) gives six bookmarked pages. Software and metadata differences can change PDF bytes.
