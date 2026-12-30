# Two ways to vary the field

[Note 05's finite decoder](../note-05/quadratic.md) · [Conditional window estimate](../note-05/moving-fields.md) · [Tests](mask-check.txt)

In the first construction we let a field depend freely on a proposed list. One quadratic field suffices on any finite range. In the second question we ask how many such fields of bounded degree and ramification can track the successive values of a height. They need not be the same field at different thresholds.

## 1. One quadratic character through any upper bound

Prescribe any labels on the odd integers $3,\dots,U$ for $U\ge3$. Denote by $H$ those labeled positive. We want a positive nonsquare $D$ with

$$
 (D/p)=1-2\mathbf1_H(p)\qquad(3\le p\le U,\ p\text{ prime}).
 \tag{1}
$$

No promise is made about the labels on composites. Use the following construction, with Jacobi symbols at every odd denominator.

1. Let $P$ be the least common multiple of the odd integers through $U$. Start with $D=5$.
2. Visit **every** odd $m$ from $U$ down to 3. Take the largest power $m^a\le U$ and put $s_m=8P/m^a$.
3. Try $j=0,1,\ldots,m-1$ in order until $((D+j s_m)/m)=1-2\mathbf1_H(m)$. On success replace $D$ by $D+j s_m$ reduced modulo $8P$. If none succeeds leave $D$ unchanged.

**Proof.** At a genuine prime $p$ the power selected is the entire $p$-part of $P$, so the stride is a unit modulo $p$. All residues are tried, and the desired sign is attained. Every subsequent $m<p$ has $p\nmid m$, so its stride is divisible by $p$. The sign is permanent, regardless of decisions made at composites. The reduction modulo $8P$ preserves every desired congruence. The final $D$ is $5\bmod8$ and $0<D<8P$. $\square$

This removes the width restriction of Note 05. The descending order prevents later interference by multiples, and the largest-power rule handles prime powers in the common multiple. Neither uses a primality predicate. The bit bound is $O(U)$ as before by the prime number theorem. Input 2 can always be handled separately.

For any subinterval of $[3,U]$, write $\mathcal P$ for its primes and restrict $H$ to that interval, now allowing even predictions too. For any weight $f$ the same $D$ gives

$$
 \sum_{m\in H\triangle\mathcal P}f(m)
 =\sum_{m\in H}f(m)+\sum_{p\in\mathcal P}(D/p) f(p).
$$

The [formal logarithm and prime-power inversion](../note-05/quadratic.md) evaluate the last sum over odd integer tuples. The old program starts at 5, so our tests use this endpoint when calling its decoder. We can also [change the weights directly](rates.md). This construction gives an actual multiplicative character with the prescribed restriction to primes. It does not improve the complexity of finding the prime list.

## 2. Separation between two fields

Consider two Galois quotients of degrees $a,b\le d$ and a rule in each accepting a union of conjugacy classes. Write $G$ for the joint Galois group of their compositum, $H,K$ for the kernels in $G$, and $A,B$ for the inverse images of the two decisions. Give $G$ its uniform probability $\mu$. Then

$$
 A\ne B\quad\Longrightarrow\quad \mu(A\triangle B)\ge 1/d .
 \tag{2}
$$

**Proof.** Partition $G$ into cosets of $HK$. Inside each block the $H$-cosets and $K$-cosets form a complete rectangular grid. Every row meets every column in $|H\cap K|$ elements. The indicator of $A$ depends only on the row, and that of $B$ only on the column. If $A$ is nonconstant on a block, each column disagrees with at least one row. That supplies at least $|H|$ disagreements on the block. If $A$ is constant there and any disagreement occurs, at least one entire column disagrees, supplying $|K|$ elements. Both are at least $|G|/d$. $\square$

The argument uses no commutativity of $G$. The bound is sharp already for a single cyclic quotient of order $d$, by adding one residue. A nonempty **one-sided** difference can be smaller, with the general lower bound $1/|G|\ge1/d^2$.

## 3. Exact chains

Let $\mathcal P$ be the same finite population of primes for all queries. Assume every prime in it is unramified in every field being compared. A rule sees only the Frobenius class of a prime in its field. Suppose that for every pair of rules every conjugacy class in the corresponding compositum occurs in $\mathcal P$. All strict chains of distinct subsets of $\mathcal P$ obtainable by these rules have length at most **$d+1$**, counting the empty and full sets if present.

Indeed an inclusion of the empirical masks is then an inclusion upstairs in the joint group. Otherwise a conjugacy class in the forbidden difference would occur. Each strict inclusion gives a jump of at least $1/d$ by (2). The individual uniform proportions are independent of the joint group used to compare them, so the jumps telescope to at most one. A single cyclic group of order $d$ with every class visible attains the bound.

Consequently if every threshold $\{p:h(p)\le T\}$ is represented on such a population, a finite-valued height $h$ takes at most $d$ distinct values there. If some heights are infinite, include the full mask separately. A Boolean combination of at most $k$ quadratic signs per query has degree at most $2^k$. Each threshold may choose a fresh collection of signs.

## 4. An error bound for moving fields

Assume the specific [uniform estimate (1) of Note 05](../note-05/moving-fields.md) on the full interval $I_x=[x,\sqrt e\,x]$. Take all its primes with probability $\mu_x$ proportional to $\log p/p$. Require every field to be unramified on the interval and take no exclusions there. Assume the following bound over the full ramification set of each field. By hypothesis this set lies outside the interval.

$$
 1+\log [L:\mathbb Q]+\sum_{q\,\mathrm{ramified\ in}\ L}\log q\le R .
$$

The joint degree is at most $d^2$ and the joint parameter at most $2R$, since an unramified prime stays unramified in the compositum. Dividing the weight estimate by the total, which is $1/2+O(x^{-1/5})$ for large $x$ under the same hypotheses, gives an absolute $C$ for which every joint union of classes has discrepancy at most

$$
 E=C R d^{4/5}x^{-1/5}.
$$

In particular $E<1/d^2$ suffices for §3. A weaker smallness condition already yields a useful stability statement. Suppose every threshold on a finite-valued height is approximated to symmetric-difference mass at most $\epsilon$ by an allowed mask. List the realized values in order, start with the empty mask, end with the full mask, and let $w$ be the largest mass of any one height value. Consecutive approximating masks differ in mass of their symmetric difference by at most $w+2\epsilon$. At least one pair has different masks, so (2) yields

$$
 \boxed{ w+2\epsilon\ \ge\ 1/d-E.}
 \tag{3}
$$

The masks need not be nested. If the continuous ordering is replaced by a partial list of thresholds, the same bound uses the largest true jump between queries including both endpoints. For **exact** thresholds each nonzero jump is at least $1/d-E$.

For example $h(p)=p$ (the height of the unique witness in $py=1$) has $w=O(\log x/x)$. Tracking every threshold exactly requires

$$
 R^5 d^9\gg x .
$$

Indeed either $1/(2d)\le w$ and the result is immediate, or $E\ge1/(2d)$. More generally if $R^5d^9=o(x)$ and $w=o(1/d)$, some threshold must incur error at least $(1-o(1))/(2d)$. For $x=\exp((\log n)^2)$ this applies to polynomial $R,d$ and the example above. The example does not impose integrality or test primality. It isolates the cost of encoding many different heights. A lower bound on the *magnitude* of a height alone need not imply any upper bound on its largest atom.

This does not contradict §1. The unconstrained character can have large ramification. Nor does (3) apply if the rule is also given the numerical value of the input prime. The finite-group statements in §§2–3 require no estimate from the Lean corpus.

## Checks

[Script](../../scripts/check_global_masks.py) · [Output](mask-check.txt). The sign audit uses an independent reference table and Euler's criterion, including multiple odd prime powers. The decoder recovers every error in all 8,192 lists on 5–17. The coset check covers all 260,100 ordered pairs of subsets in cyclic quotients of orders 1 through 8 using their least common multiple as the common modulus. It checks the separation bound and its sharpness. The proof of (2), not this enumeration, covers arbitrary joint groups.
