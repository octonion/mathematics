# First-derivative refinements for 1, zeta(3), and pi^3

**Working research note — 10 October 2026**

## Status

This note does not prove the rational linear independence of
\(1,\zeta(3),\pi^3\). It develops and checks a first-derivative construction
for every affine relation between the two weight-three periods. The main
additions are an orthogonal residue-coupling formulation, an exact negative
Smith profile, and a Pearson-equation argument supplying nonvanishing within
six consecutive determinant sizes after imposing the required zeros.

For the explicit family with \(B/A\to1/10\), \(h/A\to4/5\), the certified
arithmetic cost is below \(5.2A^2\), while the real estimate gives decay
exceeding \(0.864A^2\). These estimates are compatible under a rationality
hypothesis. Exact primitive-polynomial evaluations at finite scales do not
repair this comparison. None of the computations below establishes an
asymptotic impossibility result for this or another construction.

The constructions and proofs here are deductions from this research attempt,
not results asserted in the source papers. Historical novelty of the auxiliary
lemmas has not been established. They have not been formally verified.

## 1. Sources and the change of target

The sources are Aabir Fauzan, *zeta(5) is irrational*, supplied 17 September
2026 version; Li Lai, *The linear independence of 1, zeta(3), and zeta(4)*,
arXiv:2610.06838v1, especially Sections 2–6; and OpenAI, *Catalan's constant is
irrational*, supplied 24 September 2026 version. The previous conversation's
`zeta35_progress_note.md` concerns a third-derivative tail for zeta(5), with
arithmetic cost 54.159 against real decay 31.6 in its own normalization.
Those constants do not transfer to the present construction.

The quarter-shift identities are consequences of the Hurwitz series and
polygamma reflection (DLMF 5.15.6 and 25.11):
\[
 Z_+=\zeta(3,1/4)=28\zeta(3)+\pi^3,\qquad
 Z_-=\zeta(3,3/4)=28\zeta(3)-\pi^3.
\]
Indeed their sum is \(64\sum_{j\text{ odd}}j^{-3}=56\zeta(3)\), and
reflection gives their difference \(2\pi^3\).

Fix \(\rho\in\mathbb Q\), put
\[
 u=(1+\rho)/2,\quad v=(1-\rho)/2,\quad
 \theta_\rho=uZ_++vZ_-=28\zeta(3)+\rho\pi^3.
\]
Every nontrivial affine relation with a nonzero zeta(3) coefficient asserts
\(\theta_\rho\in\mathbb Q\) for some rational \(\rho\). A relation with
zero zeta(3) coefficient is excluded by the transcendence of pi.
Thus the full problem, not just the quotient problem, is addressed by proving
\(\theta_\rho\notin\mathbb Q\) for every rational \(\rho\).

## 2. Orthogonal coupling of residue spaces

For an integer \(A\ge0\), let
\[
 f_x(t)=\sum_{k=0}^A\frac{x_k}{t+k},\qquad
 H_k^{(s)}(a)=\sum_{j=0}^{k-1}(j+a)^{-s}.
\]
For \(a>0\), define
\[
 \mathcal B_a(f,g)=-\frac12\sum_{m\ge0}(fg)'(m+a).
\]
The series converges absolutely. Direct partial fractions give, in the
residue basis,
\[
 M_a=\zeta(3,a)I+A_a,
\]
where
\[
 (A_a)_{kk}=-H_k^{(3)}(a),\qquad
 (A_a)_{kl}=\frac{H_l^{(2)}(a)-H_k^{(2)}(a)}{2(l-k)}\quad(k\ne l).
\]
In particular all weight-two constants cancel exactly from off-diagonal
entries.

If \(O\in\operatorname{Mat}_{A+1}(\mathbb Q)\) satisfies \(O^TO=I\), and
\(V\) is a rational \((A+1)\times h\) matrix of full column rank, the pencil
\[
 G_{V,O}(X)=V^T\bigl(XI+uA_{1/4}+vO^TA_{3/4}O\bigr)V
\]
is rational and has the correct period value at \(X=\theta_\rho\).
Its coefficient matrix \(V^TV\) is positive definite, so its determinant has
exact degree \(h\).

This permits independent geometric choices for the two channels without
losing period alignment. Identity, reversal, alternating signs, signed
reversal, and cyclic-shift couplings were tested. With reversal,
\(f_{Ox}(t)=-f_x(-A-t)\), so the zeros imposed by the second channel occur
on the opposite side of the original pole interval. These are changes of
approximation subspace, not merely changes of basis in a fixed subspace.

## 3. Matched quarter-lattice zeros using only first derivatives

Take nonnegative integers \(A,B\) and a positive integer \(h\) with
\(2B+h\le A+1\). Define
\[
 Q_B(t)=\prod_{j=0}^{2B-1}(4t-(2j+1)),\qquad
 D_A(t)=\prod_{k=0}^{A}(t+k),
\]
\[
 R_{A,B}(t)=\frac{(A!)^2}{((2B)!)^2}\frac{Q_B(t)^2}{D_A(t)^2}.
\]
For \(\deg P\le2h-2\), the rational function \(R_{A,B}P\) has degree
at most -2. Both \((RP)'(m+1/4)\) and \((RP)'(m+3/4)\) vanish for
\(0\le m<B\). Hence the functional
\[
 \mathcal L_\rho(P)=-\frac12\left[
 u\sum_{m\ge0}(RP)'(m+1/4)+v\sum_{m\ge0}(RP)'(m+3/4)\right]
\]
can be moved to a contour with real part \(B\), while retaining its full-sum
partial fractions. There is no third derivative and no enlarged tail
harmonic index.

Write
\[
 b_k=\binom Ak^2
 \left(\frac{\prod_{j=0}^{2B-1}(4k+2j+1)}{(2B)!}\right)^2,
\]
\[
 g_k=2H_k-2H_{A-k}-8\sum_{j=0}^{2B-1}(4k+2j+1)^{-1},
\]
\[
 U_k=-\tfrac12\bigl(uH_k^{(2)}(1/4)+vH_k^{(2)}(3/4)\bigr),
\]
\[
 V_k(X)=g_kU_k+X-uH_k^{(3)}(1/4)-vH_k^{(3)}(3/4).
\]
Then
\[
 \Lambda_X(P)=\sum_{k=0}^{A}b_k\bigl(U_kP'(-k)+V_k(X)P(-k)\bigr),
 \qquad \Lambda_{\theta_\rho}(P)=\mathcal L_\rho(P).
\]
The last identity follows by decomposing \(RP\) into simple and double
poles. The sum of its simple-pole coefficients is zero; this removes the
weight-two Hurwitz values. The double-pole coefficients are \(b_kP(-k)\),
so the two weight-three coefficients coincide.

The determinant to be studied is
\[
 J_{A,B,h}(\rho,X)=
 \frac{\det[\Lambda_X(t^{i+j})]_{0\le i,j<h}}
 {\prod_{j=0}^{h-1}j!^2}.
\]
It has rational coefficients and degree exactly \(h\). Its coefficient
matrix of \(X\) is a positive Gram matrix on \(A+1\) distinct real nodes.
This positivity of the coefficient matrix is not an assertion that the
period-valued Gram matrix is positive.

The implementations `quarter_exact.py` and `coupled_exact.py` agree exactly
on four independently constructed test matrices. They omit the common
factor \(((2B)!)^{-2}\) when computing primitive polynomials; this common
rational scalar has no effect on a primitive polynomial. All valuation and
asymptotic calculations below include it.

## 4. Exact negative Smith profile at large primes

Let \(p>2A+1\) be odd. Work with locally integral \(X,\rho\), and suppose
the coefficient of the channel containing a denominator divisible by \(p\)
is a unit. Put \(a=p\bmod4\in\{1,3\}\),
\[
 j_0=(p-a)/4,\qquad r=\max(0,A-j_0).
\]
Only the \(a/4\) channel has a nonintegral harmonic term. Its bad node set
is \(j_0+1,\ldots,A\). The other channel is integral. Orthogonal coupling
by a locally integral \(O\) preserves this statement up to a unimodular
change of basis.

**Proposition 4.1.** The negative Smith valuations of the ambient pencil
\(XI+uA_{1/4}+vO^TA_{3/4}O\) are exactly
\[
 \underbrace{-3,\ldots,-3}_{r},\qquad
 \underbrace{-1,\ldots,-1}_{r}.
\]
All other Smith valuations are nonnegative. For locally integral
compressions, every \(h\)-minor therefore has valuation at least
\[
 -3\min(h,r)-\min((h-r)_+,r).
\]
This is not a claim that every compressed determinant attains this bound.

**Proof.** Order the good nodes first and bad nodes second. Let \(c\) be
the unit coefficient of the active channel. The matrix has blocks
\[
 \begin{pmatrix}
 E&p^{-2}C+F\\p^{-2}C^T+F^T&-64c\,p^{-3}I_r+G
 \end{pmatrix},
\]
with \(E,F,G\) integral and \(C_{ij}=8c/(j-i)\) for good \(i\), bad
\(j\). The bad block has Smith valuations all -3. Its inverse has entries
in \(p^3\mathbb Z_p\), so block elimination is unimodular. The Schur
complement has the form
\[
 E+\frac1{64cp}CC^T+\text{an integral matrix}.
\]
The Cauchy matrix \(C\) has full column rank \(r\) modulo \(p\); there
are at least \(r\) good nodes. Thus \(CC^T\) has rank \(r\), since
\(C\) is injective and \(C^T\) is surjective. This gives precisely \(r\)
further negative valuations, all -1. The minor statement follows from the
Smith form and Cauchy–Binet. QED.

The integrated negative-profile contribution for \(p/A\in(2,4)\), writing
\(\lambda=h/A\), is at most
\[
 \begin{cases}
 6\lambda-5\lambda^2,&0\le\lambda\le1/2,\\
 1+2\lambda-\lambda^2,&1/2\le\lambda\le1.
 \end{cases}
\]
It is important to retain the -1 layer: leading rank alone loses it.

## 5. Nonvanishing survives the zero constraints: a Pearson argument

Here \(O=I\). The full-rank ambient calculation does not alone establish
nonvanishing after compression. The following argument supplies it, with
a bounded adjustment in dimension.

### 5.1 Reduction to a finite-field moment determinant

First let \(p=4r-1\) be prime, \(A=2r-1\), \(1\le B<r/4\), and
\(v\in\mathbb Z_p^\times\). The bad nodes are \(r,\ldots,2r-1\).
For \(0\le d\le d_0:=r-2B\), take \(h=r+d\).

Use a locally unimodular polynomial basis whose first \(r\) elements
are cardinal for the residue evaluations at the bad nodes, and whose final
\(d\) elements are \(D_{\rm bad}(t)t^i\), \(0\le i<d\). The leading
bad block has valuation -3. The remaining first nonintegral Schur block is
\(p^{-1}\) times, up to a nonzero scalar and a unimodular affine variable
change, the \(d\)-dimensional Hankel matrix of the weights
\[
 w_z=\left[
 \frac{(2r-1-z)!(z+B)!}
 {(2r-1-z-B)!(r+z)!}
 \right]^2\in\mathbb F_p^\times,
 \qquad 0\le z<r.
\]

To verify the Schur block formula, the relevant Cauchy evaluation on good
nodes is
\[
 \sum_{i=0}^{r-1}
 \frac{Q_B(-i)(-i)^e}{D_{\rm good}'(-i)(j-i)}
 =-\frac{Q_B(-j)(-j)^e}{D_{\rm good}(-j)}.
\]
This is Lagrange interpolation: \(\deg(Q_Bt^e)<r\) for \(e<d\).
Squaring the evaluation weights, putting \(j=r+z\), and omitting common
units gives the displayed factorial expression.

Let
\[
 H_d=\det\left[\sum_{z=0}^{r-1}w_z z^{i+j}\right]_{i,j<d},\quad H_0=1.
\]
Whenever \(H_d\ne0\), for every locally integral rational \(x\),
\[
 v_p(J_{A,B,r+d}(\rho,x))=-3r-d=-(A+h+1).
\]
The leading coefficient in this scaled reduction is independent of \(x\).

For \(p=4r-3\), the same construction works with the \(1/4\) channel
active, and the factorial parameter \(2r-1\) above replaced by \(2r-3\).
This will cover \(\rho=1\), for which \(v=0\).

### 5.2 Bounded normal-index gaps

The following proof deals with both cases. Set \(\alpha=2r-1\) in the
first case and \(\alpha=2r-3\) in the second. Define
\[
 w_z=\left[\frac{(\alpha-z)!(z+B)!}
 {(\alpha-z-B)!(r+z)!}\right]^2,
 \quad \ell(f)=\sum_{z=0}^{r-1}w_zf(z).
\]
All factorial arguments are between 0 and \(p-1\) under the conditions
used here. The weight ratio is
\[
 \frac{w_{z+1}}{w_z}=
 \left[\frac{(\alpha-B-z)(z+B+1)}
 {(\alpha-z)(r+z+1)}\right]^2.
\]
Put
\[
 \phi(x)=(\alpha-B-x)^2(x+B+1)^2(x+1)(r-1-x),
\]
\[
 \psi(x)=(\alpha+1-x)^2(r+x)^2x(r-x).
\]
Then
\[
 \ell(\phi(x)f(x+1))=\ell(\psi(x)f(x))
\]
by shifting the sum; the endpoint terms vanish. Both polynomials have degree
six, leading coefficient -1, and
\[
 [x^5](\phi-\psi)=2r-4B-6=2d_0-6.
\]

**Initial normal index.** Let \(s\) be the first nonzero moment index.
Since the weights are nonzero and the support points are distinct,
\(s\le r-1\). If \(s\ge5\), apply the Pearson identity to
\(x^{s-5}\). The leading noncancelled coefficient is
\(2d_0-s-1\), multiplying the nonzero moment of degree \(s\); all lower
moments vanish. This coefficient is nonzero modulo \(p\), since
\(d_0>r/2\) and \(s\le r-1\). Contradiction. Thus \(s\le4\), and
reverse-triangularity gives \(H_{s+1}\ne0\). The first positive normal
index is at most five.

**Later gaps.** Suppose \(H_n\ne0\) and let \(q_n\) be the monic
orthogonal polynomial of degree \(n\). Let \(s\) be the smallest index
with \(\ell(q_nx^{n+s})\ne0\). Such an index exists while \(n<r\).
If \(s\ge6\), the Pearson identity and polynomial division show
\[
 q_n(x)\mid\phi(x)q_n(x+1),\qquad
 q_n(x)\mid\psi(x)q_n(x-1).
\]
For detail, pair \(\phi q_n(x+1)\) with every polynomial of degree
less than \(n\), and shift using Pearson. The resulting multiplier of
\(q_n\) has degree at most \(n+5<n+s\), so every pairing vanishes.
After division by \(q_n\), the quotient has degree at most six; its
pairings also vanish by the same orthogonality. Invertibility of \(H_n\)
forces the remainder to be zero. The reversed identity is identical.

A nonconstant polynomial of degree less than \(p\) satisfying these two
divisibilities has roots in consecutive additive strings. A string must
start at a root of \(\psi\) and end at a root of \(\phi\). A root outside
\(\mathbb F_p\) would propagate around an entire orbit of size \(p\),
which is impossible. In the \(4r-1\) case the shortest possible string has
\(r-B\) distinct roots. Explicitly the possible starts are
\(0,r,2r,3r-1\), and ends are
\(r-1,2r-1-B,4r-B-2,4r-2\), cyclically modulo \(4r-1\).
In the \(4r-3\) case the shortest possible string has \(r-B-2\) roots;
starts are \(0,r,2r-2,3r-3\) and ends are
\(r-1,2r-3-B,4r-B-4,4r-4\).

Consequently \(s\le5\) whenever \(n<r-B\) in the first case, or
\(n<r-B-2\) in the second. The standard reverse-block argument in the
monic basis
\(1,\ldots,x^{n-1},q_n,xq_n,\ldots,x^sq_n\) gives
\[
 H_{n+s+1}=H_n(-1)^{s(s+1)/2}
 \ell(q_nx^{n+s})^{s+1}\ne0.
\]
Thus successive normal indices have gaps at most six in the required range.

Since \(d_0=r-2B\) lies below those bounds (take \(B\ge3\) for the
second case), some
\[
 d\in[\max(0,d_0-5),d_0]
\]
has \(H_d\ne0\).

**Consequence.** Fix rational \(\rho,x\). For every sufficiently large
prime \(p\equiv3\pmod4\) when \(\rho\ne1\), or
\(p\equiv1\pmod4\) when \(\rho=1\), set \(A=2r-1\) as above and
\(B=\lfloor A/10\rfloor\). There is an explicitly computable
\[
 h\in\{A+1-2B-5,\ldots,A+1-2B\}
\]
for which
\[
 J_{A,B,h}(\rho,x)\ne0,\qquad
 v_p J_{A,B,h}(\rho,x)=-(A+h+1).
\]
Only finitely many primes from the fixed rational parameters are excluded.
Dirichlet's theorem gives an unbounded sequence. This proves nonvanishing
for the modified approximation spaces, including arbitrary signs of the
relation coefficients.

## 6. A complete coefficientwise arithmetic bound

Let \(p\ge5\), \(p^2>4(A+B)\), and assume the fixed coefficients are
locally integral. For each active residue \(0\le\tau\le\min(p-1,A)\), set
\[
 L_\tau=\lfloor(A-\tau)/p\rfloor,
 \quad n_\tau=\#\{0\le j<2B:p\mid4\tau+2j+1\},
\]
\[
 s_\tau=2\bigl(\lfloor A/p\rfloor-L_\tau+n_\tau-
 \lfloor2B/p\rfloor\bigr),\qquad
 \eta_\tau=\mathbf1_{4\tau<p},
\]
\[
 e_\tau=\mathbf1_{\eta_\tau=1,\ L_\tau=0,\ 2B<p,\ n_\tau=0}.
\]
The residue weight \(b_k\), for \(k\equiv\tau\pmod p\), has valuation
\(s_\tau\in\{0,2,4\}\).

**Local-minor bound.** Every \(m\)-minor of the residue-class pairing has
valuation at least
\[
 F_\tau(m)=m^2+(s_\tau-4)m+
 2\eta_\tau(m-2L_\tau)_++e_\tau\mathbf1_{m=1},
 \quad0\le m\le2L_\tau+2.
\]
Larger minors vanish.

To prove it, use centered monomials at \(-\tau\). The aggregate of the
noninitial poles has rank at most \(2L_\tau\) and entry valuations at
least \(i+j+s_\tau-3\). At the initial pole, \(\eta_\tau=1\) makes
both harmonic sums integral, improving this bound by two. If also the
conditions defining \(e_\tau\) hold, the complete base-pole pairing is
integral after removal of \(b_\tau\), giving the extra unit for a
one-minor. The sum of distinct row and column indices is at least
\(m(m-1)\). Expand by base and nonbase columns, then use a unimodular
centered-to-monomial change and Cauchy–Binet. This proves the formula,
coefficientwise in \(X\).

Expanding the full determinant by residue classes gives
\[
 v_p^{\rm G}(J)\ge
 \min_{\sum m_\tau=h}\sum_\tau F_\tau(m_\tau)
 -2\sum_{j=0}^{h-1}\lfloor j/p\rfloor.
\]
The increments of every \(F_\tau\) are nondecreasing. Their constrained
allocation is therefore computable by filling increments in increasing
order; the continuous version gives a valid asymptotic lower bound.

At odd primes, the product in \(b_k\), divided by \((2B)!\), is an
integer-valued binomial polynomial at a p-adic integer, up to a power of 2.
Thus the binomial row basis gives the coarse bound
\[
 v_p^{\rm G}(J)\ge-3h\lfloor\log_p(4(A+B))\rfloor-O_\rho(h),
\]
where the parameter term is supported on fixed primes. At 2,
\[
 v_2^{\rm G}(J)\ge-2h\,v_2((2B)!)-O_\rho(h\log(A+2)).
\]
There is no negative contribution from \(p>4A\), apart from fixed
parameter denominators: a possible denominator from \(g_k\) at a zero
factor is absorbed by the square of that factor in \(b_k\).

### Exact prime-sum certificate

Take \(B/A\to1/10\), \(h/A\to4/5\), allowing bounded changes in \(h\).
The script `quarter_certificate.py` integrates the above allocation bound
on \(p/A\in[1/100,4]\) using exact rational affine pieces. It splits all
floor-function changes, residue-type changes, and points where a cumulative
supply of increments reaches the desired dimension. There are 519 pieces.
Primes below \(A/100\) contribute at most \(3(4/5)/100\) to the leading
coefficient; primes below \(\sqrt{4(A+B)}\) contribute only \(o(A^2)\).
The prime 2 contributes \((8/25)\log2\).

The result is
\[
 C=R+\frac8{25}\log2=5.199042390699626\ldots<5.2,
\]
where the complete rational number \(R\) and all affine pieces are in
`quarter_arithmetic_certificate.json`. Rational interval arithmetic encloses
\(C\) between
\[
 5199042390699626549/10^{18}\quad\text{and}\quad
 103980847813992531/(2\cdot10^{16}).
\]
For fixed rational \(\rho\), a coefficientwise normalizer \(M_{A,\rho}\)
can consequently be chosen so that
\[
 M_{A,\rho}J(\rho,X)\in\mathbb Z[X],\qquad
 \limsup A^{-2}\log M_{A,\rho}\le C.
\]
This is an upper bound for a specified normalization, not an evaluation of
the optimal primitive content.

## 7. Real estimate and the actual comparison

On the line \(z=B+iy\), the contour kernel is exactly
\[
 K_\rho(B+iy)=\pi^2
 \frac{1+i\rho\sinh(2\pi y)}{\cosh^2(2\pi y)}.
\]
This follows by writing the two cosecant squares explicitly. For
\(\rho=0\) it decays like \(e^{-4\pi|y|}\); for fixed
\(\rho\ne0\), the character component decays only like
\(e^{-2\pi|y|}\). The faster pure-zeta estimate cannot be transferred to
the coupled problem. In all cases the slower bound is valid, with a constant
depending only on \(\rho\).

Write \(\beta=B/A\), \(\lambda=h/A\), and
\[
 F(a,y)=a\log(a^2+y^2)-2a+2y\arctan(a/y),
\]
\[
 G_\beta(y)=3F(\beta,y)-F(1+\beta,y)
 -2+4\beta(1-\log(2\beta))+4\beta\log4.
\]
Stirling's formula and comparison of the two product sums with integrals give
\(\log|R(B+iAy)|\le A G_\beta(y)+O(\log A)\), with an additional
polynomial factor in \(1+|y|\) sufficient for a uniform unbounded-contour
version. Such factors can be absorbed by an arbitrarily small weakening
of the exponential envelope and hence cost only \(o(A^2)\).

One has
\[
 G_\beta'(y)=6\arctan(\beta/y)-2\arctan((1+\beta)/y).
\]
For \(0<\beta<1/2\), the second derivative changes sign once, from
negative to positive. A tangent at \(y_0\) with positive slope is a global
upper supporting line. Put
\[
 c_1=G_\beta(y_0)-y_0G_\beta'(y_0),\quad
 c_2=2\pi-G_\beta'(y_0)>0.
\]
Heine's identity and the hyperbolic-secant moment comparison used in Lai's
Section 6 give
\[
 \limsup A^{-2}\log|J(\rho,\theta_\rho)|
 \le U=\lambda c_1+\lambda^2\log\frac{\pi}{2c_2}.
\]
All normalizations in this inequality are the same as in Section 6 above.

For \(\beta=1/10\), \(\lambda=4/5\), choose the rational point
\(y_0=3/20\). Then
\[
 c_1=\tfrac3{10}\log(13/400)-\tfrac{11}{10}\log(493/400)
       +\tfrac25\log20,
\]
\[
 c_2=3\pi-6\arctan(2/3)-2\arctan(3/22),
\]
\[
 U=-0.864177490840528\ldots<-0.864.
\]
Rational series bounds certify these inequalities, including
\(0<c_2<2\pi\), in `certify_refinements.py`.

If \(\theta_\rho\) were rational, Section 5 gives an unbounded nonzero
subsequence, but the estimates give only
\[
 -(5.2+o(1))A^2\le\log|J(\rho,\theta_\rho)|
 \le-(0.864-o(1))A^2.
\]
There is no contradiction. The more precise certified constants have
\(C+U=4.334864899859\ldots>0\). Closing this certificate requires a
substantial improvement to the arithmetic bound, real bound, or both.

A numerical screen of 33 other dimension/zero-density parameter choices
also found only positive combined upper-bound exponents. This screen used
numerical quadrature and is explicitly not an optimization theorem.

## 8. Primitive normalization and other couplings

For a rational pencil \(A+XC\) with \(C\) nonsingular, its primitive
integer polynomial is the primitive normalization of the characteristic
polynomial of \(-C^{-1}A\). Thus the tests remove every common rational
factor, not merely the factors certified by an estimate.

For \(\theta_2=28\zeta(3)+2\pi^3\), \(A=21,B=2,h=18\), exact
coefficients and integer outward-rounded evaluation prove:

| Coupling | Certified primitive value |
|---|---|
| Identity | \(10^{760}<|P(\theta_2)|<10^{761}\) |
| Reversal | \(10^{1045}<|P(\theta_2)|<10^{1046}\) |
| Alternating signs | \(10^{1031}<|P(\theta_2)|<10^{1032}\) |

All three values have negative sign when the primitive leading coefficient
is positive. The polynomial degrees are 18. Coefficients are supplied in
`primitive_identity.json`, `primitive_reverse.json`, and
`primitive_alternating.json`.

The value certificates use 3,000-digit integer intervals, Euler–Maclaurin
with \(N=4000,m=1000\) for zeta(3), and Machin's formula with alternating
arctangent remainder bounds for pi. No floating-point special-function
value is used to certify these inequalities. The finite size results do
not establish asymptotic failure or exclude a different coupling.

## 9. A rank-one period projection and its precise obstruction

There is a simpler linear-polynomial family. For \(\rho\ge0\), put
\[
 d\mu(x)=\tfrac12(-\log x)^2
 \left(\frac{28}{1-x}+\frac{32\rho}{1+x^2}\right)dx,
 \quad 0<x<1,
\]
and use moments in \(t=x^4\). Then
\[
 \int t^k d\mu=\theta_\rho-
 \left(28H_{4k}^{(3)}+32\rho\sum_{j=0}^{2k-1}
 \frac{(-1)^j}{(2j+1)^3}\right).
\]
The period coefficient matrix has rank one. The determinant is linear in
\(X\). Write its rational zero as \(r_h\). The matrix determinant lemma,
or a Schur complement, gives
\[
 \theta_\rho-r_h=
 \min_{\deg p<h,\ p(1)=1}\int p(t)^2\,d\mu(t).
\]
After the change of variables,
\[
 \frac{d\mu}{dt}=
 \frac{(\log t)^2}{128t^{3/4}}
 \left(\frac{28}{1-t^{1/4}}+\frac{32\rho}{1+\sqrt t}\right)
 \ge\frac78(1-t).
\]
Use \(-\log t\ge1-t\) and \(-\log t\ge4(1-t^{1/4})\).
Shifted Jacobi polynomials give
\[
 \min_{\deg p<h,\ p(1)=1}\int_0^1p(t)^2(1-t)dt
 =\frac2{h^2(h+1)^2}.
\]
For completeness their degree-k squared norm is \(1/[2(k+1)]\) and their
value at 1 is \(k+1\). The evaluation kernel is therefore
\(2\sum_{j=1}^h j^3=h^2(h+1)^2/2\).
Consequently
\[
 \boxed{\theta_\rho-r_h\ge\frac7{4h^2(h+1)^2}.}
\]
Even a primitive integer polynomial has leading coefficient at least one,
so its value cannot have quadratic exponential decay in \(h\) in this
family. This is a rigorous obstruction to that particular determinant
criterion, not to every possible irrationality argument. At \(h=8\),
\(\rho=2\), the primitive linear polynomial satisfies
\(10^{363}<P(\theta_2)<10^{364}\).

## 10. Audits, reproducibility, and the missing theorem

The attached scripts record:

- 84 exact negative-Smith-profile checks;
- 160 exact coefficientwise local-bound checks;
- 325 exact Pearson, normal-index, and evaluation-weight checks;
- six exact auxiliary-prime determinant valuations at rational specializations;
- four exact equalities between independently implemented matrix constructions;
- 519 rational intervals for the complete prime-sum certificate;
- rational enclosures for the real constant and arithmetic constant;
- four certified finite primitive-polynomial values.

These computations supplement the proofs; finite testing does not replace
an asymptotic argument or prove the desired independence statement.

A sufficient final theorem is a normalization on the nonzero subsequence
with logarithmic cost strictly below the absolute value of a matching real
exponent. In the current normalization a sufficient target is
\[
 M_{A,\rho}J_A(\rho,X)\in\mathbb Z[X],\quad
 \log M_{A,\rho}\le(0.864-\epsilon_\rho)A^2+o(A^2),
 \quad\epsilon_\rho>0.
\]
Under \(\theta_\rho=a/b\), the degree bound \(h=O(A)\) and proved
nonvanishing would then give a nonzero integer
\(b^hM_{A,\rho}J_A(\rho,a/b)\) tending to zero. The present arithmetic
certificate does not provide that estimate.

The concrete next issue is therefore the arithmetic and real geometry of
the full coupled module, not period isolation or nonvanishing for this
family. Simply declaring an additional cancellation, transferring the
pure-zeta Fourier decay, or interpreting a leading modular rank as the
whole Smith profile would leave a false proof.
