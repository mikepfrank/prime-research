# A further cost at inert primes

[Original elliptic endpoints](endpoints.md) · [Sextic loss factor](sextic.md) · [Finite checks](inert-check.txt) · [Script](../../scripts/check_inert_support.py)

In the original endpoint construction a prime that stays prime in $\mathbb Q(\sqrt{13})$ costs more than a split prime. This gives a stronger almost-everywhere statement at exponent 288. It applies only to the original choice of norm and width.

Let $q$ be a uniform prime in $[X,2X)$, with integer $X\to\infty$, $M_q$ as before and
$$
 I_q=\prod_{\substack{p\mid M_q\\ (13/p)=-1}}p .
$$
For any $B(X)\ge1$ with $\log B(X)=o(\log X)$, we have
$$
 \Pr(I_q\le B(X))\longrightarrow0 . \tag{1}
$$
In particular one may use $\exp(\log X/\log\log X)$ here. This is more than divergence of $I_q$ in probability. It does not assert any fixed positive exponent with success probability tending to one.

## 1. An upper sieve

Here are details, using the elementary [Selberg upper-bound sieve](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) with a deliberately small cutoff. Let $z=X^{1/256}$ and $(\log X)^5\le y\le z$. If $I_q\le y$, then either

* $p^2\mid g(q)$ for some prime $p>y$, or
* $q$ avoids zero modulo every prime $25<p\le z$ and also avoids all six roots of $g$ modulo each inert $y<p\le z$.

Here $g(q)=\prod_c(16q+c)$, $c\in\{3,5,7,9,11,13\}$. The first alternative has $O(X/y)$ integer exceptions by [the sextic count](sextic.md), as no two factors share a prime over 25. In the second alternative the seven forbidden residues, when present, are distinct. Write $\nu_p=7$ there and $\nu_p=1$ elsewhere among the primes being sieved.

Put $P=\prod_{25<p\le z}p$ and $D=X^{1/8}$. On its squarefree divisors define multiplicative functions
$$
 f(p)=\nu_p/p,\qquad h(p)=\frac{f(p)}{1-f(p)},\qquad
 J=\sum_{r\mid P,\ r\le D}h(r).
$$
Choose weights supported on $d\mid P$, $d\le D$ by
$$
 \lambda_d f(d)=\frac{\mu(d)}{J}
      \sum_{\substack{d\mid r,\ r\mid P\\ r\le D}}h(r).
$$
Then $\lambda_1=1$ and $|\lambda_d|\le1$. For the latter, write $r=dm$ in the numerator. In $J$ one can include all products $am$ with $a\mid d$ for every such $m$. Their total weight per $m$ is $h(m)\prod_{p\mid d}(1-f(p))^{-1}=h(m)h(d)/f(d)$.

For each integer $n$, put $P_n=\prod_{p\mid P:\ n\text{ forbidden at }p}p$. The indicator of surviving is bounded by $(\sum_{d\mid P_n}\lambda_d)^2$. By the Chinese remainder theorem the sum of these squares over $X\le n<2X$ is
$$
 X\sum_{d,e}\lambda_d\lambda_e f([d,e])+O(D^4)
 = X/J+O(X^{1/2}) . \tag{2}
$$
Indeed the counting error for each pair is bounded by $[d,e]\le D^2$. For the main term use
$$
 f([d,e])= f(d)f(e)\sum_{r\mid(d,e)}1/h(r),
 \qquad
 \sum_{r\mid d}\lambda_d f(d)=\mu(r)h(r)/J
$$
where the last sum ranges over all supported **multiples** $d$ of $r$ for a fixed $r\mid P$, $r\le D$. The second identity is Möbius inversion. Substitution gives the equality in (2).

Normalize $h(r)$ over all divisors of $P$. This is the law of independent inclusion with probabilities $f(p)$. Its mean $\log r$ is at most $7\sum_{p\le z}(\log p)/p=(7+o(1))\log z$ by the prime number theorem. Markov's inequality gives $J\ge\frac12\prod_{p\mid P}(1-f(p))^{-1}$ eventually.

By the [prime number theorem in fixed progressions](https://arxiv.org/pdf/2108.10878#page=3) and partial summation, the inert primes have reciprocal sum $\frac12\log\log t+C+o(1)$ through $t$. Indeed these are the six nonsquare classes modulo 13 by quadratic reciprocity. Thus
$$
 \prod_{p\mid P}(1-f(p))
 =\prod_{p\mid P}(1-1/p)
  \prod_{\substack{y<p\le z\\ (13/p)=-1}}\left(1-\frac6{p-1}\right)
 \ll\frac1{\log z}\left(\frac{\log y}{\log z}\right)^3 .
$$
Divide (2) and the exceptional count by the prime count in our window. Uniformly in the indicated range,
$$
 \Pr(I_q\le y)\ll
 \left(\frac{\log y}{\log X}\right)^3+\frac{\log X}{y}
 +\frac{\log X}{\sqrt X} .\tag{3}
$$
Take $y=\max(B(X),(\log X)^5)$ to prove (1). No independence of the factors of $g(q)$ has been assumed in this sieve.

## 2. Consequence for endpoints

With the inputs of the [endpoint note](endpoints.md), for **any** such $B(X)$,
$$
 \Pr\!\left(\text{every admissible pair satisfies }
 \log\log(e^e H_{\rm end})>X^{288} B(X)\right)\longrightarrow1 .
$$

Indeed $M_q\gg X^6/\log X$ with probability tending to one by the tightness of $g(q)/M_q$ from the [sextic note](sextic.md). Use (1) with $B(X)(\log X)^3$. The norm numerator $N$ is divisible by $(M_q I_q)^2$. Thus the width parameter $L=(\log C_0)N^{24}$ is at least a constant times $X^{288}B(X)^{48}(\log X)^{96}$ on this event. Substitute this lower estimate in the increasing right side of [inequality (6)](endpoints.md), losing at most five powers of $\log X$. The earlier bound at exponent $288-\epsilon$ retains its separate advantage of a power-saving exceptional count.

This strengthening involves neither the [modified definition](two-tests.md) nor the separate logarithmic height assumption in [the three-test argument](three-tests.md). Its exceptionally small sieve cutoff is for the asymptotic proof only. It is unsuitable for estimating numerical frequencies in the finite windows.

## 3. Two different finite checks

The [program](../../scripts/check_inert_support.py) checks the weights, inversion and exact value $1/J$ with rational arithmetic on 20 small instances. Separately it computes the full $I_q$ in prime windows by sieving each linear progression and compares two ways of computing the inert part in the smallest two windows. In $[10^6,2\cdot10^6)$, of 70,435 primes, 81 have $I_q=1$, 1,413 have $I_q\le10^6$ and 9,901 have $I_q\le10^{12}$. These three counts include the preceding smaller events. [Saved output](inert-check.txt)
