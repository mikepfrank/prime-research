# Forcing the right primes without inspecting a numerator

[Notation and arithmetic inputs](two-tests.md) · [Cost of the original interval](endpoints.md) · [Arithmetic checks](two-test-check.txt)

The two-test construction works by choosing a point that is close to the identity at every prime in an auxiliary numerator. The following alternative needs no such list, even in the conditions on the indices. Three square-denominator tests suffice. The main principle is to check **both** rational coordinates of an expression in the quadratic field. One cannot in general tell from a norm which place supplied its divisibility.

We use the inputs and the meaning of *visible height* from [§1 of the two-test construction](two-tests.md). We give two bounds with distinct dependencies, and a refinement that separates the six linear factors. In particular the assertion about $abc$ in §4 is stated as an additional hypothesis. We have not verified any proposed proof of it.

## 1. A divisibility statement for arbitrary points

Let $R$ be any nonzero element of $\Gamma=2E(F)$ and $k\ge0$ an integer **index**. Set $S=[k+1]R$, and write
$$
 Z=\frac{t(S)}{t(R)}-1,\qquad
 g(Z)=a+bd,\qquad
 \phi(v)=\frac{(4v)^2}{1+(4v)^2},\qquad
 (w_0,w_1,w_2)=(u(R),\phi(a),\phi(a+b)).
 \tag{1}
$$
Require all $w_i$ nonzero. Here $t=-x/y$, $d=(1+\sqrt{13})/2$, and $g(q)=\prod_{c=3,5,7,9,11,13}(16q+c)$. Impose $g(q)\ne0$ and
$$
 \mathcal D(w_i^2/g(q)),\qquad i=0,1,2 .\tag{2}
$$
The function $\phi$ keeps all real values between zero and one for nonzero arguments. At any odd prime $p$ it has the exact property
$$
 v_p(\phi(v))>0\quad\Longleftrightarrow\quad v_p(v)>0.
$$
Indeed a pole of $v$ gives a unit value of $\phi$, and a unit input gives valuation at most zero. Replacing the squared numerator with a first power would let poles pass this test.

**Claim.** For any solution of (2),
$$
 \boxed{M(q)\mid g(k).}\tag{3}
$$

Take $p\mid M(q)$. By the necessary condition on the three denominators, all three $w_i$ have positive valuation at $p$. The first implies there exists a place $\mathfrak p\mid p$ of $F$ with $v_{\mathfrak p}(x(R))<0$, since the norm valuation is a positive weighted sum of the valuations of $1/x(R)$, with residue degrees as weights. Thus $R$ reduces to the identity at this good place. In particular $t(R)$ has positive valuation, and the formal group gives $Z\equiv k\bmod\mathfrak p$.

The other two conditions imply $a\equiv a+b\equiv0\bmod p$, with rational coefficients integral at $p$. Hence $g(Z)\equiv0$ modulo **every** place over $p$. In particular $g(k)\equiv0\bmod\mathfrak p$, proving (3). This argument works even if the reduction of $R$ at the other place above a split $p$ is completely different. The point index does not need to obey any further condition for soundness of (3).

## 2. Completeness with small indices

For a given $k\ge0$, choose $R$ formal at all places over $2g(k)$ with the depth bounds in [equation (6)](two-tests.md), using $N=g(k)$ there and $L=3$. The same product of reduction orders works with the following minor improvement. At an unramified good prime $p\mid g(k)$ of exponent $e$, reaching the formal group and then multiplying by $p^e$ suffices for valuation $e+1$. Thus the index costs at most $9p^{e+2}$ at $p$. In fact $p^{e-1}$ suffices **for (1)–(2)**, since the error in $Z$ is at least quadratic in the parameter. This gives valuation at least $2e\ge e+1$ in $Z-k$. At the finitely many bad or ramified primes choose a fixed multiplier reaching depth at least $v_{\mathfrak p}(p)$ and then use $p^{e-1}$ as well. In this last step each multiplication by $p$ increases the depth by at least $v_{\mathfrak p}(p)$ once at that depth, by the integral series. At 2 choose a fixed depth of at least 3.

It follows that $R=[j]P_0$ can be chosen with
$$
 j\ll9^{\omega(g(k))}g(k)^2\le k^{12+o(1)}\qquad(k\to\infty).
$$
Here $\omega$ counts distinct prime divisors. The improved depth just specified suffices throughout what follows. At each $p\mid g(k)$ we have $g(Z)\equiv g(k)\bmod p^{e+1}$ at every place over $p$, so $a$ and $a+b$ both have valuation $e$. They are both units at 2. The numerators $\phi(a)$ and $\phi(a+b)$ thus have valuations $2e$ at each such odd $p$ and 4 at 2. The first value $u(R)$ also satisfies (3) of the two-test note, by $v_{\mathfrak p}(1/x)=2v_{\mathfrak p}(t)$ in the formal group. This proves (2) for $q=k$ by the sufficient side of the square-denominator lemma. In particular the multiplier $j$ was selected only to show **existence**. The definition does not need a procedure for computing it.

The upshot is a Diophantine relation between $q$ and an integer index $k$, containing the diagonal and forcing the finite bound (3) everywhere. The only index operations so far are nonnegativity, addition and multiplication.

**Why test both coordinates?** Take $Q=(d+1,d+2)$, $R=[10]Q$, $k=5$. The prime 419 splits since the two roots of $d^2-d-3$ modulo 419 are 36 and 384. The valuations at 419 of $u(R),a,a+b,g(5)$ respectively are $2,1,0,0$. Thus the first two numerator supports alone have an extra prime, removed by the last. This is a counterexample to the support implication for just those two expressions. It does not assert a false positive for the entire definition. The [script](../../scripts/check_two_tests.py) checks all three supports in 50 exact cases. Across those cases each of the one-coordinate choices, paired with the norm, retains unwanted primes twice.

## 3. A separate equality check

Keep (2) and require the following comparison at the fixed prime 2, using another pair of points. Choose once and for all a nonzero $W\in\Gamma$ at formal depth $\nu_0\ge3$ over 2. Take
$$
 R_*=[2^L]W,\quad S_*=[k+1]R_*,\quad
 Y_*=\pi_0(t(S_*)/t(R_*))-1 ,
$$
where $\pi_0(a+bd)=a-2b$. Choose a nonzero coefficient $T$ of $t(R_*)$ of smaller valuation as in [the two-test comparison](two-tests.md). One may instead allow **either** nonzero coefficient, since each has valuation at least $L+\nu_0$ and for completeness one can choose the smaller. Require
$$
 rT=q-Y_*,\qquad 4+7r^2=\sum_{i=1}^3 z_i^2 .\tag{4}
$$
Then $v_2(q-k)\ge L+\nu_0$. In the other direction $q=k$ gives (4). Indeed the error in $Y_*$ has valuation at least $2(L+\nu_0)$, and the chosen smaller coefficient has valuation $L+\nu_0$. This is precisely the three-square argument in §5 of the two-test note.

Using the rational-case height theorem, take $L=2A g(k)^{24}+3$ as there. The same argument with (3) then implies $q=k$. A sign choice gives the integers. The visible cost is again $\log\log(e^e H_{\rm vis})\asymp(2+k)^{144}$. The only index operation beyond the ordinary integer equations in this variant is forming a power of two with an index exponent. It is an enumerable relation and can be imposed by DPRM on the integer model. There is no need for calculating elliptic coordinates inside this index predicate.


## 4. What changes with a logarithmic height bound?

**Additional input.** For any fixed $0<\eta<1$ assume
$$
 (2-\eta)\log H(q)\le\log M(q)+O_\eta(1).\tag{5}
$$
The $abc$ inequality over $\mathbb Q$ suffices by the proof of [Bhargava and Burungale, number-field paper, Lemma 5.1](https://arxiv.org/html/2612.08971v2#S5), retaining the coefficient in their last displayed estimate. Use $16q+8$ and the six marks $\pm1,\pm3,\pm5$, translating the variable and marks to include zero. Outside the primes at most 25 a positive contact is unique and the contact product is exactly $M(q)$. A pole contributes no positive contact. The affine change and the finitely many excluded primes cost $O(1)$. More explicitly, the truncated counting inequality for six points gives at least $(4-\eta/2)\log H(q)-O_\eta(1)$ for the logarithmic count with each prime counted once. Twice that count is at most $6\log H(q)+\log M(q)+O(1)$ by the parity of the contacts. These two inequalities give (5).

Now (3) gives, for any fixed $\delta>0$ by choosing $\eta$ small enough,
$$
 H(q)\ll_\delta (2+k)^{3+\delta},\qquad
 |m-kn|\ll_\delta(2+k)^{4+\delta}
 \quad(q=m/n\text{ reduced}).
 \tag{6}
$$
The depth needed for the comparison becomes only logarithmic. We spell out a slightly more precise way to use these digits.

Since the formal series commutes with $(x,y)\mapsto(-x,iy)$ after adjoining $i=\sqrt{-1}$ and this automorphism acts as $t\mapsto it$, only powers of degree $1\bmod4$ occur in $[m]\,(t)$. Consequently $v_2(Y_*-k)\ge4(L+\nu_0)$. This is an identity of formal series in characteristic zero before evaluation. The coefficients of multiplication by an integer are still integral over the original ring. In (4) replace $T$ by $T^4/8$. The necessary precision is now $4(L+\nu_0)-3$, and $q=k$ still leaves three spare digits for the smaller coefficient. Choose $L$ to be the least nonnegative integer with
$$
 2^{4L}\ge C_\delta (2+k)^{4+\delta}
$$
for a large fixed integer constant and a fixed rational $\delta>0$. This is a relation of integer indices, expressible with inequalities and the power-of-two predicate after clearing the rational exponent. The divisibility of $m-kn$ by a larger power of two than its absolute bound proves equality. The indices of $R_*,S_*$ are respectively $O_\delta((2+k)^{1+\delta/4})$ and $O_\delta((2+k)^{2+\delta/4})$.

### Reducing the other point costs

For each $c\in\{3,5,7,9,11,13\}$ choose $b_c\in\{1,3,5,7\}$ such that $b_c c\equiv7\bmod8$. Put $g_c(q)=b_c(16q+c)$. Repeat (1)–(2) for each $g_c$ separately, with its own $R_c,S_c$. For the intended nonnegative integer each $g_c(k)$ is positive and $7\bmod8$, exactly the hypotheses used in §2. A prime $p>25$ with positive odd valuation in $g(q)$ cannot be a pole of $q$. It occurs in exactly one of the six original factors. The corresponding copy of §1 forces $p\mid g_c(k)$, hence $p\mid g(k)$. So (3) still holds, and now the indices of the six $R_c$ can each be taken $\le k^{2+o(1)}$.

To avoid multiplying those indices by $k+1$, fix any integer $D\ge2$. In the integer model represent $k$ by $D$ nonnegative digits in base $b=\lfloor k^{1/D}\rfloor+1$, using $b=2$ for $k=0$. Only the polynomial identity $k=\sum_{j<D}d_j b^j$, nonnegativity and $b\ge2$ need be imposed. At each $R_c$ replace $Z$ by the evaluation of this polynomial on
$$
 Z(v)=t([v+1]R_c)/t(R_c)-1
 \qquad(v=b,d_0,\ldots,d_{D-1}).
$$
At every formal place used for soundness each $Z(v)$ is congruent to $v$. In completeness the same precision as in §2 is retained under polynomial evaluation on integral inputs. Thus the proof still applies. All point indices for these tests can now be taken $\le k^{2+1/D+o(1)}$. Combining this with (6), fixed-degree rational operations and the quadratic growth of canonical height gives the following result.

**Conditional visible bound.** Under (5), for each $\epsilon>0$ there is a fixed version of this direct construction with
$$
 \boxed{\log(2H_{\rm vis})\ll_\epsilon(2+k)^{4+\epsilon}.}
$$
Choose $2/D<\epsilon$ and $\delta/2<\epsilon$. Include the fixed list of evaluation points and rational operations, the three-square variables, and the input in this height. As before it omits the internal realizations of the model arithmetic and of $\mathcal D$. The integer-model representation of the power-of-two predicate also costs auxiliary variables.

## 5. What follows, and what does not

The two tests in the previous note remove extraneous primes by coordinating two points. The three tests here make the support implication automatic at every solution. This second mechanism saves the cost of ensuring simultaneous formal reduction throughout an auxiliary numerator. The improvement is particularly useful with the stronger height input (5).

Even the last bound permits a number of bits exponential in the bit length of $k$. Changing the coordinates or writing the input in a fixed number of smaller blocks can change powers of $k$. No optimality of the exponent 4 is claimed. The [transfer criterion](cover.md) requires polynomial bit length for **all** variables, including those internal to every Diophantine relation.

For example, for any fixed $\alpha>0$ we can use a different system to get an $O_\alpha((2+k)^\alpha)$ visible bit bound under (5). Express the **field input** as a polynomial in a nonnegative integer base and a fixed number $m$ of nonnegative integer digits. Apply the entire definition to the base and each digit separately. All resulting outputs are integers, and for existence we can use base $\lfloor k^{1/m}\rfloor+1$ for $k\ge1$. Choose $m>(4+\epsilon)/\alpha$. The extra field coordinates, including intermediate polynomial values, cost only $O_m(\log(2+k))$ bits. Unlike the digit calculation in §4 this changes which field values are submitted to the integer predicate. Letting $m$ grow with the input would lose the fixed-system requirement.
