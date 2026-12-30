# What has to be added to a local point?

The original obstruction concerns the existence of a point over each completion. Here we add one piece of global information to a finite reduction at **one** prime $\ell$. We ask for small ordinary integers representing its projective coordinates simultaneously. This yields a finite exact comparison, then a limiting connection to the [interior flags](orientations.md). Only the latter interpretation uses the formal model.

## 1. The finite test

Fix the [common height convention](cover.md) and an integer input $x$. Clear coefficient denominators. For each nonzero equation write

$$
 F_j(x,y)=\sum_{a,\alpha}c_{ja\alpha}x^a y^\alpha,\qquad
 G_j(x,b,Y)=\sum_{a,\alpha}c_{ja\alpha}x^a b^{d_j-|\alpha|}Y^\alpha ,
$$

where $d_j=\deg_y F_j$, $e_j=\deg_x F_j$ and $C_j=\sum|c_{ja\alpha}|$. For $Q=\ell^n$ write $[v]_Q$ for a least absolute residue (break ties consistently). A local candidate $z=(z_0,\ldots,z_m)$ modulo $Q$ must satisfy

1. $G_j(x,z)=0\bmod Q$ for every $j$.
2. Some unit coordinate has been normalized to 1. We may fix the first unit as pivot. Its index need not be 0.
3. $z_0\ne0\bmod\ell^{\lceil n/2\rceil}$.

For a normalized tuple define the positive integer

$$
 J_Q(z)=\min_{d\in\mathbb Z_{>0}}\max\{d,|[dz_0]_Q|,\ldots,|[dz_m]_Q|\}.
 \tag{1}
$$

This is a finite minimum since $d=1$ gives an initial bound. Allowing $d$ divisible by $\ell$ is intentional. For $\ell$ odd the relation being tested is the same congruence relation seen by the successive-level slope pairings of [Note 05, §3](../note-05/flags.md), now with general multipliers and several coordinates.

**Finite comparison.** Let $X\ge\max(1,|x|)$, $B\ge1$ an integer. If

$$
 B<\ell^{\lfloor n/2\rfloor},\qquad Q>\max_j C_j X^{e_j} B^{d_j},
 \tag{2}
$$

then $h_F(x)\le B$ if and only if a local candidate has $J_Q(z)\le B$. The first bound in (2) is a convenient strict inequality. There is no requirement of good reduction.

**Proof.** From a primitive integer tuple $(b,Y)$ representing a solution at height at most $B$, choose a unit pivot and divide all entries by it modulo $Q$. Homogeneity gives condition 1. Positivity and smallness of $b$ give condition 3. The absolute pivot is a valid multiplier in (1), up to changing the sign of the entire tuple.

Conversely take a multiplier $d\le B$ as in (1), and put $u_j=[dz_j]_Q$ for the coordinates. Condition 3 and the bound on $d$ give $v_\ell(d)+v_\ell(z_0)<n$, so $u_0\ne0$. By homogeneity $Q$ divides every $G_j(x,u)$. Its absolute value is **less** than $Q$ by (2), hence it vanishes over the integers. Divide by $u_0$, changing the sign of the tuple if needed. This gives a rational solution at height at most $B$. $\square$

For a fixed budget satisfying (2), the *minimum* $J_Q$ up to that budget therefore agrees exactly with the minimum rational height up to that budget. One may also retain all lifts. Different multipliers or points can represent the same rational tuple.

### Why the third condition matters

Consider

$$
 F(y,w)=((yw)^2-13)((yw)^2-17)((yw)^2-221).
$$

There is no rational solution. There are real solutions and solutions in every $\mathbb Q_\ell$. At odd primes away from $13,17$ at least one of $13,17,13\cdot17$ is a square modulo $\ell$, and a simple root lifts. At 13 use $17\equiv4$. At 17 use $13\equiv8^2$. At 2 use $17\equiv1\bmod8$. Write $i$ for an integral local square root of an available radicand.

For each $n\ge2$ let $b=\ell^{n-1}$. The projective triple $(b,1,i b^2)$ is even an **exact local point**, with affine product $yw=i$. Modulo $Q$ it is $(b,1,0)$. It passes the naive condition $b\ne0\bmod Q$ and has $J_Q\le\ell$, since multiplying by $\ell$ kills the denominator. Yet the resulting short tuple lies at infinity. Condition 3 excludes every one of these examples. For a finite test one can alternatively insist that the selected multiplier leave $dz_0$ nonzero modulo $Q$. The half-depth rule works without referring to that choice.

## 2. A limiting version at one interior digit cutoff

Define $\lambda_Q(v)=\min_{d>0}\max(d,|[dv]_Q|)$ for a scalar residue. Then

$$
 \max_j \lambda_Q(z_j)\ \le\ J_Q(z)\
 \le\ \prod_{j\ne\text{pivot}}\lambda_Q(z_j).
 \tag{3}
$$

For the upper bound multiply the individual denominators. For each numerator multiply by all the other denominators. The pivot itself is 1. Thus with fixed arity there is no distinction between individual and joint **subexponential** costs. The numerical heights may differ.

Let $n\to\infty$ with $\log(2+|x|)=o(n)$, allowing $x$ to vary. Use $+\infty$ for the minimum over an empty collection. By (2) and (3),

$$
 \log h_F(x)=o(n)
 \quad\Longleftrightarrow\quad
 \min_{z\ {\rm candidate}}\max_j\log\lambda_Q(z_j)=o(n).
 \tag{4}
$$

The assertion includes eventual existence. For example on the right (3) gives a subexponential integer budget and (2) then holds automatically. The same proof works with convergence along an ultrafilter, using existence on a set in the ultrafilter. Changing the unit pivot preserves subexponential cost. Indeed if $dz_j\equiv u_j$ with all quantities short and $z_k$ a unit, then $u_k\ne0$ and $u_k(z_j/z_k)\equiv u_j$. Use $|u_k|$ as the new multiplier.

The [interior comparison](orientations.md) identifies the right side of (4) with the existence of projective solutions whose coordinate multiplications preserve the scalar digit flag at **one** cutoff, for example $t=\lfloor n/2\rfloor$. Equivalently, each coordinate gives a shear of the explicit rank-four example there which leaves its averaged flag unchanged in the limiting metric. This reformulation assumes the indicated model laws. Equation (4) itself needs none of them.

**How this bears on short witnesses.** Take $n(X)=\lceil(\log(2+X))^a\rceil$ with $a>1$. On a family of inputs $|x|\le X$, a uniform bound $\log(2h_F(x))\ll(\log(2+X))^A$ with $A<a$ gives the right side of (4) uniformly. Conversely a uniform $o(n(X))$ there implies a bound of exponent $a$. Taking the infimum in $a>1$ preserves the optimal exponent above 1. A fixed positive fraction of the primes through $X$ passing this uniform test for some $a$ suffices for the [transfer theorem](cover.md), provided $S_F\subseteq\mathbb Z$.

This is a criterion involving the **solutions** of the original equations. The shtuka in the example does not select them. Nor do ordinary local points alone meet the criterion. At endpoints of the digit range the comparison has no such force.

## 3. How expensive is a fixed algebraic direction?

Here $z=(1,z_1,\ldots,z_m)$ is fixed in $\mathbb Z_\ell^{m+1}$, each coordinate algebraic over $\mathbb Q$. Set $r+1=\dim_{\mathbb Q}\langle 1,z_1,\ldots,z_m\rangle$. Only in this section does $z$ denote a general direction, with no equations $F$ prescribed. Then

$$
 \lim_{n\to\infty}\frac{\log J_{\ell^n}(z)}{\log(\ell^n)}=\frac{r}{r+1}.
 \tag{5}
$$

**Upper bound.** Keep $r$ coordinates giving a basis together with 1. For $r=0$ use a fixed common denominator. Otherwise take $B=\lfloor Q^{r/(r+1)}\rfloor$. The $(B+1)^{r+1}$ tuples $(d,u_1,\ldots,u_r)$ from $[0,B]$ give only $Q^r$ possible vectors $(dz_j-u_j)\bmod Q$. A collision gives a nonzero difference with $d\ne0$ because $B<Q$. Reverse its sign if necessary. Express the other coordinates as fixed rational combinations of this basis, and clear all coefficient denominators by multiplying the whole tuple by a fixed integer. This proves $J_Q\ll_z Q^{r/(r+1)}$.

**Lower bound.** Suppose $r\ge1$ and along infinitely many levels the basis coordinates have a simultaneous approximation with $H=\max(d,|u_1|,\ldots,|u_r|)\le Q^{r/(r+1)-\epsilon}$, $d>0$. Use the [$\ell$-adic subspace theorem, Theorem 1.1 in Evertse's exposition](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1). At infinity use the $r+1$ coordinate forms. At $\ell$ use $d$ and $dz_j-u_j$ for the $r$ basis coordinates. Each tuple of forms is independent. The product of the absolute values over the two places is at most

$$
 d\prod_{j=1}^r |u_j|\, Q^{-r}\le Q^{-(r+1)\epsilon}.
$$

On dividing the vector by its positive gcd this product does not increase, by the product formula or directly since $g|g|_\ell\ge1$. The primitive norm is at most $Q$, so the theorem applies with a fixed positive exponent. A fixed nonzero integer linear relation $c_0d+\sum c_j u_j=0$ must hold infinitely often. It implies

$$
 d(c_0+\textstyle\sum c_j z_j)\equiv0\bmod Q .
$$

The parenthesis is fixed and nonzero by independence. Its finite valuation forces $d\gg Q$, a contradiction.

The same lower-bound proof with the displayed product kept asymmetric shows more. For a fixed algebraic irrational scalar $z$, if $d=Q^{o(1)}$ and $dz\equiv u\bmod Q$ then $|u|\ge Q^{1-o(1)}$. In particular one cannot trade a subexponential denominator for any fixed saving in the exponent of the numerator. There is **no uniformity in a varying algebraic point** in this argument.

For $z^2=7$ in $\mathbb Z_3$, a direct check gives $\sqrt{Q/7}\le\lambda_Q(z)\le\lfloor\sqrt Q\rfloor$. Indeed $u^2-7d^2$ is a nonzero multiple of $Q$ with absolute value at most $7\max(d,|u|)^2$. This elementary special case suffices for separation at equal cutoffs.

## Checks

[Source](../../scripts/check_projective_lifts.py) · [Saved output](lift-check.txt). The integer checks include every primitive rational solution within each tested linear budget, unit pivots away from the first coordinate, all 10,660 normalized projective triples at $3^1,\ldots,3^4$, the example at infinity and the two directions $5/2$ and $\sqrt7$ through $3^{24}$. For $y^2=x$ with $-9\le x\le64$, reduction modulo $3^8$ admits 29 inputs. At height 8 the test returns precisely the nine squares. None of these computations evaluates an ultralimit or builds the Lean system.
