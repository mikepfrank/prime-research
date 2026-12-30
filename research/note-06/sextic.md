# The sextic penalty on prime inputs

[Why the factor appears](endpoints.md) · [Source code](../../scripts/check_sextic_windows.py) · [Observed windows](sextic-check.txt)

This part is ordinary arithmetic. The only prime-distribution input for the limiting law is the prime number theorem in progressions to powers of $\log X$. The quantity we measure is a necessary divisor in [Bhargava and Burungale, Theorem A and §6](https://arxiv.org/html/2611.16130v2#S6). It is not itself a witness.

## 1. A large divisor with a power-saving exception

For a positive integer $q$ put

$$
 g(q)=G(16q+8)=\prod_{c\in C}(16q+c),\qquad
 C=\{3,5,7,9,11,13\},\quad G(x)=(x^2-1)(x^2-9)(x^2-25).
$$

Let $M_q$ be the product of primes $r>25$ with $v_r(g(q))$ odd. For $0<\epsilon<6$,

$$
 \#\{q\in[X,2X): M_q<X^{6-\epsilon}\}\ll_\epsilon X^{1-\epsilon/12}.
 \tag{1}
$$

Indeed write $16q+c=b_c^2 s_c$ with $s_c$ squarefree. No prime $r>25$ divides two factors, since their nonzero differences have magnitude at most 10. Thus $\prod_c s_c/M_q$ is bounded by a constant, and $M_q\gg X^6/(\prod b_c)^2$. In the exceptional set some $b_c\gg X^{\epsilon/12}$. For any fixed $c$, the count of $q$ for which $b^2\mid16q+c$ is at most $(32X+13)/b^2$, by counting **all** multiples. Sum over $b$ beyond the threshold and over $c$. This also proves the assertion for all but a vanishing fraction of primes in the interval.

## 2. The limiting law on primes

Choose $q$ uniformly from the primes of $[X,2X)$. There is a limiting **integer-valued** law for

$$
 T_q=g(q)/M_q .
$$

For each odd prime $r$ take independent Haar-uniform $u_r\in\mathbb Z_r^\times$. Put

$$
 A_r=\sum_{c\in C}v_r(16u_r+c),\qquad
 E_r=\begin{cases}
 A_r,&r\le25,\\
 2\lfloor A_r/2\rfloor,& r>25 .
 \end{cases}
 \qquad T=\prod_{r>2}r^{E_r}.
$$

These formulas preserve dependence between the six factors at a fixed prime. For $r>25$ the six divisibility events modulo $r$ are disjoint, and

$$
 \Pr(A_r\ge k)=\frac6{\varphi(r^k)}\quad(k\ge1).
$$

Thus $\Pr(E_r>0)=6/[r(r-1)]$ for these primes. Their sum is finite, so $T<\infty$ almost surely. No factor at 2 occurs.

**Claim.** The law of $T_q$ tends to that of $T$ in total variation, and $\mathbb E\log T_q\to\mathbb E\log T$.

**Proof.** With finitely many prime powers retained this follows by the Chinese remainder theorem and the prime number theorem in fixed progressions. To justify both passages to the limit, expand $\log T_q$ as nonnegative contributions. For $r\le25$ these are $\log r$ for each $r^k\mid16q+c$, $k\ge1$. For $r>25$ they are $2\log r$ for each $r^{2k}\mid16q+c$. Use the same expansion for $T$.

For moduli at most $L=(\log X)^8$, a contributing congruence with $r\nmid c$ has probability $O(1/\varphi(r^j))$ uniformly, by [Thorner and Zaman, §1.2](https://arxiv.org/pdf/2108.10878#page=3) on the interval from $X$ to $2X$. For $r\mid c$ and $X$ large there is no contribution. The bounds are summable with the indicated logarithmic weights. For the large primes the first exponent used is 2, which is essential.

For larger moduli, put $Y=\sqrt L$. Among the integers $q$ in the interval, the number for which some $r>Y$ contributes is $O(X/Y)$ by summing $(32X+13)/r^2$. For each $r\le Y$ take the first relevant power above $L$. Any omitted contribution at this $r$ requires divisibility by that power. Summing over all these $r$ and $c$ costs $O(XY/L)$. The total contribution to the expectation on primes is at most

$$
 O\left(\frac{(X/Y+XY/L)\log X}{X/\log X}\right)=o(1)
$$

since $0\le\log T_q\le\log g(q)=O(\log X)$. For any fixed truncation, an omitted nonzero term has size at least $\log 3$. Hence the probability of changing the integer by omission also goes to zero as the truncation grows, uniformly in the limit. The triangle inequality for the two truncated distributions proves total variation convergence. The same estimates give convergence of the logarithmic means. $\square$

In particular, for every $\delta>0$ there is a **constant** $c_\delta>0$ such that at least a $1-\delta$ fraction of the primes in every sufficiently large window satisfy $M_q\ge c_\delta X^6$. This is a statement of tightness for the loss factor, stronger in scale than (1). Neither assertion gives uniformity over every prime.

## 3. Two numerical signatures

Let $a_r$ be the number of $c\in C$ with $r\nmid c$. Summing the geometric series for each valuation gives

$$
 \mathbb E\log T=
 \sum_{2<r\le25}\frac{a_r r\log r}{(r-1)^2}
 +\sum_{r>25}\frac{12r\log r}{(r-1)(r^2-1)} .
$$

Both sums run over primes. The probability of **no** square divisor $r^2$ with $r>25$ is $\prod_{r>25}(1-6/[r(r-1)])$. The mean is about $13.6633$ and the probability about $0.94961$. At cutoff $R=2{,}000{,}000$, the omitted positive sum is bounded by

$$
 \frac{12}{(1-1/R)(1-1/R^2)}\frac{\log R+1}{R}
$$

by the integral test over **all** larger integers. The probability product changes by at most $6/R$ by a union bound. These are analytic tail bounds. The printed decimal calculations use ordinary floating point.

| $X$ | Primes in $[X,2X)$ | Mean $\log T_q$ | No large prime square |
| ---: | ---: | ---: | ---: |
| 1,000 | 135 | 13.804217 | 0.933333 |
| 10,000 | 1,033 | 13.566484 | 0.954501 |
| 100,000 | 8,392 | 13.652213 | 0.946854 |
| 1,000,000 | 70,435 | 13.672426 | 0.949358 |
| 5,000,000 | 316,066 | 13.660878 | 0.949795 |

The script sieves progressions for the contributing powers and checks the two smallest windows by separate division of the six factors. The count in the last column refers to the absence of any such square in $g$, even when a prime occurs to an odd exponent greater than one.
