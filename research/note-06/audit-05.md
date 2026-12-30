# Independent checks of Note 05

[Previous note](../note-05/README.md) · [Current results](README.md)

**Verdict.** I found no failed implication in the central claims as restricted to the stated model. Two qualifications make a large difference. A precision optimizer may throw away most primes. A representation having small traces need not have small coordinates in an arbitrary basis. The first gives the recall calculation below. The second leads to [a change of basis with measurable displacement](orientations.md).

## 1. The list identity

At a prime $p$ in the stated interval, its exponent in the odd least common multiple is 1, and no other candidate contributing to the sum is a multiple of $p$. Reducing modulo $p$ therefore discards all terms except the one controlled by the label at $p$. The proposed nonresidue search succeeds there. At an even false positive only the ordinary list sum contributes, as required. An empty prime window still gives the symmetric-difference formula, although the normalized split is not defined.

In the formal logarithm, the coefficient at a prime power $p^a$ is $\chi(p)^a/a$. The descending recursion removes exactly the higher powers because the test function is evaluated at the final power. Applying the sign to each factor of a nonmultiplicative prediction rule would be a different calculation. [The new exponent inversion](pole.md) gives an independent finite identity for arbitrary weights. The previous short-window restriction was sufficient. [The descending construction](masks.md) now removes it altogether.

## 2. Fixed fields and the price of retaining primes

I checked the [fixed-field proof](../note-05/fixed-fields.md) by first reducing an output class $C$ by its **translation** stabilizer. The image $B$ in $K$ has trivial translation stabilizer and its full inverse image is $C$. Every support upstairs is conjugacy invariant. Thus a nonempty product with image contained in $B$ must already have support $C$. Conjugation invariance gives uniformity there. This is why unequal numbers of product representations of *different* classes cause no problem.

If an intermediate product $P$ does not grow when multiplied by a class $D$, then $Pg=Ph=PD$ for $g,h\in D$. Right translation by $g^{-1}h$ stabilizes $PD$. Later classes can be placed on the left, so this element stabilizes $B$, forcing $g=h$. Thus profiles of noncentral factors have bounded size. The argument would fail without first taking the translation quotient.

In [Bellaïche and Soundararajan, §2.3 and Theorem 7](https://arxiv.org/pdf/1508.02095#page=7), the multi-Frobenian part can have height zero, and the square-full part is allowed to be 1. The central primes give every element of the abelian center of $K$ by fixed-field Chebotarev. The noncentral profiles use disjoint primes. The profile permutation factor is $h!/\prod r_D!$, canceling the $h!$ in the density. The allowed central product is a singleton. In particular the factor is $1/(|Z(K)|\Gamma(\delta_C))=1/(|K|\Gamma(1+\delta_C))$. These checks recover the constants of the previous note.

### A consequence at fixed recall

Use the splitting field of $T^3-2$, $S=\{2,3\}$, the same independently conjugated class-product distribution, and squarefree candidates prime to 6. Denote the identity, three-cycle and transposition signatures by $E,R,T$. Let recall be the fraction of all primes accepted in the interval. For a required **limiting lower recall** $0<r\le1$, constrain sequences of rules by $\liminf_{x\to\infty}\mathrm{recall}(x)\ge r$. This convention matters at the endpoints.

| Signature | Limiting share of primes | $\delta_C$ | $b_C$ | $A_C$ |
| --- | ---: | ---: | ---: | ---: |
| $E$ | $1/6$ | $1/6$ | 0 | 1 |
| $R$ | $1/3$ | $1/6$ | 1 | $1/3$ |
| $T$ | $1/2$ | 1 | 0 | 1 |

For $R$ the translation stabilizer is trivial. The two three-cycles multiplied as sets give the whole alternating subgroup. A transposition class already has size three. Thus only the single three-cycle profile works. For $T$ the translation stabilizer is the alternating subgroup, and the quotient is abelian of order two.

Write $L_*$ for the central Euler product of Note 05. A sharp asymptotic upper envelope for precision is

$$
 \begin{cases}
 \dfrac{\Gamma(7/6)}{L_*}(\log x)^{-1/6},
       &0<r\le1/6,\\[6pt]
 \dfrac{9\Gamma(7/6)}{L_*}(\log x)^{-1/6}(\log\log x)^{-1},
       &1/6<r\le1/2,\\[6pt]
 \dfrac{2\pi^2}{3}(\log x)^{-1},
       &1/2<r\le1 .
 \end{cases}
$$

More precisely, for every allowed sequence of rules the limsup of its precision divided by the indicated expression is at most one. Fixed rules attain ratio tending to one. Accept respectively $E$, $E\cup R$, or $E\cup R\cup T$, excluding all nonprime signatures. Indeed the count for $R$ dominates the count for $E$ by a growing log-log factor, and the count for $T$ dominates both. In the middle case including $E$ improves the numerator at no leading cost. In the last case the central Euler product for $T$ is $(1/\zeta(2))/((1+1/2)(1+1/3))=3/\pi^2$, and half of that squarefree main term has signature $T$. These comparisons exhaust the choices since accepting additional signatures cannot help. Any subset with limiting prime share below $r$ can occur only finitely often along a sequence tending to infinity.

The table is asymptotic. At [the largest recorded window](../note-05/frobenius-check.txt) the three rules give $30669/37333$, $92177/136823$ and $184565/573613$ respectively. All denominators include composites that match the selected prime signatures. The last rule need not accept all candidate integers.

## 3. Moving fields

The [two conditional inputs](../note-05/moving-fields.md) have different roles. [`Upper`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Comparison/Chebotarev/Defs.lean#L6-L19) bounds a subset in a quarter-unit log interval. With subgroup test set $\{1\}$ and parameter $(d^2/x)^{1/5}$ its size condition holds at both starts. Splitting the interval disjointly is legitimate since the upper bound allows arbitrary subsets. Only the complement step needs [`sum_pWeight`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Galois/PrimeIntervalSum.lean#L19-L28), which requires inclusion of the nonexcluded interior primes. Applying it to the total meets that condition. The extra exclusion cost is $O(B/x)$. The threshold $Y_0\asymp B^5d^7$ makes the resulting error smaller than a constant times $1/d$. The small-factor product argument keeps the **same field and exceptional set** on every subsidiary interval. Once $a\le x^{1/3}$, the factor $p\ge x^{2/3}$ is unique and not among the small primes through $x^{1/32}$. This justifies summing without multiplicity. Constants in these implications still depend on the asserted absolute input constants.

## 4. Flags and controls

At $t=n$ a mark depends only on its axis. Changing a splitting acts within the fibers of the quotient by that axis. The two nontrivial chart thresholds see the whole tuple and the quotient, respectively. This gives the common chart used in the finite average of [Note 05](../note-05/flags.md). For two columns $(1,a),(1,b)$ the quotient by their sum has order $\gcd(3^n,a-b)$, by subtracting the first column. The translation by a whole flag used to compare their marks is invertible on the particular pairs under consideration. Applying contraction in both directions gives equality of distances. These checks do not move the slope calculation through the averaging operation.

At general cutoffs the dimension of the box is fixed by reduction to $t$. The cancellation relation for the two whole flags gives the same distance to the negative whole flag for every such box. That calculation alone cannot determine relative interior positions. Our new argument instead uses [outgoing morphisms and the scalar residue test](orientations.md).

At baseline commit `604e687` all three saved computations reproduced exactly after normalizing text line endings and ignoring the final newline. The commands and the archived outputs are in [the previous README](../note-05/README.md). The [new controls](README.md) use additional inputs and proof checks. None of these actions was a full Lean build.
