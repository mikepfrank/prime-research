# A smaller matrix from a finite critical-line hypothesis

Conditional candidate argument, 29 December 2026. This variant of [the zero-only estimator](zero-only.md) keeps the leading zero height $2\pi n/\log n$. It reduces the matrix size and the sufficient input precision at the cost of a weaker error exponent. The [reading note on the point model](flow-trace.md) motivated the question. No result from that corpus is assumed beyond the explicit hypothesis below.

## Statement

Put $L=\log n$ and choose any $w=w(n)\to\infty$ with $w\le L$. For a given $n$ assume all nontrivial zeta zeros with $0<\Im\rho\le H$ lie on the critical line, where

$$
 H=32\sqrt{n/w}.
$$

Use the same moments and estimator as in (1)–(2) of the [longer proof](zero-only.md), with

$$
 R=\sqrt n\,Lw,\quad a=R/n,\quad N=R/L=\sqrt n\,w,\quad
 h=Nw^{-1/4},\quad d=\lceil2N+h\rceil,\quad
 q=\lceil h\rceil,\quad T=(\pi d+4h)/a.
$$

For all sufficiently large $n$ satisfying the hypothesis, the proposed conclusion is

$$
 0\le\widehat\Lambda(n)-\Lambda(n)\le e^{-h/3},\qquad
 d\sim 2\sqrt n\,w,\qquad T\sim 2\pi n/L.
$$

For example $w=\log\log n$ gives a matrix of order $\sqrt n\log\log n$. The original choice has order $n^{3/5}/\log n$. This comparison is asymptotic. **The estimator still needs the complete list through $T$**, including the real parts above $H$ and all multiplicities. Only the proof of the local counting estimate uses the shorter height $H=o(T)$.

## Counting in the window

Let $v(x)=a^{-1}\log(x/n)$. Uniformly over intervals $I\subset[-1,1]$ we claim

$$
 \sum_{v(m)\in I}\Lambda(m)=R|I|+O(R/\sqrt w).
 \tag{A}
$$

Work in $u=\log(x/n)$ and put $b=a/\sqrt w$, $k=\lceil L\rceil$. Convolve a fixed smooth nonnegative probability bump rescaled to $[-b/2,b/2]$ with $k$ copies of the uniform probability density on $[-b/(2k),b/(2k)]$. The resulting smooth probability kernel $J$ is supported in $[-b,b]$. Expand or contract $aI$ by $b$ at each end, using the empty set if necessary. Convolve each new indicator with $J$ to obtain a majorant and minorant $g$ of the original indicator, valid with either endpoint convention.

For either choice take $f(x)=g(\log(x/n))$. Its Mellin transform is

$$
 F(s)=n^s\int g(u)e^{su}\,du,\qquad
 F(1)=R|I|+O(nb+na^2).
$$

Indeed the area changes by at most $2b$ and the support is in $|u|\le a+2b$. For $s=\beta+i\gamma$, $0\le\beta\le1$, the interval contributes $O(a)$, the bump contributes $O((1+b|\gamma|)^{-2})$ by two integrations by parts, and the boxes together contribute at most

$$
 e^{b/2}\min\left(1,\frac{2k}{b|\gamma|}\right)^k .
$$

This follows by evaluating each box transform as $\sinh(sb/(2k))/(sb/(2k))$ and also bounding it by its absolute integral. For $|\gamma|>H$ the ratio is at most $1/8$ eventually since $bH=32L$. The zero count on dyadic intervals gives

$$
 \sum_\rho(1+b|\Im\rho|)^{-2}\ll b^{-1}\log(2/b).
$$

Split the sum at $H$, using conjugation and the critical-line hypothesis below it, and only $\Re\rho\le1$ above it. Hence

$$
 \sum_\rho |F(\rho)|\ll
 (\sqrt n+n8^{-k})\,a b^{-1}L\ll R/\sqrt w.
$$

The [smoothed explicit formula, Exercise 22(iii)](https://terrytao.wordpress.com/2021/02/12/246b-notes-4-the-riemann-zeta-function-and-the-prime-number-theorem/) gives the arithmetic sum as $F(1)-\sum_\rho F(\rho)-\int f(x)/(x^3-x)\,dx$, the integral over the support near $n$ being $O(R/n^3)$. Since $nb=R/\sqrt w$ and $a\sqrt w=o(1)$, the two bounds imply (A) by positivity.

Proper prime powers up to $2n$ number $O(\sqrt n+n^{1/3}L)$ by separating squares. Primes in the window have log weight $L+O(a)$. Dividing (A) by $L$, accounting for proper powers and omitting the center, gives for the list $\mathcal P_n$ of §3 of the longer proof

$$
 \#(\mathcal P_n\cap I)=N|I|+O(N/\sqrt w).
 \tag{B}
$$

## Controlling the polynomial

The degree of the product $P_0$ in §3 is at most $d$ eventually by (B). To bound its norm for arbitrarily slow growth of $w$, truncate $\log|z-e^{i\pi s}|$ from below at $-\log w$. On $[-1,1]$ its truncated integral is $O(1/w)$ by the zero mean of the untruncated logarithm and integration near the singularity. Its variation and supremum in absolute value are $O(\log w)$. Thus (B) bounds the absolute value of each truncated sum by $O(N\log w/\sqrt w)$ uniformly on the circle.

For the numerator this gives an upper bound. To undo truncation in the denominator let $A(t)$ count the listed points with $|s|\le t$. Since $|1-e^{i\pi s}|\ge2|s|$ on the interval, the cost is bounded by $\int_0^{1/(2w)} A(t)\,dt/t$. For $t<R^{-1/2}$ there are $O(\sqrt R)$ integers in range and none on the list for $t<c/R$ with an absolute $c>0$. This portion costs $O(\sqrt R L)$. For $R^{-1/2}\le t\le1$ the upper sieve of [§6](zero-only.md) gives $A(t)\ll Rt/\log(Rt)\ll Nt$ since $\log(Rt)\gg L$. We obtain

$$
 \log\|P_0\|_\infty\ll N\log w/\sqrt w+\sqrt R L+N/w=o(h).
$$

Here $\log w=o(w^{1/4})$ and $w\le L$. This proves the replacement for (6).

## Returning to the estimator

In §2 of the [longer proof](zero-only.md), $1/a=\sqrt n/(Lw)$ remains polynomially bounded, $a=o(1)$ and $h/L\to\infty$. Thus the Gaussian moment error remains at most $e^{-h}$. In §4 the shell bound is still $e^{-h+O(L)}$, and the regularization and moment errors cost at most $(e^{-h/2}+(d+1)e^{-h})e^{o(h)}$. The lower bound follows from the same positive definite comparison. This yields the stated error, with $O(h)$ bits per zero sufficient under the input and arithmetic conventions of §5.

For comparison, [Büthe, Theorem 2, equation (7.2)](https://arxiv.org/pdf/1410.7015#page=13) already allows the original §§1–5 argument with $R=\sqrt n\,L^3$ if RH holds through $5\sqrt{n/L}$. Indeed each endpoint $x=ne^{O(R/n)}$ then satisfies $4.92\sqrt{x/\log x}\le5\sqrt{n/L}$ eventually, and the endpoint errors in $\pi(x)$ are $O(\sqrt n L)=O(N/L)$. The smoothing in (A) estimates the interval directly and allows smaller $R$ with the stated change to the hypothesis. Neither argument gives a numerical starting point or an estimate for the number of prime pairs.
