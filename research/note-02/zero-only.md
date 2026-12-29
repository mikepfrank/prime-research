# Recovering a single von Mangoldt value from a linear number of zeta zeros

Candidate proof, 29 December 2026. The method is nonlinear. It uses a family of Gaussian Mellin transforms and a regularized Christoffel function. No prime labels, residue mask or rational witnesses are inputs to the estimator. The construction is expensive in precision and arithmetic work.

## 1. Estimator and claim

For an integer $n>1$, put
$$
 L=\log n,\qquad R=n^{3/5},\qquad a=R/n,\qquad N=R/L,\qquad
 h=N/\sqrt L,\qquad d=\lceil(2+1/\sqrt L)N\rceil.
$$
Let $T=(\pi d+4h)/a$ and $q=\lceil h\rceil$. For $0\le l\le d$ compute
$$
 F_l(s)=a\sqrt{\pi/h}\ n^s\exp\big((as+i\pi l)^2/(4h)\big),
 \quad
 \widehat M_l=F_l(1)-\sum_{\rho:\,|\Im\rho|\le T}F_l(\rho)
                      -\sum_{\nu=1}^{q}F_l(-2\nu).
 \tag{1}
$$
Here $\rho$ runs over the actual nontrivial zeta zeros with multiplicities. Include both signs, take the real part for $l=0$ and set $\widehat M_{-l}=\overline{\widehat M_l}$. With indices $0\le i,j\le d$, set
$$
 \widehat G_{ij}=\widehat M_{j-i},\qquad
 B=\widehat G+e^{-h/2}I,\qquad
 \widehat\Lambda(n)=\frac{1}{\mathbf1^* B^{-1}\mathbf1}.
 \tag{2}
$$
The vector $\mathbf1$ has $d+1$ entries all equal to one.

**Proposed theorem.** For every sufficiently large integer $n$, $B$ is positive definite and
$$
 0\le\widehat\Lambda(n)-\Lambda(n)\le e^{-h/3}.
 \tag{3}
$$
In particular $\widehat\Lambda(n)>(3/4)\log n$ separates all sufficiently large primes from composites, since a proper prime power contributes at most half its logarithm. The same zero table can be used at every target of any fixed constellation.

The cutoff is $T=(2\pi+o(1))n/\log n$ and the number of positive zero entries through $T$ is $(1+o(1))n$ by Riemann–von Mangoldt. A common list for all sufficiently large integers up to $x$ needs at most $(1+o(1))x$ positive entries, by the eventual increase of $n/\log n$ and the uniform meaning of $o(1)$. A direct evaluation per center uses $O(nd)$ terms and a matrix of dimension $d+1$. No optimality or speedup over elementary sieving is asserted.

This is outside the original fixed smooth linear model. The term “linear number” counts entries of the zero list. It does not describe the bit length, the complexity of obtaining zeros or the estimator as a function of its data.

## 2. What (1) measures

Set $v(x)=a^{-1}\log(x/n)$ and $f_l(x)=\exp(-h v(x)^2+i\pi l v(x))$. Its Mellin transform over $(0,\infty)$ is exactly $F_l(s)$ by the substitution $x=n e^{av}$. Define the true trigonometric moments
$$
 M_l=\sum_{m\ge2}\Lambda(m) f_l(m).
$$
Uniformly for $|l|\le d$ we claim
$$
 |\widehat M_l-M_l|\le e^{-h}
 \tag{4}
$$
for sufficiently large $n$.

**Endpoint of the explicit formula.** Use a fixed smooth cutoff $\chi$ that vanishes for $x\le3/2$, equals 1 for $x\ge2$ and lies in $[0,1]$. Apply [the smoothed explicit formula, Exercise 22(iii)](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/) to $\chi f_l$. It applies by taking a second smooth cutoff to infinity in $\log x$. For fixed $n,l$, the Gaussian and its first two derivatives times $e^{\sigma\log x}$ are integrable at infinity uniformly for $0\le\sigma\le1$. Two integrations by parts supply a summable $O_{n,l}((1+|\Im s|)^{-2})$ bound at zeros, and the arithmetic and trivial-zero terms converge absolutely.

If $F^\chi_l$ denotes the cutoff Mellin transform, the result is
$$
 M_l=F^\chi_l(1)-\sum_\rho F^\chi_l(\rho)-
 \int_{3/2}^\infty\frac{\chi(x) f_l(x)}{x^3-x}\,dx.
$$
Expand $1/(x^3-x)=\sum_{\nu\ge1}x^{-2\nu-1}$ here. For $x\ge2$ the tail after $q$ is bounded in integral by $O(2^{-2q})$. On $[3/2,2]$ the Gaussian supplies $O(\exp[-c h L^2/a^2])$. This avoids summing full Gaussian transforms at arbitrarily negative integers, which would diverge.

**Removing the lower cutoff.** In $z=\log x\le\log2$ let $w=L-z\ge L-\log2$. For $-2q\le\sigma\le1$ the real factor is bounded by
$$
 \exp(-h w^2/a^2+\sigma z)\le
 2\exp(-h w^2/(2a^2)).
$$
This uses $2q=O(h)$ and $w\gg1$. Up to two derivatives of the cut-off difference times $e^{\sigma z+i\pi l(z-L)/a}$ cost only a fixed polynomial in $n$ and $1+w$. Integration by parts in $z$ against $e^{i\gamma z}$ therefore gives
$$
 |F^\chi_l(\sigma+i\gamma)-F_l(\sigma+i\gamma)|
 \ll e^{-c hL^2/a^2}(1+|\gamma|)^{-2}.
$$
This controls the pole, the entire nontrivial zero sum and the first $q$ trivial terms. The modification did not change any integer weight.

**Truncating the nontrivial zeros.** For $|\gamma|>T$ and $0<\beta<1$,
$$
 |F_l(\beta+i\gamma)|
 \ll na h^{-1/2} \exp[-4h-2a(|\gamma|-T)]
$$
by $|a\gamma+\pi l|\ge4h+a(|\gamma|-T)$. The sum of the exponential tails after factoring out $e^{-4h}$ is polynomially bounded in $n$, by the zero count $O(t\log(2+t))$ and $1/a=n^{2/5}$. Since $h/\log n\to\infty$ and $2\log 2>1$, these estimates imply (4) with room to spare. They use the real parts $\beta$ without any RH assumption.

## 3. A polynomial needed only for the proof

Let $\mathcal P_n$ be the list of $v(m)$ for $m\ne n$, $|v(m)|\le1$, $\Lambda(m)>0$. Each positive prime power occurs once. We need uniform counts in intervals $I\subset[-1,1]$:
$$
 \#(\mathcal P_n\cap I)=N|I|+O(N/L).
 \tag{5}
$$
For a log-coordinate interval with original length $Y$ in $x$, we have $Y=R|I|(1+O(a))$. If $Y<R/L^3$ the trivial integer count suffices. Otherwise $Y\gg n^{3/5}/L^3$ and $Y=O(n^{3/5})$ are in the range of [Guth–Maynard, Corollary 1.3](https://arxiv.org/pdf/2405.20552#page=2), with for example $\epsilon=1/60$. The resulting count is $Y/\log x+O(Y\exp[-(\log x)^{1/4}])$ at the left endpoint $x\asymp n$. Open or closed ends change counts by at most two. Proper powers together cost $O(\sqrt n L)=o(N/L)$ even using the whole interval up to $2n$. Removing the center costs one. This proves (5).

Write $z_s=e^{i\pi s}$. The following polynomial is an admissible competitor in the minimization below:
$$
 P_0(z)=\prod_{s\in\mathcal P_n}\frac{z-z_s}{1-z_s}.
$$
It has degree $\le d$ eventually by (5), and $P_0(1)=1$. Its roots could be extremely close in pairs. Only distance from the center and the distribution estimate (5) will be used. We claim
$$
 \log\sup_{|z|=1}|P_0(z)|\ll N\log L/L=o(h).
 \tag{6}
$$

For a point $z$ on the unit circle put $g_z(s)=\log|z-z_s|$ and replace it from below by $g_z^*(s)=\max(g_z(s),-4\log L)$. The integral of $g_z$ over a period is zero by the elementary log-sine integral. Truncation changes that integral by $O(L^{-4})$, uniformly in $z$, by comparison with the log of distance to the nearest congruent point. The truncated function has total variation and sup norm $O(\log L)$. Integrating against (5) by parts gives
$$
 \left|\sum_{s\in\mathcal P_n}g_z^*(s)\right|\ll N\log L/L
$$
uniformly. For the numerator this gives the required upper bound. For the denominator $z=1$, a term affected by truncation has $|s|\ll L^{-4}$. There are at most $O(1+R L^{-4})$ such terms by counting **all integers** in that interval. Every $s$ on the list satisfies $|s|\gg1/R$ because the center is excluded. Removing the truncation in the denominator thus costs $O((1+R L^{-4})L)=O(N/L)$ for large $n$. This proves (6). Parseval also bounds the squared coefficient norm by $\exp(o(h))$.

## 4. Variational recovery

With $G_{ij}=M_{j-i}$ and $p$ the coefficients of $P(z)=\sum_{j=0}^d p_jz^j$,
$$
 p^*Gp=\sum_{m\ge2}\Lambda(m)e^{-h v(m)^2}|P(z_{v(m)})|^2 .
$$
The matrix is positive semidefinite. By (4), $\|\widehat G-G\|_{\rm op}\le (d+1)e^{-h}=o(e^{-h/2})$, so $B\succeq G$ and $B$ is positive definite. Cauchy–Schwarz in the $B$ inner product gives
$$
 \widehat\Lambda(n)=\min_{P(1)=1,\ \deg P\le d}p^*Bp\ge\Lambda(n).
$$
The central term alone proves the lower bound. This is the ordinary variational principle for the Christoffel function. Compare [Korda–Putinar–Mezić, §§4.1–4.2](https://arxiv.org/pdf/1710.06532#page=9) on atomic mass recovery from Toeplitz moments. Here both the measure and the degree change with $n$, so fixed-measure convergence alone would not imply (3).

For an upper bound take $P_0$. All nontargets with positive weight inside the window vanish. Outside it,
$$
 \sum_{m:\,|v(m)|>1}\Lambda(m)e^{-h v(m)^2}\le e^{-h+O(L)} .
$$
Indeed the shells $j\le |v|<j+1$, $j\ge1$, each contain at most $2ne^{a(j+1)}+2$ integers with $\Lambda(m)\le L+a(j+1)$, and the Gaussian supplies $e^{-h j^2}$. Multiply by (6) squared in exponential form. Regularization and moment errors cost at most $(e^{-h/2}+(d+1)e^{-h})\exp(o(h))$. This proves (3). The minimizing polynomial comes from (2). Constructing $P_0$ would require the very labels being sought and is unnecessary for evaluation.

## 5. Precision, scope and alternatives

An additional Hermitian error in each moment of at most $e^{-3h/4}$ leaves the argument intact for large $n$. The terms of (1) and their first derivatives at the supplied nontrivial zeros are at most polynomial in $n$, by the Gaussian formula. With a complete correctly selected list, absolute errors $\le e^{-h}$ in the zeros themselves therefore suffice asymptotically. One may include a little extra height to avoid ambiguity at the edge. This is a sufficient precision scale of order $h$ bits per entry, **not** a lower bound. Forming exponentials and solving the system need their own numerical error control. The analysis assumes exact evaluation after the specified input errors and gives no efficient bit-complexity claim.

For a version using just the [classical prime number theorem with de la Vallée Poussin error](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/), take $R=n/L$ instead. The interval error at both ends is $O(n\exp[-c\sqrt L])$, and $a=1/L$ still makes (5) valid. More generally any fixed $R=n^\theta$ with $17/30<\theta<0.99$ works by the same short-interval argument. These choices preserve the leading height but change the matrix size and precision.

The high-level ingredients are classical atomic mass estimation, the explicit formula and a short-interval theorem. The proposed deduction is the moving-measure estimate (3) with this zero budget. There is no priority claim. It gives no asymptotic for the count of prime pairs, which would require estimating a nonlinear functional of two neighboring moment matrices.

## 6. Trading height against precision using only an upper sieve

There is also a simpler family with a larger leading constant. Choose
$$
 L\log L\le R\le n^{9/10},\quad
 M=R/\log R,\quad a=R/n,\qquad
 d=\lceil C M\rceil,\qquad h=100(C+1)M
$$
for a sufficiently large fixed absolute $C$. Retain the definitions of $q,T$ and (1)–(2). Then (3) still holds for sufficiently large $n$, with $T=O(n/\log R)$. No precise local prime asymptotic is needed for this version.

To prove it, the number of prime powers within distance $w$ of $n$ is $O(w/\log(2w))$ uniformly for $1\le w\le 3R$. A fixed-dimensional upper sieve through $w^{1/6}$ bounds those with larger prime base by this quantity, using level $w^{1/3}$ and an interval of length $2w$ as in [audit 01](../audit-01.md). Each smaller prime supplies at most one power because $(n+w)/(n-w)<2$ eventually. Bounded $w$ needs only the trivial bound.

In particular the list in §3 has size $O(M)$. The polynomial there has
$$
 \log\|P_0\|_\infty\le\sum_{s\in\mathcal P_n}\log(2/|1-z_s|)
 \ll M.
$$
Indeed $|1-z_s|\ge2|s|$ on this interval, $|s|\gg |m-n|/R$, and summing over dyadic distances $w$ gives an upper bound by a constant times $\sum_{w\le 3R,\ {\rm dyadic}}(1+\log(3R/w))w/\log(2w)$. Below $\sqrt R$ even the trivial bound costs only $O(\sqrt R\log R)$. Above it the remaining geometric sum is $O(M)$. Choose $C$ larger than both implied constants for degree and log norm. Now the squared coefficient norm is at most $e^{h/50}$. The estimates in §§2 and 4 have ample margin even at the lower endpoint $M\sim L$. Specifically the nontrivial zero tail is $\ll n^5 e^{-4h}$ by summing the counting bound on unit intervals, the arithmetic tail before multiplying by the norm is $\ll n^2 e^{-h}$, and $h\ge50 L$ eventually. The other error bounds are unchanged. This gives (3).

- With $R=L\log L$, one obtains $d,h=O(\log n)$, a sufficient $O(\log n)$-bit precision scale for the zeros, and height $O(n/\log\log n)$.
- With $R=n^\kappa$ for any fixed $0<\kappa\le9/10$, the height is $O_\kappa(n/\log n)$ with $d,h=O_\kappa(n^\kappa/\log n)$.

These bounds use unspecified absolute sieve constants and concern large $n$. The numerical experiment uses the explicit parameters of §1 throughout.

## 7. Finite test

Run `python -B scripts/check_christoffel.py` and `python -B scripts/verify_christoffel.py` from the project root. The [main script](../../scripts/check_christoffel.py) computes the estimator from the original rounded ordinates, assuming their real parts equal $1/2$. It recomputes the moments from prime powers for validation, extending the log-coordinate cutoff from 6 to 8, and minimizes the reference quadratic by eliminating the constant coefficient and solving a rectangular least-squares problem. The [precision check](../../scripts/verify_christoffel.py) evaluates (1) at 45 decimal digits by a recurrence in $l$, using the very same input zeros. [Results](../christoffel-check.txt) and [precision output](../christoffel-precision.txt) are saved locally.

| Inclusive interval | Max degree | Max height | Positive entries | True primes | Misses | False positives |
|---|---:|---:|---:|---:|---:|---:|
| 251–500, fresh test | 17 | 770.58 | 468 | 42 | 0 | 8 |
| 101–250, original range | 13 | 448.84 | 234 | 28 | 0 | 7 |

On 251–500 the false positives were 270, 282, 312, 348, 352, 360, 432 and 462. Six are midpoints of twin primes. The largest score was about 1.674 at 348. Across the interval the estimates from arithmetic and zero moments differed by less than 0.000220 in mass. At 348 the error against $\Lambda(348)=0$ was about 9.798. The finite estimator itself can merge nearby atoms. Across the ten precision spot checks the two implementations of the zero formula differed by less than $3\times10^{-12}$ in mass. That does not certify the zeros.

Both targets had to be inside the same test interval for the pair check. The rule happened to identify the seven pairs in the fresh range and nine in the old range with no pair errors. All false positives in these finite runs were even. No parity condition was applied. These observations were made after inspecting the outcomes and carry no prediction for another sample.
