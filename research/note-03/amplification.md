# How large must the filter get?

Candidate proof, 29 December 2026. [Height theorem](height.md) · [Finite calculation](sequential.md) · [Numerical diagnostics](prolate-check.txt)

At the last integer the test function has to be appreciable a distance about $1/n$ from an endpoint where it vanishes. Cutting off its Fourier transform produces a bandlimited function which must make essentially the same transition. How large must that function get elsewhere?

In the continuous absolute-tail model of the [height theorem, §6](height.md), the logarithm of this amplification has an explicit optimal leading coefficient. A comparison in a plane with three slits gives the lower bound. A prolate spheroidal wave function gives the same coefficient from above. The construction also controls the sum over the actual omitted zeta zeros, including possible zeros off the critical line. The lower bound needs the **continuous** tail condition.

## 1. Statement

Fix $C>1/2$. At step $n$ write

$$
 L=\log n,\qquad R=\log(n+1),\qquad \delta=R-L,\qquad
 T=C\sqrt{nL},\qquad S=\sqrt n\,L^{3/2}.
$$

Let $k$ be continuous, supported on $[0,R]$, with $k(L)\ne0$ and integrable Fourier transform. It can change sign. Use

$$
 G(z)=\int k(t)e^{zt}\,dt,\qquad
 M_T=\int_{|u|>T}|G(iu)|\,du,\qquad
 B=\frac{\|k\|_\infty}{|k(L)|}.
$$

Thus the target coefficient in the [explicit formula](sequential.md) is $k(L)/\sqrt n$. The quantity $B$ is unchanged by scaling. Put

$$
 D(v)=\int_v^1\sqrt{\frac{x^2-v^2}{1-x^2}}\,dx,\qquad
 v_*=\sqrt{1-\frac{1}{4C^2}},\qquad
 d(C)=\frac C2 D(v_*).
$$

**Lower bound.** For any family with $\sqrt n M_T/|k(L)|=O(L)$,

$$
 \liminf_{n\to\infty}\frac{\log B}{S}\ \ge\ d(C).
 \tag{1}
$$

**Matching upper bound.** For every $\eta>0$ there are real tests of the regularity in [the sequential formula, §1](sequential.md), supported inside $[1/2,R]$ for sufficiently large $n$, for which

$$
 \limsup_{n\to\infty}\frac{\log B}{S}\le d(C)+\eta,\qquad
 \frac{\sqrt n}{|k(L)|}\left(M_T+
 \sum_{|\Im\rho|>T}|G(\rho-1/2)|\right)=o(1/L).
 \tag{2}
$$

In particular the infimum of the leading coefficient is unchanged if one requires this stronger error bound. It is also unchanged if one replaces the numerator of $B$ by $\|k\|_1$ or by $\int_{-T}^T |G(iu)|\,du$. Indeed $\|k\|_1\le R\|k\|_\infty$, the in-band integral is at most $2T\|k\|_1$, and Fourier inversion bounds $2\pi\|k\|_\infty$ by that integral plus $M_T$. The factors $R$ and $T$ have logarithms $o(S)$.

For example $d(1)\approx0.101575$. As $C$ decreases to $1/2$, $d(C)$ tends to $1/4$. As $C$ grows, $d(C)\sim\pi/(32C)$. To see this, put $m=1-v^2$ and substitute $x=\sqrt{1-m\sin^2\theta}$. Then

$$
 D(v)=m\int_0^{\pi/2}\frac{\cos^2\theta}{\sqrt{1-m\sin^2\theta}}\,d\theta.
$$

The integral increases from $\pi/4$ to 1 as $m$ runs from 0 to 1. Thus $\pi/(32C)<d(C)<1/(8C)$. The last number is also the coefficient obtained from the elementary growth bound in [height.md](height.md) by shortening the starting interval to length $\alpha L$, with $\alpha$ just above $1/(4C^2)$. For that comparison, the edge gains $n^{C\sqrt\alpha+o(1)}$ and the interior bound is $\exp((C\alpha/2+o(1))S)$. Moving the left endpoint to the right only improves the high-frequency bound there. The comparison uses a sufficient estimate for that simpler construction.

## 2. Three slits and the lower bound

Normalize $k(L)=1$. Write $A=R/2$, $c_0=AT$ and $s=1-\delta/A$. Truncate the inverse Fourier integral,

$$
 f(z)=\frac1{2\pi}\int_{-T}^T G(iu)e^{-iuA(1+z)}\,du.
$$

For real $x$ we have $|f(x)-k(A(1+x))|\le M_T/(2\pi)$. Choose $\epsilon=L^2/\sqrt n$, eventually an upper bound for this error by hypothesis. Then $|f(s)|\ge1-\epsilon$, $|f|\le B+\epsilon$ on the real line and $|f|\le\epsilon$ on $|x|\ge1$. For some finite $K_n$, $|f(z)|\le K_n e^{c_0|\Im z|}$.

Fix $0<v<1$. Remove the three real sets $(-\infty,-1]$, $[-v,v]$ and $[1,\infty)$ from the complex plane. In the upper half-plane define

$$
 U_v(z)=\Im\int_1^z \frac{\sqrt{w^2-v^2}}{\sqrt{w^2-1}}\,dw,
$$

with both square roots asymptotic to $w$ at infinity. Start at 1 by a limit from above. The integral is locally convergent at the endpoints. On each open gap between the slits the quotient is purely imaginary, so the normal derivative of $U_v$ is zero. Even reflection across the real line gives a harmonic function in the slit domain. It is 0 on the two outer rays, $D(v)$ on the center slit and, for $v<x<1$,

$$
 U_v(x)=\int_x^1\sqrt{\frac{u^2-v^2}{1-u^2}}\,du.
$$

Indeed the quotient on the right gap has negative imaginary part and on the left gap it has the opposite sign. At infinity $U_v(z)=|\Im z|+O_v(1/|z|)$ since the quotient is $1+O_v(1/z^2)$ and the integration constant on the positive ray is real.

If $B+\epsilon\le\epsilon e^{c_0 D(v)}$, comparison with this harmonic function gives

$$
 \log |f(z)|\le\log\epsilon+c_0 U_v(z).
 \tag{3}
$$

For detail, the difference of the left and right sides is subharmonic, bounded above at infinity and nonpositive on the three slits. Subtract a positive multiple of $\log |z/v+\sqrt{(z/v)^2-1}|$, with the square root asymptotic to $z/v$. This is a nonnegative harmonic function outside $[-v,v]$ growing as $\log|z|+O_v(1)$. Apply the maximum principle on large disks cut along the slits, then send the multiple to zero. No uniform bound on $K_n$ is needed.

For fixed $v$ the edge integral gives

$$
 c_0 U_v(s)=(1+o(1))T\sqrt{2A\delta}\sqrt{1-v^2}
          =(C\sqrt{1-v^2}+o(1))L .
$$

If $v>v_*$ the right side of (3) at $s$ tends to $-\infty$, contradicting $|f(s)|\ge1-\epsilon$. Consequently $B+\epsilon>\epsilon e^{c_0 D(v)}$ eventually. Since $c_0/S\to C/2$ and $\log\epsilon=o(S)$, letting $v$ decrease to $v_*$ proves (1).

This also explains the height threshold from a second perspective. Without a bound on $B$, remove just the two outside rays. The comparison function is then $\Re\sqrt{1-z^2}$ with positive real part. On a large circle the maximum principle can be justified, for example, by subtracting a positive multiple of $\log|1+\sqrt{1-z^2}|$, which is nonnegative on the boundary and grows logarithmically. The same argument with $\epsilon=M_T/(2\pi)$ gives $1\le\epsilon(1+\exp(T\sqrt{L\delta}))$ for $k(L)=1$. This yields a direct version of inequality (7) in [height.md](height.md) with an explicit constant.


## 3. A supply of prolate functions

We need three estimates on a classical family. For the differential equation and its normalization see [DLMF §§30.2–30.3](https://dlmf.nist.gov/30.2) and [Wang, Zhang and Zhang, §2, equations (2.1)–(2.6)](https://arxiv.org/pdf/1310.3457#page=3). In the [DLMF convention](https://dlmf.nist.gov/30.3) the parameter $\lambda$ is $\chi-c^2$ with order zero. Compare [Dunster's high-frequency asymptotics](https://arxiv.org/abs/1601.00699). We give direct estimates to keep the dependence on the moving endpoint and on complex arguments explicit. All the estimates below have $v$ fixed strictly between 0 and 1.

For each large $c$ we can take a real entire function $y$ with $y(1)=1$, either even or odd, satisfying

$$
 -((1-x^2)y')'+c^2 x^2 y=\chi y,\qquad
 \nu=\chi/c^2\longrightarrow v^2,\qquad
 \int_{-1}^1 e^{icxt}y(t)\,dt=\mu y(x),\qquad
 0<|\mu|\le\sqrt{2\pi/c}.
 \tag{4}
$$

Here is a construction using only the compact spectral theorem. The finite Fourier operator on $L^2[-1,1]$ with kernel $e^{icxt}$ is compact, normal and injective. Normality follows from the identical sinc kernels of both products with its adjoint. Injectivity follows from analytic continuation and Fourier uniqueness. Its nonzero eigenspaces span densely, are finite dimensional and consist of restrictions of entire functions. The differential expression on the left of (4) commutes with this operator on smooth functions, by applying it in either variable of the kernel and integrating by parts. The boundary terms vanish at $\pm1$. It is Hermitian on each invariant eigenspace. Hence there is a complete orthonormal system of joint eigenfunctions.

For a given $\chi$ there is at most one line of solutions analytic at 1. Substitution of a Taylor series in the differential equation determines each next coefficient from the preceding ones, with nonzero leading factor $2(j+1)^2$ at order $j$. A nonzero such solution cannot vanish at 1. Real coefficients, real $\chi$ and reflection now give the stated normalization and parity. Plancherel on the full line bounds $|\mu|$ by $\sqrt{2\pi/c}$.

To choose $\chi$, take a smooth nonzero bump supported in $(-1,1)$, rescale its argument by $\sqrt c$, and multiply by $e^{icvx}$. On this test, the differential expression divided by $c^2$ differs from multiplication by $v^2$ by $O_v(c^{-1/2})$ in relative $L^2$ norm. Indeed $x^2=O(1/c)$ there and each derivative of the bump costs $O(\sqrt c)$ instead of the carrier's $O(c)$. Expand in the joint basis and integrate by parts to move the expression onto the eigenfunctions. Parseval then forces an eigenvalue with $|\nu-v^2|=O_v(c^{-1/2})$. One can also use a real even bump and a cosine carrier to select an even function.

### Size on the interval

Let $Y(\theta)=y(\cos\theta)$ on $0\le\theta\le\pi/2$ and $Q(\theta)=\cos^2\theta-\nu$. Then

$$
 Y''+\cot\theta\,Y'=c^2QY,\qquad Y(0)=1,\qquad Y'(0)=0 .
$$

For $r>0$ put $E=(Y'/c)^2+(|Q|+r^2)Y^2$. Differentiating where $Q\ne0$ and dropping the nonpositive damping term gives

$$
 (\log\sqrt E)'\le
 c\frac{Q+|Q|+r^2}{2\sqrt{|Q|+r^2}}
 +\frac{|Q'|}{2r^2}
 \le c\big(\sqrt{Q_+}+r\big)+\frac{|Q'|}{2r^2},
$$

where $Q_+=\max(Q,0)$. Integrate across the turning point by continuity and use $r=c^{-1/3}$. Since $\int_0^{\pi/2}\sqrt{Q_+}\,d\theta=D(\sqrt\nu)$, parity gives

$$
 \max_{[-1,1]}|y|\le\exp(cD(v)+o(c)).
 \tag{5}
$$

### Size near the right endpoint

For small $\theta_0>0$ with $\cos^2\theta_0>\nu$, $Y$ is positive and increasing up to $\theta_0$. This follows by integrating $(\sin\theta\,Y')'=c^2\sin\theta\,QY$ up to a possible first zero. On that interval

$$
 I_0(c\theta\sqrt{\cos^2\theta_0-\nu})\le Y(\theta)
 \le\cosh(c\theta\sqrt{1-\nu}),\qquad 0\le Y'/Y\le c.
 \tag{6}
$$

For the lower bound use $\cot\theta\le1/\theta$, giving $Y''+Y'/\theta\ge c^2(\cos^2\theta_0-\nu)Y$. Integrate twice with positive kernels and iterate, obtaining the $I_0$ series. For the upper bound use $Y''\le c^2(1-\nu)Y$ and the same comparison by integration. The logarithmic derivative bound follows from $(Y'/Y)'\le c^2-(Y'/Y)^2$.

### Uniform decay outside the interval

For $x>1$ put $p=x^2-1$, $q=x^2-\nu$. Then $(py')'+c^2 qy=0$. The quantity $y^2+p(y')^2/(c^2 q)$ starts at 1 and has derivative $-(p'q+pq')(y')^2/(c^2 q^2)\le0$. In particular $|y|\le1$ and $|y'|\le c\sqrt{q/p}$.

For $x\ge2$ we need the extra decay

$$
 |y(x)|+|y'(x)|/c\ \ll_v\ c^{-1/2}/x .
 \tag{7}
$$

Set $\tau=\int_1^x\sqrt{q/p}\,du$ with $p,q$ evaluated at $u$, $w=(pq)^{1/4}$ and $Z=wy$. Dots denote derivatives in $\tau$. Direct differentiation gives

$$
 \ddot Z+c^2Z=(\ddot w/w)Z .
$$

Near $x=1$, $\tau$ is $\sqrt{x-1}$ times a smooth nonzero function of $x-1$, so $w$ is $\sqrt\tau$ times a smooth positive function of $\tau^2$. For $x\ge2$, $w\asymp x$, $\dot w=O(1)$ and $\ddot w=O(x^{-3})$ by differentiating the elementary formulas. It follows that $|\ddot w/w|\ll_v\tau^{-2}$ everywhere. All constants are uniform for $\nu$ in a compact subinterval of $(0,1)$ containing $v^2$ in its interior.

At $\tau=1/c$ the first energy bound gives $|y|\le1$ and $|\dot y|\le c$, so $|Z|+|\dot Z|/c\ll_v c^{-1/2}$. The logarithmic derivative of $Z^2+(\dot Z/c)^2$ is bounded above by $|\ddot w/w|/c$. Its integral bound from $1/c$ to infinity is $O_v(1)$. This proves (7) by undoing the change of variables.


## 4. From the differential equation to the zeta tail

Fix $0<v<v_*$, so $C\sqrt{1-v^2}>1/2$. Use the constants and convolutions of [the height theorem, §§3–4](height.md), with a new starting function,

$$
 \omega=(1-1/L)T,\quad a=(R-1)/2,\quad b=(R+1)/2,\quad c=a\omega,
 \qquad k_0(t)=\mathbf 1_{[1,R]}(t)y((t-b)/a).
$$

The transform of $k_0$ at $z=x+i\gamma$ is

$$
 G_0(z)=a e^{bz}\mu y((\gamma-ix)/\omega).
 \tag{8}
$$

For later use we check the complex argument in detail. Take $|x|\le1/2$, $u=|\gamma|/\omega\ge T/\omega$ and evaluate $y$ along the vertical segment from $u$ of length $|x|/\omega$, using parity when needed. Write $\zeta$ for a point on this segment. The system for $(y,y'/c)$ in the complex coordinate has matrix

$$
 \begin{pmatrix}0&c\\-c(\zeta^2-\nu)/(\zeta^2-1)&-2\zeta/(\zeta^2-1)\end{pmatrix}.
$$

For $u\ge2$ its Euclidean operator norm is at most $c(1+O_v(u^{-2}))+O(1/u)$. Indeed the off-diagonal matrix has norm the larger of its two entry moduli. The leading coefficient 1 matters here. By (7) and integration of the norm bound,

$$
 |y((\gamma-ix)/\omega)|\ll_v \frac{1}{u\sqrt c}
 \exp\left(a|x|(1+O_v(u^{-2}))+O(1/(u\omega))\right).
$$

For $T/\omega\le u\le2$, we have $|\zeta^2-1|\gg1/L$. Use the vector $(y,y'/(c\sqrt L))$ instead. The real starting norm is $O_v(1)$ by the first exterior energy estimate. The matrix norm is $O_v(c\sqrt L+L)$, hence the propagated norm is at most $\exp(O_v(L^{3/2}))$.

Put $U=n/L^4$, which eventually exceeds $2\omega$. Combining (4), (7)–(8) and $a/c=1/\omega$ gives

$$
 \begin{aligned}
 |G_0(x+i\gamma)|&\le\exp(O_{C,v}(L^{3/2})) && (T<|\gamma|\le U),\\
 |G_0(x+i\gamma)|&\ll_{C,v} n^{\max(x,0)}/|\gamma| && (|\gamma|\ge U).
 \end{aligned}
 \tag{9}
$$

In the second line $L(\omega/U)^2=o(1)$ and $bx+a|x|$ is either $Rx$ or $x$. These are the estimates needed before applying the convolution factors.

### Smooth the endpoints and suppress the intermediate band

Set $h=1/(nL)$, $d=4L/U$ and $m=\lceil L^2\rceil$. Let $\sigma$ and $\tau_0$ be the images under $r\mapsto-r$ of the densities $h^{-1}\mathbf 1_{[0,h]}(r)$ and $Ue^{-Ur}\mathbf 1_{[0,d]}(r)$. Define

$$
 k=k_0*\sigma*(\delta_0-\tau_0)^{*m},
$$

where $\delta_0$ is the unit atom at zero. The result is supported on $[1-h-md,R]\subset[1/2,R]$ eventually. The box average makes it continuous with derivative of bounded variation. Convolution with the remaining finite measures preserves these properties. By (5) and the total variation bound $2^m$,

$$
 \log\|k\|_\infty\le cD(v)+o(c)=(C D(v)/2+o(1))S .
 \tag{10}
$$

For the target set $\theta_0=\arccos(1-\delta/a)$. Then $c\theta_0=(C+o(1))L$ and $\theta_0\to0$. By (6) and the [large-argument asymptotic of $I_0$](https://dlmf.nist.gov/10.40#i),

$$
 k_0(L)=n^{C\sqrt{1-v^2}+o(1)} .
$$

Over $[L,L+h]$ the angular argument changes by $O(\theta_0 h/\delta)=O_C(1/c)$, so the box average at $L$ is at least a fixed positive fraction of $k_0(L)$ by (6). Throughout $[L,R]$ the kernel is positive and nonincreasing. In the expansion of the remaining power each contributing shift has magnitude at most $\delta$. Hence the terms with at least one $\tau_0$ have total absolute value at most $k_0(L)(\exp(mU\delta)-1)=o(k_0(L))$. This proves

$$
 k(L)=n^{C\sqrt{1-v^2}+o(1)}.
 \tag{11}
$$


### Sum the tails

The transform after smoothing is

$$
 G(z)=G_0(z)\frac{1-e^{-hz}}{hz}
          \left(\frac{z+U e^{-(U+z)d}}{U+z}\right)^m .
$$

On $|\Re z|\le1/2$ the last factor has modulus at most $(4/5)^m$ up to height $U$ for all sufficiently large $n$, and $1+o(1)$ everywhere. The box costs $O(\min(1,1/(h|\Im z|)))$. Thus in (9) the first range contributes less than any negative power of $n$ after integration, or summation over zeros.

For $|\gamma|\ge U$ the continuous integral on $x=0$ costs $O(1+\log(1/(hU)))$. On the zeros the estimate needed is exactly the [dyadic bound of the height theorem, §4](height.md), from [Ingham's density estimate as stated in Guth–Maynard, (1.2)](https://arxiv.org/pdf/2405.20552#page=2). For every fixed $0<\epsilon<1$ and $Y\ge U$,

$$
 \sum_{Y<|\Im\rho|\le2Y} n^{\max(\Re\rho-1/2,0)}
 \ll_\epsilon Y^{1+\epsilon}.
$$

Consequently the sum of the absolute transforms over omitted zeros is $O_\epsilon(h^{-\epsilon})=n^{o(1)}$, in the sense of an upper bound for every positive power. Combine this with (11) to obtain the second part of (2). Finally take $v$ sufficiently close to $v_*$ from below in (10), proving the first part as well.

## 5. What does this imply about digits?

The following distinctions matter for interpreting the [finite precision sweep](precision.csv).

* **What must grow.** Normalize $k(L)=1$. If the error model charges the continuous absolute tail, the peak magnitude, the time integral of $|k|$ and the integrated absolute transform in the retained band all have the same optimal logarithmic growth rate $d(C)S$. The continuous inverse integral at $L$ has value $1+o(1)$ while its absolute integral is exponentially large. This is a condition number for that integral under arbitrary bounded relative perturbations of its integrand.
* **A sufficient input budget.** For the construction in (2), $|G'(z)|\le R e^R\|k\|_1$ when $|\Re z|\le1$. There are polynomially many retained zero coordinates. For any fixed $\eta>0$, choose the construction with slack smaller than $\eta/2$. Then $(d(C)+\eta)S/\log 2$ fractional bits per coordinate, rounded up, suffice asymptotically to make the input error negligible. The support begins above $1/2$, so a sufficiently large multiple of $S$ trivial terms suffices as well. Numerical evaluation errors need their own budget.
* **What remains open.** (1) gives no necessary precision for the actual zeta ordinates. Their errors enter through specific derivatives at a discrete set, not through arbitrary perturbations of a continuous integral. A stable implementation could exploit that structure. The growth estimate alone also gives no runtime, starting integer or improvement to the published 740-bit input. No prolate filter went into the finite certificate.

### A finite consequence at 500

Even without taking limits, set $n=500$, $T=200$ and assume

$$
 \frac{M_T}{2\pi |k(L)|}\le 5\cdot10^{-6}=\epsilon.
$$

The [Bessel kernel in the calculation](sequential.md) meets this requirement. On the imaginary axis the estimate in §3 there gives $M_T\le 4(a+1/D)/(q^2T)$ by integration, with $a<3$, $D=\sqrt{T^2-176^2}>90$, $q=D/T$ and $|k(L)|>417\sqrt{500}$. Here $D$ is the frequency gap parameter, distinct from the function $D(v)$.

In the three-slit comparison take $v=0.84$, $t=\delta/A$. Then $s=1-t>v$ and

$$
 U_v(s)\le\sqrt{2t(1-v^2)/(1-t/2)},\qquad D(v)\ge(1-v^2)\pi/4.
$$

The first bound follows by replacing $u^2-v^2$ by $1-v^2$ and $1+u$ by its lower bound $2-t$ in the integral. These bounds give $\epsilon\exp(c_0 U_v(s))<1-\epsilon$. Thus by (3),

$$
 B>\epsilon(\exp(c_0D(v))-1)>2^{189}.
$$

For the actual Bessel kernel $\log_2 B\approx712.816$ since the positive Bessel series increases with $r$ and peaks at $r=a$. This is a large gap from the finite lower bound. The calculation in [cell_threshold.py](../../scripts/cell_threshold.py) checks both inequalities in ball arithmetic. The [715-bit threshold](precision-threshold.md) for a specific model of ordinate uncertainty comes from a separate argument.

## 6. Reproducible checks

Run `python -B scripts/check_prolate.py` from the project root with NumPy and SciPy. The [script](../../scripts/check_prolate.py) and [recorded output](prolate-check.txt) give floating-point diagnostics. They check ingredients of the proof and do not implement a second prime table.

1. The integral for $D$ is evaluated both by quadrature and using complete elliptic integrals with parameter $1-v^2$. The script also compares $d(C)$ to the elementary shortened-window bound.
2. To select $\nu$ near $v^2$, the script writes the differential expression in orthonormal Legendre polynomials of even degree. Multiplication by $x$ has neighboring entries $(j+1)/\sqrt{(2j+1)(2j+3)}$, so its square on that subspace is tridiagonal. Two truncations are compared. The angular equation is then integrated from near zero using $Y'/(cY)$ and $(\log Y)/c$. For $v=0.75$, $c=8192$ the predicted $D(\sqrt\nu)$ is about 0.366346. The observed $(\log Y)/c$ at the turning point is about 0.365921. The edge test takes $\theta_0=2\log(c)/c$ and compares with the $I_0$ approximation.
3. A separate integration in $x=\cosh t$ checks the exterior energy and the scaling in (7). At moderate $c$, Gauss–Legendre quadrature on the interior is compared with continuation of the endpoint solution at two real and one complex argument. The largest discrepancy after division by the Fourier eigenvalue and endpoint value is about $7.3\times10^{-12}$ or less in the recorded run.

This is a proposed proof for review. The classical prolate theory is used here for a specific choice of error budget and target distance. No priority claim is intended.
