# The least positive eigenvalue of a random Fourier matrix

**Proposed finite-size results · 29 December 2026.** These concern independent uniform phases. The [primorial matrices](primorial-energy.md) can have a different extreme scale even when their weak spectral limit agrees. Nothing in this note transfers an extreme-value statement through weak convergence alone.

Let $V_{ji}=n^{-1/2}e^{-2\pi i j U_i}$ for $0\le j<m$ and independent uniform $U_i$ on $[0,1)$. Write $\lambda_+$ for the smallest **positive** eigenvalue of $V^*V$, and
$$
 B_{m,n}=\frac1n\sum_{\lambda>0}\lambda^{-1}
$$
for the scaled budget at its finite rank floor. We consider two distinct regimes.

* If $m=n$, then both $\log(1/\lambda_+)/\sqrt n$ and $\log B_{n,n}/\sqrt n$ converge in distribution to
  $$
      2\pi\left(\max_{[0,1]}\mathcal B-\min_{[0,1]}\mathcal B\right)
      \tag{1}
  $$
  for a standard Brownian bridge $\mathcal B$. This proof is independent of the spectral-tail notes.
* If $m/n\to\alpha\ne1$ with $0<\alpha<\infty$, put $p=|z_\alpha|$ for the [proposed spectral exponent](spectral-tails.md). Then in probability,
  $$
      \frac{\log(1/\lambda_+)}{\log n}\to\frac1p,\qquad
      \frac{\log B_{m,n}}{\log n}\to(1/p-1)_+ .
      \tag{2}
  $$
  If $p>1$ the budget itself converges in probability to the finite limiting positive inverse moment. These results use the local estimates from both sides of the proposed tail proof.

In particular (1) addresses the **square** case. It makes no assertion about the transition when $m-n$ grows sublinearly. In (2) all statements about orders are in probability. They would not justify averaging an unbounded inverse over random configurations.

## 1. Square case

[Tucci and Whiting, §5, especially Theorem 7](https://arxiv.org/pdf/1202.3184#page=25) relate bounds on the smallest eigenvalue to random polynomial maxima and Brownian bridges. Our argument keeps the variation at the sample points as well, and uses a common truncation to control both extrema. We give the proof without an assertion of novelty.

### 1.1. A deterministic inequality

For $z_i=e^{2\pi i U_i}$ distinct, let $P(z)=\prod_i(z-z_i)$, $H=\max_{|z|=1}|P(z)|$ and $D=\min_i|P'(z_i)|$. Then
$$
 \frac{H^2}{4D^2}\le\lambda_+^{-1}\le n^4\frac{H^2}{D^2}.
 \tag{3}
$$
The cardinal polynomials $P(z)/((z-z_i)P'(z_i))$ give the rows or columns of the inverse up to transposition, conjugation and a factor $\sqrt n$. For the index realizing $D$ the circle supremum is at least $H/(2D)$ by evaluation at a maximizing point. The coefficient norm is at least this supremum divided by $\sqrt n$. For every index the coefficient norm of $P(z)/(z-z_i)$ is at most $n\|P\|_2\le nH$ by the partial-sum formula in [the arithmetic proof](primorial-energy.md). Sum the squared inverse row norms for the upper bound. Also $1/(n\lambda_+)\le B_{n,n}\le1/\lambda_+$.

### 1.2. The log field

Use the one-periodic functions
$$
 f(t)=\log|2\sin\pi t|,\qquad f_n(t)=\max(f(t),-\log n),\qquad
 X_n(x)=\frac1{\sqrt n}\sum_{i=1}^n(f_n(x-U_i)-\bar f_n),
$$
where the bar denotes the period average. Here $\bar f=0$, $\bar f_n=O(1/n)$, and $f_n\to f$ in $L^2$ by the integrable log singularity. For any fixed finite set of arguments the difference of the centered normalized sums with $f_n$ and with $f$ tends to zero in mean square. The ordinary independent-sum central limit theorem gives a Gaussian limit. The Fourier expansion of $f$ in $L^2$ has cosine coefficients $-1/k$ for $k\ge1$, by taking radial limits of $\log(1-z)$. The covariance at displacement $0\le t\le1$ is therefore
$$
 \tfrac12\sum_{k\ge1}\frac{\cos(2\pi kt)}{k^2}
 =\frac{\pi^2}2(t^2-t+1/6).
$$
This also follows by computing the Fourier coefficients of the quadratic. It equals the covariance of $\pi(\mathcal B(x)-\int_0^1\mathcal B)$ by integrating $\min(x,y)-xy$.

Here is a tightness check that keeps the shrinking truncation. For $0<h\le1/2$ and $j=2,4$ we have
$$
 \int_0^1|f_n(x+h)-f_n(x)|^j dx
 \ll_j \min(h,n^{j-1}h^j).
$$
For the first bound the truncation is a contraction. For small $h$ on a $2h$ neighborhood of the singularities of the two terms rescale $x$ by $h$. The difference of logs reduces to $\log|t+1|-\log|t|$ up to a bounded term on a bounded interval, with integrable $j$th power. Outside use $O(h/\|x\|_{\mathbb R/\mathbb Z})$ and integrate. Larger $h$ only needs the fixed $L^j$ bound. For the second bound use the $j$th power integral of the derivative, $O_j(n^{j-1})$, and Jensen on the segment. Independence and the centered fourth moment expansion now yield
$$
 \mathbb E|X_n(x+h)-X_n(x)|^4
 \ll h^2+\frac1n\min(h,n^3h^4)\ll h^2 .
$$
For example, on the dyadic grid of mesh $2^{-k}$ the probability of any adjacent increment exceeding $2^{-k/8}$ is $O(2^{-k/2})$ by a union bound. Sum over finer levels and chain adjacent grid points to get uniform equicontinuity in probability. Together with the finite-dimensional convergence and continuity this gives the stated centered bridge limit in $C[0,1]$.

### 1.3. Remove the truncation at the two extrema

With probability tending to one all of the following conditions hold.

* The sample points are pairwise separated by more than $n^{-4}$ and farther than $n^{-4}$ from the regular grid $\{j/n\}$. Use a union bound over $O(n^2)$ pairs.
* Every cell of length $1/n$ in that grid contains $O(\log n)$ points. A binomial exponential moment and a union bound suffice.
* The sample points form a net of mesh $O(\log n/n)$. Cover by a grid of intervals of length comparable to $4\log n/n$ and use $(1-l)^n\le e^{-nl}$ for an interval of length $l$.

For the numerator, $\log H$ is bounded above by $\sqrt n\max X_n+n\bar f_n$. At every grid point the difference between the truncated and true log sums is $O(\log^2 n)$, since only a bounded number of nearby cells can contribute, each term costing $O(\log n)$. The grid maximum of $X_n$ differs from the full maximum by $o_{\Pr}(1)$ by tightness. For the denominator evaluate at $U_i$ omitting the single self term $-\log n$. The same $O(\log^2 n)$ error holds uniformly by the separation and occupancy conditions. By the net property the minimum of $X_n$ over the samples is within $o_{\Pr}(1)$ of its continuous minimum. Hence
$$
 \frac{\log H-\log D}{\sqrt n}
 =\max X_n-\min X_n+o_{\Pr}(1).
$$
The centering constant cancels. Use (3) to prove (1). The range of a standard bridge is the Kuiper statistic, see [Perman and Wellner, Theorem 6 and formula (3.8)](https://arxiv.org/pdf/0904.3473#page=10). The limiting variable in (1) has mean $2\pi\sqrt{\pi/2}\approx7.8748$ since the bridge maximum has upper tail $e^{-2x^2}$ for $x>0$ by reflection and the minimum has the reflected law. Distributional convergence alone would not imply convergence of the means.

## 2. Rectangles bounded away from the square ratio

We give details of uniformity because convergence of empirical spectral distributions at a fixed cutoff would not prove (2). Let $N_s$ count the positive eigenvalues through $s$ and $\rho_n=n/m\to\rho=1/\alpha$. Use a circle of circumference $m$ with samples $x_i=mU_i$.

### 2.1. Upper estimate on the expected small-eigenvalue count

For any fixed $C>0$ and $0<\epsilon<p$ the upper-bound proofs give
$$
 \mathbb E N_s/n\le s^{p-\epsilon}\qquad
 (n^{-C}\le s\le s_0(\epsilon,C),\ n\text{ sufficiently large}).
 \tag{4}
$$
Here is why the local probability bounds remain valid on this range. For a window or union of windows of total length $l=O(u)$ with $u\to\infty$, $u=O(\log n)$, the likelihood ratio of the fixed-count sample to a Poisson process of intensity $\rho_n$, for $k=O(u)$ observed points, is
$$
 \frac{(n)_k}{n^k}\left(1-\frac lm\right)^{n-k}e^{nl/m}
 =\exp(O(u^2/n)).
 \tag{5}
$$
The falling factorial is used. This follows from the binomial mass ratio and identical conditional positions. Excluding a designated sample replaces $n$ by $n-1$ in the count, changing this estimate by a factor $\exp(O(u/n))$. Replacing $\rho_n$ by $\rho$ in the Poisson law costs $\exp(o(u))$ uniformly in the specified count range. The omitted tail of counts above $C_1 u$ is at most $e^{-C_2u}$ for any prescribed $C_2$ by taking $C_1$ large enough in the binomial exponential bound.

* In [the subcritical upper proof](subcritical-upper.md), take $s=e^{-2u}/u^2$. The bound for the witness event uses a fixed finite set of tests once the slack is fixed. Its deterministic part allows arbitrary frequencies in the band. Equation (5) applies to the tests on $[-Au,Au]$, and the projector argument bounds the actual count at $s$ without taking a weak limit. Take $r<p$ sufficiently close to $p$ to absorb all slack.
* In [the supercritical upper proof](supercritical-upper.md), the auxiliary period construction requires $m$ large compared to $Ku$ and the taper degree. Both requirements are automatic in this range. The test list is again fixed. Equation (5) applies to the other points after shifting a designated location to 0, and the outside envelope uses the exact uniform mean. All thresholds between $v/4$ and $v+1$ in the last step are $O(\log n)$ for $s=e^{-2v}$. Bound the actual expected diagonal and choose the two exponents there sufficiently close to $p$.

These arguments apply along every sequence with $s\to0$ in the stated range. Equivalently, after leaving an arbitrarily small positive slack one obtains (4) for some $s_0$ and all sufficiently large $n$, by contradiction along a sequence. Taking $s=n^{-1/p-\tau}$ and then small enough $\epsilon$ proves that $\Pr(\lambda_+\le s)\to0$ for every $\tau>0$.

### 2.2. Obtain at least one local witness

Conversely fix $0<\tau<1/p$ and put $s=n^{-1/p+\tau}$. We need an eigenvalue no larger than $s$ with probability tending to one. We use disjoint windows of radius $O(R)$ with $R$ a fixed constant times $\log n$. For any identically specified events inside those windows having count capped at $C_1 R$, (5) with **intensity $\rho_n$ kept throughout** says that the joint probability for two different windows is their marginal product times $1+O(R^2/n)$. The Poisson restrictions on disjoint windows are independent. This gives the relative estimate even for rare events. Comparison to the limiting intensity $\rho$ is needed only for individual probabilities, where the cost is $\exp(o(R))$.

There are $\asymp n/R$ such disjoint windows. If the marginal probability is $\ge n^{-1+\xi}$ for fixed $\xi>0$, the expected number tends to infinity and the variance divided by the square of the expectation tends to zero by the pair estimate. With probability tending to one the number of events is at least half its mean.

**Below critical width.** Use [the root-moving construction](subcritical-lower.md) with fixed small $\eta,\epsilon>0$ and
$$
 2(H_\eta-5\epsilon)R=(1/p-\tau)\log n .
$$
The events (7)–(8) there, on windows of radius $R$, already have the count cap. Their limiting cost ratio $(I(Q)+\epsilon)/(2(H_\eta-5\epsilon))$ can be made as close to $p$ as desired, so the marginal comparison gives $n^{-1+\xi}$ for some $\xi>0$. The polynomial estimates still apply with $m\asymp n$ and $R\asymp\log n$. In (9) of that construction the scaled count approximation has additional error $O_A((R/m)^2+1/m)$, by expanding the cosine quotient and factoring $y^2-1$ before taking the square root. The argument also follows by $1-\cos h=2\sin^2(h/2)$ and the cosine difference formula. The center growth uses $\operatorname{arccosh}(\sec t)=t+O(t^3)$ near zero. The ellipse estimate holds with $R/m\to0$ and $\kappa=4\pi\sqrt R/m$ by the same inequality, since $1-\cosh^2 h/\cosh^2\kappa\sim\kappa^2$ and $\tan^2(\pi R/m)\sinh^2h/\sinh^2\kappa\sim \pi^2R/(16m^2)$. The sine approximations on fixed scaled intervals are uniform in this range. The remaining estimates have no extra size dependence.

Conditionally on each inside event, the chance that its witness has Rayleigh quotient above $s$ is $O(e^{-2\epsilon R})$ by the integral bound (14) there and Markov. Thus the expected number of inside events with failed witnesses is $o(1)$ times the expected number of inside events. Markov and the preceding second moment estimate give at least one successful witness with probability tending to one. No independence of the outside tests is needed.

**Above critical width.** Use [the crowding construction](supercritical-tail.md) with
$$
 2(H-2\epsilon)R=(1/p-\tau)\log n .
$$
On a window of radius $R+1$ require a sample within one unit of the center satisfying (2) of that construction and cap the window count at $C_1R$. To bound the probability, count the possible designated samples in the central two units. Their expected number passing the crowding test is at least a constant times $\exp[-(I(q)+\epsilon)R+o(R)]$, by conditioning on one position, applying (5) to the rest and summing over the labels. Counts above the cap make a negligible contribution for large $C_1$ by the binomial exponential moment applied to the entire window. Divide by $C_1R$ to bound the event probability below. As $I(q)/(2H)=p$, this again exceeds $n^{-1+\xi}$ for suitable $\epsilon,\xi>0$. The corresponding vector is supported on the neighborhood, so its Rayleigh bound requires no outside test.

This proves the other inequality in probability for the first limit in (2).

### 2.3. The inverse trace

For the second limit of (2), the lower bound follows from $B_{m,n}\ge1/(n\lambda_+)$ and from Cauchy–Schwarz using $\mathrm{tr}\,V^*V=m$ and rank $\min(m,n)$. The latter gives a positive constant lower bound. For the upper bound, discard the event $\lambda_+<l=n^{-1/p-\tau}$, of vanishing probability. By (4) the expected contribution of eigenvalues between $l$ and a fixed small $s_0$ to the normalized inverse trace is
$$
 \ll 1+\int_l^{s_0}x^{p-\epsilon-2}\,dx
 \ll(1+\log n)\max(1,n^{(1/p+\tau)(1-p+\epsilon)}) .
$$
This follows by integrating the counting bound, with $C>1/p+\tau$. Larger eigenvalues cost at most $1/s_0$. Apply Markov and take $\tau,\epsilon$ arbitrarily small.

For $p>1$ choose $\epsilon<p-1$. The same argument with an upper cutoff $a\le s_0$ bounds the expected contribution on $[l,a]$ by $O(a^{p-\epsilon-1})$, including the endpoint term from integration by parts. Contributions below $l$ vanish in probability. Above a fixed positive continuity point $a$, use [the spectral law](spectral-limit.md) with the known nullity removed. Let $a\downarrow0$ to obtain convergence in probability of $B_{m,n}$ to $\int_{x>0}x^{-1}d\mu_\alpha(x)$.

## 3. Check of the square normalization

Run `python -B scripts/check_square_extremes.py` for [the seeded report](square-extreme-check.txt). The [script](../scripts/check_square_extremes.py) evaluates the cardinal polynomials at a shifted grid of $n$ equally spaced points. The grid evaluation matrix with normalization $1/\sqrt n$ is unitary, so the resulting matrix has exactly the inverse singular values in exact arithmetic. Its entries in modulus are products of sine ratios. Accumulating the logs avoids taking a tiny singular value as the difference of nearly equal floating-point numbers. The maximum squared row or column norm and the squared Frobenius norm bracket $1/\lambda_+$. The squared Frobenius norm divided by $n$ gives $B_{n,n}$.

The calculation passes 80 direct SVD checks at small dimensions. At $n=2048$ in 48 trials the sample mean of the normalized negative log of the smallest eigenvalue is bracketed by 7.109 and 7.126, with sampling standard errors about 0.213 for the two bounds. The limiting variable has mean 7.875. The difference is appreciable. Discretizing the bridge itself at 4,096 steps also underestimates its continuous range on average. No empirical convergence rate or equality of finite means is being assumed.
