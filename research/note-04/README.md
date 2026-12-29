# Which zeros identify primes?

[Five-page illustrated guide](output/pdf/which-zeros.pdf) · [Project overview](../../README.md) · [First paper](../../site/files/Prime-Detection-and-Spectral-Resolution.pdf) · [The earlier 79-zero calculation](../note-03/README.md)

If a polynomial system recognizes primes by the existence of **rational** solutions, what happens when a solver searches over the **reals**?

Keep the input fixed. For $x^2=6$ the real answers are $\pm\sqrt6$. The input 6 stays an integer. For a system representing primes, the first paper shows that **every sufficiently large composite** has a real solution, and at least one coordinate in each such solution has to be irrational. The rational definition remains exact. A solver that checks only the existence of real roots loses the distinction.

This note follows the original question in two directions. Can we choose real roots more carefully? Can we build an analytic function that retains the rationality requirement?

**[Does the formula use the primes to find the primes?](no-prime-list.md)** The sum on page 4 of the guide is an interpolation of a known list. A follow-up computes $A$ from ordinary sums over integers and tests what it can do. One rounded sample distinguishes the two neighboring odd inputs. Two normalized coefficients suffice to identify every single omission from the earlier 95-prime table and, in a separate run, to recover the table starting from no labels. A control experiment skips the interpolation entirely. [Reproduction steps](no-prime-list.md#reproduce)

## Proposed results for review

| Question | Finding | Argument |
| --- | --- | --- |
| Can a fixed polynomial rule select the right real roots? | Every fixed semialgebraic rule returning finitely many tuples at an input finds rational witnesses at only finitely many primes. Even the shortest real solution, with ties broken in coordinate order, eventually misses. | [Real branches and rational points](real-branches.md) |
| Can a periodic equation repair the loss? | Several coupled integer constraints can enforce rationality. With just one unrestricted sine argument and otherwise polynomial constraints, a test accepting almost all primes must also accept almost all integers coprime to a fixed modulus. | [One periodic argument](one-phase.md) |
| How large can the smallest witness be? | For the specific 14 equations of Jones, Sato, Wada and Wiens we propose an exact minimum and growth law. At 2 the largest required coordinate has about $4.885\times10^{58}$ **decimal digits**. This concerns the integer coordinates of that presentation. | [The Pell calculation](pell-height.md) |
| Can we get real zeros at exactly the primes? | Keeping numerator and denominator indices gives an entire function with that property in the exact limit. Its Taylor coefficients after normalization are prime zeta values. A sharp bandwidth follows from the range and integer interpolation conditions. | [Rational solutions and the zeta function](rational-spectrum.md) |

The last two results fit together. The limiting function depends only on which integers have rational solutions. The rate of approach depends on how large a solution must be. For a fixed test at $1/2$, a positive power rate in the resolution parameter is equivalent to polynomially bounded minimum heights. The 14-equation integer calculation instead gives a leading error of $2/(\pi^2\log_4(1/\eta))$, where $\log_4$ means **four iterated natural logarithms**. For a full rational encoding retaining that integer system we obtain only a lower bound on the error.

The real roots of the original equations, the real zeros of this new function, and the complex zeros of the Riemann zeta function play different roles. The connection to the [previous explicit formula](../note-03/sequential.md) is through sums of prime weights. There is no identification of their individual zeros.

## What still needs review

* The mathematical arguments are working proofs. The statements using a particular prime representation take its exact rational projection as a premise. The paper of Bhargava and Burungale is used for existence and padding, without an independent audit of that paper.
* The calculation for 2 checks the size of a particular tuple in two ways. The exclusion of every smaller tuple depends on the index and comparison arguments. The modular checks alone could never establish minimality.
* The periodic result allows a finite Boolean combination of separate tests. It gives no such conclusion when several integer witnesses constrain each other. Its density estimate allows infinitely many exceptional integers.
* The construction supplies no efficient primality algorithm and makes no claim about where the zeros of the Riemann zeta function lie. A central remaining question for this project is whether one can exhibit a substantially smaller rational representation with an explicit upper bound on the height of every auxiliary coordinate needed.

## Reproduce the checks

From the repository root with Python 3.11 or 3.12, the first three programs use only the standard library. They read the indicated archived data and print their results. They do not modify the website or fetch data.

```sh
python -B scripts/check_witness_heights.py
python -B scripts/check_rational_spectrum.py
python -B scripts/check_one_phase.py
```

* [Height transcript](height-check.txt) includes 6,144 Pell index comparisons, all 14 equations modulo 36 moduli, and the integer digit count at 2. The estimates of iterated logarithms use rounded decimals.
* [Spectrum transcript](spectrum-check.txt) includes 288 finite mode searches, 60 decimal places from zeta values, a comparison with the saved 79-zero experiment and a numerical convergence test with three representations of squares.
* [Periodic tests](one-phase-check.txt) count the joint outcomes in four reduced residue classes through ten million. All boundary tests use exact integer square roots.

For a second calculation of the digits and the illustrated guide, use an environment with the following packages. The [independent check](independent-check.txt) compares ball arithmetic with the two saved transcripts. The [guide source](guide.py) uses the bundled Lato fonts, the earlier recovered table and the saved checks.

```sh
python -m pip install --only-binary=:all: python-flint==0.9.0 reportlab==5.2.0
python -B scripts/audit_witness_spectrum.py
python -B research/note-04/guide.py
```

The analytic tests and the exact integer checks are separately labeled in the detailed notes. The [first website](../../site/) and the [second website package](../../web/README.md) remain separate from this research checkpoint.
