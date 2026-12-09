# Green–Hankel estimates for Catalan’s constant

The determinant identities and local nonvanishing statements have different hypotheses from the remaining arithmetic growth problem.

## 1\. A rigorous Green–Hankel theorem

The proposed construction does yield a useful exact theorem. Its strongest feature is that the entire Catalan-dependent determinant reduces to a **rank-one perturbation of a positive rational matrix**\.

Let

$$
m_k=\frac1{(2k+1)^2},
\qquad
b_{ij}=m_{i+j}+m_{i+j+1}.
$$

For $n\ge1$, define

$$
B_n=(b_{ij})_{0\le i,j<n},
\qquad
v_n=(m_0,\ldots,m_{n-1})^T,
$$

and

$$
\boxed{
r_n=v_n^TB_n^{-1}v_n.
}
$$

All entries are rational, and $B_n$ is positive definite.

**Theorem 1.** The following statements hold\:

1. $r_n\in\mathbb Q$ and $0<r_n<G$\.
2. $r_n$ increases strictly to $G$\.
3. The exact determinant identity is
   \\$$
   \\boxed{
   \\det
   \\begin{pmatrix}
   X&amp;v\_n\^T\\
   v\_n&amp;B\_n
   \\end{pmatrix}
   \=\\det(B\_n)(X-r\_n).
   }
   \\tag{1}
   \\$$
4. Its error admits the positive variational representation
   \\$$
   \\boxed{
   G-r\_n=
   \\min\_{\\substack{Q(-1)=1\\\\deg Q\\le n}}
   \\int\_0\^1 Q(u)\^2
   \\frac{-\\log u}{4\\sqrt u(1+u)},du.
   }
   \\tag{2}
   \\$$

### Proof

Consider the positive measure

$$
d\mu(u)=\frac{-\log u}{4\sqrt u}\,du.
$$

It satisfies

$$
\int_0^1u^k\,d\mu(u)=m_k,
\qquad
G=\int_0^1\frac{d\mu(u)}{1+u}.
$$

The matrix $B_n$ is the Gram matrix of $1,u,\ldots,u^{n-1}$ with respect to $(1+u)d\mu$; hence it is positive definite.

Let

$$
P_n(u)=\sum_{j=0}^{n-1}c_ju^j,
\qquad c=B_n^{-1}v_n.
$$

The normal equations give

$$
\int_0^1u^j\bigl[1-(1+u)P_n(u)\bigr]\,d\mu(u)=0
$$

for $0\le j<n$\.

Completing the square gives

$$
\begin{aligned}
G-r_n
&=\int_0^1
\left(\frac1{1+u}-P_n(u)\right)^2
(1+u)\,d\mu(u)\\
&=\int_0^1
\frac{[1-(1+u)P_n(u)]^2}{1+u}\,d\mu(u).
\end{aligned}
$$

Every polynomial $Q$ of degree at most $n$ satisfying $Q(-1)=1$ is uniquely of the form $1-(1+u)P(u)$\. This proves (2).

The Schur complement proves (1), and increasing polynomial approximation spaces give strict monotonicity. Convergence follows from the Chebyshev bound proved next.

Thus the entire theorem is unconditional.

## 2\. We can determine the exact exponential approximation rate

A further improvement is possible: the decay constant in our earlier Chebyshev estimate is optimal.

**Theorem 2.**

$$
\boxed{
\lim_{n\to\infty}(G-r_n)^{1/n}
=(3+2\sqrt2)^{-2}
=17-12\sqrt2.
}
\tag{3}
$$

### Upper bound

Set

$$
Q_n(u)=\frac{T_n(2u-1)}{T_n(-3)},
$$

where $T_n$ is the Chebyshev polynomial.

Since $Q_n(-1)=1$ and $|T_n(2u-1)|\le1$ on $[0,1]$, equation (2) gives

$$
G-r_n\le \frac{G}{T_n(3)^2}.
$$

Because

$$
T_n(3)=\frac{(3+2\sqrt2)^n+(3-2\sqrt2)^n}{2},
$$

we obtain

$$
\limsup_{n\to\infty}(G-r_n)^{1/n}
\le(3+2\sqrt2)^{-2}.
$$

### Lower bound

Fix $0<\delta<1$ and put $L=1-\delta$\. On $[0,L]$,

$$
\frac{-\log u}{4\sqrt u(1+u)}
\ge\frac{\delta}{8}.
$$

For a polynomial $Q$ of degree at most $n$, the shifted Legendre expansion and Cauchy–Schwarz imply

$$
\|Q\|_{\infty,[0,L]}
\le\frac{n+1}{\sqrt L}\|Q\|_{L^2[0,L]}.
$$

The Chebyshev extremal inequality outside $[0,L]$ then yields

$$
|Q(-1)|
\le T_n\left(\frac{3-\delta}{1-\delta}\right)
\frac{n+1}{\sqrt L}
\|Q\|_{L^2[0,L]}.
$$

Applying this to $Q(-1)=1$ in (2), we conclude

$$
G-r_n\ge
\frac{\delta(1-\delta)}
{8(n+1)^2
T_n\left(\frac{3-\delta}{1-\delta}\right)^2}.
$$

Taking $n$\-th roots, then letting $\delta\downarrow0$, gives the reverse bound.

This proves (3).

The precise asymptotic base is therefore

$$
17-12\sqrt2\approx0.0294372515.
$$

The construction completely eliminates analytic cancellation, with the optimal exponential rate for this positive moment problem.

## 3\. A prime-local nonvanishing theorem

This is the strongest additional result of the investigation. The rank-one determinant not only has positive real structure: at prime dimensions, it also possesses an explicit $p$\-adic certificate.

(Proved)

**Theorem 3 — Uniform prime-local nonvanishing.**

Let $p\ge7$ be prime, and put $h=(p-1)/2$\. Then

$$
\boxed{
v_p(r_p)=-2,
\qquad
p^2r_p\equiv
(-1)^h\frac9{10}\pmod p.
}
\tag{4}
$$

Here the congruence is interpreted in the localization $\mathbb Z_{(p)}$\.

Moreover,

$$
\boxed{
v_p(\det B_p)=-2p.
}
\tag{5}
$$

Consequently, for every rational $z$ whose denominator is prime to $p$,

$$
\boxed{
v_p\left(
\det\begin{pmatrix}
z&v_p^T\\
v_p&B_p
\end{pmatrix}
\right)
=-2p-2.
}
\tag{6}
$$

In particular, the determinant never vanishes at any such $z$\.

### Proof

Write

$$
\widetilde B=p^2B_p,\qquad
\widetilde v=p^2v_p.
$$

Both have entries in $\mathbb Z_{(p)}$\. Reduction modulo $p$ gives

$$
\widetilde v\equiv e_h,
$$

and

$$
\widetilde B_{ij}\equiv
\mathbf1_{i+j=h}
+\mathbf1_{i+j=h-1}
+\frac19\left(
\mathbf1_{i+j=3h+1}
+\mathbf1_{i+j=3h}
\right).
\tag{7}
$$

Indeed, for $0\le k\le2p-1$, the only denominators $2k+1$ divisible by $p$ are $p$ and $3p$\. After multiplication by $p^2$, these contribute $1$ and $1/9$, respectively.

Partition the indices into

$$
\{0,\ldots,h\}\sqcup\{h+1,\ldots,2h\}.
$$

Put $\lambda=1/9$\. Then the reduced matrix has diagonal blocks consisting of two adjacent anti-diagonals, together with one off-diagonal coupling of strength $\lambda$, between indices $h$ and $2h$\.

Reversing the columns of each diagonal block makes it unit-bidiagonal. Direct inversion gives

$$
(L^{-1})_{hh}=(-1)^h,
\qquad
(C^{-1})_{h-1,h-1}=-\frac{(-1)^h}{\lambda}.
$$

Taking the Schur complement yields

$$
\boxed{
\det\widetilde B
\equiv
(-1)^h\lambda^h(1+\lambda)\pmod p,
}
$$

and

$$
\boxed{
(\widetilde B^{-1})_{hh}
\equiv\frac{(-1)^h}{1+\lambda}
=(-1)^h\frac9{10}\pmod p.
}
$$

Since $p\ge7$, neither $9$ nor $10$ vanishes modulo $p$\. Thus $\widetilde B$ is invertible modulo $p$\.

It follows that

$$
\begin{aligned}
p^2r_p
&=(p^2v_p)^T(p^2B_p)^{-1}(p^2v_p)\\
&\equiv(-1)^h\frac9{10}\pmod p.
\end{aligned}
$$

This proves (4). The determinant calculation proves (5).

Finally, if $v_p(z)\ge0$, then $v_p(z-r_p)=-2$\. Applying the exact factorization (1),

$$
v_p\left(\det B_p(z-r_p)\right)
=-2p-2.
$$

This proves (6). $\square$

### Why this matters

Litsey's construction relies on a nonvanishing theorem for rational inputs whose denominators are prime to the designated prime. His Proposition 2.1(d) supplies that ingredient for the OpenAI determinant.

We have proved **the analogous nonvanishing property for a completely different, positive Hankel pencil**, and obtained its exact valuation.

This is the first concrete evidence that positive Gram structures and strong prime-local arithmetic certificates can coexist in this setting.

## 4\. The real determinant asymptotic can also be proved

The determinant has an exact leading asymptotic.

**Theorem 4 — Hankel determinant capacity law.**

$$
\boxed{
\lim_{n\to\infty}
\frac{\log\det B_n}{n^2}=-\log4.
}
\tag{8}
$$

### Proof

The matrix $B_n$ is the Hankel moment matrix for

$$
w(u)=\frac{(1+u)(-\log u)}{4\sqrt u}.
$$

The elementary inequalities

$$
\frac{1-u}{2}\le w(u)\le\frac2e u^{-3/4}
$$

hold for $0<u<1$\.

Consequently, in positive-semidefinite order,

$$
\frac12 J_n^{(0,1)}
\preceq B_n
\preceq\frac2e J_n^{(-3/4,0)},
$$

where $J_n^{(\alpha,\beta)}$ denotes the moment matrix of the Jacobi weight $u^\alpha(1-u)^\beta$ on $[0,1]$\.

The classical monic Jacobi norm formulas, together with Stirling's approximation, give

$$
\log\det J_n^{(\alpha,\beta)}
=-(\log4)n^2+O(n\log n)
$$

for fixed $\alpha,\beta>-1$\.

Determinant monotonicity and the two inequalities now prove (8).

Thus we know both principal Archimedean rates\:

$$
\boxed{
\begin{aligned}
\log\det B_n&=-(\log4)n^2+o(n^2),\\
\log(G-r_n)&=-2n\log(3+2\sqrt2)+o(n).
\end{aligned}
}
\tag{9}
$$

These estimates are rigorous.

## 5\. The decisive arithmetic test

Define

$$
\Delta_n(X)=\det B_n(X-r_n)=a_nX-b_n,
$$

and let $D_n$ be the smallest positive integer such that

$$
D_na_n,\quad D_nb_n\in\mathbb Z.
$$

For a successful integer-linear-form argument, we would need the normalized quantity

$$
D_n|\Delta_n(G)|
=D_na_n(G-r_n)
$$

to become sufficiently small.

I calculated these exact rational coefficients for several prime dimensions.

| $p$ | $\log D_p/p^2$ | $-\log a_p/p^2$ | $\log(D_pa_p)/p^2$ |
|--------|--------|--------|--------|
| 7 | 5.211 | 1.260 | 3.952 |
| 11 | 5.162 | 1.312 | 3.850 |
| 19 | 5.370 | 1.346 | 4.024 |
| 31 | 5.403 | 1.363 | 4.040 |

Exact rational determinant calculations, with logarithms displayed to three decimals. The table is finite computational evidence, not an asymptotic theorem for $D_p$\.

The problem is stark.

The positive determinant provides real decay of order

$$
e^{-(\log4)p^2},
$$

but the denominator normalization in these calculations is much larger. The resulting integer slope $D_pa_p$ grows at a rate near $e^{4p^2}$ over the tested range, whereas

$$
G-r_p=e^{-O(p)}.
$$

Thus the resulting integer linear forms are growing, not shrinking.

**The local nonvanishing and real positivity are compatible, but the straightforward determinant normalization loses the arithmetic competition.**

This does not disprove the possibility of a different mixed construction. It shows that the rank-one positive Hankel pencil, used without further modifications, is insufficient.

## 6\. An alternative: explicit confluent Hermite–Padé polynomials

There is one further construction worth retaining. It uses the double Euler-operator structure directly and avoids solving large rational Gram systems.

For $n\ge1$, define the integer polynomial

$$
\boxed{
P_n(u)=
\sum_{j=0}^{2n}
(-1)^j\binom{2n}{j}
\left(\prod_{k=0}^{n-1}(2j+2k+1)^2\right)u^j.
}
\tag{10}
$$

It satisfies an exact double-orthogonality theorem.

**Theorem 5.** For every $0\le k<n$,

$$
\boxed{
\int_0^1u^{k-1/2}P_n(u)\,du=0,
\qquad
\int_0^1u^{k-1/2}\log u\,P_n(u)\,du=0.
}
\tag{11}
$$

### Proof

The Mellin transform is the rational function

$$
\boxed{
\int_0^1u^sP_n(u)\,du
=
4^n(2n)!
\frac{\displaystyle\prod_{k=0}^{n-1}(s-k+\tfrac12)^2}
{\displaystyle\prod_{j=0}^{2n}(s+j+1)}.
}
\tag{12}
$$

To verify this identity, take residues at $s=-j-1$\. The residue is exactly the coefficient of $u^j$ in (10).

The right side has a double zero at every $s=k-\tfrac12$, $0\le k<n$\. Evaluating the Mellin transform and its derivative at these points proves (11).

This produces an explicit arithmetic version of the doubled Euler symmetry.

In particular,

$$
\int_0^1u^kP_n(u)\,d\mu(u)=0
\qquad(0\le k<n).
$$

Also,

$$
P_n(-1)>0
$$

is an integer. Polynomial division therefore gives a rational number $s_n$ satisfying

$$
P_n(-1)(G-s_n)
=
\int_0^1\frac{P_n(u)}{1+u}\,d\mu(u).
$$

No unproved transcendence input enters this construction.

The advantage is that the polynomial coefficients are explicitly integral, and their heights are bounded by $e^{O(n\log n)}$\. The disadvantage is that the final error integral is no longer sign-definite.

Initial exact calculations confirm rapid approximation but do not give sufficiently small integer linear forms\:

| $n$ | Approximation error $\lvert G-s_n\rvert$ |
|--------|--------|
| 1 | $1.82418\times10^{-3}$ |
| 2 | $5.43733\times10^{-6}$ |
| 4 | $2.24238\times10^{-12}$ |
| 8 | $1.43347\times10^{-23}$ |

This is a promising alternative family to investigate, but its denominator growth still prevents an immediate irrationality-measure improvement.

## 7\. What remains to prove

The analysis now separates two problems that were previously entangled.

The positive Hankel family already has\:

- Exact rational determinant coefficients.
- Sign-definite real errors with optimal exponential rate.
- Explicit prime-local nonvanishing and valuations for every prime $p\ge7$\.
- An unconditional $n^2$\-scale determinant asymptotic.

What it lacks is a sufficiently economical global denominator structure.

The Green–Wronskian identity also remains valid, but we have not proved that adding its boundary pairing changes those denominators favorably. Merely adjoining it to the Gram matrix could reproduce the same arithmetic obstruction.

The next theorem I would target is therefore more precise than the original proposed conjecture\:

**Arithmetic flux-compression problem.** Construct a Green-compatible modification of the positive Hankel pencil whose real determinant retains an $n^2$\-scale decay, whose prime-local nonvanishing survives, and whose global denominator exponent is strictly smaller than its Archimedean decay exponent.

That inequality would already provide a qualitatively new arithmetic mechanism. Obtaining $\mu(G)=2$ would require stronger, approximation-uniform estimates beyond it.

## Status

We have proved five substantive structural statements, including the prime-local theorem and the sharp approximation rate, and tested two explicit arithmetic families.

We have **not proved the full quantitative noncancellation conjecture or improved the bound $\mu(G)\le8127$**\.

The most consequential result is Theorem 3: it shows, by an exact calculation for every sufficiently large prime, that a positive Hankel determinant can support the strong local-place nonvanishing used in Catalan's irrationality proofs. The remaining obstacle is global arithmetic height, not a fundamental incompatibility between positivity and prime-local nonvanishing.
