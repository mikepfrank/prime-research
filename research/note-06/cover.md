# How many short prime witnesses would suffice?

Candidate results. The main transfer below uses an established finite sumset theorem. It does not use the recent Diophantine preprints, an assumption about zeta zeros or the Lean corpus. Section 5 explains a separate converse that uses an additional result about witnesses **over the integers**.

## 1. A partial target

Take a fixed finite list of rational polynomial equations $F(t,y)=0$. All variables, even $t$, range over $\mathbb Q$. Write

$$
 S_F=\{t\in\mathbb Q:\exists y\in\mathbb Q^m,\ F(t,y)=0\},\qquad
 h_F(t)=\min_{F(t,y)=0} H(y),
$$

where $H(y)$ is the least $\max(b,|a_1|,\ldots,|a_m|)$ with $y=a/b$, $b>0$ and integral $a,b$. An empty minimum is infinite. This is [Note 04's common denominator](../note-04/rational-spectrum.md). If $H_*$ uses the largest separate reduced numerator or denominator, then $H_*\le H\le H_*^m$ for $m\ge1$, by taking a product of denominators. We allow $H=1$ for an empty tuple.

A definition of $S$ requires **exactly** $S_F=S$, including on nonintegral inputs and with no bound on how long a solution may be. Call a definition of a set of integers **honest** if, on every member $t$,

$$
 \log(2h_F(t))\le C[\log(2+|t|)]^A
 \tag{1}
$$

for some fixed $C,A$. In fixed dimension this is a polynomial bound on the number of bits. The stronger requirement of polynomial **magnitude** is (1) with $A=1$. The question of honesty for $\mathbb Z$ in $\mathbb Q$ appears in [Ganz, Remark 7.15 and Question 7.16](https://hexagonmath.org/pdf/2612.01309v1#page=86). The existence of a definition alone provides no such length bound.

**Transfer theorem.** Suppose that

1. $S_F\subseteq\mathbb Z$. Composites, negative integers and zero are allowed.
2. For some fixed $\delta>0$ and every sufficiently large integer $X$, at least $\delta\pi(X)$ primes $p\le X$ have $h_F(p)\le B(X)$.

Then one fixed system defines **all** of $\mathbb Z$ in $\mathbb Q$. Every sufficiently large $|n|=X$ has a solution of separate height at most $\max(X,B(X),K)$ and common height at most $\max(X,K)B(X)^{4K}$, for a constant $K=K(\delta)$. In particular both types of bound above are preserved, including the exponent $A\ge1$ in (1).

Thus providing short solutions even for a small fixed proportion of the primes would suffice, under the first condition. Conversely an honest definition of $\mathbb Z$ already meets these two conditions with $\delta=1$ and a bound of type (1). This equivalence supplies a weaker target for a construction. **We do not have a system meeting it with short witnesses.** Merely testing an equation on integer inputs would lose the first condition. The equation $ty=1$ illustrates why that matters.

## 2. A finite covering lemma

Let $\varnothing\ne A\subseteq[1,X]\cap\mathbb Z$ be arbitrary. Write $D=A+A$, $s=\max D-\min D$, $b=\lfloor (X+s+1)/|D|\rfloor$. Every integer $|n|\le X$ has a representation

$$
 n=r+\sum_{j=1}^k(a_j+b_j-c_j-d_j),\qquad
 a_j,b_j,c_j,d_j\in A,\qquad k+|r|\le 2b-1 .
 \tag{2}
$$

**Proof.** On $0,\ldots,X$ join two distinct vertices $i,j$ if $|i-j|=1$ or $(D+i)\cap(D+j)\ne\varnothing$. The unit steps connect the graph. An independent set yields pairwise disjoint translates in $[\min D,X+\max D]$, so has at most $b$ vertices. On any shortest path from 0 to $n\ge0$ the even-numbered vertices form an independent set. A chord between two of them would shorten the path. Hence the length is at most $2b-1$. Each step is a unit or an element of $D-D$. Sum them, collect the units, and reverse signs for $n<0$. $\square$

This proof works with any set for which $|A+A|\gg X$. More generally, any fixed number of summands in place of two works if the resulting sumset is this large. One can test that condition on **all** certified integers without a prime list.

## 3. Proof of the transfer and dependence on density

For $A=A_X$ take the primes in hypothesis 2. Apply the **finite** [sumset theorem of Kaisa Matomäki, Theorem 2.1](https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/SumsetsOfPrimes.pdf#page=3) to two copies of the same set. To respect the density range in that theorem, fix its error at $1/2$, choose $\alpha=\min(\delta/2,\gamma_1/2)$, thin to $\lfloor\alpha\pi(X)\rfloor$ elements and take $\gamma_0=\alpha/2$. For all sufficiently large $X$, the resulting relative density lies strictly between $\gamma_0$ and $\gamma_1$. We get $|D|\ge c_\delta X$ for the original set as well. As $\delta\downarrow0$ one can take $c_\delta\gg\delta/\log\log(1/\delta)$. The theorem applies even if the lists at different $X$ are unrelated.

Since $s\le2X-2$, choose one integer $K=\lceil6/c_\delta\rceil$. In (2) pad with zero differences to reach exactly $K$ blocks. Introduce $4K$ independent copies of $F$ with output variables $a_j,b_j,c_j,d_j$ and their own witnesses. Add the displayed equality for $n$ and

$$
 \prod_{v=-K}^{K}(r-v)=0 .
$$

This is the whole construction. There is no variable for $X$, no prime predicate and no height inequality in these equations. Every solution has integer output by hypothesis 1. Every $n$ has a solution by (2), using $X=|n|$ when sufficiently large and one fixed larger $X$ for the finitely many remaining inputs. Multiplying the $4K$ common denominators gives the asserted height bounds. A sum of squares combines a finite list of equations if desired.

**Order of the uniform bound.** The resulting $K$ is $O(\delta^{-1}\log\log(1/\delta))$. This order cannot be improved for a uniform assertion of the form (2) with $k$ and $|r|$ both at most $K$. Take $A_X$ to be the primes $1\bmod m$ through $X$. Every four-term difference is divisible by $m$. Once $X\ge m$, the allowed $r$ must cover all residues, forcing $2K+1\ge m$.

For all sufficiently small $\delta$ choose $y=\frac12\log(1/\delta)$, start with $m_0=\prod_{p\le y}p$, and multiply $m_0$ by a nonnegative power of 2 until

$$
 (4\delta)^{-1}<\varphi(m)\le(2\delta)^{-1}.
$$

This is possible since $\log m_0\sim y$, the starting totient is below the lower threshold and each step doubles it. The [prime number theorem in fixed progressions](https://arxiv.org/pdf/2108.10878) gives relative density $1/\varphi(m)>\delta$ in the limit with $m$ held fixed. By [Mertens' product formula](https://arxiv.org/pdf/2103.14747#page=3),

$$
 m/\varphi(m)=\prod_{p\le y}(1-1/p)^{-1}\asymp\log y\asymp\log\log(1/\delta).
$$

This proves the lower bound. It concerns the covering scheme. It imposes no general lower bound on the number of variables in a Diophantine definition.

## 4. Scales and a numerical check

The proof still works if, for each large $X$, one good scale $Y$ lies between $X$ and $\exp(C(\log X)^a)$, with $a\ge1$. Use (2) at $Y$ to cover $n$ with $|n|=X$. A bound of type (1) at $Y$ gives exponent $aA$ at $X$ for $A\ge1$. A positive limsup along a completely uncontrolled sequence is a different condition. The proof would lose the relation between the bit lengths of $Y$ and $X$.

[Reproducible checks](../../scripts/check_prime_cover.py) compare a bit-mask breadth-first search with direct intersection of translates for every nonempty subset of $[1,X]$, $1\le X\le10$. For $X=5000$ they verify actual sums for every target and nine choices of $A$, including sparse, clustered and periodic examples. [Full output](cover-check.txt)

| Subset of the primes through 5,000 | Size | $\lvert A+A\rvert$ | Longest shortest path from 0 | Largest $\lvert r\rvert$ used | Most blocks used |
| --- | ---: | ---: | ---: | ---: | ---: |
| First 80 | 80 | 478 | 7 | 0 | 7 |
| First and last 40 | 80 | 796 | 4 | 0 | 4 |
| $1\bmod 30$ | 80 | 325 | 16 | 15 | 2 |
| $1\bmod 210$ | 13 | 43 | 106 | 105 | 2 |

The last two columns are separate maxima. For the last row the correction reaches its forced lower bound. These checks test the finite combinatorics with supplied lists. They give no evidence that a short rational definition exists.

## 5. What about defining exactly the primes?

There are two implications to separate.

* An honest definition over $\mathbb Q$ of **just the positive primes** gives an honest definition of $\mathbb Z$ by the transfer theorem.
* In the reverse direction take as an extra input **IP**. There is a fixed polynomial system over the nonnegative integers with a solution exactly for positive prime inputs, having at least one solution of polynomial bit length on each such input. On a false input there must be no solution of **any** size.

Assuming IP and an honest definition of $\mathbb Z$ over $\mathbb Q$, impose the integer definition on the input and every integer variable of IP. Nonnegativity can be imposed by writing the guarded variable as a sum of four rational squares. Lagrange's theorem gives integer summands of magnitude at most the square root for any nonnegative integer. All guarded values on a true input have polynomial bit length, so the fixed number of guard witnesses do too. This proves the reverse implication **at the bit-length scale**, with no claim about polynomial magnitude.

IP is the ordinary primality specialization of the honest integer result reported in [Ganz, Theorem 3.2 and §3](https://hexagonmath.org/pdf/2612.01309v1#page=13), using [Agrawal, Kayal and Saxena](https://annals.math.princeton.edu/2004/160-2/p12). See also [Yu, Theorem 1.1(ii) and the proof of Corollary 1.2](https://hexagonmath.org/pdf/2612.00279v1#page=2). The bounded-witness definition of the class $D$ in that paper by itself allows longer spurious roots. This is why we state IP separately. We have not independently audited these recent integer witness theorems. None supplies an honest integer guard over $\mathbb Q$.

See [the spectral formulation](rates.md) and [the local formulation](lifting.md) for two ways to recognize the partial target in §1.
