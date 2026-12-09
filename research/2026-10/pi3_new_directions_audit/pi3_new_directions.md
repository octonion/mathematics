# New directions for 1, zeta(3), and pi^3

Working mathematical note, 10 October 2026. This note does not prove the requested linear independence. The auxiliary statements below are working proofs supplemented by exact computations, not a formal verification or a claim of historical priority.

## 1. What the pi paper contributes

The source consulted is OpenAI, *The irrationality exponent of pi is 2*, September 24, 2026, in `openai/math`, specifically `build/main.tex` and the interpolation, determinant, and conclusion sections at

https://github.com/openai/math/tree/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build

Its transferable ingredients are center-uniform separated-weight interpolation, full-simplex polynomial spaces, and repeated-Taylor-degree cancellation. Its theorem about rational approximation to pi does not itself bound approximation to pi by cubic algebraic numbers. Taking a cube root of a rational approximation to pi^3 does not make a rational approximation to pi. Also, an assumed affine relation between zeta(3) and pi^3 does not automatically supply the exceptional rational approximants to pi used in the source proof.

The preceding working construction in `zeta3_pi3_refinements.md` had certified arithmetic cost 5.199042390699626 A^2 and real exponent -0.864177490840528 A^2. Those constants do not transfer to the new construction below.

## 2. Exact refinement of grouped Taylor cancellation

Suppose an N-row determinant is expanded in Taylor coefficient rows indexed by a group label a and a degree d. Within a fixed a, repeated degrees give identical coefficient rows and vanish. Let n_a be the number of rows in that group. Suppose the bound for testing degree d supplies a factor q^d, for a fixed 0<q<1.

The identity

\[
\sum_{0\le d_1<\cdots<d_n}q^{d_1+\cdots+d_n}
=\frac{q^{n(n-1)/2}}{\prod_{j=1}^{n}(1-q^j)}
\]

follows by writing d_i=i-1+e_1+...+e_i, with all e_i nonnegative. Thus summing over distinct degrees exactly, rather than splitting the geometric decay into two halves, gives a collision contribution

\[
-\frac{\log(1/q)}2\sum_a n_a^2+O_q(N\log N).
\]

More explicitly, if coefficient entries are bounded by D and row tests by M_r q^d, a valid upper bound is

\[
N!D^N\prod_r M_r
\prod_a\frac{n_a!\,q^{n_a(n_a-1)/2}}{\prod_{j=1}^{n_a}(1-q^j)}.
\]

At q=1/2 this improves the coefficient (log 2)/4 used in the source to (log 2)/2, retaining its other growth costs. At fixed auxiliary parameters, N is polynomial in the final degree H, so O(N log N)=o(NH). Increasing the Cauchy radius also increases the growth bound D and is not a free gain.

One can keep translation-error and collision savings together. For nonnegative n_a with sum N, costs w_a, and positive nu,kappa, completing squares gives, for every real Lambda,

\[
\nu\sum_a w_a n_a+\kappa\sum_a n_a^2
\ge \Lambda N-\frac1{4\kappa}\sum_a(\Lambda-\nu w_a)_+^2.
\]

Maximizing the right side is a one-variable, piecewise-quadratic problem. Dropping restrictions on which labels individual rows may use is a relaxation, not an equality assertion for the original determinant. These estimates require a common analytic coefficient expansion and do not automatically apply to arbitrary period pairings.

## 3. A biorthogonal family with separate auxiliary poles

Put

\[
\theta_\rho=28\zeta(3)+\rho\pi^3,
\quad u=(1+\rho)/2,\quad v=(1-\rho)/2.
\]

The quarter-shift identities give theta_rho = u zeta(3,1/4)+v zeta(3,3/4).

Let h,B be positive integers, A=h+2B-1, and choose disjoint integer sets

\[
C=\{0,\ldots,h-1\},\quad
U=\{h,\ldots,h+B-1\},\quad
V=\{h+B,\ldots,h+2B-1\}.
\]

For a=1/4 or 3/4, write q_a(t)=prod_{j=0}^{B-1}(t-j-a). For k in C define

\[
f_k^{(a)}(t)=
\frac{\prod_{u\in U}(u-k)}{q_a(-k)}
\frac{q_a(t)}{(t+k)\prod_{u\in U}(t+u)},
\]

and define g_k^{(a)} by replacing U with V.

Both rational functions have residue one at -k, no other shared pole, zeros at j+a for 0<=j<B, and decay O(1/t). Write F_a,G_a for their matrices of residues on all indices 0,...,A. Their common rows are the identity and their other nonzero rows are disjoint, so F_a^T G_a=I_h.

For a>0 define

\[
\mathcal B_a(f,g)=-\tfrac12\sum_{m\ge0}(fg)'(m+a).
\]

The sum converges. A simple-pole term contributes (1/2)(zeta(2,a)-H_k^(2)(a)); a double-pole term contributes zeta(3,a)-H_k^(3)(a). The simple-pole coefficients sum to zero because fg=O(t^-2). The only possible double pole of f_k g_l is at -k when k=l, with coefficient one. Therefore

\[
[\mathcal B_a(f_k^{(a)},g_l^{(a)})]_{k,l}
=\zeta(3,a)I_h+T_a,\quad T_a\in M_h(\mathbb Q).
\]

Explicitly T_a=F_a^T A_a G_a, where

\[
(A_a)_{kk}=-H_k^{(3)}(a),\qquad
(A_a)_{kl}=\frac{H_l^{(2)}(a)-H_k^{(2)}(a)}{2(l-k)}\ (k\ne l).
\]

Set

\[
J_{h,B,\rho}(X)=\det(XI_h+uT_{1/4}+vT_{3/4}).
\]

This is a monic rational polynomial of degree h with the exact intended period value at theta_rho. At the first B sampling points each product has a double zero, so its first derivative vanishes. Unlike a common squared numerator, this construction permits distinct row and column spaces.

### 3.1 Low-rank channel change

F_{3/4}-F_{1/4} is supported on U and has rank at most B; G_{3/4}-G_{1/4} is supported on V and has rank at most B. Consequently the two-channel pencil differs from

\[
F_{1/4}^T(XI+uA_{1/4}+vA_{3/4})G_{1/4}
\]

by a rational matrix of rank at most 2B. The correction has no period part because all cross products of shared and disjoint private supports vanish. This is an exact rank statement, not a bound on the correction's real norm or arithmetic height.

## 4. Removing the cubic denominator layer in an outer prime band

Let p>4(h+B) be prime. Fixed rational parameters are assumed p-integral. Let a_int be 1 or 3 according to p modulo 4, j0=(p-a_int)/4, and r=(A-j0)_+.

All row functions have zero residues at the bad nodes j0+1,...,A, which lie in V. The matrices F_a,G_a are p-integral: all differences of pole indices and all normalization factors q_a(-k), k<h, are units in the denominator.

Only the a_int/4 channel has a nonintegral harmonic term. In its ambient residue matrix the good-good block is integral, the good-bad block is p^-2 times a Cauchy matrix plus an integral matrix, and the bad-bad block has a p^-3 diagonal contribution. Since F has no bad rows, that entire p^-3 contribution disappears. Thus the compressed pencil is

\[
E(X)+p^{-2}L,\quad E(X)\in M_h(\mathbb Z_p[X]),
\quad L\in M_h(\mathbb Z_p),\quad\operatorname{rank}L\le r.
\]

Expansion by minors gives

\[
v_p^{\mathrm G}J_{h,B,\rho}\ge-2\min(h,r).
\]

This statement is only for the specified band. It is not a global normalization theorem. Eighty exact coefficientwise tests are in `private_pole_certificates.json`.

## 5. Exact auxiliary-prime nonvanishing

Fix rho,x in Q. If rho is not 1, take sufficiently large primes p=8B-1. If rho=1, take sufficiently large primes p=8B-3. For every 1<=h<=B-1,

\[
\boxed{v_p J_{h,B,\rho}(x)=-2h.}
\]

Exclude the finite set dividing parameter denominators or the active coefficient. There are unbounded prime sequences in both congruence classes.

Proof: In both cases j0=2B-1, so the bad nodes are exactly 2B,...,2B+h-1: there are h of them, all in V. The leading reduction of p^2 times the pencil is a unit scalar times

\[
(F_{\rm good}^T C)G_{\rm bad},\qquad C_{ij}=1/(j-i).
\]

The first factor is -[f_k(-j)]_{k,j}, by partial fractions. Its entries are nonzero row and column factors times 1/(k-j), hence it is an invertible square Cauchy matrix up to diagonal unit factors. The second factor consists of the residues of g_k at those bad poles; it too is a square Cauchy matrix times diagonal units. All units are indeed units at p: pole differences have absolute value below p; normalization factors at the shared poles have numerators below p; factors of q_a(-j) at bad nodes lie above the first possible multiple p and below the next possible multiple 3p in that odd residue class. All nodes are distinct modulo p. The Cauchy determinant formula therefore proves invertibility. The leading reduction is independent of x, proving the valuation and nonvanishing.

The proof covers a higher-zero-density regime than the h=18,B=2 finite comparison below. It does not provide the missing full prime-sum or real estimate in that regime. The script `audit_private_nonvanishing.py` verifies 117 exact rational determinant valuations.

## 6. Finite primitive-polynomial comparisons

For A=21,h=18,B=2,rho=2, exact characteristic polynomials, denominator clearing and gcd removal give the following certified bounds at theta_2:

| Construction | Absolute primitive value | Maximum coefficient digits |
|---|---:|---:|
| Previous common-square construction | between 10^760 and 10^761 | 1373 |
| Separate auxiliary poles, balanced zeros | between 10^667 and 10^668 | 1171 |
| Separate auxiliary poles, all zeros on one side | between 10^683 and 10^684 | 1194 |

All three signs are negative for positive primitive leading coefficient. The certifications use 3000-digit integer intervals, an Euler--Maclaurin remainder for zeta(3), and alternating arctangent remainders in Machin's formula for pi. They are not floating-point sign checks.

The reduction in height is genuine, but none of these values is below one. Additional dense-zero scans are numerical diagnostics only and likewise found no small primitive value. Neither set of finite computations proves an asymptotic impossibility result.

## 7. What remains to connect this with the pi proof

One must still establish compatible global arithmetic and real bounds for the new biorthogonal spaces. The preceding work's constants and Pearson argument cannot simply be transferred. The new Cauchy argument supplies nonvanishing in the specified alternative regime, but does not supply the estimates.

A larger-scale direction is interpolation for a filtered polylogarithmic system. The identities

\[
\operatorname{Li}_3(i)=-3\zeta(3)/32+i\pi^3/32,
\quad
\operatorname{Li}_3(-i)=-3\zeta(3)/32-i\pi^3/32
\]

place the targets in one triangular differential system

\[
z\operatorname{Li}_1'(z)=z/(1-z),\quad
z\operatorname{Li}_2'(z)=\operatorname{Li}_1(z),\quad
z\operatorname{Li}_3'(z)=\operatorname{Li}_2(z).
\]

However, its lower-weight periods must remain controlled until projection, and Li_3(e^z) is not entire at the logarithmic return centers. The entire-function collision argument in the pi paper is not directly applicable. What is missing is a suitable center-uniform, regularized interpolation theorem and matching arithmetic/error budget, not merely a formal substitution into the logarithmic theorem. Also, the full-simplex dimension counts must be justified for genuinely independent columns; multiplying polynomials in one variable does not create independent parameters.

There is a particularly concrete geometric extension to test. In coordinates (z,L1,L2,L3), the polylogarithmic horizontal field is

\[
D=z\partial_z+\frac{z}{1-z}\partial_{L_1}
+L_1\partial_{L_2}+L_2\partial_{L_3}.
\]

Its transverse commutators are

\[
[D,\partial_{L_1}]=-\partial_{L_2},\qquad
[D,\partial_{L_2}]=-\partial_{L_3},\qquad
[D,\partial_{L_3}]=0.
\]

Thus the failure of commutativity is a fixed nilpotent chain. A nilpotent, filtered version of separated-weight interpolation is a specific candidate bridge, not a theorem established here. The pole at z=1, growth of iterated derivatives, lower-weight projection costs, and analytic domains after continuation all have to enter its estimates. The commuting-frame and entire-function hypotheses from the logarithmic proof cannot be suppressed.

No linear-independence conclusion is asserted in this note.
