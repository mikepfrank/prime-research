# Can a shtuka check a prime list?

Research checkpoint, 30 December 2026. [Five-page illustrated guide](output/pdf/frobenius-and-primes.pdf) · [Project overview](../../README.md)

The [construction in constantterm/gln](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean#L55-L82) already uses primes. What it supplies is a way to average Galois information about them. We asked two different questions. Can we **check** a proposed list by choosing a field to suit the question? Can the labels from a **fixed** field distinguish primes from composites on their own?

## What worked

**A list can be checked without assuming any entry is correct.** On 201–330, a deliberately corrupted list matched the prime count, sum and sum of squares. One quadratic character chosen from the candidates, evaluated through finite sums over ordinary integers, located all six errors.

| Omitted primes | Incorrect entries |
| --- | --- |
| 223, 241, 257 | 221, 247, 253 |

The method measures both kinds of error with the same sign, so they cannot cancel. We also recovered the errors in all 8,192 labelings of 13–25. The same finite calculation works by changing test weights directly. The field is useful because it makes the sign on primes into an ordinary multiplicative character. There is no speedup claim. [Proof and measurements](quadratic.md)

**A fixed family of normalized labels loses precision.** To make a test on composites we had to specify how to combine prime labels. We chose the distribution obtained by multiplying independent uniform elements of their Frobenius classes. For the splitting field of $T^3-2$, the prime 7,927 and the composite $8,587=31\cdot277$ both give the identity distribution. At the first two tested levels that class contained only primes. In the largest window it contained 30,669 primes and 6,664 composites.

For a fixed finite Galois group $G$ the best fraction of genuine primes in an accepted set is asymptotic to a positive constant times $(\log x)^{-|Z(G)|/|G|}$ in this model, even on squarefree inputs outside the bad primes. Here $Z(G)$ is the center. The proof combines a finite group argument with established counting results. It allows the real and all local **existence** tests of the [original paper](../../source/proof.tex#L54-L81) on their common domain. It says nothing against a different observation rule, such as one seeing the individual factors. [Precise model and proof](fixed-fields.md) · [Separate check of the constants](counting-check.md)

## What the Lean source contributes

We used a local checkout to follow the [Shtuka directory](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka) into [Chart](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Chart), [State](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/State), [Galois](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Galois) and the neighboring [Comparison proofs](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Comparison/Chebotarev). We distinguish three levels of evidence.

| Claim | Dependency |
| --- | --- |
| Finite character construction, exact error recovery and fixed-field counts | Ordinary arithmetic and established theorems. Independent of the Lean corpus. |
| An exact formula for the finite averaged flag in the regular representation, a slope calculation before averaging and a universal loss of information at the diagonal limit | [Specific flag, chart and lattice laws](flags.md). The calculations are proposed deductions on paper. |
| A uniform precision bound for some growing fields, a cost for prescribing a strongly biased sign and an obstruction to encoding two different nested lists cheaply | [Two explicit prime-window estimates](moving-fields.md) from the corpus, taken as hypotheses. |

No independent full Lean build, claim of priority or claim about the entire Langlands program is made. The [MIT verification page](https://math.mit.edu/~drew/gln/) tracks the formal checks separately.

## Why rational witnesses still matter

Given an exact prime representation over $\mathbb Q$, let the list contain the inputs with a verified solution of height at most $B$. As $B$ varies, the missing share of prime weight gives the distribution of minimum witness heights. Its integral is their weighted mean. A second integral over the window centers recovers the [prime-zeta deficit](../note-04/no-prime-list.md). The field can vary with both parameters. The model height of the chart flags is identically zero. The actual witness heights enter through the lists we provide.

The unresolved question is whether any observable can control the **rate** of discovery without first enumerating those witnesses. At interior digit cutoffs, the limiting squared norms are prescribed, but relative flag positions may still vary. Any proposed improvement needs to extract information there and explain how to obtain it independently of the prime or witness list.

## Reproduce

From the project root with Python 3.11 or 3.12, these programs use only the standard library.

```sh
python -B scripts/check_shtuka_windows.py
python -B scripts/audit_shtuka_windows.py
python -B scripts/check_frobenius_filters.py
```

* [Decoder output](twist-check.txt) includes the field parameter, power sums, and the two error lists. It reads no files.
* [Arithmetic controls](audit-check.txt) use a sieve, Euler's criterion, rational bounds for logarithms and the earlier [scores](../note-02/scores-251-500.csv). The height control uses the simple equation $mz=1$ that also works on composites.
* [Group and window checks](frobenius-check.txt) include direct enumeration of finite class products, modular root counts and seven windows up to 7,303,936. The last three asymptotic comparisons are illustrative. One exceeds 1 at this scale, a warning against treating an asymptotic equivalent as a finite probability.

To rebuild the [illustrations](guide.py) from the saved results and the project's Lato fonts, run

```sh
python -m pip install reportlab==5.2.0
python -B research/note-05/guide.py
```
