# Reading the shtuka construction at finite and limiting resolution

Source audit and candidate deductions, 30 December 2026. We inspected selected definitions, theorems and proof paths in [constantterm/gln at 9924a35](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas). We have not rebuilt the full library, verified all its assumptions or formalized our deductions. [Andrew Sutherland's verification page](https://math.mit.edu/~drew/gln/) records separate checks of the formal corpus. The results here that use the formal model are conditional on the specified laws.

## 1. Which statement is relevant?

The [assembled statement](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/ClassicalResults/Assembly/MainTheorems/Shtukas.lean#L7-L15) combines a system of places, scaling, an existence theorem for representations, a Lang theorem and positivity. We use the representation branch. The [statement of Theorem D](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Statement/RepresentationHasShtuka.lean#L10-L54) concerns semisimple number-field Galois representations over $\mathbb Q_\ell$ with a bound on Frobenius traces. Its [proof](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationHasShtuka.lean#L51-L76) uses a particular construction, `T.shtuka`, and properties obtained in [EveryPrime](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/EveryPrime.lean#L233-L246).

For each positive scale $s$ the construction assigns a family of flags to finite reductions modulo $\ell^n$. The additional index $t$ selects a digit cutoff. The conclusions include controlled changes of scale, comparisons under Frobenius, shortness conditions and a uniqueness clause up to `Same` under hypotheses. They do not assert that an arbitrary rational solution of a polynomial is a point or a vector in these spaces. The [Lang theorem's hypotheses](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L28702-L28710) concern maps, kernels and filtered spaces, with specific conditions at good places. The [other uses of the word shtuka](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/ArthurParameters/ShtukaModuli/Main.lean#L10-L16) need their own input data. None of these steps justifies identifying our minimum rational witness height with a model height.

### Where primes enter

In the [representation, frame and spread definitions](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean#L37-L82), take the open subgroup equal to all of $G_{\mathbb Q}$. The coefficient ring here is $R=\mathbb Z_\ell$, and $O$ is a finite free $R$-algebra of rank $d$. The image of $\rho$ lies in the units of $O$. A finite exceptional set $S$ contains 2, 3 and all ramified primes. A frame at exponent $e$ is a $d$-tuple of Galois elements whose images span a module containing $\ell^e O$. Take the least exponent and use the union of the chosen image classes modulo $\ell^{e+1}$. In both examples below this accepts every Frobenius.

At the prime level the [window](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Galois/Defs.lean#L9-L23) and weight are

$$
 I_x=[x,\sqrt e\,x],\quad x_n=\exp((\log n)^2),\qquad
 w_p=\frac{\log p}{p},\quad M(x)=\sum_{\substack{p\in I_x\\p\notin S}}w_p.
$$

Here $e$ in $\sqrt e$ is Euler's number. Throughout, $p$ denotes a prime. The [measure on algebraic primes](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/PrimesAndReadings/AlgebraicPrimes.lean#L21-L68) takes counting measure on rational primes and 0, times Haar probability on $G_{\mathbb Q}$, and pushes it forward by translating a base place. Only the finite primes in the window survive. Thus the prime test is already in the measure and in the window. Direct evaluation alone does not answer how to find the primes.

For an unramified quotient, different Frobenius lifts have the same image and moving the place conjugates that image, as in [Unram.frob_smul](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Galois/Frobenius.lean#L199-L216). In a finite quotient the Haar average at $p$ is therefore uniform on $C_p$, since each conjugate has the same number of preimages. This also follows from the [finite group reduction](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Comparison/Chebotarev/StepanovComplement.lean#L12-L39).

Write $m(v)$ for the mark at an algebraic prime $v$ before multiplying by $d$. After identifying $O\otimes_R R$ with $O$, the expression on a nonempty window is, schematically,

$$
 s^{-1}\cdot\operatorname{HN}_v\left(
  s\,\frac{w_{p(v)}\mathbf1_{I_x\setminus S}(p(v))}{M(x)}
        \cdot d\cdot m(v)\right).
 \tag{1}
$$

Set the argument to zero off the selected primes, including the infinite place. Here HN refers to the Harder–Narasimhan operation in this model. At $x=x_n$ this is the specified shtuka, while a free $x$ uses its `spread` operation. Equation (1) is a flag operation, with linear averaging justified below only in a common chart.

## 2. Regular representations give an exact post-averaging formula

Let $G$ be a finite Galois quotient of order $d$. Use $O=R[G]$ with $\rho(\sigma)=[\bar\sigma]$, realized by left multiplication. The image algebra is the group ring because the basis units all occur and left multiplication is faithful. The regular trace is $d$ times the coefficient of the identity. It is cyclic and its pairing is nondegenerate by testing against inverse basis elements. This works even if $\ell$ divides $d$, since only zero-kernel nondegeneracy is required. The representation is semisimple over $\mathbb Q_\ell$ by finite-group averaging. The trace at Frobenius is $0$ or $d$. The frame exponent is zero, since the basis occurs, and any such frame must use every basis vector. Finite image gives continuity, and all primes outside $S$ have trivial inertia image.

For the explicit finite calculation we assume the system and chart laws. We do not invoke the general theorem of existence. Fix $n=t\ge 1$. Identify $O/\ell^n O$ with the product of $d$ copies of $R/\ell^n R$ indexed by $G$. Let $q_g$ be the partition by coordinate $g$. Together these give a chart, meaning that the joint map to the product of the quotient sets is bijective. Define

$$
 r_g(x)=\frac1{M(x)}\sum_{\substack{p\in I_x,\ p\notin S\\g\in C_p}}
                         \frac{w_p}{|C_p|}.
$$

**Finite calculation.** For every $s>0$ and $M(x)>0$,

$$
 Z_x(s;n,n)=\operatorname{chart}\big(q,(-d\,r_g(x))_{g\in G}\big).
 \tag{2}
$$

For an empty window, use the zero flag by the totalized division of the source formula. No unit-mass claim is made then.

**Proof.** At $t=n$, [the digit flag](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Chart/BetaFlags.lean#L95-L116) is the whole flag of coefficient $-1$. Under the tensor identification the map marking $g$ sends $a$ to $a[g]$. The [definition of along](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean#L21-L30) and [existence of a splitting for a unit mark](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/Marks.lean#L42-L68) express the mark by taking the first factor in a splitting along this line. This is the product with the zero flag on a complement, by [the inclusion identity](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean#L116-L121) and [oplus_zero](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Chart/Product.lean#L141-L149).

The chosen splitting need not be the coordinate splitting. Apply [the chart transport, product and congruence laws](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/PrimesAndReadings/SpacesOfReadings.lean#L73-L83). For any threshold $a\le-1$ the selected coordinates require equality of the full tuples. For $-1<a\le0$ they require equality in the quotient by the $g$-axis, hence equality of all coordinates other than $g$. For $a>0$ there is no condition. These tests agree with the coordinate chart with coefficient $-1$ at $g$ and zero elsewhere. This step avoids assuming a preferred complement and is specific to this cutoff.

All the resulting marks now use a common chart. [Nonnegative dilation](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Chart/ReadingFlags.lean#L68-L81) scales its coefficients. The coefficient functions are locally constant under an open normal subgroup, with finite prime support. Thus [harderNarasimhan_chart](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/PrimesAndReadings/Defs.lean#L71-L81) integrates these coefficients. The scale cancels, and Haar conjugation gives (2). This proves the formula for the explicit construction. It does not identify every representative of an asymptotic equivalence class pointwise.

Each coordinate partition has entropy $n\log\ell$. Hence the [pairing and distance formulas](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Chart/ReadingFlags.lean#L68-L79) give, for two flags on this chart at the same level,

$$
 \langle Z,Z'\rangle=d^2 n\log\ell\sum_g r_g r'_g,\qquad
 \operatorname{dist}(Z,Z')^2=d^2 n\log\ell\sum_g(r_g-r'_g)^2.
 \tag{3}
$$

These recover every coordinate by pairing with a coordinate flag. The whole flag of coefficient $-1$ is the uniform vector $r_g=1/d$. Its squared distance from $Z$, divided by $d n\log\ell$, is $d\sum_g(r_g-1/d)^2$. Regardless of this distance, [each cut of a chart flag has zero height](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/PrimesAndReadings/Defs.lean#L46-L52), hence [the whole chart flag has height zero](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Average/Height.lean#L54-L58). In particular the chart height cannot stand in for a varying rational numerator or denominator bound.

For $G=C_2$ write $r_+$ and $r_-$ for the split and inert masses. Formula (2) gives $(-2r_+,-2r_-)$. The [quadratic test](quadratic.md) uses this finite result **after** averaging.

## 3. A different two-dimensional representation retains the integer before averaging

Use $\ell=3$, $O=\mathbb Z_3\times\mathbb Z_3$ and $\rho=1\oplus\chi_3$, with $\chi_3$ the 3-adic cyclotomic character. Arithmetic Frobenius at $p\ne3$ maps to $(1,p)$ by its action on roots of unity at all powers of 3. This is the [cyclotomic Artin map](https://math.mit.edu/classes/18.785/2015fa/LectureNotes20.pdf#page=2). The two images $(1,1),(1,-1)$ of identity and complex conjugation span $O$ over $\mathbb Z_3$. Every exponent-zero frame uses both units modulo 3, so again the frame includes everything. The diagonal trace $1+p$ satisfies a bound $2p$.

For any integer $a$ set $A_j=(\mathbb Z/3^j)^2$, $L_j(a)=\langle(1,a)\rangle\subseteq A_j$. Write $Q_j(a)$ for the quotient flag of this line and $M_j(a)$ for the mark of the column on the diagonal, **before** the factor $d=2$ and HN. For $j=0$ use the trivial group and zero flags. The column always splits by first-coordinate projection, even for $3\mid a$ when the column is not a unit of $O$. These are arithmetic probes for arbitrary slopes. Only prime slopes arise as Frobenius inputs.

By [pair_quot](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Chart/ReadingFlags.lean#L168-L181),

$$
 \langle Q_j(a),Q_j(b)\rangle
 =\log [A_j:L_j(a)+L_j(b)]
 =\log\gcd(3^j,a-b).
$$

Indeed subtract the first generator from the second to get $(0,b-a)$, then divide out the first line. The same formula holds for $M_j$. In a splitting along $L_j(a)$ the coefficients for $Q_j(a)$ and $M_j(a)$ are $(0,1)$ and $(-1,0)$. Adding the whole flag of coefficient $-1$ takes the first to the second, and adding the whole flag of coefficient $1$ takes it back, by [chart addition](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Chart/ReadingFlags.lean#L74-L79) and [whole_eq_chart](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Chart/ReadingFlags.lean#L116-L132). The shifts are common to all slopes. Each translation contracts distances by [dist_add_le](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Flag/Sum.lean#L142-L146). Applying both proves equality of distances. Both flags have squared norm $j\log 3$, so polarization gives equality of pairings. This avoids assuming that addition of arbitrary flags is linear.

Thus the successive-level difference

$$
 \frac{\langle M_j(a),M_j(b)\rangle-\langle M_{j-1}(a),M_{j-1}(b)\rangle}{\log3}
 =\mathbf1_{a\equiv b\bmod 3^j}
 \tag{4}
$$

is an exact congruence test. For the actual window at level $n\ge1$, even its upper endpoint is below $3^n$. In fact $(\log n)^2/n\le4/e^2$ by differentiation and $4/e^2+1/2<\log3$. Thus (4) at $j=n$ is the equality test on that window. Compare the **same** two columns reduced at the two levels. The two levels do not use two successive prime windows here.

This identifies a point at which separation is present. It holds equally for composite slopes and does not itself select primes. The many slope lines need not lie in one chart. There is no justification for interchanging their pairings with HN or for reading (4) off the final averaged shtuka.

## 4. A universal loss of information on the diagonal

The following implication uses the stated lattice and state results. It applies more widely than the regular representation calculation. The limiting notion of equality discards some data which are exactly available at each finite level.

At indices $i$ write $U_i$ for the diverging scale, $n_i=O(U_i)$ and $0\le t_i\le n_i$. Take an actual generic lattice $Y$ on a free module of fixed rank $d$ over $\mathbb Z_\ell$. Denote its flags by $y_i=Y_i(n_i,t_i)$ and put $w_i=\mathrm{whole}(-1)$ on the same spaces. The generic fibre uses identity reductions. Its [pairing and Same relation](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean#L54-L86) take an ultralimit of pairings divided by $U_i$ and identify sequences at distance $o(\sqrt{U_i})$, respectively.

The [lattice axiom](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Fibre/Defs.lean#L97-L107) gives a box with subgroup $D_i$ the kernel of reduction from level $n_i$ to $t_i$. Its index is $\ell^{d t_i}$. Write $P$ for the limiting pairing and $a=\lim_{\mathcal U}d t_i \log\ell/U_i$. The [two box identities](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/State/Defs.lean#L393-L406) give

$$
 P(y,y)=a,\qquad -P(y,\mathrm{whole}(1))=a.
$$

For the second use the rank of the identity map, whose kernel is zero, and [quot_bot](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Chart/ReadingFlags.lean#L168-L173). By the state's cancellation clause $P(y,w)=a$. Therefore

$$
 \lim_{\mathcal U}\frac{\|y_i\|^2}{U_i}=a,\qquad
 \lim_{\mathcal U}\frac{\operatorname{dist}(y_i,w_i)^2}{U_i}
 =\lim_{\mathcal U}\frac{d(n_i-t_i)\log\ell}{U_i}.
 \tag{5}
$$

The required boundedness follows from [State.normed](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/State/Basic.lean#L315-L317) and the whole-flag norm formula. Equivalently use [same_iff_pairing](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/State/Basic.lean#L246-L258). At $t_i=n_i$ one can check this independently by combining [box_whole and Box.mor_whole](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/State/Defs.lean#L433-L451) with [same_of_box](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/ProjectionToDivisor.lean#L146-L151), since [down_self](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Basic/Adic.lean#L195-L196) has zero kernel.

**Consequences.** At $t=n$, or within $o(U)$ of it, all such flags are `Same` as the whole flag of coefficient $-1$. Within $o(U)$ of $t=0$ they are `Same` as zero. At interior cutoffs their limiting squared norm is still prescribed. The calculation leaves open what relative positions at interior cutoffs can encode. This is a conclusion in the limiting metric only.

For a fixed regular representation, ordinary Chebotarev and partial summation also give $r_g(x)\to1/d$ in (2). For a varying family, [Small](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/RepresentationVirtualLattice.lean#L102-L112) requires, among other conditions, polynomial control in $U$ of the sum of logarithms of exceptional primes. [The frame comparison theorem](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Motives/AbelianVarieties/Shtukas/Shtuka/Existence.lean#L195-L210) assumes admissible windows and low lattices, and concludes `Same`. One cannot insert an arbitrary height mask into its weights and infer the same conclusion for that new object. The [cost calculation](moving-fields.md) explains how a finite quadratic test can have a large imbalance without contradicting (5).
