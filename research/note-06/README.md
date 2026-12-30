# How short is a witness?

**Research note 06 · 30 December 2026 · Draft for independent review**

[Eight-page illustrated guide](output/pdf/how-short-is-a-witness.pdf) · [Third website edition, offline ZIP](../../releases/prime-spectra-netlify-v3.zip) · [Audit of Note 05](audit-05.md) · [Project index](../../README.md)

A polynomial equation can have a real solution, and even solutions at every finite place, without a rational solution. What extra information would let us recognize the rational ones? We study how many bits are needed to write down a solution. That question returns us to the original Diophantine problem, with a role for both the spectral filter and the geometry of flags.

## The main reduction

Suppose one fixed system $F(x,y)=0$ over $\mathbb Q$ has the following two properties.

1. Every rational solution has **integer** $x$, no matter how long the witness $y$ is. The system may accept composites.
2. For some $\delta>0$ and every sufficiently large $X$, at least $\delta\pi(X)$ primes through $X$ admit a solution with a number of bits bounded by a fixed polynomial in $\log X$.

Then a bounded number of copies of $F$, with a single extra input equation and a bounded integer correction, defines **all integers** over $\mathbb Q$ with polynomial bit length. The converse holds by using an integer definition itself. The proof applies a finite sumset theorem of Matomäki and a shortest-path argument. It preserves a fixed exponent in the bit bound. The scale may also vary within the range in [the proof](cover.md).

We have **no example satisfying both conditions**. The first condition cannot be checked by running through integer inputs. The equation $xy=1$ is cheap on every positive prime and also works for $x=1/2$.

The [spectral criterion](pole.md) replaces the second condition, at the level of existence, by positivity of the lower limit of a statistic using zeta zeros and scores on ordinary integers. Prime sums occur in the proof. The input to the statistic need not include a list of the primes. There is no assumption of RH and no claim of computational savings. The different question of defining the primes themselves with short witnesses is treated separately in [§5 of the covering proof](cover.md).

## What changed in the elliptic construction

The two strongest bounds below concern the **displayed coordinates** of particular definitions. We use specified results of the [rational-case preprint](https://arxiv.org/html/2611.16130v2) and have not independently verified that entire work. The new deductions are candidate proofs.

* **Why the endpoints are expensive.** A point used to form the norm is a double, so the numerator is a perfect square. The [endpoint argument](endpoints.md) gives a lower bound $\exp(\exp(X^{288-\epsilon}))$ for the height of the original pair at almost every prime input in $[X,2X)$ for every fixed $0<\epsilon<288$. The [sextic calculation](sextic.md) explains the contribution of the six linear factors. The [inert-prime estimate](inert.md) strengthens the typical bound further.
* **Why two tests help.** Both numerators must contain each required prime. A second point can eliminate the unwanted primes from the intersection. The [modified definition](two-tests.md) has an upper bound on the double logarithm of the displayed height of order $X^{144}(\log X)^4$ through $X$. Another variant uses one congruence at 2 in place of real endpoints. It adapts a formal-parameter idea already used in [the number-field paper, Proposition 4.2](https://arxiv.org/html/2612.08971v2#S4.SS2).
* **What three tests buy.** Testing both coordinates in the quadratic field gives a [divisibility implication at every solution](three-tests.md). With an extra logarithmic height estimate implied by $abc$, one can bound the displayed **bit length** by $O_\epsilon((2+k)^{4+\epsilon})$ at input $k\ge0$. We treat that estimate as an assumption here. This is polynomial in the **value** of the input. The main reduction requires a polynomial in its bit length.

We still lack size bounds for the auxiliary variables that implement square-denominator tests and arithmetic on elliptic point indices. The upper estimates therefore cannot be substituted for a bound on the full witness. The [rate result](rates.md) explains how a lower bound on even a single required coordinate can force slow convergence in the analytic function of [Note 04](../note-04/README.md).

## What a shtuka can measure

The [audit](audit-05.md) checks the earlier list decoder, the fixed-field argument and the hypotheses of the conditional estimates. It derives the asymptotic tradeoff between the precision of an $S_3$ rule and the fraction of the primes retained. The [new character construction](masks.md) works on an arbitrary finite interval, with a separate restriction on how well fields with bounded degree and ramification can track height thresholds.

The manuscript distinguishes three levels of the geometric argument.

| Result | Scope |
| --- | --- |
| [Small projective lifts at one prime](lifting.md) | A finite congruence plus a small simultaneous integer representative and a denominator condition is equivalent to a rational witness within the budget. A local point at infinity shows why the denominator matters. |
| [Counting distinct remainders in a box](flag-rank.md) and [all cutoffs](full-curve.md) | The finite counts and packing arguments are elementary. Under the stated model laws, a pairing with a quotient gives the same limiting curve as the counts. The first bend records the shortest simultaneous relation. Later bends record further independent ones. |
| [Interior orientations](orientations.md) | For the two natural representations studied, averaging agrees in the limiting metric with the standard digit flags. A basis change can produce a visible displacement without changing the traces. The comparison probe contributes information. |

The interpretations involving averaged flags are conditional deductions from the specified laws at [the pinned Lean revision](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas). We inspected the relevant definitions and statements. We did not rebuild or independently certify the Lean development.


## Reproduce the experiments

Run from the repository root with Python 3.11 or 3.12, assertions enabled. We used Python 3.12.5. The first seven commands use only the standard library.

```sh
python -B scripts/check_prime_cover.py
python -B scripts/check_projective_lifts.py
python -B scripts/check_flag_boxes.py
python -B scripts/check_global_masks.py
python -B scripts/check_sextic_windows.py
python -B scripts/check_inert_support.py
python -B scripts/check_two_tests.py
python -m pip install --only-binary=:all: python-flint==0.9.0
python -B scripts/check_pole_spectrum.py
python -B scripts/export_witness_counts.py
```

| Saved output | Check |
| --- | --- |
| [Cover](cover-check.txt) | All 2,036 nonempty subsets at sizes 1 through 10. Separate reconstructions of all targets through 5,000 for nine lists. |
| [Projective lifts](lift-check.txt) | Linear examples, squares, all projective triples at four small levels, and the obstruction at infinity. |
| [Boxes](box-check.txt) | 6,678 image sizes on 858 directions. Logarithmic comparisons use floating point. |
| [Character rules](mask-check.txt) | All 8,192 labelings on 5 through 17 and 260,100 pairs of cyclic decisions. |
| [Sextic windows](sextic-check.txt) | Exact progressions through ten million and floating-point comparisons to a limiting law. |
| [Inert primes](inert-check.txt) | Exact Selberg weights and prime windows through two million. |
| [Elliptic tests](two-test-check.txt) | Exact operations in the quadratic field. Examples of an unwanted divisor 101 and the need to check both coordinates at the split prime 419. |
| [Direct spectral enclosures](pole-check.txt) | Five list rules and a control that deliberately retains prime powers. |
| [All subsets](subset-check.txt) | Fresh interval evaluation of all 57 single entries against [the saved integer endpoints](cells.json). |

Both spectral programs compute the positive zeros below height 2,600 and check the count using FLINT. With their conjugates and the explicit terms and tail bounds, the total width of all 57 singleton count intervals is 0.046559461951. Hence **every** subset of the integers 8 through 64 has a unique count, by adding intervals. The programs compare with trial division only after the spectral evaluation. This is a mathematical argument for $2^{57}$ subsets, not an enumeration of them. The two programs share the transform implementation and FLINT. The verifier checks the archived data by default. Use `--write` only to regenerate them.

## Rebuild the guide and offline site

With the above FLINT dependency, local Chrome and the following packages, run

```sh
python -m pip install reportlab==5.2.0 playwright
python -B research/note-06/guide.py
python -B research/note-06/edition/build.py
python -B research/note-06/edition/test.py
```

The [edition source](edition/) uses the [second edition ZIP](../../releases/prime-spectra-netlify-v2.zip) as a pinned input. Every prior file is included byte for byte, with the earlier landing page renamed `table.html`. The build writes a local preview under `checks/site-v3/` and a separate [third edition ZIP](../../releases/prime-spectra-netlify-v3.zip). Extract it and open `index.html`. The experiments, documents and verification bundle are local. Links to the research archive require a connection. The scripts contain no deployment step.

The browser check unpacks the actual ZIP and uses Chrome both on local files and on loopback. It checks 15 widths, the earlier bookmarks, both plots at all 28 sizes, all 74 square inputs, 116 subsets including all singletons, mismatch markers and keyboard controls. The nested verification bundle contains the nine experiments, their dependencies within the repository, the decimal endpoints and the transcripts.

## A useful next test

Track the variables hidden inside the imported equations, beginning with the two square-denominator witnesses in the simplest example. A bound on these variables would tell us which of the improvements to the outer construction survive translation into actual polynomial equations. In parallel, a genuinely different way to exclude nonintegers is worth looking for. Any scheme that uses a fixed list of small points on fixed elliptic curves to specify a bounded number of possible outputs already faces the [counting obstruction](endpoints.md).
