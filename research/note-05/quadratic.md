# Checking an arbitrary proposed list with one quadratic character

Candidate construction, 30 December 2026. The arithmetic here is independent of the formal library. Only the interpretation of the two normalized masses as a specific flag uses [the chart calculation](flags.md).

Suppose a rule predicts primality on an integer interval $I=[L,U]$ with $5\le L\le U<2L$. Write $H$ for its positive predictions and $\mathcal P$ for the true primes in $I$. No soundness assumption is required.

**Main identity.** We can construct a positive nonsquare $D$ from $L,U,H$ alone such that, for every test function $f$,

$$
 \sum_{m\in H\triangle\mathcal P} f(m)
 =\sum_{m\in H}f(m) + \sum_{p\in\mathcal P}\chi_D(p)f(p).
 \tag{1}
$$

Here $\triangle$ denotes the symmetric difference, containing both kinds of errors. On odd integers $\chi_D(m)$ is the Jacobi symbol $(D/m)$ and it is zero on even integers. The same character works for all $f$. The second sum can be obtained by a finite contraction of logarithms of Dirichlet series over ordinary integers. The cost matters, as discussed below.

## 1. Build the field without knowing the answer

Let $P$ be the least common multiple of **all odd integers** of $I$, with empty value one. For each odd $a\in H$ try $j=1,\ldots,a-1$ until

$$
 \left(\frac{1+8j(P/a)}{a}\right)=-1 .
$$

Take the first such $j_a$ or zero if there is none. Jacobi symbols can be computed by [reciprocity](https://dlmf.nist.gov/27.9) with no primality decisions. Define

$$
 D=1+4P+8\sum_{\substack{a\in H\\a\text{ odd}}} j_a(P/a).
 \tag{2}
$$

**Proof.** Since $P$ is odd, $D\equiv5\bmod8$, hence $D$ is a nonsquare even for an empty list. For any actual prime $p\in I$, there is no other multiple of $p$ in $I$, since $2p>U$. Thus $p$ occurs in $P$ to exponent one and $p\mid P/a$ for every other candidate $a$. If $p\notin H$, then $D\equiv1\bmod p$. If $p\in H$, the stride $8P/p$ is a unit modulo $p$, so the search visits every residue except $1$ and necessarily finds a nonsquare. It follows that

$$
 \chi_D(p)=1-2\mathbf1_H(p) \quad(p\in\mathcal P).
$$

No prime of this interval divides $D$. The behavior of the search at a composite denominator is immaterial. Expanding the symmetric difference proves (1).

The extension $\mathbb Q(\sqrt D)$ is unramified at these primes. The two Frobenius possibilities are split $(+1)$ and inert $(-1)$, since the $p$-power map sends $\sqrt D$ to $D^{(p-1)/2}\sqrt D$ on reduction. At odd primes dividing $D$ outside the window the symbol may vanish even if a square factor of $D$ is removable. One can include those primes in $S$ together with $2,3$. The finite algorithm need not determine the field discriminant.

The uncompressed integer is less than $(5+8|H|)P$ when $P>1$ and at most that bound in general. In particular its bit length is $O(U)$ since $\log\operatorname{lcm}(1,\ldots,U)=\sum_{p^k\le U}\log p=O(U)$ by the prime number theorem. This can be far larger than the information in the answer. The [size estimates](moving-fields.md) distinguish description length from rank.

## 2. What the actual normalized window can tell us

Take $I$ to consist of the integers in $[x,\sqrt e\,x]$ with the exceptional small primes omitted. The same argument applies after starting at the first integer at least 5. Put $w(m)=\log(m)/m$ and $M=\sum_{p\in\mathcal P}w(p)$. With $M>0$ the regular representation of this quadratic field gives the two coefficients $(-2r_+,-2r_-)$ in [formula (2) of the source calculation](flags.md), where

$$
 r_+=\frac{\sum_{p\in\mathcal P\setminus H}w(p)}{M},
 \qquad
 r_-=\frac{\sum_{p\in\mathcal P\cap H}w(p)}{M}.
 \tag{3}
$$

In particular $r_+=0$ if and only if every prime is present. If any is missing, $r_+\ge1/(\sqrt e\,|I|)$, since $w$ decreases above $e$ and its maximum-to-minimum ratio on this window is at most $\sqrt e$. For a sound list this is a completeness test. With false positives possible, knowing $M$ separately gives both the missed weight $Mr_+$ and the spurious weight $\sum_{m\in H}w(m)-Mr_-$. Their sum is (1) for $f=w$. On an empty prime window define $Mr_\pm=0$ and use (1) directly.

The normalized flag alone does not supply $M$ or all the other test functions in (1). It also cannot certify the absence of extra composites using $r_+$ alone. For instance, listing every integer forces $r_+=0$. In the [experiment](twist-check.txt) we calculate the extra arithmetic sums separately.

## 3. Evaluate the right side over ordinary integers

For odd $m$ let $a(m)=\chi_D(m)$, with $a(1)=1$, and set $a=0$ on even integers. This is a completely multiplicative character with the Euler factor at 2 removed. For each $r\ge1$, use $a^r$ pointwise, retaining all zero factors. Write $b_r(m)$ for the Dirichlet coefficient at $m$ of

$$
 \log\left(1+\sum_{v\ge2}a(v)^r v^{-s}\right).
$$

Expanding the logarithm gives the finite formula

$$
 b_r(m)=\sum_{k\ge1}\frac{(-1)^{k+1}}{k}
 \sum_{\substack{v_1\cdots v_k=m\\ v_i\ge3\ \mathrm{odd}}}
 \prod_i a(v_i)^r,\qquad m>1.
$$

This can be read formally, since no factor smaller than 3 contributes. Equivalently expand first for large real $s$. On the other hand the [Euler product](https://dlmf.nist.gov/25.15.E2) gives the contribution $a(p)^{rj}/j$ at $m=p^j$ for odd primes and zero elsewhere.

Extend $f$ by zero outside $I$. Define

$$
 T_r=\sum_{m\ge3} b_r(m) f(m^r),\qquad
 F_r=\sum_{p\ge3} a(p)^r f(p^r).
$$

Then $T_r=\sum_{j\ge1} F_{rj}/j$. Work downwards from $\lfloor\log_3 U\rfloor$, using

$$
 F_r=T_r-\sum_{j\ge2}F_{rj}/j .
 \tag{4}
$$

All higher indices vanish. The desired signed sum is $F_1$. In particular simply using the logarithm without (4) would leave contributions at prime powers. For even $r$ the character still vanishes at nonunits. Replacing it by the unrestricted constant one would also change the answer.

The [decoder](../../scripts/check_shtuka_windows.py) visits ordered tuples directly, accumulates by $r$ and tuple length, and contracts them with several choices of $f$. It forms no table of $b_r(m)$, prime labels or prime powers. It uses exact integers and fractions. For the raw weights it uses $\lfloor10^{24}w(m)\rfloor$, with the logarithm enclosed using correctly rounded decimal neighbors. After (1) the downward error in the rescaled total is less than $10^{-24}$ per nonzero term. The [independent check](../../scripts/audit_shtuka_windows.py) verifies the floors through 1,800 by rational bounds on the series for $2\operatorname{atanh}((y-1)/(y+1))$ after removing powers of two. The discarded positive tail after $k$ terms is at most $2z^{2k+1}/((2k+1)(1-z^2))$, $z=(y-1)/(y+1)$.

## 4. Locate the errors

Use (1) at $f(m)=1$ to get $k=|H\triangle\mathcal P|$. If $k=0$ stop. Otherwise evaluate it at $m,m^2,\ldots,m^k$ to get the power sums $s_1,\ldots,s_k$ of the erroneous entries. With $c_0=1$, Newton's identities give

$$
 c_j=-\frac1j\sum_{i=1}^j c_{j-i}s_i .
$$

The monic polynomial $\sum_{j=0}^k c_j X^{k-j}$ has precisely the errors as its roots. Evaluate it on the integer grid. A root on the proposed list is spurious and a root off it was missed. This uses $k+1$ integer observables from the same twist. They can require many bits.

**A deliberately difficult comparison for low moments.** The tenth window has integer endpoints 201 and 330. We designed a 20-entry list with the same count, sum and sum of squares as the primes. The decoder is given only that list and the endpoints.

| Measurement | Proposed list | Prime reference |
| --- | ---: | ---: |
| Count | 20 | 20 |
| Sum | 5,296 | 5,296 |
| Sum of squares | 1,422,788 | 1,422,788 |

The 326-bit $D$ from (2) gave an error count of **6**. The next six moments gave missing entries **223, 241, 257** and extra entries **221, 247, 253**. For example $221=13\cdot17$, $247=13\cdot19$, $253=11\cdot23$. The missing fraction of the true prime weight was about $0.16106236$. After correcting the list both the count and total weight of errors were zero. The independent untwisted sums in this comparison were used only after locating the errors. [Full transcript](twist-check.txt)

We also tested every one of the 8,192 subsets of $[13,25]$, fixed and perturbed lists in the first fourteen windows, and the [Note 02 scores](../note-02/scores-251-500.csv). The latter test takes only the index and whether the score exceeds $0.75$. Its interval $[251,500]$ satisfies $U<2L$ but is wider than the source window. The decoder found all eight false positives, including 348, and no omissions. All eight are even, so a parity check also fixes this particular list. [Reference checks](audit-check.txt)

## 5. Return to rational witnesses

Let $F$ be a correct prime representation over $\mathbb Q$. Define $h(p)$ as the least maximum of absolute reduced numerators and positive denominators of an auxiliary tuple witnessing $F(p,\cdot)=0$, with a floor of 1. If there are multiple equations require all to hold on the same tuple. Enumerate the finite height box through $B$ and call the set of distinct inputs with verified witnesses $H_B$. Then $\mathcal P\setminus H_B$ consists exactly of primes with $h(p)>B$. In this specialization there are no spurious entries.

At each threshold use (2) afresh. Write $r_+(x,B)$ for the missing mass fraction in (3). For a fixed nonempty window and $a>0$,

$$
 a\int_0^\infty B^{a-1} r_+(x,B)\,dB
 =\frac{\sum_{p\in\mathcal P} w(p)\, h(p)^a}{M(x)} .
 \tag{5}
$$

This follows by integrating each indicator up to its height. The reference script verifies the discrete version for $a=1,2$ with the proxy equation $mz=1$. Its minimum height is $m$. It has composite solutions too, which do not enter the missed-prime coordinate. This control has a known height function. We did not enumerate the giant prime witnesses of [Note 04](../note-04/pell-height.md).

There is also an exact relation to the [prime-zeta deficit](../note-04/no-prime-list.md). Use the continuum of spread windows $x=e^u$, excluding 2 and 3, and set $R(u,B)=M(e^u) r_+(e^u,B)$ with zero on empty windows. For $s>1$,

$$
 \frac{s-1}{\exp((s-1)/2)-1}\int_{\mathbb R} e^{-(s-1)u}R(u,B)\,du
 =\sum_{\substack{p\ge5\\h(p)>B}}\frac{\log p}{p^s}.
 \tag{6}
$$

Each $p$ occurs for $\log p-1/2\le u\le\log p$. Integrating over that interval proves (6) termwise by positivity. Integrating the displayed identity in $s$ from $\sigma>1$ to infinity gives $\sum_{p\ge5,\,h(p)>B}p^{-\sigma}$. Add the separate terms at 2 and 3 if needed. This requires the continuum and the missing normalization. No claim of exact reconstruction from the sampled centers $x_n$ alone is involved.

## 6. What has the character bought?

It realizes an arbitrary candidate-dependent sign **on the primes in the given interval** by the Frobenius of one genuine quadratic field. Its normalized sign is a coordinate contrast in the finite flag. The [moving-field estimates](moving-fields.md) can consequently constrain the cost and the possible behavior of such representations. There is no need to guess the missing primes when constructing the field.

For the finite integer computation alone there is an important control. The same logarithm and power correction with the ordinary odd-integer series and test function $(1-2\mathbf1_H)f$ gives the same signed answer. Even more simply, one can sieve the interval. The field buys a multiplicative character to which arithmetic theorems apply. It supplies neither a computational speedup nor an independent source of prime information. That last information comes here from the Euler product and unique factorization. The height dependence in (5) is supplied by the changing lists. This construction does not bound the cost of finding the witnesses.
