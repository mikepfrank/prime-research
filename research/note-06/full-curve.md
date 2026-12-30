# The full curve of ranks

This extends [the single-direction calculation](flag-rank.md) beyond half the digits. A single cost explains the first deviation from full growth. Later deviations record further independent relations. We use only fixed-dimensional boxes and the laws already listed in [§2 of the rank calculation](flag-rank.md). The finite counting theorem is independent of those laws.

## 1. Statement

Keep $d$ fixed. At a level $Q=\ell^n$ consider an additive map $f$ from $(\mathbb Z/Q)^d$ into a finite abelian group. Its integer relations form

$$
 L=\{v\in\mathbb Z^d:f(v\bmod Q)=0\}.
$$

For $j=1,\ldots,d$ let $\lambda_j$ be the least side radius $h$ such that $L\cap[-h,h]^d$ contains $j$ vectors independent over $\mathbb Q$. These are the successive minima for the sup norm, and $1\le\lambda_1\le\cdots\le\lambda_d\le Q$. We may choose independent $w_j$ of these respective lengths by extending bases of the nested spans.

For $1\le B\le Q$ let $V_B(f)=|f(\{0,\ldots,B-1\}^d)|$. Then

$$
 V_B(f)\asymp_d\prod_{j=1}^d\min(B,\lambda_j).
 \tag{1}
$$

For sequences of such maps with the index and normalization of the preceding calculation, take $\gamma_j=\lim_{\mathcal U}\log_Q\lambda_j$, $\theta=\lim_{\mathcal U}t/n$. Assume the target groups are admissible for the state operations, as for the quotient probes in the preceding calculation. Then

$$
 \boxed{\displaystyle
 r(P_t^d,f)=\sum_{j=1}^d\min(\theta,\gamma_j)
           =\lim_{\mathcal U}\frac{\log V_{\ell^t}(f)}{\log Q}.}
 \tag{2}
$$

The first equality is conditional on the stated model laws. The last expression equals the middle expression by elementary counting. We give both arguments because finite counts are independently checkable, whereas a flag rank is a limiting object.

## 2. A packing in layers

Here is the only geometric observation required. For a real subspace $V\subset\mathbb R^d$ of dimension $k$ there is a coordinate subspace $E$ of dimension $d-k$ such that

$$
 \operatorname{dist}_\infty(u,V)\ge \|u\|_\infty/(d+1)\qquad (u\in E).
 \tag{3}
$$

For $k=0,d$ this is immediate. Otherwise place a basis of $V$ in the columns of a matrix. Choose $k$ rows with maximal absolute determinant. Every other row is a combination of those rows with coefficients bounded by 1 in absolute value, by Cramer's rule. Let $E$ vanish on the chosen rows. For $u\in E,v\in V$, the selected coordinates of $v$ have size at most $\|u-v\|_\infty$, hence $\|v\|_\infty\le d\|u-v\|_\infty$. This proves (3).

For the upper bound in (1), choose one box point for each distinct image. To each representative add all sums $\sum a_j w_j$ with integers $0\le a_j<B/(d\lambda_j)$. These translates are disjoint across distinct outputs and have no repetitions within one output, by independence. They fit in $[-B,2B)^d$. The number of sums per output is at least $\prod_j\max(1,B/(d\lambda_j))$. This proves the upper bound with constant $(3d)^d$.

For the lower bound, put $B_0=1$ and let $B_1<\cdots<B_k=B$ be the distinct numbers greater than 1 among the $\min(B,\lambda_j)$. If none exist the lower bound is immediate. At layer $a=1,\ldots,k$ let $V_a$ be the real span of relations of norm **strictly below** $B_a$. Choose $E_a$ by (3), and write

$$
 c_a=\dim E_a=\#\{j:\lambda_j\ge B_a\}.
$$

Choose $C=4(d+1)^2$. Form all sums $\sum_a B_{a-1} u_a$, where $u_a$ is supported on the coordinate axes of $E_a$ and each allowed coordinate is an integer in $[0,B_a/(C B_{a-1}))$. They have nonnegative entries below $dB/C<B$.

Consider a difference of two distinct digit choices. Take the highest differing layer $a$. Its contribution has distance at least $B_{a-1}/(d+1)$ from $V_a$. The sum of the earlier differences has norm below $d B_{a-1}/C$. Hence the difference is outside $V_a$. Its norm is below $d B_a/C<B_a$, so it cannot be a relation. All choices give **distinct outputs**. Their number is at least

$$
 \prod_{a=1}^k\left(\frac{B_a}{C B_{a-1}}\right)^{c_a}
 \ \ge\ C^{-d^2}\prod_{j=1}^d\min(B,\lambda_j),
$$

by telescoping. In particular the constants are uniform in $f,n,t$ at fixed dimension. This direct proof of the familiar type of estimate in (1) also furnishes the structured test columns needed for the state law.

## 3. Proof of the rank formula

Use the same finite construction at $B=\ell^t$. The number of layers, the integers $c_a$ and the chosen coordinate axes can be held fixed on a set in the ultrafilter, since $d$ is fixed. If $k=0$ the target lower bound is zero. Otherwise use a column $B_{a-1} e_j$ for each axis in $E_a$, from a scalar digit flag of cutoff

$$
 s_a=\max(0,\lfloor\log_\ell(B_a/(C B_{a-1}))\rfloor).
$$

These are morphisms into $P_t^d$. Indeed $s_a\le t$ and $B_{a-1}\ell^{s_a}\le B$. If $s_a=0$, the only allowed coefficient in the counting law is zero. Otherwise its absolute value is strictly below $B_a/(C B_{a-1})$. The highest-layer argument above applies directly to **signed** coefficients too. Thus the counting law and the telescoping product give

$$
 r(P_t^d,f)\ \ge\ \lim_{\mathcal U}\sum_a c_a\,s_a/n
 =\sum_j\min(\theta,\gamma_j).
$$

The floors, the truncation at zero and the constant $C$ cost only $O_d(1)$ digits in total.

For the upper bound, take $b_j=\max(0,\lfloor\log_\ell(B/(2d\lambda_j))\rfloor)$ for indices with $\gamma_j<\theta$. Use the columns $w_j$ as a map from the product of these scalar flags at cutoffs $b_j$ into $P_t^d$. It is a morphism by the same scalar and product laws, since $\lambda_j \ell^{b_j}\le B$ eventually for these indices. Its image in the noise object is killed by $f$.

The counting law on this product, with the coordinate inclusions and the column map, gives image dimension at least $\sum_{\gamma_j<\theta}(\theta-\gamma_j)$. Indeed the allowed combination of the columns has norm at most $B/2<Q$, so vanishing modulo $Q$ forces equality to zero in $\mathbb Z^d$, and all coefficients are zero by independence. Subtract this kernel contribution from $d\theta$ using rank and nullity. This proves (2). Empty products of columns simply contribute zero. No finite count has been substituted for a flag pairing.

## 4. What a curve says about a direction

Use $d=m+1$ and $f=f_z$ from [§1 of the pairing calculation](flag-rank.md). At $\theta=1$ this map is onto $(\mathbb Z/Q)^m$, so $\sum\gamma_j=m$. Also $\gamma_1$ is the exponent of $J_Q$, and $\gamma_1+\gamma_2\ge1$ since a nonzero minor of two independent relations is divisible by $Q$. This gives a second derivation of the half-cutoff and scalar laws.

Away from a breakpoint the slope in (2) is the number of exponents strictly above the cutoff. Thus the whole curve determines their multiset, including exponents 0 and 1 when $d$ is known. It records independence of **integer congruence relations**. They need not be independent rational solutions to the original nonlinear equations.

For fixed algebraic $z=(1,z_1,\ldots,z_m)$ put $r+1=\dim_\mathbb Q\langle 1,z_1,\ldots,z_m\rangle$. Then

$$
 r(P_t^{m+1},f_z)=(m-r)\theta+\min((r+1)\theta,r).
 \tag{4}
$$

Here the italic $r$ inside the formula on the right is an integer, whereas $r(\cdot,\cdot)$ denotes normalized model rank. To see the formula, choose $m-r$ independent integer linear forms annihilating $z$ over $\mathbb Z_\ell$. They vanish modulo $Q$ on every relation. On relations of norm less than $cQ$ for a sufficiently small fixed $c>0$ they therefore vanish as ordinary integers. Thus the last $m-r$ exponents are 1. The smallest exponent is $r/(r+1)$ by [the subspace-theorem argument](lifting.md), and all the first $r+1$ exponents must equal it since their sum is $r$.

### Three directions with a common ambient dimension

For $m=2,\ell=3$, take $(1,2,4)$, $(1,\sqrt7,7)$ and $(1,\alpha,\alpha^2)$ where $\alpha^3-\alpha-3=0$ and $\alpha\equiv0\bmod3$. The cubic has three simple roots modulo 3 and no rational root, hence is irreducible over $\mathbb Q$. Their curves are respectively $2\theta$, $\theta+\min(2\theta,1)$ and $\min(3\theta,2)$. These three examples need no subspace theorem.

For the second direction use the quadratic lower bound for $\sqrt7$ from [the local test](lifting.md) and the fixed rational relation for the last coordinate. For the third let $w=(a,b,c)$ be a nonzero integer relation modulo $Q$ and $A$ an abstract root of the cubic. The algebraic integer $a(A^2-1)+bA+c$ is nonzero by irreducibility. At each of the **two other** $3$-adic roots $\alpha'$ it vanishes modulo $Q$, since

$$
 (\alpha')^2+\alpha\alpha'+\alpha^2-1=0 .
$$

Hence its nonzero integer norm is divisible by $Q^2$. The ordinary absolute value of that norm is at most a fixed constant times $\|w\|_\infty^3$. This gives $\gamma_1\ge2/3$, and the sum already forces all three exponents to be $2/3$.

[Finite checks](../../scripts/check_flag_boxes.py) · [Output](box-check.txt). These test (1) and the arithmetic behind (4). The actual model ranks are conditional deductions.
