# How much can a single periodic constraint add?

Candidate theorem for review, 29 December 2026. [Overview](README.md) · [Real roots](real-branches.md) · [Exact finite checks](one-phase-check.txt)

One can restore the original rational condition with finitely many analytic equations. Given $F_j(t,x)=0$, use real variables $q,a_1,\ldots,a_m$ and impose
$$
 q>0,\qquad \sin(\pi q)=\sin(\pi a_1)=\cdots=\sin(\pi a_m)=0,\qquad
 q^{d_j} F_j(t,a/q)=0
$$
with $d_j$ the auxiliary degree. The last equations are polynomial after expansion. If desired replace $q>0$ by $qv^2=1$ with real $v$. Thus $q$ and the numerator coordinates are forced to be integers and $x=a/q$ is rational. This works for fixed **integer** inputs. To guarantee that the projection onto the whole **real** input line is exactly the primes, also require $\sin(\pi t)=0$. The original assumption alone says nothing about irrational inputs with rational auxiliary coordinates.

A single unrestricted periodic argument can already reject infinitely many composites. The following result limits what one such argument can do. It also covers a finite list of tests when they are run separately and combined by Boolean operations.

## 1. Statement on integer inputs

Work in any fixed polynomially bounded o-minimal expansion of the real field. This means that definable subsets of the real line are finite unions of points and intervals, and that every definable function of one variable on a positive ray is eventually bounded in magnitude by some power of its argument. Real constants are allowed. The field with restricted real analytic functions $\mathbb R_{\rm an}$ is an example, by [van den Dries and Miller, Facts 3.1](https://www.numdam.org/article/AIF_1994__44_5_1367_0.pdf#page=15). It includes any analytic function restricted to a box on whose neighborhood it is analytic.

Let $A_1,\ldots,A_s\subset\mathbb R^2$ be fixed definable sets. Make the tests
$$
 D_i(n)=\mathbf 1\{\exists k\in\mathbb Z:\ (n,k)\in A_i\}.
 \tag{1}
$$
Write $D=(D_1,\ldots,D_s)$. The integer indices are separate. All additional real quantification used to define $A_i$ is allowed.

**Claim.** There is a fixed positive integer $W$ such that on every reduced residue class $a\bmod W$, the entire answer vector has the same limiting distribution on the primes and on all positive integers in the class. In detail, for every $E\subseteq\{0,1\}^s$ both limits exist and
$$
 \lim_{X\to\infty}
 \frac{\#\{p\le X:p\equiv a\bmod W,\ D(p)\in E\}}
      {\#\{p\le X:p\equiv a\bmod W\}}
 =
 \lim_{X\to\infty}
 \frac{\#\{1\le n\le X:n\equiv a\bmod W,\ D(n)\in E\}}
      {\#\{1\le n\le X:n\equiv a\bmod W\}} .
 \tag{2}
$$
The same conclusion holds on every further fixed multiple of $W$, again on reduced classes.

Consequently any fixed Boolean combination retaining all sufficiently large primes, or a proportion tending to one of all primes, retains **all but $o(X)$ of the positive integers through $X$ coprime to $W$**. In particular it retains at least $(\varphi(W)/W-o(1))X$ composites. A test accepting only primes can retain at most a vanishing fraction of them.

This is a relative density result. It gives no error rate, no uniform statement for a growing list of tests, and no claim that a whole progression is accepted point by point.

### Why one sine argument is covered

Consider an existential problem with real variables, polynomial constraints and the pair $(\sin u,\cos u)$ at one unrestricted argument $u$. The expression supplying $u$ can itself be a real variable constrained by the other equations. Write $u=2\pi k+v$ with integer $k$ and $0\le v<2\pi$. The functions of $v$ are restricted analytic. Quantify out all the other real variables, including $v$. This gives a set $A$ as in (1). The same argument handles a finite collection of periodic terms with a **common period** in the same argument and definable restrictions to a bounded period interval.

In particular the impossibility already holds when the input is promised to be an integer. It does not extend to tests with several jointly constrained integer indices. For example, compositeness on integers $n\ge2$ has the elementary form $\exists j,k\in\mathbb Z,\ j,k\ge2,\ n=jk$. With a Boolean complement after the joint test, two indices suffice to distinguish primes. This illustrates exactly why it matters whether indices are coupled. It gives no two-index existential formula for primality itself.

## 2. Proof by comparing fractional parts

**First reduce to intervals.** By [o-minimal cell decomposition](https://arxiv.org/pdf/2010.14046#page=32), on a common tail each $(A_i)_x$ is a finite union of points and intervals with definable endpoints and fixed endpoint conventions. Ignore empty pieces. Unbounded intervals always contain integers. Each bounded interval of length eventually greater than 1 also always succeeds. For the rest write the interval with lower endpoint $f(x)$ and length $l(x)$, with $0\le l\le1$ eventually. A single point is a closed interval of length zero. The limit $\lambda=\lim l(x)\in[0,1]$ exists by o-minimal monotonicity. Collect all the finitely many lower endpoints as $f=(f_1,\ldots,f_d)$.

**A dichotomy for each frequency.** For $m\in\mathbb Z^d$ set $g=m\cdot f$. Either
$$
 g(x)=Q(x)+c+o(1),\qquad Q\in\mathbb Q[x],\ c\in\mathbb R ,
 \tag{3}
$$
or for every $Q\in\mathbb Q[x]$ the quotient $(g(x)-Q(x))/\log x$ tends to $+\infty$ or $-\infty$. In fact a bounded difference has a finite limit. An unbounded difference tends in magnitude to infinity and is eventually strictly monotone in magnitude. Its inverse is definable and polynomially bounded, so the magnitude grows at least like a positive power of $x$.

The germs of definable functions on a tail form a Hardy field. A nonzero germ has an eventual reciprocal by o-minimality, and each germ is eventually differentiable with definable derivative by one-variable cell decomposition. All these functions grow more slowly than some integral power. Hence the [Bergelson–Kolesnik–Son theorem, Theorem 1.6](https://arxiv.org/pdf/1503.04960#page=3), applies in the second case. Both $g(n)$ and $g(p)$ are uniformly distributed modulo one. The same holds for $g(x)+b x/M$ with any integers $b$ and $M>0$, since adding a rational polynomial preserves that case.

**A single modulus works.** The $m$ for which (3) holds form a subgroup of $\mathbb Z^d$. Choose a finite generating set and take $W$ clearing the coefficient denominators in (3) for these generators. For every $m$ in the subgroup, an integer linear combination now gives a representation with those same denominators dividing $W$. For $n\equiv a\bmod W$ the difference $Q(n)-Q(a)$ is integral. The character $\exp(2\pi i m\cdot f(n))$ tends to a constant on the class, hence has the same limiting average on its primes.

For the other $m$, express the indicator of a residue class by the finite sum of additive characters modulo $W$. Every resulting average vanishes by the second case, both along integers and along primes. Dividing by the proportion of the class is valid since it tends to $1/W$ among integers and to $1/\varphi(W)$ among primes for a reduced class, by the [prime number theorem in arithmetic progressions](https://terrytao.wordpress.com/2014/12/09/254a-notes-2-complex-analytic-multiplicative-number-theory/). This argument is unchanged with $W$ replaced by a multiple.

It follows by approximation by trigonometric polynomials that continuous functions on the torus of fractional parts of $f$ have the same limiting averages in the two samples. Correlations between different endpoints have been retained. Treating the coordinates as independent would in general give a wrong answer.

**Pass to discontinuous tests.** Two cases are needed for a lower endpoint.

* If $f_i$ has form (3), subtract $Q(n)-Q(a)$ from its whole interval on the class. The shifted interval is bounded, so only finitely many integers can occur. For each such integer the endpoint comparisons, including equalities, are eventually constant by definability on the real line. Here one applies definability to the functions $f_i(x)-Q(x)+Q(a)$ and $l(x)$ before restricting to the progression.
* Otherwise the coordinate is uniformly distributed in the class on both samples, by the character argument applied to every nonzero integral multiple. Outside arbitrarily small neighborhoods of $0$ and $1-\lambda$ on the circle, the interval test eventually agrees with the fixed test $\{f_i(n)\}>1-\lambda$. Endpoint conventions can only affect the discarded neighborhoods. This includes $\lambda=0$ and $\lambda=1$.

There are finitely many endpoints. The union of all discarded neighborhoods has arbitrarily small limiting upper proportion in both samples. Elsewhere every Boolean decision agrees with a fixed decision on arcs. Replace each arc indicator by a continuous function between 0 and 1 agreeing off the neighborhoods and extend the Boolean function by its multilinear interpolation on the unit cube. The continuous comparison just proved applies. Shrinking the neighborhoods proves (2).

## 3. Examples and scope

**Infinitely many exceptions are possible.** The test $\exists k\in\mathbb Z,\ k<\sqrt n<k+1$ accepts every prime and misses all squares. In every fixed modulus there are infinitely many missed squares coprime to that modulus. Through ten million the [exact program](../../scripts/check_one_phase.py) counts 3,162 rejected positive integers, including 2,530 coprime to 5.

**A modulus can be necessary for a joint decision.** Consider the two tests
$$
 \{\sqrt n\}<3/5,\qquad \{\sqrt n+n/5\}<3/5 .
$$
Each has the form (1), by asking for an integer $k$ with $0\le f(n)-k<3/5$. In a fixed class $a\bmod5$ the second fractional part is the first rotated by $a/5$. The arcs overlap in length $2/5$ for $a=1,4$ and $1/5$ for $a=2,3$. In the excluded class 0 the length is $3/5$. Without conditioning, the limiting joint fractions are $9/25$ for all integers and $3/10$ for primes.

| Residue modulo 5 | All integers through ten million | Primes through ten million | Common limit |
| --- | ---: | ---: | ---: |
| 1 | 0.400484 | 0.398052 | 0.4 |
| 2 | 0.200218 | 0.200515 | 0.2 |
| 3 | 0.199963 | 0.200006 | 0.2 |
| 4 | 0.399915 | 0.400061 | 0.4 |

These are [finite counts](one-phase-check.txt) rounded for display. The script uses $\lfloor\sqrt{25n}\rfloor\bmod5$ to avoid roundoff at boundaries. The limits rely on the proof.

**Combining with the original local obstruction.** Let $W_0$ be the fixed modulus in the [first paper, §1](../../site/files/Prime-Detection-and-Spectral-Resolution.pdf). On inputs coprime to $\operatorname{lcm}(W,W_0)$ the real and all $p$-adic solvability tests already pass beyond a fixed threshold. Adding a fixed collection of separate tests (1) that keeps almost all primes still leaves almost all those integers. The proof does not address the nonlocal rational existence condition itself.
