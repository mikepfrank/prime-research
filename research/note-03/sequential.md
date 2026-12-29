# Recovering a prime table in order

Candidate proof and finite certificate, 29 December 2026. [Overview and reproduction instructions](README.md) · [Asymptotic refinement](height.md) · [Geometric interpretation](point-heights.md)

The [precision follow-up](precision-threshold.md) checks the exact cutoff for this decision rule with independent input cells. This note describes the original 740-bit run.

**Result to check.** With the 79 positive zeta zeros through height 200, enclosed at high precision, one can recover the von Mangoldt weights at all 499 integers from 2 through 500. The calculation uses ball arithmetic and an analytic bound for every omitted zero. In particular it allows zeros off the critical line above 200. A separate verifier checks the entire table using a more conservative bound.

This is a different question from recovering an isolated value by the [earlier nonlinear rule](../note-02/zero-only.md). Here the computation starts at 2. Each step uses every previously recovered nonzero weight in the window. The large cancellations require considerable precision. No speed or storage advantage over sieving is claimed.

## 1. Keep all earlier decisions exact

Write $L_m=\log m$. The possible values of $\Lambda(n)$ belong to

$$
 {\cal A}_n=\{0\}\cup\{L_n/j:1\le j\le\lfloor\log_2 n\rfloor\}.
$$

There is no test of whether $n$ is a perfect power. A successful step records the unique allowed value in an enclosure. Store just its exponent $j$, using $j=0$ for zero. At later steps use the expression $L_n/j$ afresh. Thus successful steps pass on exact labels even when the original enclosures were wide. The smallest spacing is at least $(\log 2)^2/L_n$.

Fix $0<\ell<\log 2$. At step $n$ set

$$
 R=L_{n+1},\qquad a=(R-\ell)/2,\qquad b=(R+\ell)/2.
$$

For a continuous kernel $k$ supported on $[-a,a]$ and vanishing at the endpoints, define

$$
 H(z)=\int_{-a}^a k(u)e^{zu}\,du,\qquad F(s)=e^{b(s-1/2)}H(s-1/2).
$$

The Mellin transform of $x^{-1/2} k(\log x-b)$ is $F$. Assume throughout that $k$ is piecewise smooth with derivative of bounded variation, including jumps at the ends after extension by zero. The [smoothed explicit formula, Exercise 22(ii)–(iii)](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/) yields

$$
 \sum_{m=2}^{n}\frac{\Lambda(m)}{\sqrt m}k(L_m-b)
 =F(1)-\sum_{\rho}F(\rho)-\sum_{j\ge1}F(-2j).
 \tag{1}
$$

The sum over nontrivial zeros includes both signs and multiplicities. To pass from smooth functions to this regularity, mollify in log coordinates by a smooth probability kernel of radius tending to zero. The transforms on $0\le\Re s\le1$ are bounded by $C_n/(1+|\Im s|^2)$ by two integrations by parts in the distributional sense. The zero count gives an absolutely summable bound. The trivial terms are dominated by a geometric series since the log support stays above $\ell/2$. Uniform convergence handles all integer terms, including the zero at $n+1$.

Set $c_n=k(L_n-b)/\sqrt n>0$. Subtract the known terms for $m<n$ from the right side of (1), and divide by $c_n$. With a complete list through $T$ and $J$ trivial terms, the uncertainty before division is bounded by

$$
 E_{\rm zeros}+E_{\rm triv},\qquad
 E_{\rm zeros}\ge\sum_{|\Im\rho|>T}|F(\rho)|,\qquad
 E_{\rm triv}\ge\sum_{j>J}|F(-2j)|.
$$

All arithmetic and input errors must also be enclosed. Stop if the resulting interval meets more than one allowed value. Excluding every allowed value indicates a failure. The positive diagonal and the vanishing right endpoint make (1) triangular.

## 2. A kernel with a computable transform

Take $0<\omega<T$. Inside the window put $r=\sqrt{a^2-u^2}$ and choose

$$
 k(u)=\frac{r}{\omega}I_1(\omega r)
 =\frac{r^2}{2}\,{}_0F_1(2;\omega^2r^2/4).
$$

This is nonnegative and vanishes linearly at both endpoints. To compute the transform, first integrate $I_0(\omega r)e^{zu}$. Averaging $e^{a(\omega x+z y)}$ over the unit sphere in three dimensions gives $\sinh(a\lambda)/(a\lambda)$ by rotation for real $z$, where $\lambda^2=\omega^2+z^2$. Slicing by $y=u/a$ gives the same average as $1/(2a)$ times the desired integral. Analytic continuation and differentiation by $\omega^{-1}\partial_\omega$ now give

$$
 H(z)=2\frac{a\lambda\cosh(a\lambda)-\sinh(a\lambda)}{\lambda^3}
 =\frac{2a^3}{3}\,{}_0F_1(5/2;a^2\lambda^2/4).
 \tag{2}
$$

The apparent singularity is removable. This construction differentiates the classical Logan kernel. Compare [Büthe, §2, equation (2.2)](https://arxiv.org/pdf/1410.7015#page=2). The use here is to isolate the last unknown weight of a growing interval.

## 3. A bound for all the omitted zeros

Write $\rho=\beta+i\gamma$, $x=\beta-1/2$, $q=\sqrt{1-\omega^2/T^2}$ and $D=qT$. When $|\gamma|>T$ and $\lambda^2=\omega^2+(x+i\gamma)^2$,

$$
 |\lambda|^2\ge\gamma^2-\omega^2\ge q^2\gamma^2,\qquad
 |\Im\lambda|\ge\sqrt{\gamma^2-\omega^2},\qquad
 |\Re\lambda|\le |x|/q.
$$

Indeed $|\lambda^2|\ge |x+i\gamma|^2-\omega^2$, and $2(\Im\lambda)^2=|\lambda^2|-\Re(\lambda^2)$. The last inequality follows from $(\Re\lambda)(\Im\lambda)=x\gamma$. Both hyperbolic functions in (2) are bounded in modulus by $e^{a|\Re\lambda|}$. Consequently a valid bound is

$$
 E_{\rm zeros}=\frac{2(a+1/D)}{q^2}\exp\left(\frac b2+\frac a{2q}\right) S_T,
 \qquad S_T\ge\sum_{|\gamma|>T} \gamma^{-2}.
 \tag{3}
$$

To bound $S_T$ without assuming anything about the real parts of further zeros, use

$$
 B=\sum_{\rho}\Re\frac1{\rho(1-\rho)}
  =2+\gamma_{\rm E}-\log(4\pi).
$$

Subtract the logarithmic derivatives of the [Hadamard product for $\xi$](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/) at 1 and 0. The functional equation makes the result $2\xi'(1)/\xi(1)$. Its stated value follows from $\xi(s)=s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s)/2$, the constant term $\gamma_{\rm E}$ of zeta at 1, and $\psi(1/2)=-\gamma_{\rm E}-2\log 2$. Each summand is

$$
 \frac{\beta}{\beta^2+\gamma^2}+\frac{1-\beta}{(1-\beta)^2+\gamma^2}
 \ \ge\ \frac1{1+\gamma^2}.
$$

Thus take $S_T=(1+T^{-2})(B-\sum_{|\gamma|\le T}\Re[1/(\rho(1-\rho))])$. With the verified critical-line segment each positive ordinate contributes $2/(1/4+\gamma^2)$ including its conjugate. The same total $B$ will calibrate a [conditional height-pairing test](point-heights.md).

For the trivial terms, nonnegativity and $b+u\ge\ell$ give

$$
 E_{\rm triv}=\frac{F(-2J-2)}{1-e^{-2\ell}}.
 \tag{4}
$$

The finite proof uses (1)–(4) only. The asymptotic analysis in [height.md](height.md) is separate.

## 4. One bound for the whole table

Use $\ell=\log(3/2)$, $T=200$, $\omega=176$ and $J=352$. The [input file](ordinates-740.txt) gives the integer parts of $2^{740}\gamma$ for the 79 positive ordinates. The separate verifier below checks every entry and establishes $S_T<0.00711$ by the preceding subtraction.

For $2\le n\le500$ the nearest two members of the allowed set differ by at least $\log(2)/7$. Indeed if $k=\lfloor\log_2 n\rfloor\ge2$ the minimum is $L_n/(k(k-1))\ge\log(2)/(k-1)$ and $k\le8$. For $k=1$ the gap is $L_n$.

The edge of the kernel is close to the target. Nevertheless

$$
 r_n^2=\log(1+1/n)(\log n-\ell)\ge\frac{\log n-\ell}{n+1}>0.011595=x_0.
$$

The last function has no interior minimum since its derivative has the sign of $1+1/n-\log n+\ell$, which decreases. Check the two endpoints. Keeping just 17 nonnegative terms gives

$$
 c_n\ge\frac{x_0}{2\sqrt{500}}\sum_{j=0}^{16}
     \frac{(\omega^2 x_0/4)^j}{j!(j+1)!}>417.
$$

The multiplier of $S_T$ in (3) increases with $n$ and is below 2883 at 500. Thus $E_{\rm zeros}<20.5$. For the first omitted trivial term take $\mu=2(353)+1/2$. The inequalities $\sqrt{\mu^2+\omega^2}\le\mu+\omega^2/(2\mu)$ and (2) give

$$
 E_{\rm triv}\le\frac{2a\exp(a\omega^2/(2\mu)-\ell\mu)}
                      {\mu^2(1-e^{-2\ell})}<0.001.
$$

For a real ordinate the derivative of $F(1/2+i\gamma)$ in $\gamma$ is at most $R H(0)$ in modulus, by nonnegativity of $k$. Moving each ordinate by at most $2^{-740}$ costs at most

$$
 158\,R\,(2a e^{a\omega}/\omega^2)\,2^{-740}<0.05
$$

in the raw sum. Allow another $0.05$ for all numerical evaluation errors before division, expressed in the same raw units. Equivalently, require the final numerical contribution to the error in the quotient to be at most $0.05/417$. A nearest-value choice then succeeds uniformly because

$$
 \frac{20.5+0.05+0.05+0.001}{417}<\frac{\log 2}{14}.
$$

This sufficient-precision argument uses a deliberately rounded budget. The actual decoder encloses all operations, including division and input uncertainties, and tests for a unique compatible label directly. It never adds the input allowance a second time.

## 5. Two checks for 2 through 500

The [decoder](../../scripts/recover_table.py) runs at 832 working bits. For the archived CSV it reads the published cells. Without a file it can also recompute the count and enclosures via [FLINT](https://flintlib.org/doc/acb_dirichlet/index.html). The inverse-square bound is about $0.007108554$. It obtains all 499 labels before computing a separate reference sieve. The largest analytic radius after division is about $0.048568$, at 500. The smallest exclusion margin in the ball calculation exceeds $0.09897$, at 256.

The [verifier](../../scripts/audit_table.py) reads the proposed exponents from the CSV. Its proof by induction starts again at 2. It uses no sieve, built-in zero list or built-in zero count.

1. At height 200 the real part of zeta is positive on the horizontal segment $1/2\le\sigma\le2$, checked by enclosing 16 adjacent boxes. On $\sigma=2$ this follows from $\zeta(2)-1<1$. Thus the principal argument at $1/2+200i$ is the continuous one from the right. The argument principle for the completed zeta gives the integer $1+(\vartheta(200)+\arg\zeta(1/2+200i))/\pi=79$. Here $\vartheta$ uses the continuous log gamma branch from positive real arguments. See [DLMF §25.10](https://dlmf.nist.gov/25.10) and [the argument formula in Carneiro–Chandee–Milinovich, §1](https://arxiv.org/pdf/1309.1526#page=1).
2. Starting from the [original rounded ordinates](../../site/files/prime_sampling.py), Newton steps give guesses. The verifier encloses [Hardy's real function](https://dlmf.nist.gov/25.10#i) at both ends of disjoint brackets of radius $2^{-960}$. Each product is strictly negative. The 79 sign changes and the count together establish completeness, simplicity and the critical line up to this height.
3. The verifier uses 1,088 bits, the Bessel form of the time kernel and the hypergeometric form of the spectral transform. It ends the trivial sum separately when $a\lambda-b(2j+1/2)<-65$, bounding that term by $2a\exp(a\lambda-b(2j+1/2))/\lambda^2$ and then using (4). Here $\lambda^2=\omega^2+(2j+1/2)^2$.
4. Even discarding the partial subtraction from $B$ gives $S_T<1/20$. Rounding $2/q^2,1/D,1/(2q)$ up to $10,1/50,11/10$ gives the cruder bound $(a+1/50)\exp(b/2+11a/10)/2$. Each proposed value is closer to the calculated center than the gap to its nearest rival minus the entire error allowance. The smallest resulting slack exceeds $0.09864$.
5. All 499 proposed values also fall inside the public decimal endpoints. These endpoints come from the main run with outward rounding. Other CSV fields are display approximations.

Both checks rely on python-flint and its underlying ball arithmetic and special functions. They provide a reproducible computer-assisted argument, subject to implementation and mathematical review. Neither is a formal proof. The first 79 ordinates supplied in the original experiment lack the precision used here. A [separate experiment](precision.csv) quantifies how much that matters.
