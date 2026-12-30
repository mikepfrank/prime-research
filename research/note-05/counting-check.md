# A second derivation of the class counts

Check on [the fixed-field formula (4)](fixed-fields.md), 30 December 2026. This argument avoids the multi-Frobenian counting theorem. It still uses ordinary fixed-field Chebotarev and the corresponding Mertens estimate. It checks the main term by another method. Both derivations are part of the same project.

Fix the quotient $K$ for one target. Write $Z=Z(K)$, $\delta=|Z|/|K|$, $U=U_C$, $L=L_C$ as in the main note. Denote a noncentral class by $D$ and put $\rho_D=|D|/|K|$. For a fixed vector $r=(r_D)$ of nonnegative multiplicities put

$$
 h=\sum r_D,\qquad a_r=\prod_D \frac{\rho_D^{r_D}}{r_D!}.
$$

Let $\mathcal N_r$ be all squarefree numbers outside the excluded primes with exactly this noncentral profile. Include $1$ when $h=0$. For $m$ in this set write $z(m)$ for the product of its central prime images. We first ignore $z(m)$.

## 1. The reciprocal sum

For $u>0$, selecting distinct noncentral primes gives

$$
 F_r(u)=\sum_{m\in\mathcal N_r}m^{-1-u}
 =\prod_{p\in U}(1+p^{-1-u})
 \prod_D e_{r_D}\left((p^{-1-u})_{\operatorname{Frob}_p\in D}\right),
$$

with $e_j$ the elementary symmetric polynomial, applied only to allowed primes. By the [Mertens formula for conjugacy classes](https://arxiv.org/pdf/2103.14747#page=3), $\sum_{p\le y,\ C_p=D}1/p=\rho_D\log\log y+c_D+o(1)$, using classes in $K$. Thus $\sum_{C_p=D}p^{-1-u}=\rho_D\log(1/u)+O(1)$ by partial summation. For $j\ge2$ the contribution of repeated indices in the $j$th power is at most $\binom j2(\sum p^{-2})(\sum_{C_p=D}p^{-1-u})^{j-2}$. The cases $j=0,1$ are exact.

For the central product divide by $\zeta(1+u)^\delta$. In the logarithm, the terms linear in $p^{-1-u}$ converge to their value at $u=0$ by Abel summation since $\sum_p(\mathbf1_{p\in U}-\delta)/p$ converges. Higher powers converge absolutely and uniformly. Hence the ratio tends to $L$. Since $u\zeta(1+u)\to1$,

$$
 F_r(u)\sim L a_r\,u^{-\delta}(\log(1/u))^h .
$$

Consequently

$$
 H_r(X):=\sum_{\substack{m\le X\\m\in\mathcal N_r}}\frac1m
 \sim\frac{L a_r}{\Gamma(1+\delta)}
       (\log X)^\delta(\log\log X)^h.
 \tag{1}
$$

For clarity, here is the limiting argument for this last implication. Give $v=(\log m)/T$ mass $m^{-1}/(T^\delta(\log T)^h)$ for $m\in\mathcal N_r$. Multiply the measure by $e^{-v}$ and push it to $y=e^{-v}\in[0,1]$. Its $j$th moment tends to $L a_r(j+1)^{-\delta}$, for every integer $j\ge0$, by applying the previous estimate at $(j+1)/T$. These are the moments of the pushforward of

$$
 \frac{L a_r}{\Gamma(\delta)} e^{-v}v^{\delta-1}\,dv,\qquad v>0.
$$

Convergence of total masses and polynomial approximation on $[0,1]$ give weak convergence. Integrate $y^{-1}\mathbf1_{[e^{-1},1]}(y)$, extended by zero near $0$. Its only discontinuity has zero limiting mass. Taking $T=\log X$ yields (1).

## 2. Distinguish one factor with a logarithmic weight

Fix $z\in Z$ and sum $\log n$ over $n\in\mathcal N_r$, $n\le X$, $z(n)=z$. Call this sum $V_{r,z}(X)$. Expand $\log n$ as a sum of $\log p$ over its distinct prime divisors. The terms with a distinguished central prime are

$$
 \sum_{\substack{m\le X\\m\in\mathcal N_r}}
 \ \sum_{\substack{p\le X/m,\ p\nmid m\\ C_p=z\,z(m)^{-1}}}\log p,
$$

where a central element denotes its singleton class. Dropping $p\nmid m$ costs at most $X\sum_p(\log p)/p^2=O(X)$. The [fixed-field prime asymptotic](https://arxiv.org/pdf/1803.02823#page=1) and partial summation give $\sum_{p\le y,C_p=g}\log p\sim y/|K|$, uniformly among the finitely many central $g$. For $m\le X/Y$ the relative error is bounded by a quantity tending to zero as $Y\to\infty$. For larger $m$ use the bound $O(X/m)$ and (1), which gives $H_r(X)-H_r(X/Y)=o(H_r(X))$ for each fixed $Y$. Take $X$ to infinity first.

Terms with a distinguished noncentral prime in $D$ can contribute at most $O(X H_{r-e_D}(X))$ when $r_D>0$. Here $e_D$ is a unit vector. These terms are negligible by (1). Also $H_r(X)\to\infty$ since $\delta>0$. We conclude

$$
 V_{r,z}(X)\sim \frac{X}{|K|}H_r(X).
$$

The unweighted count lies between $V_{r,z}(X)/\log X$ and $X^{1-\epsilon}+V_{r,z}(X)/((1-\epsilon)\log X)$ for any fixed $0<\epsilon<1$. Let $\epsilon$ decrease to zero after taking limits. The resulting main term agrees with [formula (4)](fixed-fields.md) after summing the admissible profiles with their unique central products and differencing endpoints.

**Checks on normalization.** With $K$ trivial, $S$ empty and $r$ empty, $L=1/\zeta(2)$ and the answer is the squarefree density. With $K$ abelian, the additional factor is $1/|K|$ in each class. Both checks require the factor $1/\Gamma(1+\delta)$ in (1) and the central singleton prime density $1/|K|$ in the second step.
