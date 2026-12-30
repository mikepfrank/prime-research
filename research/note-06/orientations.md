# Do interior flags contain a prime signal?

[Background in Note 05](../note-05/flags.md) · [Quantitative rank calculation](flag-rank.md) · [Full curve](full-curve.md)

**Conclusion in the two natural coordinate systems we studied.** At every interior digit cutoff the averaged flags of a regular finite-group representation, or of $1\oplus\chi_3$ in its split coordinates, are `Same` as a product of ordinary digit flags. Even the second example, with all prime slopes separated before averaging, has this property. A change of coordinates can produce a large relative displacement with no change whatsoever in the trace data. We give a criterion for this and a quantitative example.

These are candidate deductions from the pinned [`constantterm/gln` source](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas). We assume the specified laws and do not claim an independent verification of the Lean corpus. No statement here identifies finite flags exactly when only their limiting distance is known.

## 1. Setting

Use the notation and normalization of [the rank calculation](flag-rank.md). In particular $R=\mathbb Z_\ell$, $\log(\ell^n)/U\to\nu>0$ along the index ultrafilter, and $t/n\to\theta$ with $0<\theta<1$. We write $P_t^d$ for the product of $d$ scalar digit flags. `Same` in the generic fibre means distance $o(\sqrt U)$ along that ultrafilter. The two endpoints follow separately from [Note 05, (5)](../note-05/flags.md).

Let $V$ be a family of [representations satisfying `Small`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean#L102-L112) in a fixed finite free $R$-algebra $O$ of rank $d$. Put $Z=Z(W,V,s)$, the actual family formed with the prescribed frame and positive scale sequence $s$, including its averaging and normalization. Use the [source definition](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean#L65-L82). We assume the state and noise laws of the rank calculation, the height-average laws, `Chebotarev` and the [`HasShtukas` facts](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/Defs.lean#L173-L179) for the place system $W$. In particular $Z$ is a low lattice, as are the [scalar digits](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/Vectors.lean#L11-L20). All maps with varying coefficients below are sequences of linear maps, reduced at level $n$.

The source handles prime sequences and places with distinct filters. Here are the [quantifiers in use](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean#L116-L140).

* A good prime sequence $p$ is eventually prime outside $S_i$ and of moderate size. We call it negligible in size if $\log p=o(U)$. At places over $p$ we use `HoldsAtPlacesOverPrimeSequence`, meaning the source's `nearly` filter on place sequences, conditional on degree one. We retain that quantifier throughout, with no conversion into a pointwise statement at every lift.
* `AtWindow` allows a choice of one admissible center sequence $x$ and a discarded set of primes of vanishing window weight. Its assertion then holds at places in the preceding sense for **each** remaining prime sequence in the window. Such sequences are [good and negligible in size](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/Lemmas.lean#L56-L62). Admissible centers exist, for example [the source choice](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/Corollaries.lean#L66-L70).
* For a row $a_i:O\to R$ and a place sequence $\omega$, put $v_i(\omega)=a_i(\rho_i(W.\mathrm{frob}(\omega_i)))$. Say that this row satisfies the **residue condition** there if
  $\log\lambda_{\ell^{n_i}}(v_i(\omega))=o(U_i)$,
  with $\lambda_Q(v)=\min_{d>0}\max(d,|[dv]_Q|)$ as in [the local test](lifting.md). This is a statement about the whole sequence, for one modulus sequence $n$. The minimizing integers can depend on $\omega$.

## 2. When a row is a morphism

At a fixed interior cutoff the following are equivalent.

1. In the generic fibre the reduction of $a$ is a morphism $Z(n,t)\to\beta_{n,t}$.
2. The residue condition holds at places over every good prime sequence negligible in size.
3. The residue condition holds `AtWindow`.

**Proof of 1 ⇒ 2.** A generic morphism remains a morphism in the local fibre at scale $s$ by [`generic_finer` and `Finer.mor`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Average/Defs.lean#L512-L539). For each of the specified sequences [`Z_frob_zero`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/Vectors.lean#L45-L53) gives the local vector bound of size 0 for $\rho_i(W.\mathrm{frob}(\omega_i))$, with $\Delta=s$. Evaluating [`Vec` and `Bdd`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean#L89-L104) at equal cutoffs makes that column a scalar-to-$Z$ morphism. The local states needed for composition follow by the same finer-fibre laws. Compose to obtain multiplication by $v_i(\omega)$ as a morphism between scalar flags. The [residue theorem](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Noise/Main.lean#L25-L30) gives the desired small multiplier and small numerator at $t'=t$. Equivalently use the scalar calculation of [equation (4)](flag-rank.md). The latter proof uses only laws valid in that fibre as well.

**Proof of 2 ⇒ 3.** Use any admissible center and no discarded primes.

**Proof of 3 ⇒ 1.** Equation (4) of the rank calculation and the morphism criterion show that the residue condition makes the scalar multiplication a morphism in the generic fibre, hence in the relevant local fibre. Use [`Core.mor_out`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/OutgoingMorphisms.lean#L57-L76) with source lattice $\beta$, target box $\beta_{n,t}$, $\Delta=s$, and the row $a$ after the identification $O\otimes_R R\simeq O$. The composite with the mark column $c\mapsto\rho(\mathrm{Frob})\otimes c$ is precisely multiplication by $v_i(\omega)$. The source core is supplied by [`facts_β`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/Vectors.lean#L19-L23). The resulting generic morphism has the required source by [the transport defining $Z$](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/Lemmas.lean#L277-L280). This step uses the **single-cutoff** result. It would be insufficient to feed a condition at just one cutoff into a hypothesis requiring a bound at all levels. $\square$

## 3. The reference flag and the two earlier examples

Take any basis of $O$, even a sequence of bases, and its $d$ coordinate rows. In those coordinates the actual $Z(n,t)$ is `Same` as $P_t^d$ **if and only if** each row meets the residue condition of §2 in sense 3, equivalently in sense 2. The coordinate rows may initially use different windows.

Indeed the row morphisms combine to a morphism to the product by [the product description of $N$](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Noise/Basic.lean#L325-L346), or by adding their composites with the coordinate inclusions. After transport it is the identity. Both boxes have the same subgroup, the kernel of reduction to $t$, since any linear basis change preserves this subgroup under transport. Apply [`same_of_box`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/ProjectionToDivisor.lean#L146-L151). Conversely `Same` gives the coordinate morphisms by [congruence](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/State/Basic.lean#L325-L333) and projection. Transport here uses only [the state maps in both directions](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/State/Defs.lean#L288-L298) and [products of boxes](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/State/Defs.lean#L423-L429).

A simple sufficient condition is that the coordinates of the relevant Frobenii are rational with numerator and denominator at most a fixed power of $p$ times a fixed constant. Indeed these have logarithms $o(U)$ on every admissible window. One may use either interpretation of Frobenius that replaces a unit $p$ by $1/p$ in a cyclotomic coordinate.

* For the regular representation in $R[G]$, use its group basis. Every column is a coordinate vector. For fixed $G$ the hypotheses are checked in [Note 05, §2](../note-05/flags.md). This also covers varying quotients in the same fixed group ring whenever the family satisfies `Small`. In particular the required polynomial bound on the exceptional-prime log sum must be checked.
* For $O=\mathbb Z_3^2$ with $\rho=1\oplus\chi_3$ use the two split coordinates. The columns $(1,p)$ have the required bound. The trace is the sum of coordinates. The image contains $(1,1)$ and $(1,-1)$, a basis at 3. The $3$-adic cyclotomic character is unramified away from 3, and the exceptional set can contain 2 and 3. This verifies the other parts of `Small` as in [Note 05, §3](../note-05/flags.md).

Thus in both examples the actual average at every interior cutoff agrees in the limiting metric with the product of scalar flags. This does not follow merely from the equality of their squared norms. The successful comparison uses the arithmetic of the **coordinates** of Frobenius as well as the trace hypothesis.

## 4. A coordinate change that can be seen

For the product flag, an invertible linear matrix $A_i$ preserves the flag up to `Same` at one interior cutoff exactly when each entry $a_i$ satisfies $\log\lambda_Q(a_i)=o(U_i)$. Indeed compose with coordinate projections and inclusions for necessity, and add the resulting single-entry maps for sufficiency. Use [the scalar criterion](flag-rank.md) and `same_of_box` after transport. This calculation makes no rationality assumption about the matrix.

For an example made from actual representations take $R=\mathbb Z_3$, $O=M_2(R)$ and the ordinary matrix trace. Use the dihedral group of order eight acting by

$$
 R_0=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 S_0=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

It occurs as the Galois group of the splitting field of $T^4-2$. Eisenstein gives the real fourth-root field degree four. Adjoining $i$ doubles the degree. Rotation of the fourth root by $i$ and complex conjugation satisfy the displayed group's relations. The four images $1,S_0,R_0,R_0 S_0$ form a basis of $O$ because 2 is a unit. The trace pairing is nondegenerate by the matrix units. Use a fixed exceptional set containing the ramified primes and 2 and 3. These finite-image data satisfy `Small`, and the associated flags are `Same` as $P_t^4$ in the entry coordinates.

Now conjugate the representation by $U_z=\left(\begin{smallmatrix}1&z\\0&1\end{smallmatrix}\right)$, $z\in R$, possibly varying with the index. It has exactly the same traces at all elements, the same ramification and a transported integral frame. In the transported basis its columns still have bounded integer coordinates. Thus its averaged flag, **in the original entry coordinates**, is `Same` as $P_t^4$ moved by conjugation. This argument does not require finite-level equivariance of a chosen splitting used to define a mark.

Consider the projection onto the top left entry. It sends a conjugated matrix with original entries $(a,b,c,d)$ to $a+zc$. The normalized rank is $\theta$ before the change. Afterward it is

$$
 \theta+\min(\theta,\gamma,1-\theta),\qquad
 \gamma=\lim_{\mathcal U}\frac{\log\lambda_Q(z)}{\log Q},
$$

by [the scalar formula](flag-rank.md), transport and the fact that the other two entries have zero image. Write $Y,Y_z$ for the two actual averaged flags. The quotient probe has squared norm $\log Q$ by [`size_quot_sq`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Chart/ReadingFlags.lean#L172-L174). Apply the [pairing Lipschitz inequality](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Flag/TriangleInequality.lean#L87-L93) to the two flags and this same probe. In our normalization it gives

$$
 \lim_{\mathcal U}\frac{\operatorname{dist}(Y,Y_z)}{\sqrt{\log Q}}
 \ \ge\ \min(\theta,\gamma,1-\theta).
$$

For $z=5/2$ the same coordinate change preserves the product up to `Same`. For $z=\sqrt7\in\mathbb Z_3$ we have $\gamma=1/2$ by [an elementary inequality](lifting.md). The distance divided by $\sqrt{\log Q}$ is then at least $1/2$ in the limit at the middle cutoff. This is a **lower bound**, with no assertion that equality holds.

More generally the two flags agree up to `Same` precisely when $\gamma=0$ at an interior cutoff. Sufficiency follows since all entries of the conjugation matrix on $O$ are fixed integral polynomials in $z$ of degree at most two. A short pair $d,u$ for $z$ gives pairs of subexponential size for all these entries by clearing $d^2$.

## 5. What this gives the prime problem

Given a projective local solution of the original equations, use each normalized coordinate as a shear parameter. The simultaneous agreement of this fixed finite set of pairs of flags, with the denominator condition in [the local test](lifting.md), is equivalent to the existence of short rational coordinates for the input at the chosen growth scale. The more quantitative [line-quotient pairing](flag-rank.md) uses a single probe per local solution.

This explains both the opportunity and the limitation. If one already has an integral basis with small Frobenius coordinates, the limiting averaged flag itself supplies the reference. The new information in these constructions comes from the variable probe or from the deliberately chosen change of coordinates. For a general `Small` representation, the trace of one matrix being a small rational number does not imply that each of its entries has that property. Nor is a test on all candidate local solutions an independent supply of those solutions.
