# Critical width costs exponentially much scaled energy

Proposed theorem and proof, 29 December 2026. The constants are absolute and are not optimized. This note uses the [finite normalization](audit-02.md) and the notation of [the limiting law](spectral-limit.md).

**Theorem.** At $A=\pi$ ($\alpha=1$), for all sufficiently small $t,s>0$ and sufficiently large $B$,
$$
 J_1(t)\asymp\frac1{\log(1/t)},\qquad
 \mu_1([0,s])\asymp\frac1{\log(1/s)},\qquad
 E_1(B)\asymp\frac1{\log B}.
 \tag{1}
$$
Moreover the upper bounds hold **uniformly for the finite arithmetic models**. Consequently
$$
 \sup_{W\ {\rm squarefree}} E_{W,1}(B)\asymp\frac1{\log B}.
$$
A finite fixed modulus has its own inverse trace and need not have a matching lower bound. In particular the statement about a budget $\exp(\Theta(1/\epsilon))$ is a worst-case and sparse-limit assertion. It concerns $B_*=\delta G$, with $X\to\infty$ already taken in defining the error.

The upper proof modifies a small proportion of the points to control a trigonometric interpolation polynomial. The lower proof turns a regularized inverse into a distribution on subsets and tests the zeros of their cardinal functions by Jensen's formula. The two proofs can be checked separately.

## 1. A finite interpolation bound

Let $n$ distinct points $x_j$ lie on a circle of length $n$, $V_{kj}=n^{-1/2}e^{-2\pi i k x_j/n}$, $0\le k<n$, and $Q=V^*V$. Write $J(Q,t)=n^{-1}\mathrm{tr}\,[t(Q+tI)^{-1}]$. For a subset $I$ let $Q_I$ be the corresponding principal submatrix. Interlacing and positivity give
$$
 J(Q,t)\le 1-|I|/n+\frac t n\,\mathrm{tr}\, Q_I^{-1}. \tag{2}
$$
The diagonal $(Q_I^{-1})_{ii}$ is the least possible $\int_0^n |f(x)|^2dx$ for a polynomial $f(x)=n^{-1/2}\sum_{k=0}^{n-1}c_k e^{-2\pi i k x/n}$ taking value 1 at $x_i$ and 0 on the other points of $I$. This follows by least squares and orthogonality. Deleting points in (2) controls a spectral trace. Simply ignoring those sample locations in the original filter error would not justify (2).

Take the arithmetic points $x_j=\delta a$ on length $d$ and fix a large dyadic integer $R$. We can work on a length $n$ divisible by $R$, $n\ge4R$, by repeating this configuration $M=n/d$ times with $M$ an integer. Indeed taking the unitary Fourier transform in the copy index $0,\ldots,M-1$ splits the Fourier matrix into blocks indexed by the frequency modulo $M$. Each block is the original matrix up to unitary column phases. Thus $J(Q,t)$ is exactly unchanged. A common random rotation also preserves its value.

We show that, after the rotation, there is a subset $I$ satisfying
$$
 \mathbb E(1-|I|/n)\ll R^{-1/2},\qquad
 (Q_I^{-1})_{ii}\le\exp(C\sqrt R)\quad(i\in I). \tag{3}
$$

### 1.1. Counts under rotation

For a fixed interval of integer length $r\ge1$ on the rotated circle let $N$ count its original points. Then
$$
 \mathbb E|N-r|^8\ll r^4. \tag{4}
$$
Condition on the fractional offset of the lattice. The interval covers $h=\lfloor r/\delta\rfloor$ or $\lceil r/\delta\rceil$ consecutive sites with uniform starting residue modulo $W$. The eighth centered moment is $O(h\delta+(h\delta)^4)$ by [Montgomery–Vaughan, *On the distribution of reduced residues*](https://annals.math.princeton.edu/1986/123-2/p04), as stated in [Bloom–Kuperberg, §1.1](https://arxiv.org/pdf/2312.09021#page=1). One may first subtract complete periods. Since $|h\delta-r|\le1$, this proves (4). Independent uniform points satisfy the same estimate by expanding the eighth power of a sum of centered indicators, as each surviving monomial uses at most four distinct indices.

The other input is that the fraction of original points with a neighbor at distance $<R^{-1/2}$ is $O(R^{-1/2})$ by the [mean pair bound](spectral-limit.md). This holds in expectation for independent points.

### 1.2. Modify the configuration in short intervals

Partition into half-open blocks of length $R$. Set $\tau(r)=R^{1/4}r^{1/4}$ for $1\le r\le R$. Call a dyadic cell of length $\ell$ good if all its dyadic subcells, itself included, of lengths $r\ge1$ have original count within $\tau(r)$ of $r$. By (4) and a union bound,
$$
 \Pr(\text{cell fails})\ll\sum_{r\le\ell,\ {\rm dyadic}}\frac{\ell}{r}
 \frac{r^4}{\tau(r)^8}\ll (\ell/R)^2 .
$$
Stop on good cells. Bisect a failing cell until a unit cell, where we stop in all cases. We will build an auxiliary multiset $Y$ of exactly $n$ points. On each final cell, in coordinates $[0,\ell)$, require mass $\ell$ and first moment $\ell^2/2$. Every inserted point will be called a filler. Fillers need not occur in the final subset $I$.

On a good cell every interval of length $s\in[1,\ell]$ has discrepancy $O(\tau(s))$. Decompose into at most two dyadic intervals at each scale and at most two partial unit intervals. The geometric series converges and a unit interval contains at most $1+\tau(1)$ points. In particular the discrepancy of any prefix is at most $12\tau(\ell)$, by using just one interval per scale for the prefix and one partial unit.

- If $\ell\le512\tau(\ell)$, replace the whole cell by the $\ell$ unit midpoints. Do the same on a failed unit cell.
- Otherwise let $D=\lceil256\tau(\ell)\rceil$. From the original $N$ points retain exactly $l=\ell-D$ in increasing order by retaining index $i$ when $\lfloor il/N\rfloor$ increases. Here $0<l\le N$. The retained count on a prefix of length $s$ differs from $ls/\ell$ by at most $14\tau(\ell)$, using $|N-\ell|\le\tau(\ell)$ and integer rounding. Integrating the prefix discrepancy shows that the retained first moment differs from $l\ell/2$ by at most $14\ell\tau(\ell)$. Place $D$ equally spaced midpoints of equal subintervals of an interval of length $\ell/2$ centered so that their mean corrects this moment exactly. The center moves from $\ell/2$ by at most $14\ell\tau(\ell)/D<\ell/8$, so the fillers lie inside.

On any good cell the number of removed and inserted points is $O(\tau(\ell))$. The new discrepancy on an interval of length $1\le s\le\ell$ is still $O(\tau(s))$. Indeed thinning multiplies the original count by $l/N$ up to an error of two, while the drift and the filler count cost $O(1+s\tau(\ell)/\ell)=O(\tau(s))$. Whole-cell replacement by midpoints also satisfies this. An arbitrary interval of length $s\in[1,R]$ meets at most two partial final cells, the full ones having zero discrepancy. Partial pieces shorter than 1 cost $O(\tau(1))$. Thus the bound holds everywhere after modification, and any interval shorter than 1 contains $O(\tau(1))$ points.

A cell of length $\ell<R$ can be final only if its parent failed. The expected total edits per unit length on good cells are bounded by
$$
 O\left(\frac{\tau(R)}R+\sum_{\ell<R,\ {\rm dyadic}}
 \frac{\tau(\ell)}{\ell}(\ell/R)^2\right)=O(R^{-1/2}).
$$
Failed unit cells add $O(R^{-7/4})$ by Hölder, (4) and their failure probability $O(R^{-2})$. No independence between neighboring cells is needed.

### 1.3. Bound a logarithmic potential

For circular distance $s_*=\|s\|_n$, set
$$
 L_h(s)=\log|2\sin(\pi(s+ih)/n)|,\qquad
 P_h(x)=\sum_{y\in Y}L_h(x-y).
$$
For $1\le h\le n/2$, $|L_h^{(j)}(s)|\ll(h+s_*)^{-j}$ for $j=1,2$, by the sine formula. The integral of $L_h$ over a period is $\pi h$, by factoring out $e^{\pi h/n}$ and averaging the convergent series for $\log(1-z)$ with $|z|<1$. We claim
$$
 \sup_x |P_1(x)-\pi|\ll\sqrt R. \tag{5}
$$

Let $\sigma=\sum_{y\in Y}\delta_y-dx$. Its cumulative discrepancy $F$ starts and ends at zero in every final cell. Its integral over each such cell is zero by the first moment condition. Thus $F$ has a periodic primitive $G$ vanishing at all those boundaries. We have $\|F\|_\infty\ll\sqrt R$, $\|G\|_\infty\ll R^{3/2}$. Integrate $L_1$ against $\sigma$ by parts once on the circle. On $|s|\le R$ one can subtract $F(x)$ from $F(x-s)$ since $L_1'$ is odd. The bound from §1.2 gives cost
$$
 \ll\tau(1)+\int_1^R \tau(s)\,\frac{ds}s\ll\sqrt R.
$$
On the remaining arcs use the original $F$ and integrate once more. The endpoint terms and the integral cost $\ll R^{3/2}(R^{-1}+\int_R^\infty s^{-2}ds)\ll\sqrt R$. This proves (5). Matching first moments avoids a logarithm depending on the size of the circle.

### 1.4. Recover the retained columns

Use for $I$ those original points still present in $Y$ which have no other original within $R^{-1/2}$ and no filler within $R^{-1/2}$. For the filler test there are at most three otherwise eligible points per filler, by their mutual separation. The preceding counts prove the first assertion of (3). Points excluded only at this step remain in the product below. Repeated fillers are harmless.

For $i\in I$, the difference between the height-one and real log products with the $i$th factor omitted is
$$
 \sum_{y\in Y,\ y\ne x_i}\frac12\log\left(1+
 \frac{\sinh^2(\pi/n)}{\sin^2(\pi(x_i-y)/n)}\right)
 \ll \tau(1)(1+\log R)\ll\sqrt R .
$$
Indeed the nearest points cost $O(1+\log R)$ each by separation, the other unit shells cost $O(j^{-2})$ per point, and all unit intervals have $O(\tau(1))$ points. Since $L_1(0)=-\log n+O(1)$, (5) yields
$$
 \prod_{y\ne x_i}|2\sin(\pi(x_i-y)/n)|\ \ge n e^{-C\sqrt R}.
$$
At an arbitrary real $x$ the analogous numerator is at most the height-one product with this factor omitted, hence at most $n e^{C\sqrt R}/(1+\|x-x_i\|_n)$. The quotient, multiplied by $e^{-\pi i(n-1)(x-x_i)/n}$, is a polynomial with the required frequencies and cardinal data on $I$. The square of the distance envelope is integrable with an absolute bound on every circle. This proves (3).

Combining (2) and (3) and averaging the rotation,
$$
 J_W(\pi,t)\ll R^{-1/2}+t e^{C\sqrt R}.
$$
Take $\sqrt R$ comparable to a sufficiently small constant times $\log(1/t)$, rounding $R$ down to a power of two. This proves the uniform upper bound. By interlacing it even gives $J_W(\pi\alpha,t)\le(1-\alpha)_++O(1/\log(1/t))$ for every $\alpha>0$. Via (3) in [the limiting-law note](spectral-limit.md), or its finite version, this gives the same uniform upper bound on the excess error with $\log B$ in the denominator. Indeed the dual supremum only requires $0<t\le1/B$.

## 2. A lower bound from local excesses

It suffices to work with independent uniform points on the circle, since [the comparison theorem](spectral-limit.md) gives the same limit for reduced residues at each fixed $t>0$. Write $\bar J=\mathbb E J(Q,t)$. The argument also gives a finite estimate when $n$ is sufficiently large in terms of $t$.

### 2.1. Choose a subset with exact interpolation data

Conditionally on the distinct points, draw a subset $I$ with probability
$$
 \Pr(I\mid Q)=\frac{\det Q_I\ t^{n-|I|}}{\det(Q+tI_n)}.
$$
The empty determinant is one. Expansion by principal minors normalizes the distribution. A logarithmic derivative in $t$ gives $\mathbb E(n-|I|\mid Q)=nJ(Q,t)$. More importantly, putting $b_i=(Q_I^{-1})_{ii}$ for $i\in I$,
$$
 \mathbb E\left(\sum_{i\in I} b_i\,\middle|\,Q\right)=\frac{nJ(Q,t)}{t}.
$$
To check this, multiply by $\det Q_I$, delete the $i$th row and column by the cofactor identity, and reindex by $I\setminus\{i\}$. Each smaller subset $T$ occurs $n-|T|$ times and its power of $t$ has decreased by one. This calculation uses no independence of the deletions.

### 2.2. Crowding forces energy or deletions

For $1\ll R<n/2$ put $w_{ij}=\log^+(R/\|x_i-x_j\|_n)$ for $i\ne j$ and $D_i=\sum_{j\ne i}w_{ij}$. For a well-defined minimum-norm interpolant at $i\in I$, multiply by the centering phase $e^{\pi i(n-1)(z-x_i)/n}$. The resulting entire function $f$ has $f(x_i)=1$, zeros at all translates of other retained points by multiples of $n$, and by Cauchy–Schwarz
$$
 |f(x+iy)|\le\sqrt{b_i}\,e^{\pi |y|}.
$$
Jensen's formula on the disk of radius $R$ about $x_i$ bounds the weighted count of its zeros by the mean boundary logarithm, so
$$
 D_i-\sum_{j\notin I}w_{ij}\le 2R+\tfrac12\log b_i. \tag{6}
$$
Indeed the mean of $\pi R|\sin\theta|$ is $2R$. Radii meeting a zero follow by a limit.

Conditioned on $x_i$, the $n-1$ terms of $D_i$ are independent with $h$th raw moment $2R h!/n$ for integers $h\ge1$. The moment follows by integrating $\log^h(R/s)$ on $(0,R)$. Thus $\mathbb E D_i=2R(1-1/n)$, $\operatorname{Var}(D_i)\asymp R$ and the centered fourth moment is $O(R^2)$ when $n\ge 4R$ and $R\ge1$, by the centered independent sum expansion. There exist absolute $p,c>0$ such that for large $R$ and $n\ge4R$,
$$
 \Pr(D_i\ge2R+c\sqrt R)\ge p.
$$
For detail, if $Z=D_i-\mathbb E D_i$ then $\mathbb E|Z|\ge(\mathbb E Z^2)^{3/2}/(\mathbb E Z^4)^{1/2}\gg\sqrt R$ by Hölder. The positive part gets half this mean. Cauchy–Schwarz above a sufficiently small multiple of $\sqrt R$ gives the probability claim, since the shift of the mean is at most $1/2$.

A crowded point in this event is either deleted, retained with $b_i\ge e^{c\sqrt R}$, or, by (6), has lost at least $c\sqrt R/2$ of neighbor weight. Expected fractions in the first two cases are bounded by $\bar J$ and $e^{-c\sqrt R}\bar J/t$. The total lost weight summed over retained points is at most $\sum_{j\notin I}D_j$. By Cauchy–Schwarz over points and randomness its expectation divided by $n$ is at most
$$
 2R\bar J+O(\sqrt{R\bar J}).
$$
This accounts for the possibility that the subset preferentially deletes precisely the most crowded points. Consequently
$$
 p\le\bar J+e^{-c\sqrt R}\bar J/t+C(\sqrt R\,\bar J+\sqrt{\bar J}).
$$
Choose $\sqrt R=(2/c)\log(1/t)$ and take $n\to\infty$ with $t$ fixed. Since $\bar J\to J_1(t)$, the inequality forces $J_1(t)\gg1/\log(1/t)$, as claimed.

## 3. Interpret the bounds

For any probability law on $[0,\infty)$ and its transform $J$,
$$
 J(s^2)-s\le \mu([0,s])\le 2J(s)\qquad(0<s<1).
$$
For the left inequality, outside the interval the integrand is at most $s$. For the right, on the interval it is at least $1/2$. This proves the assertion about the spectral tail. It also implies an infinite limiting negative log moment by the layer-cake integral. There is no atom at zero.

For the energy lower bound use the dual inequality with $t=B^{-2}$ to get $E_1(B)\ge J_1(B^{-2})-1/B$. Together with §1.4 this proves (1). The same argument and rank interlacing give a transition region of width at least a constant times $1/\log B$ around $\alpha=1$ in which the excess over $(1-\alpha)_+$ is still of order $1/\log B$. Explicitly $E_\alpha(B)-(1-\alpha)_+\ge E_1(B)-|\alpha-1|$.

The lower proof used the sparse limit through the random comparison. It makes no prediction of a universal numerical prefactor for the small moduli in the original experiment.

## 4. Numerical checks and limitations

Run `python -B scripts/check_spectral_limit.py`. The [script](../scripts/check_spectral_limit.py) checks the centered real representation, replication, the two principal-minor identities by enumeration of 256 subsets, and 5,120 finite instances of (6). It uses singular values of real sine and cosine rows to reduce loss of precision at small $t$. The [seeded output](spectral-check.txt) records sample sizes and Monte Carlo standard errors.

| Critical matrix | $J(10^{-2})$ | $J(10^{-6})$ | $J(10^{-14})$ |
|---|---:|---:|---:|
| Uniform phases, $n=480$, 40 trials | 0.24467 | 0.11642 | 0.05591 |
| Uniform phases, $n=1440$, 16 trials | 0.24069 | 0.11520 | 0.05531 |
| Reduced residues, $W=2310$, $n=480$ | 0.06734 | 0.000889 | $1.04\times10^{-11}$ |

The arithmetic example is far from the random limit on this range. Its $J(t)/t$ tends to $\delta L_W\approx1038.65$ as $t$ decreases at this *fixed* $W$. At $n=1440$ the random mean of $J(t)\log(1/t)$ goes from 1.11 to 1.78 across the table. This experiment neither identifies a limiting constant nor estimates the rate of approach as $\delta\to0$. The proof of (1) uses both limits in a specified order.
