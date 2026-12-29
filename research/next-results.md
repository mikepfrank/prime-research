# Two continuations of the prime detection note

Private working draft, 28 December 2026. These are candidate proofs for independent review. The second note has yet to be written. No priority or peer review is claimed. The results use classical analysis, sampling and sieves. Nothing here gives a new count of twin primes.

## Conventions

Use the first paper's Lemma 2 with both signs and multiplicities of the nontrivial zeros $\rho=\beta+i\gamma$. All logarithms are natural. Set $\Lambda(m)=0$ for $m\le 0$.

$$
 K(t)=\frac{1}{2\pi}\int g(u)e^{-itu}\,du,\qquad
 R_g(n)=g(0)-\sum_{\rho} n^{\rho-1}g(\gamma/n).
$$

For a fixed smooth compactly supported profile, the lemma gives
$R_g(n)=\sum_j\Lambda(n+j)K(j)+O_g(n^{-1/4}\log^5 n)$.
The error constant matters below. The analytic statements use the actual $\beta$'s. A numerical list that gives ordinates alone suffices only where the real parts are also known or assumed.

## 1. A moving sieve and a single score for any fixed pattern

**Candidate theorem.** Fix a set $H$ of $k\ge1$ distinct integer shifts. For $X<n\le 2X$, put

$$
 L=\log X,\qquad 1\ll v=v(X)\le\sqrt L,\quad v\longrightarrow\infty,\qquad
 u=v^{1/(2(k+1))},\qquad y=X^{1/u},\qquad b=v/L.
$$

Discard $n$ if any $n+h$ has a prime divisor $\le y$. This side information is essential in this proof. Its prime cutoff grows as $X^{o(1)}$ and can still be very large.

Choose a real even nonnegative smooth bump supported strictly inside $[-1/2,1/2]$ with positive integral. Square the inverse Fourier transform divided by its value at zero. The resulting even Schwartz function $B$ satisfies $0\le B\le1$, $B(0)=1$, and its Fourier transform $g$ is smooth and supported in $[-1,1]$. Take $K_X(t)=B(bt)$, $g_X(s)=b^{-1}g(s/b)$. On survivors use the **one** inequality

$$
 \frac{R_{g_X}(n)}{\log n}> k-\frac12 .
$$

For all sufficiently large $X$ it accepts every true prime tuple. The number of other accepted integers is

$$
 O_H\!\left(\frac{X}{L^k\sqrt{v}}\right)
$$

with the bump fixed. The zero height used is at most $2Xv/L$, hence $O(Xv)$ zeros by the zero-counting formula. This is a count of distinct spectral inputs, not a bound on the cost of evaluating all the sums. For twins the score threshold is $1.5$. This result measures error against the conjectural scale $X/L^k$, even if there are very few or no true tuples.

### Argument

1. **Uniformity of the explicit formula.** Revisit the proof on page 4 of the paper with a fixed cutoff $\chi(x/n)$ and a fixed split at $4n$. The integral of $(1+|t|+t^2)|K_X(t)|$ is $O(b^{-3})$. Thus the error per low zero is $O(b^{-3}n^{\beta-2})$. With the same split at $\beta=3/4$ and Ingham's bound, their sum is $O(b^{-3}n^{-1/4}\log^5 n)=o(1)$. For the high zeros put $x=nw$ and integrate by parts in $w$ at fixed frequency $s$ in the support of $g_X$. The phase derivative $\gamma/w-ns$ stays $\gg|\gamma|$ in modulus and $\|g_X\|_1=\|g\|_1$. No derivative of the changing profile is needed. The cutoff tails are negligible by Schwartz decay with $1/b\le L$ and the trivial-zero integral is $O(n^{-3}/b)$. These give an additive $o(1)$, uniformly over the interval.

2. **True tuples.** All pass the sieve eventually. Each of the $k$ targets contributes $B(bh)\log(n+h)/\log n=1+o(1)$, and every term of the additive convolution is nonnegative. This proves the one-sided guarantee.

3. **A false positive needs extra mass.** Drop the $O_H(\sqrt X\,L^3)$ inputs having a proper prime power at one of the shifts in $H\cup[-L^2,L^2]$, using a union bound. For each fixed large $M$, the normalized contribution of $|j|>L^2$ is $O_M(L^{-M})$, by summing Schwartz decay against $\log(2+n+|j|)/\log n$. At an improper tuple the targets now contribute at most $k-1+o(1)$. Acceptance forces at least $0.4$ of normalized mass at the other shifts. Since $\log(n+j)/\log n\le 2$ there, the false positives apart from the discarded inputs are bounded by a constant times

$$
 \sum_{\substack{|j|\le L^2\\j\notin H}} B(bj)
 \#\{X<n\le2X:\ n+h\text{ is }y\text{-rough for each }h\in H\cup\{j\}\}.
$$

Here $y$-rough means having no prime divisor at most $y$. A contributing prime at $n+j$ is automatically larger than $y$.

4. **Uniform sieve bound.** For $J=H\cup\{j\}$ write $\nu_p(J)=|J\bmod p|$. A local obstruction makes the rough count zero for large $X$, since any obstructing prime is $\le k+1$. Otherwise use the upper fundamental lemma with dimension $k+1$, level $D=X^{1/3}$ and $s=\log D/\log y=u/3\to\infty$. The dimension bound follows from $\nu_p\le k+1$, Mertens and the finite small primes. CRT gives a total remainder at most $O(\sum_{d\le D}(k+1)^{\omega(d)})=X^{1/3+o(1)}$. For primes outside a fixed finite set depending on $H$, the local ratio to $(1-1/p)^{k+1}$ is $1+O_k(p^{-2})$ unless $j$ collides with a target modulo $p$. At a collision it is $\le 1+C_k/p$ after increasing the constant. Thus the count is

$$
 \ll_H \frac{X}{(\log y)^{k+1}}\prod_{h\in H}F(j-h)+X^{1/3+o(1)},\qquad
 F(t)=\prod_{p\mid |t|}(1+C_k/p)\quad(t\ne0).
$$

5. **Average the collision factors.** Expanding $F(t)^k$ into a sum over squarefree divisors gives nonnegative coefficients $\le C'_k{}^{\omega(d)}/d$. Summing over $1\le |t|\le T$ gives $O_k(T)$ by the convergent product $\prod_p(1+C'_k/p^2)$. Hölder on $|j|\le T$, excluding $H$, therefore gives $O_H(1+T)$ for the product sum. A central interval of length $O(1/b)$ followed by dyadic shells gives a weighted sum $\ll_H 1/b$. The main term becomes

$$
 \frac{X}{b(\log y)^{k+1}}
 =\frac{X u^{k+1}}{v L^k}
 =\frac{X}{L^k\sqrt v}.
$$

The summed remainder and the proper powers are negligible. This completes the proposed bound.

**What this leaves open.** For an admissible pattern, a main term for the number above threshold at the expected scale would also be a main term for prime tuples, by the bound just derived. Obtaining that distribution is the difficult step. The changing sieve, nonlinear decision, and exceptional set all differ from the fixed linear mean-square model in the first paper. A control experiment should measure the contribution of the sieve alone. With these parameters the fundamental lemma predicts roughly $\mathfrak S(H)e^{-k\gamma_{\rm E}}u^k X/L^k$ survivors for an admissible fixed pattern. The classifier would have to remove almost all of them.

## 2. Bandwidth and energy for the fixed-modulus model

Let $W$ be squarefree, $U$ the units modulo $W$, $d=|U|$, $\delta=d/W$, $c=A\delta$ for fixed $A>0$. The paper takes $X\to\infty$ for fixed $W$ and profiles before varying the modulus. Write

$$
 e_a=\sum_{j:\,a+j\in U\bmod W}|K_a(j)-\mathbf1_{j=0}|^2,\qquad
 G_a=\frac1{2\pi}\int |g_a|^2,\qquad
 \mathcal E=\operatorname{avg}_a e_a,\quad G=\operatorname{avg}_a G_a,\quad B_*=\delta G.
$$

Here $B_*$ denotes a budget or scaled energy and is unrelated to the bump in §1.

### 2.1 Exact regularized optimum

Set $A_m=(W^{-1/2}\exp(-2\pi i j a/W))_{0\le j<m,\ a\in U}$. Mix the two adjacent integers bracketing $Wc/\pi$ with weights giving that mean. Average the eigenvalues $\lambda$ of $A_m^*A_m$ **including zeros**, counting each of the $d$ eigenvalues equally within each case. With $\tau=t\delta>0$,

$$
 J_W(A,t)=\inf_g(\mathcal E+tB_*)=\mathbb E\frac{\tau}{\lambda+\tau},\quad
 \mathcal E_{\rm opt}=\mathbb E\frac{\tau^2}{(\lambda+\tau)^2},\quad
 G_{\rm opt}=\mathbb E\frac{\lambda}{(\lambda+\tau)^2}.
$$

Indeed (2) in the paper reduces the problem at each frequency to minimizing $(\|CA_m-I\|_F^2+\tau\|C\|_F^2)/d$ up to unitary phases. The minimizer is $(A_m^*A_m+\tau I)^{-1}A_m^*$. The energy change of variables is in Proposition 4. The formulas are for the relaxed $L^2$ minimizer and for limits of smooth approximants. Smooth attainment is a separate question.

Adding one frequency row adds a positive matrix of rank at most one to the Gram matrix. Eigenvalue interlacing, applied to $\tau/(\lambda+\tau)\in[0,1]$, bounds the drop by $1/d$. Mixing linearly gives, for $A'\ge A$,

$$
 0\le J_W(A,t)-J_W(A',t)\le (A'-A)/\pi .
$$

The file ridge-results.txt checks the formulas numerically. For example at $W=2310$, $t=0.02$, moving from critical width to $1.2$ times critical width changes the optimized leading error from $0.04924$ to $0.00321$. The unregularized inverse trace at critical width is about $4998.5$. The two quantities measure different things.

### 2.2 Proposed uniform approximation result

For every $A>0$ and $\epsilon>0$ there should exist smooth profiles **for each squarefree W** with

$$
 \mathcal E\le (1-A/\pi)_+ +\epsilon,\qquad B_*\le C(A,\epsilon)
$$

uniform in $W$. This allows a fixed loss. Proposition 5 in the original paper concerns exact interpolation.

It suffices to construct the profiles for $A>\pi$. For $A\le\pi$ choose $A'=\pi+\pi\epsilon/4$. At $A'$ obtain error at most $\epsilon/4$ and a uniform energy bound $C$. Choose $t>0$ with $tC\le\epsilon/4$. The preceding inequality and a smooth approximation within $\epsilon/4$ of the infimum give the desired error at $A$, with $B_*\le (1+\epsilon)/t$. The natural scale of the energy follows also from $|K_a(0)|^2\le cG_a/\pi$, hence $G\ge(\pi/c)(1-\sqrt{\mathcal E})^2$ when $\mathcal E\le1$.

### 2.3 Counting the other survivors from a typical residue

Take $H=\{0\}$ for the main claim, or $H=\{0,2\}$ for the extension below. Choose $a$ uniformly from $V=\{a\bmod W:a+H\subset U\}$. Form the two-sided point set
$\mathcal L_a=\{\delta j:j\in\mathbb Z\setminus H,\ a+j\in U\bmod W\}$.
All points, including repetitions of a residue after a full period, are counted. For each $\epsilon>0$, outside a fraction at most $\epsilon$ of $V$, both signed counting functions $N_\pm(T)=\#\{\lambda\in\mathcal L_a:0<\pm\lambda\le T\}$ satisfy, for every $T>0$,

$$
 \min_{\lambda\in\mathcal L_a}|\lambda|\ge r_\epsilon>0,\qquad
 |N_\pm(T)-T|\le D_\epsilon(1+T^{3/4}).
$$

The constants here and below may depend on the fixed pattern.

**Uniform factorial moments.** In either signed interval of $L$ consecutive integers next to zero, omit $H$. Let $N$ count the remaining shifts giving a unit. For $l=1,2$, the claim is
$\mathbb E(N)_l=\delta^l(L^l+O_\eta(L^{l-1+\eta}))$ for $L\ge1$ and every small $\eta>0$, where the subscript means falling factorial.

By CRT the conditional probability for an ordered tuple $\mathbf j$ of distinct added shifts is $\delta^l\prod_{p\mid W}f_p(\mathbf j)$ with

$$
 f_p(\mathbf j)=\frac{p-\nu_p(H\cup\{j_1,\dots,j_l\})}{(p-\nu_p(H))(1-1/p)^l}.
$$

Each $f_p$ has mean one over the entire residue box by first fixing an allowed $a$ and choosing each $j_i$ independently. For $p>|H|+2$, put $c_p=(1-l/(p-\nu_p(H)))/(1-1/p)^l=1+O(p^{-2})$ and write $f_p=c_p(1+u_p)$. For smaller primes use $c_p=1$ and $u_p=f_p-1$. Thus $|u_p|\le C/p$, and $u_p$ vanishes unless $p$ divides

$$
 D(\mathbf j)=\prod_{p\le |H|+2}p
 \prod_{i=1}^l\prod_{h\in H}(j_i-h)\prod_{i<s}(j_i-j_s).
$$

The constants $\prod_{p\mid W}c_p$ are bounded above and below uniformly.

Expand the product of $1+u_p$ into terms $u_q=\prod_{p\mid q}u_p$ over $q\mid W$. The complete sum of $|u_q|$ over a $q$-box is $\le C^{\omega(q)}q^{l-2}$ by counting the collision hyperplanes prime by prime, enlarging $C$ for the small primes. For $q\le L$, each residue vector is repeated $(L/q)^l+O((L/q)^{l-1})$ times. The summed error from the boundary is $O(\sum_{q\le L}C^{\omega(q)} L^{l-1}/q)=O_\eta(L^{l-1+\eta})$. Deleting the $O(L^{l-1})$ invalid tuples from these partial sums obeys the same bound by $|u_q|\le C^{\omega(q)}/q$.

For $q>L$ a valid tuple has $0<|D|\ll (1+L)^{O(1)}$. The tail per tuple is bounded by $L^{-1}\sum_{q\mid |D|,\ q\ {\rm squarefree}}C^{\omega(q)}\ll_\eta L^{-1+\eta}$, using the elementary divisor bound. The tail of complete averages is $\ll\sum_{q>L} C^{\omega(q)}/q^2\ll_\eta L^{-1+\eta}$. Restore the constant factors. The complete product mean is exactly one, proving the factorial moment estimate.

For $L=\lfloor T/\delta\rfloor$, expanding the square gives $\mathbb E|N_\pm(T)-T|^2\ll_\eta 1+T^{1+\eta}$. The first moment also gives probability $O(r)$ of a point within distance $r\le1$ on either side (if $L=0$ there are none). On each dyadic $[R,2R]$, $R\ge1$, use $O(R^{1/4})$ grid points with gaps $\le R^{3/4}$. Chebyshev and a union bound cost $O_\eta(D^{-2} R^{-1/4+\eta})$ for deviations above $DR^{3/4}$. Sum with $0<\eta<1/4$. Interpolate by monotonicity and control $T<1$ using $N_\pm(1)$. Choose $D$ large and $r$ small. This proves the good-residue statement.

### 2.4 Constructing a profile for a good residue

Let $P(z)=\lim_{T\to\infty}\prod_{\lambda\in\mathcal L_a,\ |\lambda|\le T}(1-z/\lambda)$ with symmetric truncation. The discrepancy bound makes the signed sum of reciprocals converge by partial summation. The reciprocal squares are summable, so the product converges locally uniformly and $P(0)=1$.

For $|\Im z|\ge1$ compare the log modulus with $\int_{-T}^T\log|1-z/t|\,dt$, whose limit is $\pi|\Im z|$ by integration or differentiation in the real and imaginary parts. Integrate the difference against the two counting discrepancies by parts. The boundary at infinity vanishes, and below $r_\epsilon$ the discrepancy has size $|t|$. The derivative of the log integrand is bounded in modulus by $|z|/(|t||t-z|)$. For $|t|<|z|/2$ integrate against $2/|t|$, and for $|t|>2|z|$ against $2|z|/t^2$. In the middle the integral of $1/|t-z|$ is $O(\log(2+|z|))$. Hence

$$
 \log |P(z)|\le\pi|\Im z|+O_\epsilon((1+|z|)^{3/4}\log(2+|z|)).
$$

For smaller imaginary parts compare to height one by monotonicity of each finite product in $|\Im z|$.

For $A>\pi$ choose $\eta_0>0$ with $S=\sum_{j\ge1}\eta_0j^{-8/7}<A-\pi$. Multiply $P$ by the product of $\operatorname{sinc}(\eta_0j^{-8/7}z)$ over all $j\ge1$, with $\operatorname{sinc}(w)=\sin(w)/w$, to obtain $J$. The product converges on compact sets. Each factor is at most $e^{|\Im w|}\min(1,1/|w|)$ in modulus. At least $\lfloor(\eta_0|z|/2)^{7/8}\rfloor$ factors gain $1/2$. The resulting decay dominates the discrepancy term, giving, for every $N$,

$$
 |J(z)|\le C_{N,A,\epsilon}(1+|z|)^{-N}e^{(\pi+S)|\Im z|}.
$$

Paley–Wiener gives a smooth profile for $K_a(t)=J(\delta t)$ supported strictly inside $[-A\delta,A\delta]$. For $H=\{0\}$ this kernel interpolates every required integer exactly, and $\delta G_a=\int |J(t)|^2dt$ is bounded uniformly by Plancherel. Use the zero profile for all other residues, contributing one unit of error per bad row. This completes the proposed upper bound.

### 2.5 Why a bounded scaled energy cannot drive the error to zero

Along squarefree $W$ with $\delta\to0$, the fraction $p_W$ of unit residues whose next unit lies within distance $r/\delta$ tends to $1-e^{-r}$ by Granville–Kurlberg, Theorem 1. For distinct local shifts, $N_l=p-l$ and $(1-1/p)^lp=p-l+O_l(1/p)$, giving the needed relative $O_l(p^{-2})$ estimate. The cyclic convention does not affect the limit.

For one such row apply the triangle inequality at zero and the next unit, then Cauchy–Schwarz on the derivative of the bandlimited function. This gives
$1\le\sqrt{2e_a}+r\sqrt{A^3\delta G_a/(3\pi)}$.
Taking the normalized Euclidean norm over those rows gives
$\sqrt{p_W}\le\sqrt{2\mathcal E}+r\sqrt{A^3B_* /(3\pi)}$.
If $B_*\le B_0$ is fixed, choose $r$ a sufficiently small multiple depending on $A$ of $1/(1+B_0)$. Then $\liminf\mathcal E\gg_A(1+B_0)^{-1}$. The order in $B_0$ need not be sharp. The limit fixes the budget first.

**Further lead for audit.** A cluster may give a stronger obstruction than a single neighbor. For fixed large $D$ and integer $m$ use intervals $I_j=m[e^{-Dj/m},e^{-D(j-1/2)/m}]$ for $j=1,\ldots,m$. Put $P_0=e^{-D(m+1)/2}$. The limiting probability of one point in each and no others in $(0,m]$ is at least $q=e^{-m}P_0(D/2)^m$ by joint exponential gaps. For the scaled function $K_a(z/\delta)$ interpolate at those $m$ points to estimate its value at zero. The absolute weights should be bounded by $\prod_{l\ge1}(1-e^{-Dl/(2m)})^{-2}\le e^{2\pi^2m/(3D)}$, by expanding the logarithm. The squared remainder should be bounded by $(A/\pi)e^D P_0^2(eA)^{2m}\delta G_a$, using the divided-difference integral and the bound on the $m$th derivative. This suggests that for $B_0\le [\pi/(4Ae^D)]P_0^{-1}(D/(2e^3 A^2))^m$ one gets $\liminf\mathcal E\ge q/[4(m+1)e^{4\pi^2m/(3D)}]$. Recheck all constants and orders of limits before using this possible power-law refinement.

### 2.6 Extension to the sum at a twin candidate

Condition on $H=\{0,2\}$ in §2.3. Neither target is now a prescribed zero. The bound in §2.4 is uniform for good rows, so Cauchy's formula gives $J(2\delta)=1+O_{A,\epsilon}(\delta)$ near zero. For sufficiently small $\delta$ replace $J(z)$ by

$$
 \left(1+z\,\frac{J(2\delta)^{-1}-1}{2\delta}\right)J(z).
$$

It equals one at both targets and still has the same type and uniform energy bound. On retained classes the score therefore gives $\Lambda(n)+\Lambda(n+2)+O_{W,g}(1)$ as $n\to\infty$. Other shifts reaching nonunits contribute at most $\max_{p\mid W}\log p$ per shift times an absolutely summable kernel. A threshold of $1.75\log n$ distinguishes twins there for sufficiently large $n$, since proper prime powers give at most half the normalized prime weight. For a fixed $W$ a classical upper sieve applied to $Wj+a,Wj+a+2$ bounds the count per surviving class by $\ll \mathfrak S(\{0,2\})X/(|V|\log^2 X)$ in the limit. The primes dividing $W$ remove the corresponding local factors $1-\nu_p/p$ and $|V|/W$ is exactly their product. Thus discarding an $\epsilon$ fraction of classes misses at most $O(\epsilon X/\log^2 X)$ twins in this iterated limit. Check the uniform upper-sieve constant explicitly before publication. No estimate here permits arbitrary simultaneous variation of $X$ and $W$.

## Reading for the next audit

- [First paper](../site/files/Prime-Detection-and-Spectral-Resolution.pdf), especially Lemma 2, Theorem 3, Propositions 4 and 5, and the last question on page 10.
- [Granville and Kurlberg, Poisson statistics via the Chinese remainder theorem](https://arxiv.org/pdf/math/0412135), Theorem 1 for consecutive spacings. The uniform conditional discrepancy calculation above is supplied separately.
- [Tao, Some sieve theory](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/), Corollary 19. Check the prime cutoff convention and dimension constant.
- [Green and Tao, Restriction theory of the Selberg sieve](https://www.numdam.org/item/JTNB_2006__18_1_147_0.pdf), especially the normalization of the upper bound for linear forms.
- [Tao, The Riemann zeta function and the prime number theorem](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/), Exercise 22, and [an explicit form of Ingham's estimate](https://arxiv.org/abs/2507.15184).

