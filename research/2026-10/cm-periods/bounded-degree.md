# Bounded-degree approximation for CM elliptic periods

This conditional draft relies on the cited manuscript’s analytic inputs and the transfer estimates stated below.

**The strongest extension I can justify is broader than the general-CM power theorem suggested earlier: a bounded-degree algebraic-approximation theorem, which then gives irrationality-measure bounds for every rational function of a real CM elliptic period.**

The argument combines three ingredients: their interpolation machinery, a resultant–Mahler-measure replacement for the Kummer-root argument, and our exact collision summation and convex optimization.

I will distinguish the status carefully. The new arithmetic and combinatorial arguments below are elementary and are supplied explicitly. The resulting period theorem is **proved relative to the paper’s stated interpolation and analytic-transport results**; I have not independently certified all their geometric foundations, formalized this extension, or established its priority in the literature.

## 1. The principal extension

Let $E/\mathbb Q$ be a nonsingular CM elliptic curve, let $\eta$ be a nonzero rational invariant differential, and let $\omega\ne0$ be a real period. For a real algebraic number $\alpha$, write $H(\alpha)$ for the maximum absolute coefficient of its primitive integral minimal polynomial.

### Extension theorem, relative to the manuscript’s inputs

There is a constant $C_\omega>0$ such that, for every integer $d\ge1$, there is a threshold $H_0(d)$ satisfying
$$
\boxed{
|\omega-\alpha|
>
H(\alpha)^{-C_\omega d\lceil\log(2d)\rceil}
}
\tag{1}
$$
for every real algebraic $\alpha$ with
$$
[\mathbb Q(\alpha):\mathbb Q]\le d,
\qquad H(\alpha)\ge H_0(d).
$$

Consequently, for every nonconstant rational function
$$
R(X)=\frac{P(X)}{Q(X)}\in\mathbb Q(X),
\qquad
D=\max(\deg P,\deg Q),
$$
written in lowest terms,
$$
\boxed{
\mu(R(\omega))
\le C_\omega D\lceil\log(2D)\rceil.
}
\tag{2}
$$

The exponent constant can be chosen independently of the coefficients of $R$. The approximation threshold is allowed to depend on $R$.

In particular,
$$
\boxed{
\mu(\omega^n)\ll_\omega n\log(2n)
}
\tag{3}
$$
for **every real CM period covered by Theorem A**, not just the lemniscate period. The manuscript explicitly restricts its power theorem to the latter.

The crucial point is that (1) is genuinely stronger than $\mu(\omega)=2$. We are not making the invalid inference that a sharp rational-approximation theorem automatically controls powers or polynomial values.

---

## 2. The arithmetic improvement: replace Kummer roots by a resultant

This is the main new step.

### A reusable resultant lemma

Let $F$ be an imaginary quadratic field, let $\alpha\in\mathbb R$ be algebraic of degree $s$, and write its primitive integral minimal polynomial as
$$
f(X)=a_s\prod_{j=1}^{s}(X-\alpha_j),
\qquad \alpha_1=\alpha.
$$

Suppose $\Delta(X)\in F[X]$, with
$$
\Delta(\alpha)\ne0,\qquad \deg\Delta\le E,
$$
and suppose that, for some positive integer $\mathcal D$,
$$
\mathcal D\Delta(X)\in\mathcal O_F[X].
$$

Assume also that, at the other conjugates,
$$
|\Delta(\alpha_j)|
\le B\max(1,|\alpha_j|)^E
\qquad (j\ge2).
$$

Then
$$
\boxed{
|\Delta(\alpha)|
\ge
\mathcal D^{-s}B^{-(s-1)}\mathcal M(f)^{-E},
}
\tag{4}
$$
where
$$
\mathcal M(f)=|a_s|\prod_{j=1}^{s}\max(1,|\alpha_j|)
$$
is the Mahler measure.

**Proof.** Because $\alpha$ is real and $F$ is imaginary quadratic,
$$
[F(\alpha):F]=[\mathbb Q(\alpha):\mathbb Q]=s.
$$
Thus $f$ remains irreducible over $F$. Since $\Delta(\alpha)\ne0$,
$$
\operatorname{Res}(f,\mathcal D\Delta)\ne0.
$$
This resultant is an algebraic integer in an imaginary quadratic field, so its complex absolute value is at least one. If $e=\deg\Delta\le E$,
$$
1
\le
|a_s|^e\mathcal D^s
|\Delta(\alpha)|
\prod_{j=2}^{s}|\Delta(\alpha_j)|.
$$
Applying the assumed conjugate bounds and using $e\le E$ gives (4). $\square$

The elementary estimate
$$
\mathcal M(f)\le \sqrt{s+1}\,H(f)
\tag{5}
$$
follows from Jensen’s formula and the $L^2$ norm of $f$ on the unit circle.

**Why this matters:** we pay for the *product* of the conjugate sizes, not a worst-case bound raised to the field degree. That is precisely how we avoid an unnecessary factor of $d$ in the leading height term.

### Applying it to the interpolation determinant

Use the general-CM origin chart and the one-additive-coordinate specialization of the paper’s interpolation theorem. Its local series have the properties
$$
U(t)\in\mathbb Z[[t]],
\qquad
j[t^j]L(t)\in\mathbb Z.
$$
The required arbitrary-center interpolation is Corollary 13.5; the general-CM analytic transport is supplied in Section 16.

Let $T$ denote the large interpolation cutoff, $M$ the number of rows, and
$$
w=\lceil\log H(\alpha)\rceil.
$$

Select a nonzero minor at centers $\lambda_j\alpha$. Now keep those exact columns and replace $\alpha$ by an indeterminate $X$, obtaining a determinant polynomial $\Delta_T(X)$.

If $\ell_c$ are the selected columns’ additive degrees and $\beta_r$ the rows’ additive derivative orders, put
$$
E_T=\sum_c\ell_c-\sum_r\beta_r.
$$
Every nonzero determinant term has the same total grade $E_T$. Consequently,
$$
E_T\ge0,\qquad \deg\Delta_T\le E_T.
\tag{6}
$$

Write
$$
\overline W_T=\frac{w}{MT}\sum_r\beta_r.
$$
The source-degree budget gives
$$
E_T\le \frac{MT}{w}(1-\overline W_T).
\tag{7}
$$

The degree-aware denominator construction applies coefficientwise to this polynomial determinant:
$$
\mathcal D_T^M\Delta_T(X)\in\mathcal O_F[X],
$$
with
$$
\frac{\log\mathcal D_T}{T}
\ll
\frac{1+\log(1/\theta)}{v_0}.
\tag{8}
$$
The underlying clearing lemma depends only on the integration-coefficient denominators and their total order, not on the Kummer equation.

There is also a conjugate bound retaining the exact grade:
$$
|\Delta_T(z)|
\le B_T\max(1,|z|)^{E_T},
\tag{9}
$$
where
$$
\frac{\log B_T}{MT}
\le
\frac{c_{\rm loc}}{v_0}
+\frac{\log(CK)}{w}
+O\!\left(\frac{\log M}{T}\right).
\tag{10}
$$

To see this, choose a small fixed local circle on which all relevant truncations of $U$ and $L$ are bounded by one. Cauchy’s estimate bounds the local coefficient extraction. In every nonzero permutation product, the powers of $\max(1,|z|)$ sum to $E_T$, not to a separately inflated entrywise estimate.

Substituting (6)–(10) into the resultant lemma gives
$$
\frac{\log|\Delta_T(\alpha)|}{MT}
\ge
-(1-\overline W_T)
-
O\!\left(
\frac{d(1+\log(1/\theta))}{v_0}
\right)
-o_w(1)-o_T(1).
\tag{11}
$$

Here $d$ is fixed before $w$ becomes large, and all finite data are fixed before $T\to\infty$.

**The leading term is $-(1-\overline W_T)$, not $-d(1-\overline W_T)$.** This is the decisive arithmetic saving.

It also eliminates the auxiliary denominator radical used in the specialized power argument.

---

## 3. Our collision ideas give a sharper and simpler analytic estimate

There are two improvements here.

### 3.1 Exact summation doubles the leading collision coefficient

Suppose $n$ rows share one analytic tag. A nonzero determinant contribution requires their Taylor indices to be distinct. For $0<r<1$,
$$
\boxed{
\sum_{\substack{h_1,\ldots,h_n\ge0\\h_i\ {\rm distinct}}}
r^{h_1+\cdots+h_n}
=
\frac{n!\,r^{n(n-1)/2}}
{\prod_{j=1}^{n}(1-r^j)}.
}
\tag{12}
$$

To prove this, first order the indices increasingly and write them as
$$
h_j=(j-1)+g_j,\qquad 0\le g_1\le\cdots\le g_n.
$$
The generating function for the gaps gives the denominator; multiplying by $n!$ restores the labelled orderings.

The manuscript’s collision estimate splits the geometric decay into two equal factors and obtains the coefficient $(\log2)/4$.

Using (12) instead gives
$$
\boxed{
\log|\det B_g|
\le
-\frac{\log2}{2}\sum_\tau n_\tau^2
+\text{analytic growth}
+O(M\log M).
}
\tag{13}
$$

The factorials introduced by exact summation contribute only to $O(M\log M)$. The infinite product
$$
\prod_{j\ge1}(1-2^{-j})
$$
is positive, so the denominator products also contribute only a lower-order term.

Thus our earlier exact-index summation **doubles the useful quadratic collision coefficient**, while preserving the required cutoff asymptotics.

### 3.2 Replace the two-case argument by one convex inequality

The displacement and collision contributions can be optimized together.

Let $n_j\ge0$ be the number of rows assigned tag $j$, with
$$
\sum_{j\ge0}n_j=M.
$$
The combined cost is
$$
\mathcal E
=
\kappa\sum_jn_j^2+\nu w\sum_j jn_j,
$$
where $\kappa=(\log2)/2$ is available from (13).

For every such allocation,
$$
\boxed{
\mathcal E
\ge
\frac43\sqrt{\kappa\nu w}\,M^{3/2}
-\nu wM.
}
\tag{14}
$$

**Proof.** For any $\lambda>0$,
$$
\kappa n_j^2+\nu wjn_j
\ge
\lambda n_j-
\frac{(\lambda-\nu wj)_+^2}{4\kappa}.
$$
Moreover, monotonicity gives
$$
\sum_{j\ge0}(\lambda-\nu wj)_+^2
\le
\lambda^2+\frac{\lambda^3}{3\nu w}.
$$
Sum the first inequality and choose
$$
\lambda=2\sqrt{\kappa\nu wM}.
$$
This gives (14). $\square$

The relaxed optimizer is the truncated affine profile
$$
n_j=\frac{(\lambda-\nu wj)_+}{2\kappa}.
$$
This is exactly the convex allocation mechanism we previously identified.

For the one-coordinate triangular row set,
$$
M\sim\frac{K\theta T^2}{2v_0w},
\qquad
\overline W_T\longrightarrow\frac{\theta}{3}.
\tag{15}
$$

Combining the exact tag expansion, (13), and (14), an approximation
$$
|\omega-\alpha|\le H(\alpha)^{-\nu}
$$
therefore yields
$$
\boxed{
\frac{\log|\Delta_T(\alpha)|}{MT}
\le
\varepsilon_{\rm an}
+\nu\overline W_T
-\frac43
\sqrt{\frac{\kappa\nu K\theta}{2v_0}}
+o_T(1).
}
\tag{16}
$$

This replaces the auxiliary low-weight cutoff and two competing branches by one estimate.

### 3.3 A compatible parameter choice

The parameter comparison can now be made quite transparent.

Use the slightly weaker convenient constant $\kappa=1/3$. Choose
$$
K=\left\lceil\sqrt{18v_0}\right\rceil^2.
$$
For $v_0\ge100$,
$$
18\le \frac K{v_0}<20.
$$

Choose a sufficiently large fixed curve-dependent constant $C_1$, and set
$$
w_0=C_1K,\qquad
\theta=\frac{1}{1000C_1v_0},
\qquad
\nu=\frac{12}{\theta}.
\tag{17}
$$

The interpolation conditions hold:
$$
K\theta<1,
\qquad
K\frac{w_0}{v_0}\theta
=
\frac{(K/v_0)^2}{1000}<0.4.
\tag{18}
$$

Meanwhile,
$$
\nu\overline W_T\longrightarrow4,
$$
and the collision term in (16) is at least
$$
\frac43
\sqrt{
\frac{(1/3)\cdot12\cdot18}{2}
}
=8.
$$

Thus the analytic upper bound tends to at most
$$
-4+\varepsilon_{\rm an},
$$
whereas the arithmetic lower bound is at least
$$
-1-\varepsilon_{\rm ar}.
$$
There is ample room for a contradiction.

Finally choose
$$
v_0=A_\omega d\lceil\log(2d)\rceil
\tag{19}
$$
with $A_\omega$ sufficiently large. Because
$$
\log(1/\theta)=O_\omega(1+\log v_0),
$$
the principal arithmetic error in (11) becomes small. Increasing $C_1$ controls the fixed analytic growth term; increasing the height threshold controls the $w^{-1}$ terms; then increasing $T$ controls the cutoff errors.

Since $\nu=12000C_1v_0$, this proves the claimed order
$$
\nu\ll_\omega d\log(2d).
$$

**This gives an actual extension argument, rather than merely suggesting that the power proof should generalize.**

---

## 4. Consequences for polynomial and rational-function values

Let
$$
R=\frac PQ\in\mathbb Q(X)
$$
be nonconstant, of degree $D$, and set $\xi=R(\omega)$.

The relevant CM periods are transcendental; this is also the classical qualitative input recorded in the manuscript. Hence
$$
Q(\omega)\ne0,\qquad R'(\omega)\ne0.
$$
The second assertion follows because the numerator of the derivative of a nonconstant rational function is a nonzero rational polynomial.

Suppose $p/q$ is close to $\xi$. By the local inverse-function theorem, the equation
$$
qP(X)-pQ(X)=0
$$
has a real root $\alpha$ near $\omega$, with
$$
|\omega-\alpha|
\ll_R
\left|R(\omega)-\frac pq\right|.
\tag{20}
$$

Moreover,
$$
[\mathbb Q(\alpha):\mathbb Q]\le D,
\qquad
H(\alpha)\ll_R q.
\tag{21}
$$

The height bound remains valid when $qP-pQ$ is reducible: the primitive minimal polynomial of $\alpha$ is a factor, and the usual coefficient–Mahler bounds control its height by a degree-dependent constant times the height of $qP-pQ$.

Applying (1) to (20)–(21) gives
$$
\mu(R(\omega))
\le C_\omega D\lceil\log(2D)\rceil.
$$

This covers, for example,
$$
\omega^n,\qquad
\omega^2+\omega,\qquad
\frac{\omega^3+2\omega+1}{\omega^2+1},
$$
without separate determinant constructions.

### The distinction from our earlier pullback result

Our previous elementary transfer went in the opposite direction:
$$
R(x)=\omega
\quad\Longrightarrow\quad
\mu(x)\le (\deg R)\mu(\omega),
$$
provided the local derivative is nonzero.

Thus the exponent-two theorem already gives
$$
\mu(\omega^{1/n})\le2n
$$
for a positive real period.

The new resultant argument controls the **forward image**
$$
\omega\longmapsto R(\omega).
$$

That is precisely the direction where knowing only $\mu(\omega)=2$ is insufficient.

---

## 5. An additional exact-exponent extension: rational twists

There is also an immediate strengthening of the family for which the exponent is exactly two.

Work with
$$
E:\quad y^2=x^3+Ax+B,
\qquad \eta=\frac{dx}{2y}.
$$

Let $c>0$ be algebraic and suppose
$$
A/c^4\in\mathbb Q,
\qquad
B/c^6\in\mathbb Q.
\tag{22}
$$
Then
$$
E_c:\quad Y^2=X^3+\frac A{c^4}X+\frac B{c^6}
$$
is a rational CM elliptic curve. Under
$$
X=x/c^2,\qquad Y=y/c^3,
$$
its differential satisfies
$$
\frac{dX}{2Y}=c\,\frac{dx}{2y}.
$$

Therefore $c\omega$ is an actual period of a rationally defined differential on $E_c$. Applying the paper’s Theorem A gives
$$
\boxed{\mu(c\omega)=2.}
\tag{23}
$$
This uses a new rational model, not a supposed invariance under arbitrary algebraic multiplication.

The resulting families are:

| Curve type | Sufficient condition on $c$ | Conclusion |
|---|---|---|
| Any rational CM curve | $c^2\in\mathbb Q_{>0}$ | $\mu(c\omega)=2$ |
| $j=1728$, so $B=0$ | $c^4\in\mathbb Q_{>0}$ | $\mu(c\omega)=2$ |
| $j=0$, so $A=0$ | $c^6\in\mathbb Q_{>0}$ | $\mu(c\omega)=2$ |

In particular,
$$
\boxed{
\mu\!\left(r^{1/4}\Omega\right)=2
\qquad(r\in\mathbb Q_{>0}).
}
\tag{24}
$$

For a real period $\omega_0$ of a rational $j=0$ curve,
$$
\boxed{
\mu\!\left(r^{1/6}\omega_0\right)=2
\qquad(r\in\mathbb Q_{>0}).
}
\tag{25}
$$

Rational Möbius transformations preserve the irrationality exponent, so these also give exact-two statements for
$$
\frac{a\,c\omega+b}{u\,c\omega+v},
\qquad
a,b,u,v\in\mathbb Q,\quad av-bu\ne0.
$$

These are elementary corollaries once Theorem A is accepted, but they substantially enlarge the explicit families.

---

## 6. What this contributes to our programs—and what remains unproved

### The strongest contribution is a common higher-degree theorem

For our irrationality-measure work, the right organizing result is (1), rather than a collection of separate proofs for $\Omega^2,\Omega^3,\ldots$.

It makes the logic modular:
$$
\text{interpolation}
\;+\;
\text{graded denominator control}
\;+\;
\text{resultant bound}
\;+\;
\text{collision optimization}
$$
gives bounded-degree algebraic approximation, which then gives rational-function consequences by elementary height estimates.

The resultant lemma is also reusable in our other determinant constructions. Its applicability, however, requires a nonzero determinant at the algebraic approximant—not merely nonvanishing at the transcendental target. That distinction remains important for the Catalan and $p$-adic programs.

### Our collision machinery improves their proof directly

Exact distinct-index summation and the convex inequality (14) provide a concrete transfer in the other direction: **our earlier analytic ideas strengthen and simplify their determinant upper bound**.

The improvement does not depend on elliptic geometry. Wherever our logarithmic or period constructions have the same “equal tag plus equal Taylor index forces a zero determinant” structure, the same replacement is available.

### The elliptic part of EIT benefits, but not all of EIT

For the elliptic $(3,2)$ sector, the extension applies to quantities that have actually been identified as rational multiples of periods of rational CM curves. It then supplies degree-uniform bounds for rational expressions in those periods.

It does **not** automatically turn general EIT nonvanishing into an irrationality measure. Exponentially weighted periods, mixed periods, and higher-genus targets still require their own quantitative arithmetic and analytic estimates.

In particular, this argument does not yet provide a new bound for $\Gamma(1/5)$, a repair of the $p$-adic zeta constructions, or an improvement of our numerical Catalan bound.

### The logarithmic degree loss remains

I have not obtained
$$
|\omega-\alpha|\ge H(\alpha)^{-C_\omega d}
\quad\text{or}\quad
\mu(\omega^n)\ll_\omega n.
$$

Within the present parameter scheme, the obstruction is identifiable:
$$
\text{arithmetic error}
\asymp
\frac{d\log(1/\theta)}{v_0},
\qquad
\theta\asymp \frac1{v_0},
\qquad
\nu\asymp v_0.
$$
Making the error small therefore leads to
$$
v_0\gtrsim d\log d.
$$

The sharper collision estimate improves constants and removes unnecessary auxiliary parameters, but does not eliminate this logarithm. A linear-degree theorem would require an additional arithmetic saving—most plausibly determinant-level divisibility or a better integral basis exploiting the actual elliptic logarithm, rather than the generic denominator condition $j[t^j]L\in\mathbb Z$.

**The strongest outcome of this attempt is therefore the general-CM bounded-degree approximation theorem and its rational-function corollary, supported by a new resultant argument and a sharper collision estimate.** The exact-two twisting families are immediate additional consequences. None of these arguments establishes $\mu(\omega^n)=2$ for all $n$, but they go materially beyond the two main statements of the manuscript.
