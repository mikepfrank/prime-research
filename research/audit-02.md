# Second audit · Approximate recovery at bounded energy

Working note, 29 December 2026. This checks §§2.1–2.6 of [the draft](next-results.md) in the model of [the original paper](../source/proof.tex). The initial mean-square limit still takes $X\to\infty$ at fixed modulus. These are proposed proofs, with no priority or formal verification claim.

**Verdict.** The approximation theorem survives. The near-neighbor lower bound and the suggested cluster argument also work, with the budget fixed before taking the sparse limit. The twin-class argument works with a uniform sieve constant and extends to arbitrary fixed admissible constellations. The main qualifications concern infima, conditioning on *distinct integers* and the order of limits.

Two further results give the question more structure.

1. [The limiting spectral law](spectral-limit.md) identifies the sparse arithmetic matrices with the uniform random Vandermonde model in the limit. This specifies the entire optimal regularization curve at any fixed positive penalty.
2. [Critical energy](critical-energy.md) gives a matching order at the critical width. To reach small error $\epsilon$ uniformly, the logarithm of the necessary scaled budget is of order $1/\epsilon$. The constant in the exponent remains undetermined.

## 1. Normalize the finite problem first

Let $d=\varphi(W)$, $\delta=d/W$, $U=(\mathbb Z/W\mathbb Z)^\times$, $\alpha=A/\pi$, $c=A\delta$. Use $U=\{0\}$ when $W=1$. Retain the definitions of $\mathcal E$, $G_a$ and $B_*=\delta\,\mathrm{avg}_a G_a$ in §2. Mix $m=\lfloor\alpha d\rfloor$ and $m+1$ to have mean $\alpha d$, using a single integer if the mean is integral. Define

$$
 V_{ja}=d^{-1/2}e^{-2\pi ija/W},\qquad 0\le j<m,\quad a\in U,\qquad Q_m=V^*V .
$$

Write $\mu_{W,\alpha}$ for the mixed empirical law of **all $d$ eigenvalues** $x$ of $Q_m$, zeros included. These are $\lambda/\delta$ in the draft. Put $J_W(A,t)=\inf(\mathcal E+tB_*)$. Then

$$
 J_W=\int\frac{t}{x+t}\,d\mu_{W,\alpha},\quad
 \mathcal E_t=\int\frac{t^2}{(x+t)^2}\,d\mu_{W,\alpha},\quad
 B_t=\int\frac{x}{(x+t)^2}\,d\mu_{W,\alpha}. \tag{1}
$$

Indeed, for a frequency $s\in[-\pi,\pi)$ in (2) of the original paper, the active indices are consecutive. Removing the initial index and $s$ by column phases leaves $V$. The left factor before absorbing phases has entries $\sqrt d\,g_a(v_\ell)e^{iav_\ell}/W$. Its squared Frobenius norm divided by $d$, averaged in $ds/(2\pi)$, is $B_*$ because $ds=W\,dv_\ell$. The identity target can be preserved by the corresponding row phases. Thus minimize $(\|CV-I\|_F^2+t\|C\|_F^2)/d$. The solution $(V^*V+tI)^{-1}V^*$ gives (1), also for $m=0$. Adjacent counts occur with exactly the mixing weights above. Cell boundaries have measure zero. Smooth compactly supported profiles are dense in the relaxed problem at fixed $W,A$, so (1) gives limiting values even if the optimizer has jumps. Taking real parts of kernels cannot increase either cost.

Adding a row adds a positive rank-one matrix. Interlacing gives a decrease in $J_W$ between zero and $1/d$. The interpolation in $m$ is linear, hence $J_W$ is decreasing and $1$-Lipschitz in $\alpha$. At $t=0$ the infimal error is $(1-\alpha)_+$ by consecutive Vandermonde rank. In particular, if one obtains error $\epsilon/4$ with budget $C$ at $\alpha'=1+\epsilon/4$, then $tC\le\epsilon/4$ and smooth approximation to within $\epsilon/4$ imply error at most $(1-\alpha)_++\epsilon$ at every $\alpha\le1$, with budget at most $(1+\epsilon)/t$. This verifies §2.2. Cauchy–Schwarz at the central sample gives $B_*\ge (1-\sqrt{\mathcal E})^2/\alpha$ for $\mathcal E\le1$.

### Exact independent checks

The [new script](../scripts/check_energy.py) forms $VV^*$ by the integer Ramanujan sums $c_W(j)=\prod_{p\mid W}(p\mathbf1_{p\mid j}-1)$ divided by $d$. For squarefree $W$ this product follows immediately by CRT. For $S=(VV^*+tI)^{-1}$ and $D=S VV^*$ one has $J=1-\mathrm{tr}(D)/d$, $\mathcal E=1-(2\mathrm{tr}(D)-\|D\|_F^2)/d$ and $B_*=\mathrm{tr}(DS)/d$. All 18 [original rows](ridge-results.txt) agree to their printed precision. Direct complex least squares at shifted frequency indices through $W=210$ agreed within $1.7\times10^{-14}$ on this machine. [Full results](energy-check.txt) reproduce with `python -B scripts/check_energy.py`.

There is also an **exact trace identity**. Let $P_{j,\ell}$ be the coefficient of $z^\ell$ in $z^j\bmod\Phi_W(z)$ for $0\le j<W$, $0\le\ell<d$. If $F$ is the unnormalized square evaluation matrix on the primitive roots with rows of degrees $0,\ldots,d-1$, then $PF$ consists of orthogonal columns of squared norm $W$. Therefore $P^*P=W(FF^*)^{-1}$ and

$$
 L_W=\frac{\|P\|_F^2}{d}.
$$

The script generates the remainders by multiplying by $z$ and reducing once. It checks integer overflow bounds at every step. It gives $L_{210}=145/3$, $L_{2310}=9997/2$ and $L_{30030}=22033315123/360$. The latter uses $d=5760$. A few extremely small eigenvalues can dominate this statistic.

## 2. The conditional counting lemma

Assume $H$ is fixed, contains zero and is admissible at all primes dividing $W$. Choose $a$ uniformly among residues for which every $a+h$ is a unit. The following works also for $H=\varnothing$ with unrestricted $a$. For every *fixed* $\ell\ge1$ and intervals $I_i$ of integers inside $[-CL,CL]$, $L\ge1$, the expected number of ordered distinct shifts $j_i\in I_i\setminus H$ with all $a+j_i$ units is

$$
 \delta^\ell\left(\prod_i |I_i|+O_{C,H,\ell,\eta}(L^{\ell-1+\eta})\right). \tag{2}
$$

Here $|I_i|$ counts integers. In particular no condition excludes nonzero multiples of $W$ or differences equal to such multiples.

**Proof.** Use the CRT factors $f_p$ in §2.3. Their complete-box means are one by conditioning on $a$ first, even when random added residues coincide. Put $m=|H|+\ell$. For $p>m$ let $c_p=(1-\ell/(p-\nu_p(H)))/(1-1/p)^\ell=1+O_m(p^{-2})$. Else put $c_p=1$. All $c_p$ are positive. Write $u_p=f_p/c_p-1$. Then $|u_p|\ll_m 1/p$, and for large primes the support consists only of collisions involving an added shift. For squarefree $q\mid W$, $u_q=\prod_{p\mid q}u_p$ has sup norm $\le C_m^{\omega(q)}/q$ and complete absolute sum $\le C_m^{\omega(q)}q^{\ell-2}$. This uses $O_m(p^{\ell-1})$ collision tuples per large prime and a larger constant at small primes.

Expand $\prod(1+u_p)$. For $q\le L$ multiply the complete absolute sum by $O((L/q)^{\ell-1})$ for the rectangle boundary. The total error is $O_\eta(L^{\ell-1+\eta})$. Removing $O_{C,H,\ell}(L^{\ell-1})$ invalid tuples costs the same by the sup norm. On any valid tuple every contributing $q$ divides the nonzero integer

$$
 \left(\prod_{p\le m}p\right)\prod_{i=1}^\ell\prod_{h\in H}(j_i-h)
 \prod_{1\le i<s\le\ell}(j_i-j_s),
$$

where the middle product ranges over all added indices $1\le i\le\ell$ and $h\in H$. Its magnitude is polynomial in $1+L$. The squarefree divisor sum with weights $C_m^{\omega(q)}$ is $O_\eta(L^\eta)$ by the elementary divisor bound with an exponent chosen for this degree. Thus the tail $q>L$ costs $O_\eta(L^{-1+\eta})$ per tuple. The tail of complete means is bounded by $\sum_{q>L}C_m^{\omega(q)}/q^2\ll_\eta L^{-1+\eta}$. Restore $\prod c_p$ and the complete mean to obtain (2). This argument includes a product over an empty set.

**Two consequences.** First, on either side of zero, with $L=\lfloor T/\delta\rfloor$, the first two factorial moments give $\mathbb E|N_\pm(T)-T|^2\ll_\eta1+T^{1+\eta}$ and the chance of a nontarget within scaled radius $r\le1$ is $O_H(r)$. The case $L=0$ is immediate. A grid of $O(R^{1/4})$ points with gaps at most $R^{3/4}$ on $[R,2R]$ costs $O(D^{-2}R^{-1/4+\eta})$ in exceptional probability. Sum over dyadic $R\ge1$ with $\eta<1/4$, interpolate by monotonicity and use $N_\pm(1)$ below one. This proves the *simultaneous* good-row estimates.

Second, as $\delta\to0$, (2) with $L\asymp1/\delta$ gives all mixed factorial moments of the counts on fixed disjoint bounded scaled intervals. The errors are $O(\delta^{1-\eta})$. These are the moments of independent Poisson variables with the respective lengths as means. Tightness follows from the first moment, uniform integrability of each fixed moment from the next higher moments, and the joint Poisson law is moment determinate by its exponential moments. Hence local counts converge jointly, also under the fixed-pattern conditioning. This gives the spacing input directly. Compare [Granville–Kurlberg, Theorem 1 and Remark 1](https://arxiv.org/pdf/math/0412135#page=3), which explicitly covers reduced residues.

## 3. Interpolation on a good row

Fix $\epsilon>0$. On the good rows write $r,D$ for the bounds just obtained and $\mathcal L$ for the scaled nontarget points. Partial summation gives convergence of $\sum_{\lambda\in\mathcal L}1/\lambda$ under symmetric truncation, since $N_+(T)-N_-(T)=O_D(1+T^{3/4})$. The reciprocal squares sum absolutely. Thus $P(z)=\prod_{\lambda\in\mathcal L}(1-z/\lambda)$ converges locally uniformly in that order, with $P(0)=1$.

For $|\Im z|\ge1$, the reference integral of $\log|1-z/x|$ over $[-T,T]$ tends to $\pi|\Im z|$. For example, the real-part derivative is a logarithmic endpoint difference tending locally uniformly to zero, and at $z=iy$ integration of $\frac12\log(1+y^2/x^2)$ gives the stated value. In the discrepancy integral integrate by parts on each half-axis. The boundary at infinity is $O_z(T^{-1/4})$, and at zero the discrepancy is of size $|x|$ up to $r$. For $R=|z|$ the derivative is bounded by $R/(|x||x-z|)$. The regions $|x|<R/2$, $R/2\le|x|\le2R$, $|x|>2R$ contribute respectively $O_{r,D}(1+R^{3/4})$, $O_D((1+R^{3/4})\log(2+R))$ and $O_D(1+R^{3/4})$. The middle estimate uses $|\Im z|\ge1$. Compare termwise with height one for smaller imaginary parts. This verifies the uniform log upper bound in §2.4.

With $\sum_j a_j=S<A-\pi$, $a_j=\eta_0 j^{-8/7}>0$, set $J=P\prod_j\operatorname{sinc}(a_j z)$. The estimate $|\operatorname{sinc} w|\le e^{|\Im w|}\min(1,1/|w|)$ follows from the integral representation and the sine formula. The first $\lfloor(\eta_0 |z|/2)^{7/8}\rfloor$ factors each gain $1/2$. The resulting bound

$$
 |J(z)|\le C_{N,A,H,\epsilon}(1+|z|)^{-N}e^{(\pi+S)|\Im z|}
$$

holds for every $N$. Uniform real-axis decay makes the Fourier transform smooth. Translating its integration contour up for positive frequencies and down for negative ones gives support inside $[-\pi-S,\pi+S]$. With $K_a(t)=J(\delta t)$ Plancherel gives $\delta G_a=\|J\|_2^2$. For $H=\{0\}$ discard bad rows by setting their profiles to zero, losing at most $\epsilon$ in mean error. This proves the draft's approximation result together with §1 above.

[Olevskii–Ulanovskii, §1.1 and Theorem 1](https://www.mathnet.ru/links/d55442fd7a3b16b0d364b22163286d6e/aa1168.pdf#page=2) review the separated-set interpolation theorem and give a related lower bound for uniformly approximating each delta function. Here minimum separation in scaled units may approach zero and the objective averages over rows. The good-row construction also forces zeros at *all* nontarget points including those belonging to bad rows.

## 4. Lower bounds and the quantifiers in the cluster argument

For $f_a(x)=K_a(x/\delta)$ write $b_a=\delta G_a=\|f_a\|_2^2$. Its bandwidth is $A$. Cauchy–Schwarz gives $\sup|f_a^{(m)}|\le A^m\sqrt{A b_a/(\pi(2m+1))}$. If the next point is within $r$, the value difference gives $1\le\sqrt{2e_a}+r\sqrt{A^3b_a/(3\pi)}$. Taking normalized Euclidean norms on those rows gives the stated inequality in §2.5. Their fraction tends to $1-e^{-r}$ by (2). Choosing $r=c_A/(1+B_0)$ for small $c_A$ proves the draft's lower bound at fixed budget $B_0$.

For the stronger version, fix $D>0$ and $m\ge1$ **before** $\delta\to0$. In the intervals $I_j$ of §2.5 the probability in the limit of exactly one point each and no others in $(0,m]$ is $e^{-m}\prod|I_j|$. Since $e^x-1\ge x$, this is at least $q=e^{-m}P_0(D/2)^m$, $P_0=e^{-D(m+1)/2}$. For interpolation nodes $x_j$ in the respective intervals, the ratio of the smaller to the larger of two nodes is at most $e^{-D|j-l|/(2m)}$. Each Lagrange weight at 0 is bounded by

$$
 \prod_{s\ge1}(1-e^{-Ds/(2m)})^{-2}
 \le e^{2\pi^2m/(3D)}.
$$

Indeed the log is $2\sum_{h\ge1}1/(h(e^{Dh/(2m)}-1))\le (4m/D)\sum h^{-2}$. Interpolate $\Re f_a$ to use the ordinary real remainder. The product of nodes is at most $m^m e^{D/2}P_0$. Using $m!\ge(m/e)^m$, the derivative bound, and Cauchy–Schwarz for the $m+1$ sample errors, gives

$$
 1\le\sqrt{(m+1)e^{4\pi^2m/(3D)}e_a}
       + \sqrt{(A/\pi)e^D P_0^2(eA)^{2m} b_a}.
$$

Taking norms on these rows proves exactly the proposed bound

$$
 \liminf_{\delta\to0}\mathcal E\ge
 \frac{q}{4(m+1)e^{4\pi^2m/(3D)}}
 \quad\text{if}\quad
 B_*\le B_0\le\frac{\pi}{4Ae^D}P_0^{-1}
 \left(\frac{D}{2e^3 A^2}\right)^m.
$$

In particular put $a=D/2+\log(2e/D)+4\pi^2/(3D)$ and $b=D/2+\log(D/(2e^3 A^2))$. For $D$ sufficiently large depending on $A$, $0<a<b$. Choose the least $m\ge1$ satisfying the budget condition. It is $(\log B_0)/b+O_A(1)$ for large $B_0$ with $D=D(A)$ fixed. The lower bound is $\gg_A B_0^{-a/b}/\log(2+B_0)$ for $B_0\ge1$. This improves the neighbor exponent. The separate [critical estimate](critical-energy.md) is stronger at $A=\pi$.

## 5. Fixed constellations, including twins

For any fixed admissible $H\ni0$, the good-row construction omits precisely the target zeros. To set all target values to 1, take the degree $<k=|H|$ interpolation polynomial of $1/J$ at $\delta h$, $h\in H$, and multiply $J$ by it. The uniform bound and $J(0)=1$ give a fixed disk free of zeros for all these $J$ by Cauchy's estimate. For small $\delta$ the nodes lie in the half-disk. The divided differences of $1/J$ are bounded independently of their separation by the Cauchy integral over the disk boundary with denominator $\prod(z-\delta h)$ for the selected nodes. Thus Newton coefficients and polynomial coefficients stay bounded. This includes the two-node formula of §2.6.

At fixed $W$ sufficiently sparse, the nonunit contributions are from powers of primes dividing $W$ and sum absolutely to $O_{W,g}(1)$. On retained classes the inequality $R(n)>(k-1/4)\log n$ eventually detects the entire tuple exactly. A composite target contributes at most $(1/2+o(1))\log n$. The sieve bound on a single allowed class is

$$
 \limsup_{X\to\infty}\frac{\log^k X}{X}
 \#\{X<n\le2X:n\equiv a\bmod W,\ n+H\text{ prime}\}
 \ \le\ \frac{C_k\mathfrak S(H)}{|V|}.
$$

To see uniformity put $Z=X/W$ and sieve the interval of $j$ for $n=Wj+a$ at $z=\lfloor Z^{1/6}\rfloor+1/2$, $D=Z^{1/3}$. The forbidden counts are zero for $p\mid W$ and $\nu_p(H)$ otherwise. The same [dimension and remainder bounds as in audit 01](audit-01.md) have constants depending only on $k$. Restoring the omitted factors costs at most $\prod_{p\mid W}(1-\nu_p(H)/p)^{-1}=W/|V|$. The unmodified product is asymptotic to $\mathfrak S(H)e^{-k\gamma_{\rm E}}/\log^k z$ and $\log z\sim(\log X)/6$ for fixed $W$. Multiplication by $Z$ gives the claim. Hence discarding $\epsilon |V|$ classes loses $O_H(\epsilon X/\log^k X)$ tuples in this order of limits. The argument also works uniformly for $W\le X^{1-\eta}$ with a constant depending on $\eta>0$ in the sieve bound. The spectral approximation needs its own uniformity analysis when $W$ varies.
