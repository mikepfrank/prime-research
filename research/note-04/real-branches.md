# What a real root can tell us about a prime

Candidate arguments for review, 29 December 2026. [Overview](README.md) · [Witness sizes](pell-height.md) · [Analytic functions](rational-spectrum.md)

Keep the input $t$ separate from the auxiliary coordinates $x=(x_1,\ldots,x_m)$. For a fixed finite polynomial system over $\mathbb Q$, write
$$
 V=\{(t,x): F_1(t,x)=\cdots=F_r(t,x)=0\}.
$$
Assume that for rational $t$ there exists a rational $x$ exactly when $t$ is a positive prime. The existence of such systems follows from [Bhargava and Burungale, Corollary 1.2](https://arxiv.org/html/2611.16130v2). We use that result as an input. All implications about a given $V$ below can instead start from the displayed description and this assumption.

## 1. The field matters even when the input is fixed

For intuition take $x^2=t$. Rational solutions at positive integer inputs exist exactly at squares, while real solutions exist at every such input. At $t=6$ both roots are irrational. The number 6 itself did not become irrational. This example tests squareness. It illustrates the field issue without purporting to test primality.

The [original paper, §1](../../site/files/Prime-Detection-and-Spectral-Resolution.pdf) makes the following observation. The projection of $V(\mathbb R)$ onto the input line is semialgebraic by [Tarski–Seidenberg](https://arxiv.org/pdf/2010.14046#page=39). That is, one can describe it by finitely many polynomial signs and Boolean operations. On the line the signs can change only at finitely many roots. The projection includes the unbounded sequence of primes, so it contains an entire positive ray.

Thus **every sufficiently large composite has real witnesses, and each of them has at least one irrational coordinate**. The same conclusion would hold for any unbounded set of integer inputs in place of the primes. No claim about the first such composite follows. The stronger statement in the first paper includes all $p$-adic places for inputs avoiding a fixed finite set of prime divisors. The witnesses can depend on the place.

What happens at the primes themselves? Could a rule always select one good real root and let us check it for rationality? The next result places a restriction even on very careful choices.

## 2. Every fixed finite semialgebraic choice misses almost all rational witnesses

**Claim A.** Let $A\subset V(\mathbb R)$ be any fixed semialgebraic subset, allowing real constants, with finite fibers $A_t$ over each $t$. Only finitely many rational points of $V$ belong to $A$.

Equivalently, for every sufficiently large prime, **every** tuple returned by that particular rule contains an irrational coordinate. A different rule can have a different exceptional set. A procedure with a growing arithmetic search, or a rule using unrestricted oscillation, lies outside this claim.

### Step 1. An algebraic curve cannot carry infinitely many different primes

Call a curve horizontal when $t$ is nonconstant on it. Every irreducible horizontal curve over $\mathbb Q$ contained in $V$ has only finitely many rational points.

Suppose there were infinitely many. The curve is geometrically irreducible, since otherwise its conjugate components meet only in finitely many points and a rational point must lie in all conjugate components. Discard the finitely many singular points and pass to the smooth projective model $C$. The function $t$ gives a finite morphism $C\to\mathbb P^1$.

The infinitely many rational points have integral $t$. They are $S$-integral on $C^\circ=t^{-1}(\mathbb A^1)$ for a single finite set of places $S$. Indeed its affine coordinate ring is finite over $\mathbb Q[t]$. Choose generators and monic equations for them over $\mathbb Q[t]$. Outside the finite set of primes dividing coefficient denominators, evaluating at any integral $t$ gives monic equations with integral local coefficients. Their rational roots are integral there. This step does not assume integrality of the original auxiliary coordinates.

By [Siegel's theorem on integral points](https://arxiv.org/pdf/0907.2097#page=1), $C$ has genus zero. A smooth projective genus-zero curve with a rational point is $\mathbb P^1$ over $\mathbb Q$. The original coordinates are now rational functions of one rational parameter, away from finitely many exceptions. Choose a closed real parameter interval avoiding poles and exceptions where $t$ has nonzero derivative. On the rational parameters in this interval it takes infinitely many different bounded rational values, all of which would have to be positive primes. This is impossible.

### Step 2. A finite semialgebraic choice reduces to curves

Project $A$ onto each plane $(t,x_i)$. Each image has empty interior because the fibers are finite. Being semialgebraic it lies in the zero set of a nonzero real polynomial. To see this, take a sign description with all identically zero polynomials removed. At a point where none vanishes, all signs persist on an open neighborhood. Thus the product vanishes throughout the image.

On the **rational points** of $A$ we may take a nonzero polynomial $P_i(t,x_i)$ with rational coefficients of the same or smaller degree. The evaluation equations for its coefficient vector have rational entries. Their row space has a finite rational basis, and the real nullspace is nonzero. This argument works even for transcendental constants in the choice rule.

Take the Zariski closure over $\mathbb Q$ of these rational points. It lies in $V$ and satisfies every $P_i=0$. On a component where $t$ is nonconstant, each $x_i$ is therefore algebraic over $\mathbb Q(t)$. Such a component is a curve, covered by Step 1. The remaining components account for only finitely many values of $t$, each with finitely many selected points. This proves Claim A.

## 3. Where the rational points must lie

**The closest point to the origin.** A nonempty real fiber is closed and has a minimum Euclidean norm. On the compact set of minimizers choose the lexicographically first tuple. The rule is semialgebraic over $\mathbb Q$ by elimination of the quantifiers expressing minimality and ties. It gives exactly one point whenever a solution exists. By Claim A it eventually returns an irrational tuple even on primes.

**All isolated solutions at once.** Being isolated in the fiber can be expressed by quantifying a positive radius containing no other solution. The set of these points is semialgebraic with finite fibers, since a semialgebraic set has only finitely many connected components. It follows that above every sufficiently large prime **no rational witness is isolated**. In every neighborhood of such a witness there are uncountably many real solutions and hence irrational ones. For example, the set of attained distances from the witness is semialgebraic and has 0 as an accumulation point, so it contains an interval.

**A local geometric strengthening.** One can stratify $V$ over $\mathbb Q$ into finitely many smooth locally closed pieces on which $t$ is constant over an algebraic extension or has differential of rank one. Indeed, on each reduced irreducible component with $t$ nonconstant the smooth locus where $dt\ne0$ contains a dense open set in characteristic zero. Remove intersections of components at this step and repeat on the lower-dimensional complement. Constant components contribute only finitely many input values. A rank-one piece of dimension one lies in a horizontal curve and Step 1 applies to its closure. Consequently outside finitely many inputs, **each rational witness belongs to a smooth piece of positive relative dimension**. Locally in the fiber the implicit function theorem gives a positive-dimensional analytic manifold through that point over $\mathbb R$ and separately over each $\mathbb Q_p$. No density or infinitude of rational points in that manifold follows.

**Size of a chosen real witness.** For a fixed finite semialgebraic choice defined over $\mathbb Q$, the plane polynomials of Step 2 can be taken over $\mathbb Z$ on the entire choice, by rational quantifier elimination. At an integer $n$ outside finitely many exceptions their specializations are nonzero, of bounded degree and coefficient size $O(n^A)$ for some fixed $A$. The usual root bound gives $\|x\|_\infty=O(n^A)$. In the presentation retaining the [14 integer equations](pell-height.md), every rational witness at a prime eventually has at least one coordinate larger than **any** fixed power of the prime. Here the shortest real solution and even the smallest rational witness in the integer coordinates are extremely far apart.

**Distance to bounded denominators.** For the same $\mathbb Q$-defined choice there are constants $c>0,C,d$ such that for all sufficiently large integer inputs $n$, any selected tuple $x$ satisfies
$$
 \|x-a/q\|_\infty\ge c n^{-C}q^{-d}
 \quad(a\in\mathbb Z^m,\ q\in\mathbb Z_{>0}).
$$
Indeed by Claim A some coordinate $\alpha$ is irrational. Its primitive minimal polynomial divides a specialized integral polynomial of degree at most $d$ and height $O(n^A)$. Its leading coefficient is bounded by the same estimate by Gauss's lemma. All its roots are $O(n^A)$, so its derivative within distance 1 of $\alpha$ is $O(n^{Ad})$ by differentiating the factored form. At any rational $a_i/q$ its absolute value is at least $q^{-d}$. Apply the mean value theorem within distance 1, adjusting the constant for larger distances. The exceptional threshold from Step 1 need not be effective.


## 4. A small residual can be exactly as misleading as the denominator allows

Consider an equivalent presentation obtained as follows. First clear denominators and introduce intermediate product variables to reduce the system to integer equations of degree at most two. Write the input within that system as $T$. Introduce four flags $e_i^2=e_i$ with $\sum_{i=0}^3e_i=1$, impose $T=e_0t$, and homogenize each reduced equation in $(T,x)$ to degree two with $e_0$. Require $(1-e_0)x=0$ componentwise and
$$
 y_1^2=2e_1,\qquad y_2^2=17e_2,\qquad y_3^2=34e_3 .
$$
Every equation still has degree at most two. Over $\mathbb Q$ the only possible flag is $e_0=1$, giving the original test. Over $\mathbb R$ there are isolated extra solutions at **every** input. Over every $\mathbb Q_p$ at least one extra choice works too. At 2 use $17\equiv1\pmod8$, at 17 use $2\equiv6^2\pmod{17}$, and elsewhere either one of the first two units is a square or their product is. This changes the local behavior while preserving the rational answer.

Set $e_1=1$ and use
$$
 a_j+q_j\sqrt2=(1+\sqrt2)^j,\qquad y_1=a_j/q_j,\qquad j\ge1,
$$
with all other auxiliary coordinates zero except the flag. The maximum absolute residual is exactly $1/q_j^2$, since $a_j^2-2q_j^2=(-1)^j$. The distance to the positive real root is $1/(q_j^2(y_1+\sqrt2))$.

For **any** integer system with auxiliary degree at most $d$, integer input and a common denominator $q$, the quantity $q^d\max_j|F_j(n,a/q)|$ is a nonnegative integer. A value strictly below 1 forces an exact solution. For the quadratic presentation above and a composite input the lower bound 1 is attained for infinitely many $q$. Thus a tolerance that ignores denominators can accept arbitrarily good false positives. This example was deliberately added to the equations. The ray and the non-isolation theorem require no such modification.

## 5. Extension to a wider class of real selection rules

Here is a weaker counting conclusion for a wider class. An o-minimal expansion of the real field permits additional functions while retaining the property that each definable subset of the line is a finite union of points and intervals. Definability throughout this section is in one fixed such expansion, with parameters allowed.

**Claim B.** Let $A\subset V(\mathbb R)$ be definable with finite fibers. For every $\epsilon>0$ the number of rational points of $A$ of height at most $H\ge2$ is $O_{A,\epsilon}(H^\epsilon)$, using the maximum of the reduced coordinate numerators in absolute value and their positive denominators. Thus for every fixed $b>0$ the number of primes $p\le X$ at which the rule finds a rational witness of height at most $X^b$ is $O_{A,b,\epsilon}(X^\epsilon)$. This last bound still holds with a common denominator in the definition of height.

**Proof.** By uniform finiteness and lexicographic ordering we have finitely many definable selections, each defined on a union of points and intervals. A bounded range of input contributes only finitely many rational hits since the input must be a prime. Take one selection on a positive ray. If each coordinate satisfies a nonzero real polynomial relation with $t$ on some tail, Step 2 and Step 1 give finiteness. Otherwise choose a coordinate $f(t)$ with no such relation on any tail.

For every fixed $d$, after discarding a bounded initial interval there is a uniform bound on the number of intersections of the graph of $f$ with **each** nonzero plane polynomial of degree at most $d$. To prove it, let $v(t)$ be the vector of monomials through degree $d$ evaluated at $(t,f(t))$. At each $t$ consider the span of the vectors for arguments in a sufficiently small open neighborhood of $t$. This span stabilizes as the neighborhood shrinks by finite dimension. Its dimension is definable, for instance by testing determinants in all sufficiently small neighborhoods. It is therefore constant on a tail. There the subspace itself is locally constant, since the span at a nearby point is contained in the stabilized span at $t$ and their dimensions agree. By connectedness it is fixed. It must be full or we would have a relation on a tail. Thus no such polynomial vanishes on any subinterval of this tail. Every intersection is finite by o-minimality, uniformly in the coefficients by cell decomposition.

Use the hypersurface covering step in [Bhardwaj and van den Dries, Theorems 1.2 and 1.3](https://arxiv.org/pdf/2010.14046#page=3), with [Appendix A](https://arxiv.org/pdf/2010.14046#page=32) for uniform finiteness. Invert $t$ and, on pieces with $|f|>1$, invert $f$ too. This puts the graph in a bounded square without increasing rational height. The covering theorems give $O_\epsilon(H^\epsilon)$ plane curves of some fixed degree $d$ to cover all its rational points through height $H$. After undoing the reciprocals and clearing denominators, each curve lies in a nonzero polynomial of degree at most $2d$. Use the preceding intersection bound at degree $2d$. The discarded bounded range of $t$ contributes only finitely many primes. Projection to $(t,f(t))$ counts every hit on this selection because the input determines the tuple. Summing over selections proves Claim B.

This use of the covering step avoids assuming that a general definable function is analytic or that its graph has only finitely many semialgebraic arcs. The counting result has a height restriction. Claim A has none.

## 6. If the test is guaranteed only on positive integer inputs

There is a useful variant of Step 1. Suppose the rational projection might include nonintegers, but every **positive integer** it contains is prime. Then a horizontal curve contains only finitely many rational points with positive integral input. Claims A and B still apply to hits at positive integer inputs with that qualification throughout. For Step 2 one takes the closure of just those hits.

Here is a proof. If there are infinitely many such points then $t$ is unbounded above at them, by finiteness of every fiber on the curve. The same integrality argument and Siegel give genus zero and at most two geometric poles of $t$. We again have a rational parameter. Discard the finite set of exceptional parameters where the original coordinates are undefined.

* **One pole.** It is rational. Move it to infinity, so $t=L(z)$ is a rational-coefficient polynomial. Choose an allowed $z_0\in\mathbb Q$ with $L(z_0)=p$ prime. For sufficiently divisible $M>0$, $L(z_0+Mj)\equiv p\pmod p$ in integers for all $j\in\mathbb Z$. This follows by clearing the Taylor coefficients and including a factor $p$ in $M$. One direction of this progression gives arbitrarily large positive values, hence composites.
* **Two rational poles.** Move them to $0,\infty$. Then $L$ is a Laurent polynomial with both positive and negative powers. Integrality of $L(z)$ bounds each valuation of $z$ above and below, and forces zero valuation away from finitely many primes. Indeed for sufficiently positive or negative valuation the extreme term uniquely has the lowest, negative valuation. Outside the primes of coefficient denominators and extreme numerators any nonzero valuation gives this contradiction. Only finitely many rational $z$ remain.
* **Two conjugate poles.** They are defined over a quadratic field $K$. Choose a rational parameter $s$ with both poles finite, at $\alpha,\bar\alpha$. Now $z=(s-\alpha)/(s-\bar\alpha)$ has norm one, and $t=L(z)$ is a Laurent polynomial over $K$ with both extreme terms present. Conversely any such $z\ne1$ comes from a rational $s$ by inversion and conjugation. The valuation argument bounds the possible fractional ideals of $z$ to a finite list. In an imaginary quadratic field the unit group is finite, an impossibility. In a real quadratic field take a subsequence on which $t\to+\infty$, $z$ has fixed sign in one embedding and $|z|\to\infty$ or $0$. Fix one $z_0$ from it with $t=p$. There is a totally positive norm-one unit $\lambda>1$ in that embedding, by the real quadratic unit theorem. Replace it by a power congruent to 1 modulo $pM$ in the ring of integers, where $M$ clears the denominators of all Laurent coefficients of $L(z_0 Z)$. This is possible by finiteness of the residue ring. Choose the sign so that $z_0\lambda^{\pm j}$ goes to the same end as the subsequence. Its $L$-values are rational by conjugation, differ from $p$ by elements of $p\mathcal O_K\cap\mathbb Q=p\mathbb Z$, and tend to positive infinity by the sign of the dominant term. Again there are composite inputs.

These cases exclude infinite hits even with the weaker premise. The shorter argument in §2 suffices for the original project.
