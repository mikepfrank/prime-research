# Two square-denominator tests and a fixed-place comparison

[Original endpoint estimates](endpoints.md) · [Sextic divisor](sextic.md) · [Finite controls](two-test-check.txt) · [Code](../../scripts/check_two_tests.py)

**Candidate construction, conditional on the specified arithmetic inputs.** The issue is quantitative. Bhargava and Burungale already give a definition of the integers. In their rational construction a norm numerator can contain many primes not required by the input. All of them are charged when setting the real interval width. We give a way to keep only a prescribed set in the **intersection** of two numerator supports. It leads to two variants, one with wider intervals and one with no real endpoints at all.

For an integer $k\ge0$ put $g(k)=G(16k+8)=\prod_{c=3,5,7,9,11,13}(16k+c)$. For $q$ rational with $g(q)\ne0$, let $M(q)$ be the product of the primes $p>25$ where $v_p(g(q))$ is **positive and odd**. For $q=k$ this is $M_k$ from the sextic note.

Write $H_{\rm vis}$ for the maximum ordinary rational height of the displayed elliptic point coordinates (in a fixed rational basis), their displayed rational functions, and, when used, the three-square witnesses. Include the input. Allow fixed extra operations for clearing denominators. Use the maximum of numerator and denominator in lowest terms, with positive denominator. On a fixed tuple replacing the maximum by common height changes the estimates below only by constants at logarithmic scale.

| Presentation on direct input $k$ | Bound on $\log\log(e^e H_{\rm vis})$ |
| --- | --- |
| Original endpoints in [Theorem A](https://arxiv.org/html/2611.16130v2#S1) | At least $X^{288-\epsilon}$ for every solution at almost every prime $k\in[X,2X)$, for each fixed $0<\epsilon<288$ |
| Two tests, still using real endpoints | At most $O((2+k)^{144}(\log(2+k))^4)$ for some solution at every $k$. At least $X^{144-\epsilon}$ at almost every prime in that window, $0<\epsilon<144$ |
| Two tests, using a congruence at 2 | The minimum is $\asymp (2+k)^{144}$ for all sufficiently large $k$, with our chosen precision rule |

The lower bound in the last row is a cost **imposed by our rule**. It is not a necessity theorem for all uses of congruences. These comparisons exclude the auxiliary solutions inside the square-denominator theorem and the encoding of computations on elliptic indices. They are **not bounds on the complete Diophantine witness**. No claim of priority is made.

## 1. Arithmetic inputs and the interface

From [Bhargava and Burungale, rational case, version 2](https://arxiv.org/html/2611.16130v2) use the following inputs.

* [Lemma 2.2](https://arxiv.org/html/2611.16130v2#S2) gives a rational equation $\mathcal D(c)$, for $c\ne0$, with necessary condition that the reduced denominator of $c$ is square. Conversely the square denominator suffices when $0<c<1$, $v_2(c)\ge3$, and the positive squarefree representative of its square class is $7\bmod8$. Explicitly the equation is $(1-c)(s^4-c^2)(t^4-c^2)=z^2$.
* [Proposition 3.1](https://arxiv.org/html/2611.16130v2#S3) gives $\log H(16q+8)\le C M(q)^{24}$ for a fixed $C$ when $g(q)\ne0$. Here $H$ is ordinary height. In particular $H(q)\le24\exp(C M(q)^{24})$ by the inverse affine map.
* [Lemmas 4.1–4.2](https://arxiv.org/html/2611.16130v2#S4) give $\Gamma=2E(F)=\langle P_0\rangle$ infinite cyclic on $E:y^2=x^3-d^2x$ with $d=(1+\sqrt{13})/2$, $F=\mathbb Q(d)$. For nonzero $P\in\Gamma$ the norm $u(P)=N_{F/\mathbb Q}(1/x(P))$ is in $(0,1/3)$. [Proposition 5.1 and §6](https://arxiv.org/html/2611.16130v2#S5) allow any recursively enumerable relation on a fixed number of point **indices** to be imposed Diophantinely on the corresponding points, by the integer model and DPRM.

These are substantive preprint inputs. We have not verified the entire proofs. For the fixed-place idea see also the same authors' [number-field paper, Proposition 4.2](https://arxiv.org/html/2612.08971v2#S4.SS2). They already compare a formal parameter at a multiple with a field element by using a finite place. We use that idea with the rational sextic, two different square-denominator tests, and a three-square equation.

No integer index is available as an ordinary rational coordinate of the system. An index condition below is a relation on points **alone**, decidable from their integer indices before the field input $q$ is supplied. Multiples, rational functions of their coordinates, valuations of specified rational numbers and finite divisibility checks are computable from the indices. We do not put $q=k$ or an arbitrary integer variable into such a condition. We explain the two independent ways of comparing with $q$ in §§4–5.

## 2. The support intersection

For two nonzero rationals $w_1,w_2$ put
$$
 D(w_1,w_2)=\prod_{\substack{p>25\\v_p(w_1)>0,\ v_p(w_2)>0}}p .
$$
Impose $g(q)\ne0$ and the two independent equations
$$
 \mathcal D(w_1^2/g(q)),\qquad \mathcal D(w_2^2/g(q)).
 \tag{1}
$$
For $p\mid M(q)$, each $2v_p(w_i)-v_p(g(q))$ is odd, hence positive by the square-denominator condition. Thus
$$
 M(q)\mid D(w_1,w_2). \tag{2}
$$

On the other hand, fix an intended integer $k\ge0$ and abbreviate $g=g(k)>0$. For each $w_i$, sufficient conditions for (1) at $q=k$ are
$$
 0<|w_i|<1,\qquad v_2(w_i)\ge2,\qquad
 v_p(w_i)\ge v_p(g)\quad(p\mid g).
 \tag{3}
$$
Indeed $w_i^2/g$ has square denominator, the required size and 2-adic valuation, and square class that of $g$. Since $g\equiv7\bmod 8$, dividing out its odd square factor preserves that residue.

The first choice $w_1=u(P)$ can be made by the argument of [the endpoint note, §5](endpoints.md). For some $P=[i]P_0$ it satisfies (3) and, writing $N$ for its reduced numerator,
$$
 1\le i\le k^{12+o(1)},\qquad \log(2N)\le k^{24+o(1)}
 \tag{4}
$$
as $k\to\infty$. The point of $w_2$ will be to erase **every** prime above 25 outside $g$ from the common support, regardless of how large $N$ is.


## 3. One point that works at many places

Use $t=-x/y$ at the identity of $E$. At any finite place, including the bad places, one can work in the formal neighborhood for this integral equation. There
$$
 t([m]R)=m\,t(R)+O(t(R)^3)\qquad(m\in\mathbb Z),\tag{5}
$$
where the remainder divided by $t(R)^3$ is integral. Indeed multiplication has integral formal series, linear term $m$, and $t(-R)=-t(R)$ makes the series odd. This uses the usual formal group at the identity, as in [Silverman, Chapters IV and VII](https://www.math.brown.edu/johsilve/AECHome.html). In particular the estimate is uniform in the integer $m$. None of the evaluations below has a zero or infinite parameter, since the points are nonzero multiples of an infinite-order point and $x=0$ or $y=0$ here gives torsion.

Fix $L\ge3$. Choose $R=[j]P_0$ in the formal neighborhood at every place over $2N$, with
$$
 v(t(R))\ge v(p)(v_p(g)+1)\quad (v\mid p,\ p\mid N,\ p\ne2),
 \qquad \nu=v_2(t(R))\ge L \quad\text{at }2 .
 \tag{6}
$$
Use integer-valued place valuations. The prime 2 is inert and unramified since $d^2-d-3$ is irreducible modulo 2. At a ramified prime the factor $v(p)$ accounts for rational precision.

This choice is possible with
$$
 \log(2j)\ll L+\log(2N)+\log(2g). \tag{7}
$$
At each good place over an odd $p\mid N$ multiply by the order of the reduction group. Over each $p$ the product of these orders is at most $9p^2$. At fixed bad places and above 2 take a fixed positive multiplier putting $P_0$ into the corresponding formal groups. Next multiply by $p^{2(v_p(g)+1)}$ at every odd $p\mid N$, and by $2^L$. The ramification index is at most 2, and $[p]$ increases a positive valuation by at least one. All integer multiplications preserve the neighborhood and cannot decrease a positive valuation. Taking logs of the product proves (7).

Set $S=[k+1]R$. For $z=a+bd$ let $\pi_0(z)=a-2b$, and define the following **rational** functions on the two points:
$$
 Y=\pi_0\left(\frac{t(S)}{t(R)}\right)-1,\qquad
 V=4g(Y),\qquad w_2=\frac{V}{1+V^2}.\tag{8}
$$
Everything can be expressed by rational operations in the fixed basis $1,d$. Since $\mathcal O_F=\mathbb Z[d]$, an element in $p^a\mathcal O_{F,v}$ at every $v\mid p$ has both coefficients in $p^a\mathbb Z_{(p)}$. Apply this to the error after division in (5). Any fixed linear functional $a+cb$ with $c\in\mathbb Z$ works, since it preserves rational constants. We chose $c=-2$ to give a small reproducible example below. Thus
$$
 v_p(Y-k)\ge v_p(g)+1\quad(p\mid N,\ p\ne2),
 \qquad v_2(Y-k)\ge2\nu.\tag{9}
$$

At every odd $p\mid N$, (9) gives $v_p(V)=v_p(g)$, including when that valuation is zero. If positive, $1+V^2$ is a unit. If zero, dividing by $1+V^2$ cannot create a positive valuation. At 2 we get $v_2(V)=2$. This also proves $V\ne0$. The real bound $|w_2|\le1/2$ is automatic. Every prime dividing $g$ already divides $N$ by (3). Consequently $w_2$ satisfies (3) and
$$
 \boxed{D(w_1,w_2)=\prod_{p>25,\ p\mid g(k)}p\le g(k).}\tag{10}
$$

The witness for $w_2$ was designed using primes up to the size of $N$. The bound on its index uses only **the logarithm** of $N$ because of the simultaneous product in (7). This distinction is important for the height comparison.

## 4. Keeping the interval

Require the point-index conditions of §§2–3 with $L=3$ and some integer $k\ge0$. In this variant $k$ is an auxiliary index used to construct the points. Only (2) will be needed for soundness. Compute $D$ by (10) or directly from the two values. As in [Definition 1.1](https://arxiv.org/html/2611.16130v2#S1), take a further point $P'$ with $y(P')=a+b\sqrt{13}$ and require
$$
 [a,b]\cap\mathbb Z\ne\varnothing,\qquad b-a<C_0^{-D^{24}},
 \qquad \log C_0>C+\log16
 \tag{11}
$$
for a fixed integer $C_0$. The conditions on points are decidable from their indices. In the rational variables impose (1) and $a\le q\le b$, expressing weak inequalities by sums of four squares. If only nonnegative outputs are desired impose $q\ge0$ as well.

For $q=m/n$ in lowest terms, $n>0$, the denominator of $16q+8$ is $n/\gcd(n,16)$. Equations (2) and (11) imply
$$
 b-a<C_0^{-D^{24}}<1/n .
$$
So $q$ must equal the integer in the interval. Conversely each $k\ge0$ works by (3), (10) and real density of the endpoint pairs. Allow the output to be $q$ or $-q$ to cover all integers.

For the visible upper bound, $\log\log(e^e H(R,S))\ll 1+\log(2j)+\log(2+k)\le k^{24+o(1)}$ by (4), (7) and the fixed-curve height comparison. The rational operations in (8) do not change that order. Now use [the hitting estimate (7)](endpoints.md) with the width parameter $(\log C_0)D^{24}\ll (2+k)^{144}$. Both point height and endpoint height have the asserted upper bound by the height comparison there. The four-square witnesses for a nonnegative $a/b$ in lowest terms may be obtained by representing $ab$ and dividing by $b$.

For the lower bound $D\ge M(q)$ on every accepted input. The endpoint proof using elliptic logarithms applies to any required width with this parameter. Use $M(q)\ge X^{6-\epsilon/48}$ off a power-saving exceptional set as in [the sextic estimate](sextic.md). This proves the second row of the table. The test (10) has removed the surplus primes **and** the forced square factor of a single norm numerator.


## 5. Dispensing with the interval

Pick a fixed integer $A\ge1$ such that $A\log 2>C+\log24$. Increase it if needed so $k\le 2^{A g(k)^{24}}$ for all $k\ge0$. Require (3) for $w_1$ and require the conditions of §3 on the indices with
$$
 B=2^{A g(k)^{24}},\qquad L=2A g(k)^{24}+3.
$$
Only the positive multiplier $k+1$ of $R$ and the indicated arithmetic of **indices** are used in constructing the points. Write $t(R)=a_0+a_1d$ and choose $T$ to be a nonzero coefficient with smaller 2-adic valuation, choosing either in a tie. This choice is decidable from the indices with $v_2(0)=+\infty$. Then $v_2(T)=\nu$ by the integral basis at 2. In the field variables impose (1) and
$$
 rT=q-Y,\qquad 4+7r^2=z_1^2+z_2^2+z_3^2 .\tag{12}
$$

The following one-sided version of a valuation-ring test suffices.

* Equation (12) forces $v_2(r)\ge0$. Otherwise write $r=a/b$ in lowest terms with $b$ even. Then $4b^2+7a^2\equiv7\bmod8$ cannot be a sum of three rational squares. Indeed after clearing denominators, an even common denominator forces all three integral numerators even by reduction modulo 4. Remove all powers of 2, then reduce modulo 8.
* Whenever $v_2(r)\ge3$, write $r=a/b$ with $8\mid a$, $b$ odd. Now $(4b^2+7a^2)/4\equiv1\bmod8$. The [Legendre–Gauss three-square theorem](https://arxiv.org/pdf/1702.01627#page=3) supplies integral squares with this sum. Double each root and divide by $b$. The heights of these witnesses are $O(H(r))$. This includes $r=0$.

For completeness, take $q=k$. By (9), $v_2((q-Y)/T)\ge\nu\ge3$, giving (12). The two tests in (1) hold by (3).

For soundness, (2), (10) and the height input give $H(q)\le B$. By (9) and (12), $v_2(q-k)\ge\nu\ge L$. With $q=m/n$ reduced and $n>0$, we have
$$
 |m-kn|\le B+B^2<2^L,\qquad 2^L\mid(m-kn).
$$
This forces $q=k$. We have obtained the graph of equality between the field value and the intended nonnegative index. A sign choice again gives $\mathbb Z$. All divisions used in the displayed formulas have nonzero denominators on the designated point tuples, and can be cleared using rational inverse variables.

For the upper bound in the last row of the table, (4) and (7) give $\log(2j)\ll (2+k)^{144}$. Canonical height is quadratic in the multiplier. The rational coordinate comparisons, the fixed operations in (8) and (12), and the three-square estimate give the upper bound claimed. There is no dependence on real elliptic logarithm bounds in this construction.

For the lower bound let $h$ be the positive generator of the subgroup of indices with $[h]P_0$ in the formal neighborhood at 2 of parameter valuation at least 2. It exists by finite index and is fixed. For such a parameter of valuation $a\ge2$, the linear term in (5) shows that doubling raises the valuation by exactly one, whereas odd multiplication leaves it unchanged. Consequently $\nu=v_2(t([h]P_0))+v_2(j/h)$ for any admissible $R$. Thus $\log j\gg L$ for large $k$. The height of $R$ gives the lower bound. This cost could change if one used a different precision rule.

## 6. Costs kept outside the table

The point conditions are a fixed relation on integer indices. One can simply enumerate tuples of indices and use the finite conditions above. In particular the use of $N$ in (6) and the enormous exponent in (11) do not amount to quantifying a list of field variables of unbounded length. This is exactly where the transfer through the model and DPRM from §1 is used.

It would be incorrect to infer that the resulting polynomial system over $\mathbb Q$ has all its witnesses within the displayed upper bounds. Neither of the following steps has been bounded here.

1. Producing the rational solutions of the two copies of $\mathcal D$.
2. Enforcing the point-index conditions, including the cost of the Diophantine realization of multiplication of indices.

Even the **visible** cost at our precision rule is far above polynomial bit length. The table compares the displayed variables of three different direct constructions. For example a separate encoding of the input by smaller blocks would change the comparison. The [covering target](cover.md) concerns all variables in a fixed system, with no model operations supplied for free.

The [finite checks](two-test-check.txt) test doubling, simultaneous approximation, extra-prime removal, and the three-square obstruction at modest precisions. They do not construct the huge witnesses in the upper bound, invoke the preprint results as computer oracles, or independently verify those results.

## 7. An explicit small comparison

Use $Q=(d+1,d+2)$ from the beginning of [§4 of the rational paper](https://arxiv.org/html/2611.16130v2#S4). Indices in this example refer to $Q$, with no assertion that $[2]Q$ is a generator. Take $k=1$ and $P=[120]Q$. The numerator of $w_1$ has 37,702 bits. Put $S=[2]R$ and in (8) try the linear functional $a+cb$ on $a+bd$.

| $R$ | $c$ | GCD of reduced numerators | GCD divided by $4g(1)$ |
| --- | ---: | ---: | ---: |
| $[60]Q$ | 0 | 72,574,469,100 | 101 |
| $[40]Q$ | $-2$ | 718,559,100 | 1 |

Both rows pass (3). In the first, even the common support still contains an unwanted prime. In the second, (10) holds with $D=29$. Here $v_2(T)=3$, $v_2(Y-1)=14$, so $v_2((1-Y)/T)=11$. This small precision **also** admits 65 in the three-square test alone. The global height comparison is essential. The direct calculation tests the conclusions (3) and (10) without requiring the much larger sufficient multipliers of (6).
