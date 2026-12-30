# What a fixed Frobenius test can distinguish

Candidate proof, 30 December 2026. This is a proposed application of established finite Galois theory and counting results. It requires no hypothesis about zeros, no formal model of shtukas and no unverified result in `gln`. The [source calculation](flags.md) explains how the probability measures below occur there. Extending them to composite inputs is our choice.

**Result in brief.** Give a filter the entire distribution of a product of independently conjugated Frobenius elements in a fixed finite quotient $G$. Even if we restrict the candidates to squarefree integers and let the filter choose its favorite prime class afresh in each window, its best precision is asymptotic to a constant times

$$
 (\log x)^{-|Z(G)|/|G|}.
$$

Here $Z(G)$ is the center, the elements that commute with every element. Some classes perform much worse. We give their constants and exponents, then derive the optimal rule. The distinction can be large enough for a short experiment to look perfect.

## 1. What the filter sees

Fix a finite Galois extension $L/\mathbb Q$ with group $G$, and a fixed finite set $S$ of primes containing the ramified primes. Work in $[x,cx]$ for fixed $c>1$, for example $c=\sqrt e$. For now include only squarefree $m$ with no factor in $S$. Let $C_p$ denote the Frobenius conjugacy class at an allowed prime $p$. Let $u_C$ be uniform measure on a conjugacy class $C$.

Define a probability measure on $G$ by

$$
 \mu_m=\mathop{*}_{p\mid m} u_{C_p}.
 \tag{1}
$$

Convolution means choosing one element from each class independently and taking the distribution of their product. Class measures commute under convolution. A filter can be any function of this distribution and the common window parameters. It can change with $x$. Precision means the fraction of actual primes among the accepted integers, with at least one acceptance.

Why this particular extension? For a complex irreducible representation of dimension $d_\chi$, the operator average over a class commutes with the representation and therefore equals $\chi(C)I/d_\chi$ by taking traces. Thus all the numbers

$$
 \prod_{p\mid m}\frac{\chi(C_p)}{d_\chi}
$$

are available from (1), and conversely determine it by the character basis of class functions. The prime case agrees with the distribution in the [regular representation calculation](flags.md). On a cyclotomic quotient this simply gives the residue of $m$.

The support of (1) is exactly the product of the conjugacy classes as sets. The measure is invariant under conjugation, so **it equals the prime signature $u_C$ if and only if its support is exactly $C$**. Any smaller nonempty invariant subset of $C$ is impossible.

The bound concerns the information given to a rule. We make no claim of fast evaluation. It supplies neither the individual factors nor their number to the decision rule. It excludes the exact input as an extra feature, the raw factorization, unnormalized Euler coefficients and the family of fields chosen separately for different inputs. For example two copies of the trivial character give an unnormalized product $2^{\omega(m)}$ on squarefree integers. That already counts the prime factors. Our theorem would be false for that observation.

### The original rational equations

Take any finite list of the systems covered by [Proposition 1 of the original paper](../../source/proof.tex#L54-L81). For each, all sufficiently large primes have rational witnesses. That proposition supplies a fixed $W$ such that **every** sufficiently large integer coprime to $W$ has witnesses over $\mathbb R$ and every $\mathbb Q_p$. Include the prime divisors of all these $W$ in $S$. The entire list of local existence answers is now constant on our candidates. This is the sole use of Proposition 1. One can instead take its conclusion as an explicit hypothesis for this application.

Therefore the precision bound continues to hold when the filter also sees all those local yes/no answers. Even on a larger input domain the same upper bound follows by restricting to this subdomain, which contains all large primes. We allow no numerical data about local solutions here. A verified rational tuple carries different information.

Fixed residue conditions may be included by adjoining the relevant roots of unity to $L$ and excluding their bad primes. Projection sends a uniform class to a uniform class in a quotient, and commutes with convolution. Giving the entire distribution for a compositum dominates giving the separate distributions. In particular the upper bound applies to any fixed finite collection of these tests. For an abelian factor the fraction of central elements is unchanged on adjoining it to a field with group $G$. The new group embeds in $G$ times an abelian group and surjects onto $G$, so its center is exactly the inverse image of $Z(G)$.

There is a further elementary limitation. For odd $m$ and a fixed integer polynomial $f$, the Jacobi symbol $(f(m)/m)$ equals $(f(0)/m)$, since the numerator is read modulo $m$. For $f(0)\ne 0$ this is periodic away from the finitely many bad primes by [quadratic reciprocity](https://dlmf.nist.gov/27.9). For $f(0)=0$ it vanishes for $m>1$. This type of polynomial substitution adds no adaptive choice of field.

## 2. Which products still look like one prime?

For a target conjugacy class $C$, put

$$
 H=\{g\in G:gC=C\},\qquad K=G/H,\qquad B=C/H,\qquad Z=Z(K),\qquad \delta_C=\frac{|Z|}{|K|}.
$$

Here $B$ denotes the image of $C$. Its full inverse image is $C$ because $C$ is a union of $H$-cosets. The stabilizer $H$ is normal, since $C$ is conjugation invariant. In $K$ the translation stabilizer of $B$ is trivial. A nonempty conjugation-invariant product upstairs has support $C$ precisely when its image has support $B$. Indeed, an image contained in $B$ forces the product to be a nonempty invariant subset of $C$.

Each prime now contributes either a single central element of $K$ or a noncentral conjugacy class $D$. Keep the product $z\in Z$ of the central elements and the multiplicities $r_D$ of the noncentral classes. The exact criterion is

$$
 z\prod_D D^{r_D}=B .
 \tag{2}
$$

The powers in (2) are products of sets, including $\{1\}$ for exponent zero. For a given profile $r=(r_D)$ at most one $z$ works, by the trivial stabilizer. Call such a profile admissible.

**Growth lemma.** Every noncentral factor in a successful product strictly increases the size of its partial product. In fact, suppose $P$ is a partial product, $D$ the next class, and $|PD|=|P|$. Then $Pg=Ph=PD$ for all $g,h\in D$, since each translate already has the full size. Hence $PD$ is right invariant by $g^{-1}h$. We can put all remaining factors to the left because conjugacy-invariant sets commute under multiplication. Consequently the final $B$ is right invariant by $g^{-1}h$. Left and right translation stabilizers agree for a class. Thus $g=h$ for all $g,h\in D$, and $D$ is central.

In particular only finitely many profiles occur. Define

$$
 b_C=\max_{r\ \mathrm{admissible}}\sum_D r_D \ \le\ |B|-1,\qquad
 A_C=\sum_{\substack{r\ \mathrm{admissible}\\ \sum_D r_D=b_C}}
       \prod_D\frac{(|D|/|K|)^{r_D}}{r_D!}.
 \tag{3}
$$

A prime alone supplies at least one admissible profile. Empty products have value one. Passing to the quotient is important. In $S_3$, arbitrarily many transpositions can have a product supported on the transpositions. Their image in the stabilizer quotient is central.

## 3. Counts and precision, including the leading term

Let $U_C$ consist of the primes outside $S$ with image in $Z$ in the group $K$ for this target. Define

$$
 L_C=\prod_{p}
 (1+p^{-1}\mathbf 1_{p\in U_C})(1-p^{-1})^{\delta_C}.
$$

The product is taken in increasing prime order, including the factors for excluded primes. It is positive and finite by [Arango-Piñeros, Keliher and Keyes, Theorem A](https://arxiv.org/pdf/2103.14747#page=3) applied to the finitely many central classes, or by partial summation with the fixed-field effective [Chebotarev estimate (1.2)](https://arxiv.org/pdf/1803.02823#page=1). The sum of the linear terms in the logarithm converges and the higher terms are absolutely summable.

Write $N_C$ for the number of candidates with signature $u_C$ and $P_C$ for the number of actual primes among them. We obtain

$$
 N_C\sim
 \frac{(c-1)L_C A_C}{|K|\Gamma(1+\delta_C)}
 x(\log x)^{\delta_C-1}(\log\log x)^{b_C},
 \qquad
 P_C\sim\frac{(c-1)|B|}{|K|}\frac{x}{\log x}.
 \tag{4}
$$

Hence

$$
 \frac{P_C}{N_C}\sim
 \frac{|B|\Gamma(1+\delta_C)}{L_C A_C}
 (\log x)^{-\delta_C}(\log\log x)^{-b_C}.
 \tag{5}
$$

**Counting step.** This part is an application of [Bellaïche and Soundararajan, Definition 2 and Theorems 6–7](https://arxiv.org/pdf/1508.02095#page=4). Here is the dictionary for checking the constants.

* Their Frobenian set is $U_C$ of density $\delta_C$. The abelian group is $Z$ and its label on central primes is their actual image in $K$. Every central element occurs, by Chebotarev.
* For one admissible profile of size $h=\sum_D r_D$, take their multi-Frobenian set of products of $h$ distinct primes with exactly that profile in $K$. The underlying field is the fixed field of $H$ with excluded set $S$. The density parameter is $\prod_D (|D|/|K|)^{r_D}/r_D!$ by counting ordered tuples and dividing by $h!$. None of these factors belongs to $U_C$.
* Take the square-full part to be $1$ and the allowed central product to be the singleton specified by (2). Their [Theorem 7](https://arxiv.org/pdf/1508.02095#page=7) then yields the central factor $L_C/(|Z|\Gamma(\delta_C))=L_C/(|K|\Gamma(1+\delta_C))$. Profiles are disjoint. Only those of maximal size contribute to the leading term.

Subtracting the counts at $x$ and $cx$ gives the first estimate of (4). Rounding the endpoints costs at most two. The second is ordinary Chebotarev, since $|C|/|G|=|B|/|K|$. An [independent derivation](counting-check.md) checks the logarithmic powers, factorials and gamma factor using the prime distribution alone.

### The best possible rule

Put $\delta=|Z(G)|/|G|$. The preimage of $Z(K)$ contains $Z(G)$, so $\delta_C\ge\delta$. If $b_C=0$, then $B$ is a central singleton. If also $\delta_C=\delta$, the preimage of $Z(K)$ equals $Z(G)$, so $C$ itself is a central singleton. Conversely every such singleton has $H=1$, $A_C=1$, $b_C=0$, $\delta_C=\delta$. Write $L_*$ for their common product.

Any rule on (1) combines whole signature classes. Accepting a signature which no prime has can only reduce precision. On the others its precision is a weighted average of their individual precisions. There are only finitely many prime classes. Thus the optimal precision satisfies

$$
 \max_{\text{rules}}\mathrm{precision}
 \sim \frac{\Gamma(1+\delta)}{L_*}(\log x)^{-\delta}.
 \tag{6}
$$

Accepting just the identity class attains the equivalent. This optimizes precision without a recall constraint. In a nonabelian example it deliberately omits most primes. If every prime must be accepted, add all the finitely many counts $N_C$ in (4) before taking the ratio.

## 4. A nonabelian test

Use the splitting field of $T^3-2$. The polynomial is Eisenstein at 2, and its discriminant $-108$ is not a square, so its transitive Galois group is $S_3$. Take $S=\{2,3\}$. Frobenius permutes the three roots by the $p$-power map on reduction. There is exactly one root modulo $p$ for $p\equiv2\bmod3$. For $p\equiv1\bmod3$ there are three or zero according as $2^{(p-1)/3}$ is or is not $1$ modulo $p$. These cases identify the conjugacy class. For instance, 31, 277 and 7,927 have three roots apiece. Thus $8{,}587=31\cdot277$ and the prime 7,927 give exactly the same identity signature in the level 20 window.

| Prime class | Condition for a squarefree product | Stabilizer | $\delta_C$ | $b_C$ | $A_C$ |
| --- | --- | --- | --- | --- | --- |
| Identity $E$ | All factors of type $E$ | Trivial | $1/6$ | 0 | 1 |
| Transpositions $T$ | Odd number of $T$ factors | $A_3$ | $1$ | 0 | 1 |
| Three-cycles $R$ | One $R$, the rest $E$ | Trivial | $1/6$ | 1 | $1/3$ |

For $T$, the quotient has order two. All allowed primes are central there, so $L_T=\prod_p(1-p^{-2})/((1+1/2)(1+1/3))=3/\pi^2$. Formula (5) predicts precision $\sim\pi^2/(3\log x)$. For $R$ the predicted precision is asymptotic to $6/\log\log x$ times the precision for $E$. That ratio can be misleading at small $x$. At level 50 the asymptotic factor is still above two, although observed precision for $R$ is below that for $E$. With the central Euler product truncated at the upper endpoint, the leading expressions for $E,T,R$ are about 0.795, 0.215 and 1.748. The observed fractions are 0.821, 0.212 and 0.618. The last leading expression even exceeds one. These asymptotic equivalents should never be used as calibrated finite probabilities.

The [script](../../scripts/check_frobenius_filters.py) forms the actual class products of small permutation groups, checks the growth lemma on products which reach the target, and performs a separate arithmetic experiment. It uses the same windows as `GalRep.win`, restricted to squarefree inputs coprime to 6. Each entry gives genuine primes divided by all inputs matching that class.

| Level | Integers | $E$ | $T$ | $R$ |
| --- | --- | --- | --- | --- |
| 10 | 201–330 | 5 / 5 | 11 / 20 | 4 / 6 |
| 15 | 1,531–2,523 | 25 / 25 | 63 / 153 | 40 / 54 |
| 30 | 105,678–174,232 | 986 / 1,121 | 2,907 / 10,420 | 1,879 / 2,818 |
| 50 | 4,430,062–7,303,936 | 30,669 / 37,333 | 92,388 / 436,790 | 61,508 / 99,490 |

The [transcript](frobenius-check.txt) also checks $S_3\times S_3$, where $(R,R)$ has $b_C=2$. Two noncentral steps really can occur. These finite counts test the implementation and illustrate slow convergence. They cannot verify the asymptotic formulas.

## 5. Scope

This proof holds a finite quotient fixed. A different result is needed if its degree or ramification grows with the window. The [moving-field argument](moving-fields.md) gives an upper bound in that setting conditional on a specific uniform estimate. A [list-dependent quadratic field](quadratic.md) serves another purpose. It measures errors by comparison with an independent sum over primes and never treats a Frobenius element at a composite as given by the shtuka construction.
