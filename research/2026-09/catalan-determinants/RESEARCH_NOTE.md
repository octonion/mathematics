# Catalan determinants: exact structure and arithmetic tests

Research note — 22 September 2026.

## Status

This note does **not** prove that Catalan's constant is irrational. It establishes exact identities and positivity statements, identifies a classical continuous dual Hahn structure, proves an odd-prime distribution identity, and records finite exact-arithmetic tests. The tested primitive determinant values grow at the larger checked indices. Finite tests do not establish an asymptotic impossibility theorem.

The identities below do not assume the correctness of the irrationality claim in the supplied manuscript, Aabir Fauzan, *Zeta(5) is irrational*, dated 17 September 2026. That manuscript motivates the positive determinant / local arithmetic / real decay strategy.

## 1. Positive functional

Write

\[
G=\sum_{k\ge0}\frac{(-1)^k}{(2k+1)^2},\qquad S_j=\sum_{k=0}^{j-1}\frac{(-1)^k}{(2k+1)^2},\quad S_0=0.
\]

Let \(E_{2e}\) be the signed Euler numbers defined by the Taylor series of sech. Set

\[
w(y)=\pi y\frac{\sinh(\pi y)}{\cosh^2(\pi y)},\qquad
\nu_X(t^e)=\frac{(2e+1)(-1)^e E_{2e}}{2^{2e+1}},
\]

and, for integers \(j\ge0\),

\[
\nu_X((t+j^2)^{-1})=4(-1)^j(X-S_j).
\]

The case j=0 is allowed: the integral of w(y)/y^2 converges at zero. For rational functions with polynomial part and simple poles at these nodes,

\[
\nu_G(R)=\int_0^\infty R(y^2)w(y)\,dy.
\]

Proof of the pole formula: the Fourier cosine transform of sech gives, for a>0,

\[
a\int_0^\infty\frac{\operatorname{sech}(\pi y)}{y^2+a^2}\,dy
=\int_0^\infty\frac{e^{-at}}{2\cosh(t/2)}\,dt
=\sum_{k\ge0}\frac{(-1)^k}{a+k+1/2}.
\]

Negatively differentiate in a and integrate by parts in y. It follows that

\[
F(a):=\int_0^\infty\frac{w(y)}{y^2+a^2}\,dy
=\sum_{k\ge0}\frac{(-1)^k}{(a+k+1/2)^2}.
\]

At integer j this is 4(-1)^j(G-S_j). The j=0 identity follows by dominated convergence. Polynomial moments follow by integrating by parts against sech and evaluating its odd beta values.

## 2. Two-sided determinant families and scalar invariance

Let D_K(t)=product_{j=1}^K(t+j^2). For any linearly independent rational polynomials u_1,...,u_h of degree less than K,

\[
H_U(X)=\left[\nu_X\left(\frac{u_i(t)u_j(t)}{D_K(t)}\right)\right]_{i,j=1}^h
\]

is positive definite at G. Moreover,

\[
[X]H_U=V\operatorname{diag}\left(\frac{4(-1)^j}{D_K'(-j^2)}\right)V^T\prec0,
\qquad V_{ij}=u_i(-j^2).
\]

Every diagonal coefficient is negative, and V has row rank h. Therefore det H_U has degree h and all its roots are real and strictly greater than G.

Replacing D_K by tD_{K-1} and using h independent polynomials of degree less than K reverses the sign of the coefficient matrix. The resulting roots are all strictly below G.

For the full undamped family

\[
\Delta_K(X)=\det[\nu_X(t^{i+j}/D_K)]_{0\le i,j<K},
\]

the Vandermonde identity gives [X^K]Delta_K=(-4)^K. Let P_K be its primitive integer multiple, with positive value at G. Then every other positive rational multiple of Delta_K having integer coefficients is a positive integer multiple of P_K. A rational change of full basis also leaves P_K unchanged. Thus neither rescaling nor a full basis change can improve the actual primitive value.

The damped family tested is

\[
\det\left[\nu_X\left(\frac{D_N^{2r}t^{i+j}}{D_K}\right)\right]_{0\le i,j<K-N}.
\]

It has the same positivity and upper-root property.

## 3. Continuous dual Hahn structure

The standard continuous dual Hahn weight specializes as

\[
\left|\frac{\Gamma(1/2+iy)^3}{\Gamma(2iy)}\right|^2=4\pi w(y).
\]

Consequently the monic orthogonal polynomials are

\[
p_n(t)=(-1)^n S_n(t;1/2,1/2,1/2),
\]

with

\[
p_0=1,\quad p_1=t-3/4,\qquad
p_{n+1}=(t-2n^2-2n-3/4)p_n-n^4p_{n-1},
\]

and exact norms

\[
\nu_G(p_np_m)=\delta_{nm}\frac{(n!)^4}{2}.
\]

In particular,

\[
\det[\nu_G(t^{i+j})]_{0\le i,j<n}=2^{-n}\prod_{j=0}^{n-1}(j!)^4.
\]

These are specializations of standard orthogonal-polynomial identities, not a claim to have discovered a new classical polynomial family. The program checks the recurrence against the rational moments exactly through degree 8.

## 4. Explicit rational approximants and their errors

For an integer j>=1, define integer sequences

\[
D_0=1,\quad D_1=4j^2+3,\qquad E_0=0,\quad E_1=1,
\]

both satisfying

\[
Z_{n+1}=(4j^2+8n^2+8n+3)Z_n-16n^4Z_{n-1}.
\]

The n-point Gaussian approximation to F(j) is

\[
F_n(j)=\frac{2E_n}{D_n},\qquad
c_{n,j}=S_j+\frac{(-1)^j}{4}F_n(j)\in\mathbb Q.
\]

For clarity, the D_n in this section are integer continuants and are not the pole product D_K(t).

The exact error is

\[
F(j)-F_n(j)=\frac{1}{p_n(-j^2)^2}
\int_0^\infty\frac{p_n(y^2)^2}{y^2+j^2}w(y)\,dy>0.
\]

Indeed, the quotient (p_n(t)-p_n(-j^2))/(t+j^2) has degree n-1. Orthogonality identifies the linear Cauchy-transform remainder with the displayed square remainder. It follows that c_{n,j} is an upper bound for G if j is odd and a lower bound if j is even.

Put a_n(j)=(-1)^n p_n(-j^2)/(n!)^2. The standard generating function gives

\[
\sum_{n\ge0}a_n(j)z^n
=(1-z)^{-j-1/2}\,{}_2F_1(1/2-j,1/2-j;1;z).
\]

All coefficients of the hypergeometric factor are nonnegative, and their sum at 1 is Gamma(2j)/Gamma(j+1/2)^2. The coefficients of the first factor are increasing and asymptotic to n^{j-1/2}/Gamma(j+1/2). Convolution and dominated convergence therefore prove

\[
a_n(j)\sim A_j n^{j-1/2},\qquad A_j=\frac{\Gamma(2j)}{\Gamma(j+1/2)^3}.
\]

The error bound from the exact norm tends to zero. The continuant Wronskian identity then gives

\[
F_{n+1}(j)-F_n(j)=\frac{1}{2(n+1)^2a_n(j)a_{n+1}(j)},
\]

and summing its tail proves, for every fixed integer j>=1,

\[
|c_{n,j}-G|\sim\frac{\Gamma(j+1/2)^6}{16j\,\Gamma(2j)^2}\,n^{-2j}.
\]

In particular c_{n,1}-G ~ pi^3/(1024 n^2). This is a fixed-j asymptotic, not a uniform claim when j grows with n. Growing-j computations are recorded separately.

## 5. Exact dyadic denominator of the normalized pole evaluations

For integers n>=0 and j>=1,

\[
a_n(j)\in\mathbb Z[1/2],\qquad
v_2(a_n(j))=-4n+2s_2(n),
\]

where s_2(n) is the number of binary ones in n.

Proof: the terminating hypergeometric formula is

\[
a_n(j)=\sum_{k=0}^n(-1)^k\binom nk
\frac{(1/2-j)_k(1/2+j)_k}{(k!)^2}.
\]

Each Pochhammer quotient is a binomial polynomial evaluated at a p-adic integer, hence is integral at every odd prime. Thus a_n(j) is dyadic. Now Q_n(u)=4^n p_n(u/4) is an integer polynomial with recurrence

\[
Q_{n+1}=(u-8n^2-8n-3)Q_n-16n^4Q_{n-1}.
\]

At u=-4j^2 its value is odd, by induction modulo 2. Therefore

\[
v_2(a_n(j))=-2n-2v_2(n!)=-4n+2s_2(n).
\]

This is a valuation of an individual evaluation. It must not be confused with the valuation or content of an entire determinant; additional cancellation can occur there.

## 6. Character-twisted odd-prime distribution identity

Define a centered Euler functional by

\[
\mathcal E(x^k)=E_k/2^k,\qquad \tau(P)=\tfrac12\mathcal E(P'),
\]

and extend it to simple integer poles by

\[
\tau_X((x-r)^{-1})=-4(-1)^{|r|}(X-S_{|r|}).
\]

Then

\[
\nu_X(R)=\tau_X(xR(-x^2)),
\]

and

\[
\tau_X(g(-x))=-\tau_X(g(x)),\qquad
\tau_X(g(x+1)+g(x))=g'(1/2).
\]

The polynomial identities follow from sech(z/2); the pole identities follow directly from the increments of S_j.

Fix an odd prime p, put h=(p-1)/2, delta=(-1)^h=chi_4(p), and epsilon_a=(-1)^{a+h} for -h<=a<=h. On polynomials and then on the Tate algebra Q_p<z>, tau is bounded with norm at most one. At a far pole s with v_p(s)<0, set

\[
\tau^{\rm an}((z-s)^{-1})
=-\sum_{k\ge0}\frac{(k+1)E_k}{2^{k+1}}s^{-k-2}.
\]

This converges p-adically. Let

\[
C_p=\sum_{a\ne0}\epsilon_a\tau^{\rm an}((z+a/p)^{-1}),
\qquad Y=\delta(p^2X+C_p/4).
\]

Here C_p belongs to p^2 Z_p, so Y=chi_4(p)p^2X+c_p with c_p in p^2 Z_p. If near poles are evaluated using tau_Y and far poles by the analytic expansion, then

\[
\boxed{\tau_X(g)=\frac1p\sum_{a=-h}^h\epsilon_a\tau_Y^{\rm ext}(g(a+pz)).}
\]

Proof: for polynomials use

\[
\operatorname{sech}(z/2)=\sum_{a=-h}^h\epsilon_a e^{az}\operatorname{sech}(pz/2)
\]

and differentiate once in the polynomial functional. The definition of Y makes the identity hold at 1/x. The right-hand side has the same reflection and shift-plus identities as the left: all interior shifts cancel because epsilon_{a+1}=-epsilon_a. The two boundary terms give g'(1/2). These identities determine the value at every integer pole. Analytic far-pole identities follow by continuity.

For odd primes this controls polynomial moments at every degree with no Bernoulli denominator loss. It is NOT a completed determinant valuation estimate. Near harmonic indices must still be checked: denominators of S_j involve odd integers through 2j-1, not integers only through j. The prime 2 is excluded from this distribution identity.

The auxiliary script checks 161 integer-pole instances modulo p^8 for p=3,5,7,11,13. These tests are supplementary to the proof, not a substitute for it.

## 7. Certified finite computations

The script calculates every coefficient in Q exactly, clears denominators, and removes the entire gcd. It encloses G using the positive Euler-transformed expansion

\[
G=\sum_{n\ge0}\frac{b_n A_n}{2^{n+1}},\quad
b_n=\frac{4^n(n!)^2}{(2n+1)!},\quad A_n=\sum_{k=0}^n\frac1{2k+1}.
\]

Here b_n A_n = integral_0^1 (-log x)(1-x^2)^n dx lies in (0,1], so the tail after T terms is bounded by 2^{-T}. Directed integer rounding encloses the partial sum. Polynomial Horner evaluation is also outward-rounded. Logarithms use the rational atanh series with an explicit tail bound.

Certified intervals for log P_K(G):

| K | Lower bound | Upper bound |
|---|---:|---:|
|5|-8.548010|-8.548009|
|10|4.008924|4.008925|
|15|34.771160|34.771161|
|20|80.417576|80.417577|
|25|173.373779|173.373780|
|30|282.344709|282.344710|
|40|610.548613|610.548614|

For K=30,N=2, r=1,2,3 the corresponding logarithms lie respectively in
(288.272546,288.272547), (437.944743,437.944744), and
(683.670643,683.670644). Their degrees are 28. For the exact paper ratio K=40,N=3,r=3, the degree-37 primitive Catalan polynomial has log value in [1369.900588,1369.900589].

At K=40, the primitive leading coefficient has v_2=368. Because the raw leading coefficient is (-4)^40, the primitive normalizing scalar has v_2=288. This is an exact finite value, not an asserted asymptotic formula.

The growing-pole rational approximants also lose after reduction to lowest terms:

| n | j | Digits in reduced denominator | log rational error | log cleared linear form |
|---|---|---:|---:|---:|
|40|20|99|-122.297076 to -122.297075|104.531757 to 104.531758|
|80|40|209|-245.672557 to -245.672556|234.273338 to 234.273339|
|160|80|427|-492.434997 to -492.434996|488.516057 to 488.516058|

The JSON files contain exact polynomial and rational-approximant coefficients and the certificate bounds as integer millionths.

## 8. What remains

An irrationality proof by this determinant route requires primitive integer polynomials with positive values tending to zero fast enough relative to their degrees. A sufficient target is degree O(K) and log P_K(G)<=-epsilon K^2 eventually. No family in this note has been shown to meet that target.

The exact primitive computations mean that a scalar or full-basis change cannot repair the tested values. A different rational-function space or a proper arithmetic-selected subspace could change the primitive polynomial. The continuous dual Hahn formulas and the odd-prime distribution law provide tools for studying such alternatives. Neither positivity alone nor the existence of explicit rational approximants supplies the missing arithmetic decay.

## Sources

- Supplied manuscript: Aabir Fauzan, *Zeta(5) is irrational*, 17 September 2026, especially Sections 2–5 and Appendix C. Its irrationality claim is not an input to the results here.
- NIST DLMF 18.25, continuous dual Hahn weights and norms: https://dlmf.nist.gov/18.25
- NIST DLMF 18.26, hypergeometric representation and generating function: https://dlmf.nist.gov/18.26
- Dane Wachs, *A note on a recent claimed proof of the irrationality of Catalan's constant*, arXiv:2609.22339. This concerns a different proposed construction and motivates explicit tracking of the prime 2; it is not used to prove any identity or computation above.
