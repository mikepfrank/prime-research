# How a false tuple can pass the moving sieve

Companion to [audit 01](audit-01.md), 29 December 2026. Candidate deductions. All limits below are unconditional given the cited classical theorems. They concern the unchanged score and strict threshold of §1 in [the draft](next-results.md).

## A. A bound for each number of missing targets

Let $L=\log X$, $v\to\infty$, **$v=o(L)$**, $b=v/L$, and **$y\ge1$ with $\log y=o(L)$**. Allow $y=1$ for no sieve. Put

$$
 V(y)=\prod_{p\le y}(1-1/p),\qquad
 F_r(X)=\#\{n\text{ accepted in }(X,2X]:\text{ exactly }r\text{ targets are composite}\}.
$$

For every fixed pattern $H$ of $k$ distinct integers and every $1\le r\le k$,

$$
 \boxed{ F_r(X)\ll_{H,B}\frac{X}{L^k}\left(\frac{V(y)}{b}\right)^r. } \tag{2}
$$

All true tuples pass eventually by (1) of the audit. When $y=X^{1/u}$ with $u\to\infty$ and $u=o(v)$, Mertens gives $V(y)/b\sim e^{-\gamma_{\rm E}}u/v$. Thus the total false count is $O_{H,B}(Xu/(L^kv))$. For the draft's $u$, the saving exponent is $1-1/(2(k+1))$. Alternatively one can take **$u=\sqrt v$** for every fixed $k$, retaining the draft's $v^{-1/2}$ saving with a lower sieve cutoff.

### Two counting facts

Let $P,R$ be disjoint sets of shifts in $[-L^2,L^2]$ with $a=|P|$, $d=|R|$ and $m=a+d\ge1$ fixed. Let $N(P,R)$ count $X<n\le2X$ with $n+h$ prime for $h\in P$ and $n+h$ free of prime factors through $y$ for $h\in R$. Then

$$
 N(P,R)\ll_m \frac{X}{L^a}V(y)^d
 \prod_{\{i,j\}\subset P\cup R} F(i-j)
 + X^{1/3}(1+L)^{m-1},\qquad
 F(t)=\prod_{\ell\mid |t|,\ \ell\ {\rm prime}}(1+m2^{m+1}/\ell).
 \tag{3}
$$

Indeed, in the proof of step 3 of the audit use $z=\lfloor X^{1/6}\rfloor+1/2$ and $D=X^{1/3}$. At primes $\ell\le y$ forbid the residues of $-(P\cup R)$, and at $y<\ell<z$ forbid just $-P$. This is one upper sieve with $s=2+o(1)$, sufficient for a constant bound. All required primes are larger than $z$ and eventually $y<z$. A full local obstruction gives count zero. Otherwise the dimension bound and CRT remainder are exactly as before. The comparison factors $(1-1/\ell)^m$ below $y$ and $(1-1/\ell)^a$ above it multiply to $V(y)^d\prod_{\ell<z}(1-1/\ell)^a$. Each collision costs at most the corresponding factor in $F$ for one pair. This proves (3) by [the fundamental lemma, condition (22) and Corollary 19](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) and [Mertens' theorem](https://terrytao.wordpress.com/2014/11/23/254a-notes-1-elementary-multiplicative-number-theory/).

For $r$ distinct moving shifts $j_i\notin H$, the product of pair factors in (3) for $H\cup\{j_1,\ldots,j_r\}$, summed with weights $\prod_i B(bj_i)$, is $O_{H,r,B}(b^{-r})$. In a box $\max_i |j_i|\le T$, $T\ge1$, absorb fixed pairs. For any remaining pair difference each nonzero value has $O_r(T^{r-1})$ representations and size $O_H(T)$. The moment bound of step 4 of the audit, with exponent the number of remaining pairs, and Hölder give total $O_{H,r}(T^r)$. On outer dyadic shells the **largest** coordinate alone supplies $O_{N,B}((bT)^{-N})$ with $N>r$. The same $O(T^r)$ box estimate works for an unweighted count. These arguments also apply to any fixed subset of the fixed shifts.

### Proof of (2)

Fix which $r$ targets are missing. Exclude the proper-power windows of step 2 of the audit. Put $J=\lfloor L^2\rfloor$ and
$w_j=B(bj)\mathbf1_{n+j\ {\rm prime}}$ for $|j|\le J$, $j\notin H$. At a false acceptance $S=\sum_j w_j\ge r-1/2-o(1)$ since the other $k-r$ targets can each supply at most $1+o(1)$.

The essential gain comes from **distinct** primes. Each $w_j\le1$. After choosing $i<r$ distinct indices the remaining weight is at least $S-i$. Hence the ordered sum

$$
 \sum_{j_1,\ldots,j_r\ {\rm distinct}}\prod_i w_{j_i}
 \ \ge\ \prod_{i=0}^{r-1}(S-i)\ \ge\ (1/3)^r
$$

for large $X$. Charge each false acceptance to this sum times $3^r$. There are now exactly $k$ required prime shifts in the upper bound, namely the $k-r$ true targets and $r$ replacements. The $r$ missing targets need only survive the sieve. Apply (3) with $(a,d)=(k,r)$, sum using the weighted estimate and allow the $\binom{k}{r}$ choices of missing set. The total remainder is
$O_{H,B}(\sqrt X L^3+X^{1/3}(1+L)^{k+3r-1})$.
It is negligible even compared with $X/L^{k+r}$, and $V(y)/b\gg 1/L$. This proves (2).

## B. The leading constant for one target

Take $H=\{0\}$ and the same range of $(v,y)$ as in A. Define $E_t=\{s\in\mathbb R:B(s)>t\}$ and let $|E_t|$ denote length. Then

$$
 \boxed{F_1(X)\sim |E_{1/2}|\,\frac{X V(y)}{v}.} \tag{4}
$$

In fact the accepted composites and the surviving composites having some prime $n+j$ with $j\ne0$ and $bj\in E_{1/2}$ differ on $o(XV(y)/v)$ inputs. In particular **$V(y)=o(b)$ is necessary and sufficient** for $o(X/L)$ false positives here. Without a sieve the main term is $|E_{1/2}|X/v$. This necessity concerns the stated positive kernel and fixed threshold.

### Count one neighboring prime

For $0<|j|\le L^2$ let $M_j$ count $y$-rough centers $n$ with $n+j$ prime. Uniformly in these shifts,

$$
 M_j=(1+o(1))\frac{X}{L} V(y) C_y(j),\qquad
 C_y(j)=\prod_{p\le y}\frac{1-\mathbf1_{p\nmid j}/(p-1)}{1-1/p}. \tag{5}
$$

If $2\le y$ and $j$ is odd, both sides vanish exactly. Otherwise sieve **the primes** $q=n+j$ in $(X+j,2X+j]$ with weight $\log q$. For $p\mid j$, the forbidden class $q\equiv j\bmod p$ is impossible for these primes. For $p\nmid j$ its density is $1/(p-1)$ among reduced classes. This gives dimension one with a uniform gap from 1 after handling parity.

For squarefree $d\le X^{1/3}$ coprime to $j$, the distribution error in the class $j\bmod d$ has total absolute sum $O_A(X/L^A)$ for every fixed $A$. To see this, use [Bombieri–Vinogradov, Theorem 17, (31)](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/) at both shifted endpoints. Its maximum over reduced classes handles either sign of $j$. Dropping proper powers costs at most $O(X^{1/3}\sqrt X L^2)$ in total, and all primes in this interval are coprime to $d$. The reference mass is therefore $\sum_{X+j<q\le2X+j,\ q\ {\rm prime}}\log q$ divided by $\varphi(d)$. That numerator is $(1+o(1))X$ uniformly by the prime number theorem. For $(d,j)>1$ the condition is impossible and the model mass is zero.

Use the two-sided fundamental lemma at $z=\lfloor y\rfloor+1/2$, with $s\to\infty$ if $y\ge2$. For $y<2$ just use the prime number theorem. Off the parity obstruction $C_y(j)$ is bounded below by the positive product $\prod_{p>2}(1-1/(p-1)^2)$, and $V(y)\gg1/L$, so the remainder is relatively negligible. Dividing the weighted count by $L$ incurs relative error $O(1/L)$. This proves (5).

### Average the local factors

For each fixed bounded finite union of intervals $E$ and $T\to\infty$,

$$
 \sum_{j\ne0,\ j/T\in E} C_y(j)=T|E|+o_E(T)
$$

uniformly in $y\ge1$. For $y<2$ this is immediate. Otherwise write

$$
 C_y(j)=2\mathbf1_{2\mid j}
 \prod_{2<p\le y}\left(1-\frac1{(p-1)^2}\right)
 \prod_{2<p\le y,\ p\mid j}\left(1+\frac1{p-2}\right).
$$

Expand the last product over odd squarefree $d$ supported on these primes with coefficients $a_d=\prod_{p\mid d}1/(p-2)$. For fixed $d$, the count of nonzero multiples of $2d$ is $T|E|/(2d)+O_E(1)$ and is always $O_E(T/d)$. The series $\sum a_d/d$ over **all** odd squarefree $d$ converges. Truncating first at fixed $d\le D_0$ therefore gives uniform convergence, and the factors $1+1/(p(p-2))$ cancel the prefactor product exactly.

### Turn multiplicities into decisions

For $0<t<1$, $E_t$ is bounded by rapid decay and has finite boundary because $B$ is real analytic and nonconstant. Let $U_t$ be the set of surviving composite centers having at least one prime neighbor with $bj\in E_t$, $j\ne0$. Sum (5) with $T=1/b\to\infty$. Its shifts satisfy $|j|\ll_{B,t}T$ with $T\le L$, hence lie in the window eventually. Removing prime centers costs $O_{B,t}(XT/L^2)$ by (3) with two prime shifts and the box estimate. A center hit $h\ge1$ times has excess $h-1\le\binom h2$. Repeated hits therefore cost $O_{B,t}(XV(y)T^2/L^2)$ by (3) with two prime shifts and one rough center. In each case the summed CRT remainder is absorbed by the displayed bound. Relative to $Q=XV(y)T/L=XV(y)/v$, these costs are $O_{B,t}(1/(LV(y)))=o(1)$ and $O_{B,t}(1/v)=o(1)$ respectively. Thus $|U_t|=(|E_t|+o(1))Q$.

Fix $0<\epsilon<1/4$. Every member of $U_{1/2+\epsilon}$ is accepted eventually by (1) and positivity. Conversely, outside $U_{1/2-\epsilon}$, apart from the negligible proper-power windows, an accepted composite has $S\ge1/2-o(1)$ and $\max w_j\le1/2-\epsilon$. Then

$$
 \sum_{i\ne j} w_i w_j\ge S(S-\max w_j)\gg\epsilon.
$$

The weighted two-neighbor bound from (3) gives only $O_{B,\epsilon}(Q/v)$ such exceptions. The symmetric difference with $U_{1/2}$ is therefore bounded on the scale $Q$ by $|E_{1/2-\epsilon}|-|E_{1/2+\epsilon}|+o_\epsilon(1)$. Let $X\to\infty$ first and then $\epsilon\downarrow0$. The level set has measure zero, proving (4) since $|E_{1/2}|>0$.

For the [numerical bump](../scripts/moving_sieve.py), $|E_{1/2}|\approx8.32489815$. Indeed the cosine transform of $q$ decreases strictly on $(0,\pi/0.49)$. Beyond this interval its modulus is at most $2q(0)/|t|<1/\sqrt2$ by integration by parts. For the last inequality the unnormalized bump has integral at least $(0.49/2)(e^{-16/15}+e^{-4/3}+e^{-16/7})$ by lower sums on both half-intervals. The script solves for the first crossing. At the tested $v$ the ratio $|E_{1/2}|/v$ can exceed one, another indication that the leading term is far from a finite-sample prediction.

For $k\ge2$ this proof gives an upper bound. The analogous leading term would involve multiple simultaneous prime shifts. The use of Bombieri–Vinogradov in (5) controls one such shift.
