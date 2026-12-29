# Can we evaluate A without being given the primes?

A follow-up to [the fourth note](README.md), 29 December 2026. Candidate arguments and reproducible finite checks.

**The sum on page 4 of the guide needs a prime list if evaluated literally.** For any subset $S$ of the positive integers,
$$
 K(x)=\left(\frac{\sin\pi x}{\pi x}\right)^2,\qquad
 A_S(x)=1-\sum_{m\in S}K(x-m)
$$
gives $A_S(n)=1-\mathbf 1_S(n)$ at every integer, since $K(0)=1$ by continuity and $K$ vanishes at every other integer. Replacing $S$ with the primes makes the zeros look striking, but the interpolation step works just as well on an arbitrary list. The [guide](output/pdf/which-zeros.pdf) drew its curve from the table recovered earlier.

There are two useful questions behind this objection. Can we obtain the same function from independently computable data? If so, does forming the function help with any task? The answers differ for three tasks.

| Task | What happened |
| --- | --- |
| Read two neighboring decisions from one observation | A sample of $A$ a third of the way past an even integer suffices. We computed the samples without a table. Three decimal places were enough in all 25 tests. |
| Check a search for rational witnesses | Two coefficients of the normalized function bracket the smallest missing prime. In 95 separate tests we removed one prime from the earlier table and identified the missing value every time. |
| Generate a list from scratch | The same two-moment method recovered all 95 primes through 500 and then 503 starting from no labels. A control using a single ordinary zeta value also recovered the table through 500. Both can skip evaluating $A$ itself. |

These are information and precision experiments. They establish no speed advantage over a sieve. The integer and off-integer calculations below use values of zeta at positive integers. They do not consume the list of complex zeros used in [Note 03](../note-03/README.md).

## 1. Where the arithmetic information comes from

Let $A=A_{\mathbb P}$ for the positive primes. Put $b(z)=\sin(\pi z)/\pi$. The [local expansion and Euler product](rational-spectrum.md) give
$$
 \frac{1-A(z)}{b(z)^2}
   =\sum_{j\ge0}(j+1)P(j+2)z^j,\qquad |z|<2,
$$
$$
 P(s)=\sum_p p^{-s},\qquad
 P(s)=\log\zeta(s)-\sum_{k\ge2}\frac{P(ks)}k .
 \tag{1}
$$

The first definition of $P$ explains the information in it. The second provides an independent method of computation using [Euler's product](https://dlmf.nist.gov/25.2.E11) and the ordinary sum $\zeta(s)=1+\sum_{n\ge2}n^{-s}$. Start at large integer exponents and work downwards. For $u\ge2$, $P(u)\le\zeta(u)-1\le3\cdot2^{-u}$ by the integral test. Omitting all indices $ks>M$ in a row of (1) therefore costs at most $3\cdot2^{-M}$ before propagation of earlier errors. We propagate intervals at every step.

This distinguishes dependence on a theorem about primes from dependence on a file of known primes. The theorem is doing real work. The identity for prime support is the same one that relates unique factorization to zeta.

## 2. Use a partial list as a test of completeness

Suppose $H$ is a finite set of **sound positive results**. In the original problem this could be a set of distinct inputs at which we have verified exact rational tuples for a correct prime representation. The order of discovery is irrelevant. We have no requirement on the number of failed searches. Define
$$
 D_s=P(s)-\sum_{h\in H}h^{-s}
     =\sum_{p\notin H}p^{-s},\qquad C_s(X)=X^sD_s,
$$
where $p$ ranges over primes. Equivalently $D_s$ is the coefficient of $z^{s-2}$ in $(A_H-A)/b^2$ divided by $s-1$. In particular the sign is known. A missing prime cannot cancel another one.

**A stopping rule.** If $C_s(X)<1$, every prime through $X$ is accounted for. A single omission $p\le X$ would contribute $(X/p)^s\ge1$. If all primes through $X$ are present, for positive integer $X$ we have
$$
 C_s(X)\le\sum_{m>X}(X/m)^s < \frac{X}{s-1}.
$$
Thus $s=2X+1$ gives separation between an answer below $1/2$ and one at least 1. A smaller $s$ can work for a particular list. For the archived positives through 500, the [interval calculation](moment-check.txt) gives $C_{73}(500)\simeq1.010535$ and $C_{74}(500)\simeq0.997779$. The latter certifies completeness **given soundness**. An inconclusive upper bound at a smaller exponent does not establish an omission.

This supplies a global way to stop a positive-witness enumeration on a finite range without first bounding the denominator needed in each empty fiber. It gives no control over how long it will take to find the witnesses. A false positive could mask an omission. A known prime count would also suffice for the completeness check alone.

### Locate a missing prime

Let $q$ be the smallest prime absent from $H$. For every real $s>1$,
$$
 \boxed{D_s^{-1/s}\le q\le \frac{D_s}{D_{s+1}}.}
 \tag{2}
$$
The first inequality uses the term $q^{-s}$. The right side is a weighted average of missing primes with weights proportional to $p^{-(s+1)}$. As $s$ increases the lower bound increases by monotonicity of the sequence norms of $(1/p)_{p\notin H}$, and the upper bound decreases by Cauchy–Schwarz. Both converge to $q$, as is seen by factoring out the contribution at $q$ and applying dominated convergence.

If the interval contains only one integer it identifies the missing prime. For instance, with $s=200$ the following outward-rounded intervals come from the [saved check](moment-check.txt).

| Input positives | Interval for the smallest missing prime | Only integer |
| --- | --- | ---: |
| Earlier table through 500 | $[502.77265,503.52737]$ | 503 |
| Same table with 499 withheld | $[498.50062,499.81554]$ | 499 |

The script also tests each of the 94 other single omissions. These checks use the earlier table as a stand-in for positive witnesses. No enormous Diophantine tuple was constructed in this experiment.

### Start with no answers

Start from $D_{201}=P(201)$ and $D_{202}=P(202)$. Isolate one integer with (2) and subtract its two contributions. Repeat until the first isolated integer past 500. At each step the preceding proof certifies the next positive, so soundness now follows by induction. No primality check or residue screen is supplied to this decoder.

In the [run using ball arithmetic](moment-check.txt), 1,840 fractional bits in each moment suffice for every decision. Both inputs are treated as their entire truncation intervals. The method obtains all 95 primes through 500 and then 503. It reads the 79-zero table only afterwards to compare. The [integer-only implementation](integer-moments.txt) independently computes exactly the same two input cells and reaches the same answer.

The adjacent orders 200 and 201 encounter the interval $[456.46877,458.00132]$ just after 449. The exact lower endpoint is below 457 and the exact upper endpoint exceeds 458. Thus even with exact inputs, the rule requiring just one **integer** in (2) cannot decide that step at order 200. By nesting it cannot do so at smaller orders either. In this specific protocol 201 is the least integer starting order for the whole run. Simply excluding even candidates would change the protocol.

## 3. What an off-integer sample buys

For even $n\ge2$ take $x=n+1/3$. Account for the one even prime, 2, by subtracting its known contribution after rescaling.
$$
 Y_n=\frac{64\pi^2}{27}(1-A(x))-\frac{16}{(3n-5)^2}.
$$
Each odd prime $p$ contributes $16/(3(n-p)+1)^2$. The terms from $n-1$ and $n+1$, when present, have weights **1 and 4** respectively. All other contributions are nonnegative. Summing over the entire odd lattice by the [squared cosecant identity](https://dlmf.nist.gov/4.22.E4) gives $\sum_{j\ {\rm odd}}K(x-j)=\sin^2(\pi x/2)=1/4$. Consequently
$$
 Y_n=\mathbf 1_{\mathbb P}(n-1)+4\mathbf 1_{\mathbb P}(n+1)+E_n,\qquad
 0\le E_n\le R=\frac{16\pi^2}{27}-5<0.849 .
 \tag{3}
$$

The four possible intervals starting at $0,1,4,5$ are disjoint. Computing $\lfloor Y_n+(1-R)/2\rfloor$ from an approximate sample is safe whenever the absolute error in $A(x)$ is below $(1-R)27/(128\pi^2)\simeq0.0032346$.

| Even center | Sample rounded to three decimal places | Neighboring inputs | Prime neighbors |
| ---: | ---: | --- | --- |
| 24 | 0.944 | 23 and 25 | 23 |
| 26 | 0.973 | 25 and 27 | Neither |
| 36 | 0.817 | 35 and 37 | 37 |
| 42 | 0.776 | 41 and 43 | Both |

The [25 samples](spectrum-samples.txt) were calculated from zeta values before any integer decisions. The code checks both the three-place rounding cells and errors of $\pm0.003$. The same observation would distinguish any chosen subset of odd sites with the same kernel. This is a property of the interpolation. Obtaining the samples independently is the hard part.


## 4. How the independent inputs were computed

### Two moments by integer arithmetic

The [integer-only calculation](../../scripts/integer_moments.py) needs just the exponents $201k$ and $202k$ with $1\le k\le10$ in (1). It evaluates ordinary sums through $L=1024$ for these 20 exponents. For $s$ among them,
$$
 0\le\zeta(s)-1-\sum_{n=2}^{L}n^{-s}\le L^{1-s}/(s-1).
$$
All bounds are in units of $2^{-1960}$. Each discarded fraction in the finite sum costs at most one unit. For $z=\zeta(s)-1$ and $r=z/(1+z)$ we have $\log(1+z)=\sum_{j\ge1}r^j/j$. The unused tail starting with power $j$ is at most $2r^j$ since $0<r<1/2$. These bounds and (1) with $M=2048$ enclose the two desired moments tightly enough to certify their 1,840-bit truncations.

For a purely integral version of (2), maintain an upper bound $a$ for $D_s$ and a positive lower bound $b$ for $D_{s+1}$. Put $u=\lfloor a/b\rfloor$. If $u\ge2$ and $a(u-1)^s<1$, then the missing prime lies above $u-1$ and at most $u$. To update the two bounds subtract $u^{-s}$ rounded down and $u^{-(s+1)}$ rounded up, respectively. This procedure never takes a floating-point root.

### The analytic function beyond the initial disk

The series for $(1-A)/b^2$ has radius 2. Substituting a large input in that series would be invalid. Instead multiply the two power series **at the coefficient level** and then evaluate a polynomial. For $d\ge2$, form
$$
 T_d(z)=\left[b(z)^2\sum_{j=0}^{d-2}(j+1)P(j+2)z^j\right]_{\le d},
$$
where the brackets discard every power above $d$ after multiplication. This gives the Taylor polynomial of the entire function $1-A$.

For complex $z$, the functions $\exp(2\pi i j t)$ on $[-1/2,1/2]$ are orthonormal for $j\in\mathbb Z$. The Fourier coefficients of $\exp(2\pi i zt)$ are $\sin(\pi(z-j))/(\pi(z-j))$. Bessel's inequality therefore gives
$$
 |1-A(z)|\le\sum_{j\in\mathbb Z}|K(z-j)|
 \le \int_{-1/2}^{1/2}|\exp(2\pi i zt)|^2\,dt\le \exp(2\pi|z|).
$$
Cauchy's coefficient bound on radius $3N$ and a geometric sum give
$$
 \sup_{|z|\le N}|1-A(z)-T_d(z)|
 \le\frac{\exp(6\pi N)}{2\cdot 3^d}.
$$
For $N=51,d=960$ this is below $1.46\times10^{-41}$. After also including errors in the coefficients and evaluation, all 50 integer enclosures have radius below $10^{-35}$ and isolate the correct bit. The three decimal places in §3 refer to the **observations**. This particular method of obtaining them needs much higher working precision.

The [sampling program](../../scripts/prime_zero_samples.py) and [ball-arithmetic moment check](../../scripts/witness_completeness.py) use a different implementation of (1) from the integer-only program. They use the [alternating zeta series](https://dlmf.nist.gov/25.2.E3). Write $a_i=(i+2)^{-s}$ and $\Delta a_i=a_i-a_{i+1}$. If $B_s=2^{-s}-3^{-s}+\cdots$, then
$$
 \zeta(s)-1=\frac{2^{1-s}-B_s}{1-2^{1-s}},\qquad
 B_s=\sum_{k\ge0}2^{-k-1}\Delta^k a_0 .
$$
Indeed $a_i$ is the integral of $x^{i+1}$ against the probability density $(-\log x)^{s-1}/\Gamma(s)$ on $(0,1)$. The differences integrate $x(1-x)^k$, proving the identity by a geometric sum and giving a tail at most $2^{-M}$ from $k=M$.

In the first $M$ terms, the coefficient of $(-1)^i a_i$ is $2^{-M}\sum_{j=i+1}^M\binom Mj$ by the binomial recurrence. The implementation floors each weighted unsigned term in units of $2^{-M}$ and allows $M+1$ units for rounding and the tail. It uses $M=5760$ and 5,824 working bits for the entire function, and $M=2048$ and 2,112 working bits for the separate moment test.

## 5. Control experiment without an interpolating function

Fix $X\ge2$, take $s=2X+2$ and use a single high-precision value of $\zeta(s)$. At step $n=2,\ldots,X$, let $H$ contain precisely the primes already identified below $n$, starting with the empty set. Then
$$
 T_n=n^s\left(\zeta(s)\prod_{p\in H}(1-p^{-s})-1\right)
     =\mathbf 1_{\mathbb P}(n)+e_n,\qquad
 0\le e_n<\frac{n}{s-1}<\frac12.
$$
Indeed cancellation in the Euler product leaves the sum over integers divisible by none of the removed primes. The first possible term after 1 is $n^{-s}$, present precisely for a prime $n$. Bound the rest by the full integer tail. This is closely related to the [Golomb–Keller recurrence](https://arxiv.org/abs/0711.3940) and [Cloitre's finite-parameter treatment](https://arxiv.org/abs/2508.02690). Here the same exponent is used throughout the range with a direct threshold and a rounding budget. There is no claim of priority.

The [integer implementation](../../scripts/single_zeta_control.py) truncates the input downward to $B$ fractional bits with $2^B\ge8X^s$. It rounds the running product down after each accepted prime using $G$ additional bits with $2^G\ge2X$. All product factors lie in $(0,1)$, so the downward error in $T_n$ is at most
$$
 X^s(2^{-B}+X2^{-B-G})\le3/16 .
$$
Hence a threshold of $3/4$ still separates the two cases, proving induction without any initial labels.

To obtain the input without primes, write $t_k$ for the derivative of order $2k-1$ of $\tan x$ at 0. From $(\tan x)'=1+\tan^2x$,
$$
 t_1=1,\qquad t_k=\sum_{i=1}^{k-1}\binom{2k-2}{2i-1}t_i t_{k-i}\qquad(k\ge2).
$$
From $\tan x=\cot x-2\cot(2x)$ and [the partial fractions for cotangent](https://dlmf.nist.gov/4.22.E3),
$$
 \zeta(2k)=\frac{t_k\pi^{2k}}{2(2^{2k}-1)(2k-1)!}.
$$
Arctangent series in Machin's identity and outward-rounded powering certify the dyadic input. The [single-value control](single-zeta.txt) uses 593 fractional bits of $\zeta(104)$ through 51 and 8,987 fractional bits of $\zeta(1002)$ through 500. These are sufficient budgets for this method. They are not lower bounds.

## 6. What survives the comparison

The arithmetic comes from either verified witnesses or independent zeta data. The squared-sinc interpolation makes a bounded function that permits the off-integer readout (3). Its normalized expansion identifies useful positive moments. The completeness and recovery rules can then work directly with those moments, even without the rational equations. If the sole goal is a prime list, the interpolation is dispensable.

For the original Diophantine project the remaining opportunity is to compare rigorous bounds obtained from the geometry of the witness sets with the analytic totals, particularly before the witnesses are found. This experiment does not give those geometric bounds, a way around large witness heights, or a theorem on how often twin primes occur.

### Reproduce

From the repository root, the first two checks need only standard Python 3.11 or 3.12. The last two use python-flint 0.9.0. Only the optional comparison after recovery reads previous results.

```sh
python -I -S -B scripts/integer_moments.py
python -I -S -B scripts/single_zeta_control.py
python -m pip install --only-binary=:all: python-flint==0.9.0
python -B scripts/prime_zero_samples.py
python -B scripts/witness_completeness.py --check-table
```

Reference outputs are [integer moments](integer-moments.txt), [single zeta value](single-zeta.txt), [off-integer samples](spectrum-samples.txt) and [moment bounds and omission tests](moment-check.txt).
