# Second harmonics of zeta zeros: optimized coefficients, twists, localization, and consequences

Research note — 6 December 2026

## Status and attribution

This note develops deductions from the analytic lemmas in *An Upper Bound for the Second Harmonic of the Zeros of the Riemann Zeta Function*, December 2026, hosted at <https://marbinner.github.io/documents/second_harmonic.pdf> (the source manuscript). Throughout, RH and GRH for Dirichlet L-functions are hypotheses, as in that manuscript. No claim about the independent status of those hypotheses is needed.

The source manuscript supplies the rational first-harmonic formula, the Landau–Gonek formula, the elementary coprime Möbius-sum bound, and a real additive-twist estimate under GRH. The support changes, weighted mean-square functional, exact variational optimization, stronger constants, and consequences below are deductions developed in this discussion. Their novelty has not been established by an exhaustive literature review. This is a research proof development, not a report of external refereeing or formal verification.

The strongest endpoint estimates below are stated with an o(1) remainder. The source's O(log log T / log T) rate must not be transferred to these new endpoints merely by taking a fixed exponent to its limit.

## 1. Main results

Write rho = 1/2 + i gamma for the nontrivial zeros, counted with multiplicity, and put

\[
v_\gamma=\chi(\rho)=e^{-2i\vartheta(\gamma)},\qquad
w_\gamma=\vartheta(\gamma)/\pi,\qquad
H_2(T;x)=\sum_{0<\gamma\le T}v_\gamma^2x^{i\gamma}.
\]

Also let N(T) count the zeros in this range. Under RH and Dirichlet GRH, the source's analytic inputs give the following strengthened bounds.

### Theorem A: optimized untwisted bound

\[
|H_2(T;1)|\le(C_0+o(1))N(T),
\qquad
C_0=\frac{16}{17+8\log(4/3)}
=0.828952982589864767\ldots.
\]

This improves both the source constant 8/9 and the unweighted quadrilateral constant 5/6.

### Theorem B: uniform real twists

For every compact K contained in (0,infinity),

\[
\sup_{x\in K}|H_2(T;x)|\le(C_{\rm tw}+o_K(1))N(T),
\qquad
C_{\rm tw}=\frac{2}{3+5\log(6/7)}
=0.897164090874967250\ldots.
\]

This improves the source's 15/16. For every fixed positive rational x, the stronger constant C_0 applies. More generally C_0 applies uniformly for x in K which, at height T, lie within (log T)/T of a reduced rational with denominator at most log^3 T.

### Theorem C: short intervals

For fixed delta > 0 and T^(1/2+delta) <= H <= T, write

\[
\alpha=\frac{\log H}{\log T},\qquad r=2\alpha-1.
\]

Define

\[
g(a)=\min\{(1-a)/2,1-2a\},\quad 0\le a\le1/2,
\]

\[
J(r)=\int_0^{1/2}\frac{da}{(1-rg(a))(1+ra)^2},\qquad
d(r)=\left(rJ(r)+\frac1{1+r/2}\right)^{-1}.
\]

Then, uniformly in that range of H,

\[
\left|\sum_{T<\gamma\le T+H}v_\gamma^2\right|
\le\bigl(d(r)+o_\delta(1)\bigr)\bigl(N(T+H)-N(T)\bigr).
\]

Here d(0)=1 and d(1)=C_0. A simpler consequence is

\[
\frac{|H_{2,(T,T+H]}|}{N(T+H)-N(T)}
\le1-\frac{(2\alpha-1)^2}{6}+o_\delta(1)
\le1-\frac{2\delta^2}{3}+o_\delta(1).
\]

The source's corresponding saving is 4 delta^2 / 9.

The same bounds hold after inserting a fixed nonnegative bounded-variation weight W((gamma-T)/H), with integral of W on [0,1] strictly positive, and normalizing by the weighted number of zeros. This note does not assert a uniform-in-x short-interval version of Theorem B.

## 2. The elementary phase inequality

For |v_j|=1 and arbitrary complex P_j, set

\[
A=\sum v_j\overline{P_j},\quad B=\sum v_jP_j,\quad
D=\sum|P_j|^2,\quad E=\sum P_j^2.
\]

Expanding v_j-lambda P_j and applying the triangle inequality gives

\[
\left|\sum v_j^2\right|
\le N-2\Re(\overline\lambda A)
+|\lambda|^2(D+|E|)+2|\lambda||B|.
\]

Taking lambda=A/(D+|E|) yields

\[
\left|\sum v_j^2\right|
\le N-\frac{|A|^2-2|A||B|}{D+|E|}.
\tag{2.1}
\]

Thus B=o(A) and E=o(D) reduce the problem to maximizing |A|^2/(ND).

For H_2(T;x), use v_j=v_gamma x^(i gamma/2) and P_j=P(gamma)x^(i gamma/2). The quantities A and D are unchanged; B and E acquire the real twist x^(i gamma).

## 3. Arithmetic inputs and logarithmic coordinates

For a reduced positive rational X=h/k, let

\[
c(X)=-\frac{\mu(h)}{2\pi\varphi(h)}\sqrt{h/k}.
\tag{3.1}
\]

For coprime positive integers h,k <= T^(1/2), the source's Lemma 3.4 gives

\[
\sum_{0<\gamma\le T}v_\gamma X^{-i\gamma}
=Tc(X)+O\left(T^{1/2}\log^2T
 [\sqrt h+\sqrt X+X^{-1/2}]\right).
\tag{3.2}
\]

The other basic inputs used below are:

* The Landau–Gonek formula for sums of z^(i gamma), including proximity errors near 1 and prime powers (source Lemma 3.5).
* Uniform boundedness of coprime partial sums of mu(n)/phi(n), and the harmonic estimates G(z)=sum_{n<=z}mu(n)^2/phi(n)=log z+O(1) and G_p(z)=(1-1/p)log z+O(1) (source Lemma 4.1).
* The real additive-character estimate, for beta=a/q+eta with q>=1, (a,q)=1, Y>=2, and |eta|<=1,

\[
\sum_{n\le Y}\Lambda(n)e(n\beta)
=\frac{\mu(q)}{\varphi(q)}\int_0^Y e(\eta u)\,du
+O\left(\sqrt{qY}(1+\sqrt{|\eta|Y})\log^2(qY)\right)
\tag{3.3}
\]

under RH and Dirichlet GRH (source Lemma 6.1).

Let Omega be a fixed downward-closed region in the nonnegative quadrant, with a decreasing piecewise smooth upper boundary b=g(a), 0<=a<=A. Choose a real bounded piecewise smooth coefficient weight f. Put L=log M and

\[
P_f(\gamma)=\sum_{(\log h/L,\log k/L)\in\Omega\atop(h,k)=1}
c(h/k)f(\log h/L,\log k/L)(h/k)^{i\gamma}.
\tag{3.4}
\]

The weights used below are Lipschitz on Omega. Boundary truncation is allowed: along each inner sum the resulting weight has bounded total variation, including its terminal jump.

For q=1,2, coprime harmonic summation and partial summation imply

\[
\sum_Xc(X)^2f(\log h/L,\log k/L)^q
=\frac{L^2}{4\pi^2}\iint_\Omega f^q+O_f(L).
\tag{3.5}
\]

For completeness, fix h and sum 1/k against the function of log k/L. The coprime harmonic estimate has error O(epsilon(h)); bounded variation of the weight preserves this order. Summing f_0(h)epsilon(h), where f_0(h)=mu(h)^2 h/phi(h)^2, costs O(L). The remaining h-sum is a Stieltjes integral against G(h)=log h+O(1), and the variation of its weighted logarithmic cross section is O_f(L). This gives (3.5).

## 4. The weighted mean-square functional

Extend f by zero outside Omega and define its row and column integrals

\[
\rho_f(a)=\int f(a,b)\,db,\qquad
\kappa_f(b)=\int f(a,b)\,da.
\]

For eta>=0 define

\[
\mathcal Q_\eta(f)=\iint f^2
+\eta\int\kappa_f(b)^2\,db
-\eta\int\rho_f(a)^2\,da.
\tag{4.1}
\]

The negative row term and positive column term are important. They are arithmetic main terms, not error terms.

### 4.1 Derivation from the prime ratios

The source decomposes the ratio-p contribution to the Landau term as

\[
4\pi^2L_D^{(p)}=\log p\left(\frac{S_1(p)}p-\frac{S_2(p)}{p-1}\right).
\]

For logarithmic coefficient weights, S_1 contains the product f(a,b)f(a,b+t), while S_2 contains f(a,b)f(a+t,b), where t=log p/L. Uniform partial summation gives

\[
S_1(p)=(1-1/p)L^2J_b(t)+O_f(L),
\]

\[
S_2(p)=(1-1/p)^2L^2J_a(t)+O_f(L),
\]

where

\[
J_b(t)=\iint f(a,b)f(a,b+t)\,da\,db,
\qquad
J_a(t)=\iint f(a,b)f(a+t,b)\,da\,db.
\]

The leading coefficient in S_1/p and S_2/(p-1) is the same, namely (p-1)/p^2. Summing the O_f(L) errors with weight log p/p gives O_f(L^2). The difference between (p-1)/p^2 and 1/p also costs O_f(L^2).

Using sum_{p<=z}log p/p=log z+O(1), partial summation gives

\[
L_D=\frac{L^3}{4\pi^2}\int_0^\infty[J_b(t)-J_a(t)]\,dt+O_f(L^2).
\]

For real f, integration over ordered pairs yields

\[
\int_0^\infty J_b(t)\,dt=\frac12\int\rho_f^2,
\qquad
\int_0^\infty J_a(t)\,dt=\frac12\int\kappa_f^2.
\]

Higher prime powers contribute O_f(L^2). Therefore

\[
L_D=\frac{L^3}{8\pi^2}
\left(\int\rho_f^2-\int\kappa_f^2\right)+O_f(L^2).
\tag{4.2}
\]

This derivation does not require a symmetric region or a symmetric weight. For a symmetric f on a symmetric region the two integrals agree; that is the cancellation used in the earlier unweighted 5/6 argument.

### 4.2 Other moments and the saving

In the ranges justified below, the signed product coefficients still satisfy the source's O_f(L)d(u,v) bound. To see this, use its g_1,g_2 factorization of products of reduced fractions. For fixed g_1, downward closure leaves an initial interval in g_2. Each coefficient weight, or product of two weights, has uniformly bounded variation along this interval. Abel summation applies to the bounded coprime mu(g_2)/phi(g_2) partial sums. The remaining g_1 sum is O(L).

Consequently B=o(TL^2) and E=o(N(T)L^2). For the positive optimizing weights used below, these imply B=o(A) and E=o(D). The principal terms are

\[
A=\frac{TL^2}{4\pi^2}\iint f+o(TL^2),
\]

\[
D=\frac{N(T)L^2}{4\pi^2}
\left[\mathcal Q_\eta(f)+o(1)\right],
\qquad \eta=\frac{L}{\log T}.
\tag{4.3}
\]

Here replacing T L/(2 pi N(T)) by L/log T costs only O_f(1/log T).

It follows from (2.1) that the leading saving is

\[
\boxed{\eta^2\frac{|\iint f|^2}{\mathcal Q_\eta(f)}.}
\tag{4.4}
\]

## 5. Exact solution of the variational problem

This section is a general functional theorem independent of the zeta application.

Let g:[0,A]->[0,B] be continuous, strictly decreasing, piecewise C^1, with g(0)=B and g(A)=0. Let h=g^(-1). Assume B<1. The domain is Omega_g={(a,b):0<=a<=A,0<=b<=g(a)}. Symmetry and the identity g(g(a))=a are not required.

For eta=1, let Q=Q_1. Cauchy–Schwarz along rows gives

\[
\int\rho_f^2\le B\iint f^2,
\quad\text{so}\quad Q(f)\ge(1-B)\|f\|_2^2.
\tag{5.1}
\]

For complex weights, define the complex extension of Q using absolute squares of f, its row integrals, and its column integrals in (4.1). The associated positive self-adjoint operator is

\[
\mathcal Lf=f+\kappa_f(b)-\rho_f(a).
\]

Define

\[
I(a)=\int_0^a\frac{du}{(1-g(u))(1+u)^2},\qquad
C(g)=\left(I(A)+\frac1{1+A}\right)^{-1}.
\tag{5.2}
\]

Set

\[
R(a)=-a+C(g)(1+a)I(a),\qquad \rho(a)=R'(a),
\]

\[
\kappa(b)=\frac{h(b)+R(h(b))}{1+h(b)}=C(g)I(h(b)),
\]

\[
f_*(a,b)=1+\rho(a)-\kappa(b).
\tag{5.3}
\]

### 5.1 Verification, including boundary constants

The actual column integral of f_* equals kappa, since R(0)=0. For the row integral, consider

\[
F(a)=(1-g(a))R'(a)-g(a)+\int_0^{g(a)}\kappa(b)\,db.
\]

On each smooth piece,

\[
R''(a)=\frac{C(g)g'(a)}{(1-g(a))^2(1+a)}.
\]

Since h(g(a))=a, differentiation gives F'(a)=0. The function is continuous at the breakpoints, and

\[
F(A)=R'(A)=-1+C(g)I(A)+\frac{C(g)}{1+A}=0.
\]

Thus F=0 everywhere. The actual row integral is rho, and therefore L f_*=1. This check prevents the differential equation from introducing spurious solutions.

Moreover,

\[
\iint f_*=R(A)=1-C(g),\qquad Q(f_*)=1-C(g).
\tag{5.4}
\]

Cauchy–Schwarz in the Q-inner product proves, for every real or complex square-integrable f,

\[
\left|\iint f\right|^2\le(1-C(g))Q(f).
\tag{5.5}
\]

Equality is attained by a scalar multiple of f_*. Hence the optimal normalized harmonic bound supplied by this fixed-support functional is exactly C(g).

### 5.2 Admissibility of the optimizer

The row function rho decreases to zero; the column function kappa is nonnegative and decreasing. Directly from the endpoint values,

\[
\frac{C(g)}{1+A}\le f_*\le\frac{C(g)}{1-B}.
\tag{5.6}
\]

For the polygonal boundaries below, f_* is Lipschitz and piecewise C^1. Thus it satisfies the boundedness and variation requirements in the arithmetic estimates.

### 5.3 The localized functional

For 0<=eta<=1, replace Q by Q_eta. The same argument gives

\[
C_g(\eta)=\left[
\eta\int_0^A\frac{du}{(1-\eta g(u))(1+\eta u)^2}
+\frac1{1+\eta A}\right]^{-1},
\tag{5.7}
\]

and

\[
\eta^2\sup_{f\ne0}\frac{|\iint f|^2}{Q_\eta(f)}=1-C_g(\eta).
\tag{5.8}
\]

At eta=0 the right side is zero. For eta>0 an explicit construction uses I_eta(a), the integral in (5.7) with upper limit a, and

\[
R_\eta(a)=-a/\eta+(C_g(\eta)/\eta)(1+\eta a)I_\eta(a),
\]

\[
\rho_\eta=R_\eta',\quad
\kappa_\eta(b)=C_g(\eta)I_\eta(h(b)),\quad
f_\eta=1+\eta\rho_\eta-\eta\kappa_\eta.
\]

Then L_eta f_eta=1 and eta^2 integral f_eta=1-C_g(eta). The family extends continuously to eta=0 and has uniform bounds and variation on compact eta ranges in [0,1].

## 6. The untwisted support and its optimum

The pointwise first-harmonic error costs associated with A and B impose, in power coordinates,

\[
2a+b<1,\qquad a+2b<1.
\]

The limiting downward-closed region is

\[
\Omega_0=\{a,b\ge0:2a+b\le1,\ a+2b\le1\},
\]

with boundary g_0(a)=min((1-a)/2,1-2a), A=B=1/2. To remain strictly inside the error range, first take M=T^sigma with fixed 0<sigma<1 and use h^2 k<=M, h k^2<=M.

The coefficient-weighted first-harmonic errors are

\[
\ll_f\sqrt{TM}\log^3T.
\]

This follows by splitting at h=M^(1/3) and using K(h)=min(M/h^2,sqrt(M/h)). For example sum |c(h/k)|sqrt h and sum |c(h/k)|sqrt k are O(sqrt M log M). The other two weights in (3.2) are no larger.

For the mean-square remainder, the source's near-rational arguments with d(u,v)<<_epsilon(uv)^(-1/2+epsilon) give

\[
O_{f,\epsilon}(M^{1+\epsilon}\log^C T).
\]

Choose epsilon so sigma(1+epsilon)<1. Both error types are then negligible. The same signed convolution estimates give B=o(A), E=o(D).

For the constant coefficient weight, area(Omega_0)=1/6, giving the earlier 5/6 bound. For the exact optimum,

\[
I(1/2)=\int_0^{1/3}\frac{2\,da}{(1+a)^3}
+\int_{1/3}^{1/2}\frac{da}{2a(1+a)^2}
=\frac{19}{48}+\frac12\log(4/3).
\]

Adding 1/(1+A)=2/3 gives

\[
C(g_0)=\frac{16}{17+8\log(4/3)}=C_0.
\]

Apply (4.4) with fixed sigma, then let sigma increase to one. Continuity of the functional gives Theorem A.

### Scope of optimality

The constant is optimal for the displayed quadratic-form problem on Omega_0, including arbitrary square-integrable coefficient weights. Enlarging the set of admissible weights on the same support cannot improve it. Any smaller support can be embedded by zero extension, so it cannot improve that variational maximum either.

This is not a universal lower bound for the actual second harmonic, nor an obstruction to other number-theoretic methods. In particular, averaged errors, other frequency families, or additional arithmetic information could alter the admissible support or the moment functional.

## 7. Uniform real twists: an asymmetric support is better

The limiting support for the uniform-twist argument can be enlarged beyond the symmetric cubic region. The two relevant constraints are

\[
2a+b\le1\quad\text{and}\quad a+3b\le1.
\]

The first controls A. The second controls the aggregate real-twist error. It also implies the a+2b<=1 condition needed in the nearby-rational case. Thus use

\[
\Omega_{\rm tw}=\{a,b\ge0:2a+b\le1,\ a+3b\le1\},
\tag{7.1}
\]

or in integer variables h^2 k<=M and h k^3<=M. Its vertices are (0,0), (1/2,0), (2/5,1/5), (0,1/3), and its area is 7/60. Its boundary is

\[
g_{\rm tw}(a)=\min\{(1-a)/3,1-2a\}.
\]

The lack of symmetry is harmless: the full functional Q retains the Landau contribution.

### 7.1 Adapt the rational approximation to each frequency

For X=h/k, set beta_X=Xx and Y_X=T/(2 pi Xx). The first-harmonic formula reduces B(T;x) to weighted prime sums S(Y_X;beta_X).

Choose separately for each X a Dirichlet approximant a_X/q_X with

\[
q_X\le Q_X=\lfloor\sqrt{Y_X}\rfloor,\qquad
|\beta_X-a_X/q_X|\le1/(q_XQ_X).
\]

Equation (3.3) gives an error O_K(Y_X^(3/4) log^2 T). After multiplication by (Xx)^(1/2)c(X)f, the total is

\[
\ll_{K,f}T^{3/4}\log^2T\sum_X|c(X)|X^{-1/4}.
\]

On (7.1),

\[
\sum_X|c(X)|X^{-1/4}\ll M^{1/4}\log M.
\tag{7.2}
\]

To check (7.2), use K(h)=min(M/h^2,(M/h)^(1/3)), whose branches meet at h=M^(2/5). Summing k^(-1/4) up to K(h) gives K(h)^(3/4). The first branch contributes O(M^(1/4)log M); the tail contributes O(M^(1/4)). Therefore the aggregate error is O(T^(3/4)M^(1/4)log^3T), negligible for fixed M=T^sigma, sigma<1.

### 7.2 Control the rational main terms uniformly

If x is within (log T)/T of a reduced R_0=u_0/v_0 with v_0<=log^3T, use the exact reduced fraction R_0X in (3.3). The phase integral factor is common across X. The main term is a signed C^* sum of size O_{K,f}(T log M); its error is negligible for fixed sigma<1. Indeed max_{Omega_tw}(a/2+b)=2/5, so its coefficient-weighted square-root term is at most sqrt T M^(2/5) times logarithms.

Otherwise put r_X=a_X/(q_XX). If r_X=u/v is reduced, then

\[
v\le q_Xh\ll_K\sqrt{Thk}\le T^{1/2}M^{3/10},
\tag{7.3}
\]

since max(a+b)=3/5 on Omega_tw. The total coefficient weight belonging to a particular reduced u/v is O_{K,f}(log^2 M v^(-7/8)), by the source's denominator grouping argument and the enclosing square.

Let omega=log T. Fractions with denominator at most omega^3 are separated by at least omega^(-6). The hypothesis of this case bounds the contribution of the possible closest such fraction by T/omega, before the logarithmic coefficient factor. For dyadic V>=omega^3, the contribution is at most

\[
O_{K,f}\bigl(V^{-7/8}(T+V^2\log T)\bigr).
\]

The largest denominator in (7.3) is at most T^(4/5), so the spacing error is at most T^(9/10) times logarithms. Thus the total main term is O_{K,f}(T log T). In both cases B(T;x)=o(A), uniformly on K.

### 7.3 The other moments

The same bounded-variation signed convolution estimate controls E(T;x). Applying the refined near-rational bound to the enclosing square h,k<=sqrt M gives a remainder O_{K,f,epsilon}(M^(1+epsilon)log^C T). The near-resonant terms have size O_{K,f}(T log^2 T). The corresponding D estimate uses the exact weighted Landau main term from Section 4.

For fixed sigma<1 choose epsilon with sigma(1+epsilon)<1. The uniform four-moment argument is therefore valid on Omega_tw.

### 7.4 Evaluate the optimum

Here A=1/2, B=1/3, with breakpoint 2/5. Therefore

\[
I(1/2)=\int_0^{2/5}\frac{3\,da}{(a+2)(a+1)^2}
+\int_{2/5}^{1/2}\frac{da}{2a(1+a)^2}
=\frac56+\frac52\log(6/7).
\]

After adding 2/3,

\[
C(g_{\rm tw})=\frac2{3+5\log(6/7)}=C_{\rm tw}.
\]

Take the limsup for fixed sigma, uniformly in x in K, and then let sigma increase to one. This proves Theorem B. The same proof with the quadratic region Omega_0 gives C_0 for fixed rational twists or the specified nearby-rational sets.

## 8. Localization and nonnegative weights

Take I=(T,T+H] and N_I=N(T+H)-N(T). Fix delta>0 and sigma<1, and put

\[
M=(H^2/T)^\sigma,\qquad
\eta=\log M/\log T=\sigma(2\alpha-1).
\]

Use the quadratic region Omega_0. Subtracting the full moment formulas at T+H and T replaces T in each arithmetic main term by H. It replaces N(T) by N_I. The coefficient data are kept fixed during subtraction.

The first-harmonic error is O(sqrt(TM)log^C T), whose ratio to H is at most a fixed power T^(-(1-sigma)delta) times logarithms. The mean-square error is O_epsilon(M^(1+epsilon)log^C T); choose sigma(1+epsilon)<1. Its ratio to H also tends to zero uniformly for T^(1/2+delta)<=H<=T.

Since N_I=H log T/(2 pi)+O(H+log T), the four-moment calculation gives the saving in (4.4) with this eta. Optimizing by (5.7)-(5.8), then taking sigma to one, proves Theorem C uniformly in H. Uniform continuity of d on [0,1] justifies the last limit.

For a fixed W>=0 of bounded variation on [0,1] with integral W>0, Stieltjes partial summation inserts W((t-T)/H) into all four moments. The arithmetic main term H is replaced by H integral W, the counting main term by the weighted zero count, and errors are multiplied by a constant controlled by sup W plus its total variation. The normalized quotient is unchanged. Positivity is essential to retain the Hilbert-space inequality.

## 9. What would improve these results further?

The exact optimizer proves that no change of coefficient weights inside the same fixed supports, evaluated through the same limiting mean-square functional, improves the displayed constants. This is a limitation of that specified variational framework only.

Concrete ways to leave the framework include averaging rational first-harmonic errors before taking absolute values, exploiting additional off-diagonal cancellation, allowing other frequencies, or proving new mixed moments. None is supplied by the present calculations.

These results do not establish H_2=o(N), higher-harmonic cancellation, local pair correlation, failure of the drifting Alternative Hypothesis, or a uniform real-twist theorem on short intervals. The moment consequences in the appendix explicitly separate global phase information from local-spacing information.

## References and source locations

1. *An Upper Bound for the Second Harmonic of the Zeros of the Riemann Zeta Function*, December 2026, <https://marbinner.github.io/documents/second_harmonic.pdf>. Principal inputs: Lemmas 2.1, 3.4, 3.5, 4.1, 4.3, 6.1; the near-rational estimates in Sections 4.3 and 6.3; the refined divisor bound noted in Section 7.2.
2. Juan Arias de Reyna, *On the distribution (mod 1) of the normalized zeros of the Riemann Zeta-function*, <https://arxiv.org/abs/1403.7126>.
3. Jeffrey C. Lagarias and Brad Rodgers, *Higher Correlations and the Alternative Hypothesis*, <https://arxiv.org/abs/1905.12123>.



---

# Appendix: Moment consequences and logical limits

## Setup and scope

Let \(\mu_T\) be the empirical probability measure of the unfolded zero phases, with zeros counted with multiplicity,
\[
Z_\gamma=e^{-2\pi i w_\gamma}=\chi(\rho),
\qquad
w_\gamma=\vartheta(\gamma)/\pi,
\]
and put
\[
m_j(T)=\frac1{N(T)}\sum_{0<\gamma\le T} Z_\gamma^j.
\]
The inputs for this appendix are
\[
m_1(T)\longrightarrow0,
\qquad
\limsup_{T\to\infty}|m_2(T)|\le c,
\qquad 0\le c<1.
\]
Write
\[
v=\frac{1+c}{2},\qquad \ell=\frac{1-c}{2}.
\]

We first prove exact statements for an arbitrary probability measure on the unit circle satisfying \(EZ=0\) and \(|EZ^2|\le c\). The corresponding empirical-zero assertions have an \(o(1)\) error. These errors are uniform in the phase center: the elementary inequalities below depend on the first moment only through its modulus and on the second moment through its modulus. Statements not using the first moment are identified by their proofs.

The sharpness assertions are sharpness **from these moment constraints**. They are not assertions that the displayed extremizing measures occur for zeta zeros, nor claims that the numerical bounds are best possible using all known number theory.

The underlying zero-distribution problem and its original second-harmonic formulation are in [1]. The distinction between global phase information and the Alternative Hypothesis on consecutive gaps is discussed in [1, Section 7] and [2, Section 2.3]. The deductions and comparison sequences below are proved directly.

## 1. A sharp bound for a single residue class

### Proposition 1

For every point \(\omega\) on the unit circle,
\[
\boxed{\Pr(Z=\omega)\le\frac{1+c}{3+c}.}
\]
Consequently, uniformly for real \(a\),
\[
\boxed{
\frac{\#\{0<\gamma\le T:w_\gamma\in a+\mathbb Z\}}{N(T)}
\le\frac{1+c}{3+c}+o(1).
}
\]

**Proof.** Rotate so that \(\omega=1\), and set \(X=\Re Z\). Then
\[
EX=0,\qquad EX^2=\frac{1+\Re EZ^2}{2}\le v.
\]
Since \(X\in[-1,1]\), the nonnegative polynomial majorant
\[
\mathbf1_{\{X=1\}}\le\frac{(X+v)^2}{(1+v)^2}
\]
gives
\[
\Pr(Z=1)\le\frac{EX^2+2vEX+v^2}{(1+v)^2}
\le\frac{v}{1+v}=\frac{1+c}{3+c}.
\]
For the empirical measures the same calculation has an error bounded by a constant times \(|m_1(T)|\), together with the error in the upper bound on \(|m_2(T)|\). This also proves uniformity in the rotation. \(\square\)

**Sharpness.** Give mass \(v/(1+v)\) to \(Z=1\) and mass \(1/[2(1+v)]\) to each of the conjugate points
\[
Z=e^{\pm i\arccos(-v)}.
\]
Then
\[
EZ=0,\qquad EZ^2=2v-1=c,
\]
and the atom at 1 attains the bound.

The first moment alone would give the weaker bound \(1/2\). One cannot simply halve the half-lattice occupancy bound in the next proposition: the rest of the circle can compensate for unequal masses at antipodal points.

Taking \(a=0\) concerns zeros at points satisfying \(\vartheta(\gamma)\in\pi\mathbb Z\). It does not count zeros inside individual Gram intervals, and it does not assert Gram's law.

## 2. Sharp half-lattice and tube bounds

For real \(a\), define
\[
d_a(w)=\operatorname{dist}(w,a+\tfrac12\mathbb Z)\in[0,\tfrac14].
\]

### Proposition 2

For \(0\le r<1/4\),
\[
\boxed{
\Pr(d_a(w)\le r)
\le\min\left\{1,\frac{1+c}{1+\cos(4\pi r)}\right\}.
}
\]
In particular,
\[
\boxed{\Pr(w\in a+\tfrac12\mathbb Z)\le\frac{1+c}{2}=v.}
\]
These bounds require only the second-moment hypothesis.

**Proof.** Put \(q=\cos(4\pi r)\) and \(p=\Pr(d_a(w)\le r)\). On the indicated tube,
\[
\cos(4\pi(w-a))\ge q,
\]
and everywhere its value is at least \(-1\). Hence
\[
c\ge\Re(e^{4\pi ia}EZ^2)
\ge pq-(1-p).
\]
Rearranging gives the bound; the additional bound by 1 is automatic. \(\square\)

The tube bound is nontrivial precisely for
\[
r<r_c:=\frac{\arccos c}{4\pi}.
\]
In this range it can equivalently be written as an explicit escaping proportion:
\[
\Pr(d_a(w)>r)\ge
\frac{\cos(4\pi r)-c}{1+\cos(4\pi r)}.
\]

**Sharpness, including \(EZ=0\).** When \(q\ge c\), put total mass
\[
p=\frac{1+c}{1+q}
\]
equally on the four unfolded phases
\[
a+r,\quad a-r,\quad a+\tfrac12+r,\quad a+\tfrac12-r,
\]
and distribute the remaining mass equally between \(a+1/4\) and \(a+3/4\). Coincident points at \(r=0\) are combined. Antipodal symmetry gives \(EZ=0\), while
\[
EZ^2=e^{-4\pi ia}\{pq-(1-p)\}=ce^{-4\pi ia}.
\]
For \(r\ge r_c\), the four points with \(r=r_c\) carry a probability measure wholly inside the tube and satisfying the same moments. Thus the bound by 1 is also sharp.

At \(r=0\), an extremizer has masses \(v/2\) at each of \(Z=1,-1\) and \(\ell/2\) at each of \(Z=i,-i\), after rotation. In particular, adding the vanishing first harmonic cannot improve the half-lattice occupancy constant \(v\).

## 3. A sharp RMS distance bound

### Proposition 3

For every real \(a\),
\[
\boxed{
\bigl(E d_a(w)^2\bigr)^{1/2}\ge\frac{\arccos c}{4\pi}.
}
\]
Only the second-moment hypothesis is needed. The corresponding zero statement is
\[
\boxed{
\left(\frac1{N(T)}\sum_{0<\gamma\le T}d_a(w_\gamma)^2\right)^{1/2}
\ge\frac{\arccos c}{4\pi}-o(1),
}
\]
uniformly in \(a\).

**Proof.** First,
\[
E\sin^2(2\pi d_a(w))
=\frac{1-\Re(e^{4\pi ia}EZ^2)}2\ge\ell.
\]
The function
\[
g(y)=(\arcsin\sqrt y)^2,\qquad 0\le y\le1,
\]
is increasing and convex. Indeed, writing \(y=\sin^2x\), \(0<x<\pi/2\), gives
\[
g'(y)=\frac{2x}{\sin 2x}.
\]
This is increasing in \(x\), because
\[
\sin 2x-2x\cos2x\ge0;
\]
the left side vanishes at 0 and has derivative \(4x\sin2x\ge0\).

Since \(0\le2\pi d_a\le\pi/2\), Jensen's inequality yields
\[
E d_a^2
=\frac{E g(\sin^2(2\pi d_a))}{4\pi^2}
\ge\frac{g(\ell)}{4\pi^2}
=\left(\frac{\arccos c}{4\pi}\right)^2.
\]
The last identity uses \(\arcsin\sqrt{(1-c)/2}=\tfrac12\arccos c\). \(\square\)

**Sharpness.** Give equal mass to the four phases
\[
a\pm r_c,\qquad a+\tfrac12\pm r_c.
\]
Then \(EZ=0\), \(|EZ^2|=c\), and every point has distance exactly \(r_c\) from the selected half lattice.

This is a mean squared distance statement. It does not imply that every zero stays a positive distance away from the lattice, or even that no zero lies exactly on it.

## 4. Phase covariance

Let \(U=(\Re Z,\Im Z)\). Under \(EZ=0\), its covariance matrix is
\[
\operatorname{Cov}(U)
=\frac12
\begin{pmatrix}
1+\Re EZ^2&\Im EZ^2\\
\Im EZ^2&1-\Re EZ^2
\end{pmatrix}.
\]
Its two eigenvalues are
\[
\frac{1+|EZ^2|}{2},\qquad\frac{1-|EZ^2|}{2}.
\]
Consequently every unit direction has variance between \(\ell\) and \(v\):
\[
\boxed{
\ell\le\operatorname{Var}(\Re(e^{-i\phi}Z))\le v
\quad\text{for every }\phi.
}
\]
For empirical zero phases the centering correction is a matrix of operator norm \(|m_1(T)|^2=o(1)\), so the same interval holds up to \(o(1)\), uniformly in direction. The four-point extremizer in Proposition 2 attains both endpoints.

## 5. All-pairs phase dispersion and collisions

Let \(Z,Z'\) be independent samples from the phase measure. Their unfolded phases satisfy the identity
\[
\boxed{
E\sin^2(2\pi(w-w'))=\frac{1-|EZ^2|^2}{2}\ge\frac{1-c^2}{2}.
}
\]
This follows by taking the real part of
\[
E e^{-4\pi i(w-w')}=EZ^2\,\overline{EZ^2}=|EZ^2|^2.
\]
For zeros, the exact finite-sample identity is
\[
\frac1{N(T)^2}\sum_{0<\gamma,\gamma'\le T}
\sin^2(2\pi(w_\gamma-w_{\gamma'}))
=\frac{1-|m_2(T)|^2}{2}.
\]
The sum is over ordered pairs including the diagonal; deleting the diagonal changes normalized quantities by \(O(1/N(T))\).

Since \(\sin^2(2\pi x)\) vanishes exactly when \(x\in\tfrac12\mathbb Z\), and is at most 1,
\[
\boxed{
\Pr(w-w'\notin\tfrac12\mathbb Z)\ge\frac{1-c^2}{2},
\qquad
\Pr(w-w'\in\tfrac12\mathbb Z)\le\frac{1+c^2}{2}.
}
\]
These bounds are sharp, including under \(EZ=0\): use masses \(v/2\) at each of \(Z=1,-1\), and \(\ell/2\) at each of \(Z=i,-i\). The squared phases have masses \(v\) and \(\ell\) at 1 and \(-1\), so the collision probability is exactly
\[
v^2+\ell^2=\frac{1+c^2}{2}.
\]

These are averages over all pairs across the entire sampled height range. They do not restrict to consecutive zeros or to bounded unfolded separations. They therefore give no local pair-correlation theorem and no bound for the smallest consecutive gap.

## 6. Constants for the weighted-support bound

For
\[
c_*=\frac{16}{17+8\log(4/3)}
=0.8289529825898647671975755161\ldots,
\]
the consequences are as follows.

| Quantity | Exact expression | Numerical value |
|---|---:|---:|
| Maximum single-residue mass | \((1+c_*)/(3+c_*)\) | 0.47766399611226868947 |
| Maximum half-lattice mass | \((1+c_*)/2\) | 0.91447649129493238360 |
| Minimum RMS half-lattice distance | \(\arccos(c_*)/(4\pi)\) | 0.04723425867846258561 |
| Minimum mean squared half-lattice distance | \((\arccos(c_*)/(4\pi))^2\) | 0.0022310751929039180843 |
| Minimum directional phase variance | \((1-c_*)/2\) | 0.08552350870506761640 |
| Minimum all-pairs sine-squared dispersion | \((1-c_*^2)/2\) | 0.15641847632768368008 |
| Maximum half-integral pair-collision probability | \((1+c_*^2)/2\) | 0.84358152367231631992 |

For comparison, the original constant \(c=8/9\) gives single-residue mass at most \(17/35\) and half-lattice mass at most \(17/18\). The symmetric shaped-support constant \(c=5/6\) gives \(11/23\) and \(11/12\), respectively.

## 7. Why the moment consequences do not automatically extend to higher harmonics

For each integer \(k\ge3\), let \(Z\) be uniform on the \(k\)-th roots of unity. Then
\[
EZ=0,\qquad EZ^2=0,\qquad EZ^k=1.
\]
Thus even the stronger assumptions \(m_1=m_2=0\) cannot imply \(|m_k|<1\) for any specified \(k\ge3\). Bounds for higher harmonics need new arithmetic information, not just an iteration of these moment consequences.

Conversely, the extremizer of Proposition 1 has \(EZ^2=c\), so the first two moment constraints do not by themselves improve a fixed bound \(c>0\) to second-harmonic cancellation \(m_2=o(1)\).

## 8. Full global phase equidistribution can coexist with a drifting Alternative Hypothesis

The following is an abstract comparison sequence. It illustrates a limitation of global harmonic information; it is not proposed as a sequence satisfying all arithmetic constraints on zeta zeros.

Define
\[
d_n=\operatorname{dist}(\sqrt n,2\mathbb Z)\in[0,1],
\qquad w_n=n+d_n.
\]
Then the sequence is strictly increasing, has counting function \(N_w(x)=x+O(1)\), and satisfies
\[
w_{n+1}-w_n=1+O(n^{-1/2})\longrightarrow1.
\]
Indeed, distance to a fixed closed set is 1-Lipschitz, so
\[
|d_{n+1}-d_n|\le\sqrt{n+1}-\sqrt n<1.
\]
The counting assertion follows from \(n\le w_n\le n+1\).

Nevertheless, for every fixed nonzero integer \(k\),
\[
\frac1N\sum_{n\le N}e^{2\pi ikw_n}\longrightarrow0.
\]
Here is a direct proof. On a block \(n=m^2+r\), \(0\le r\le2m\),
\[
\sqrt{m^2+r}=m+\frac{r}{2m}+O(1/m)
\]
uniformly in \(r\). If \(m\) is even, \(d_n=\sqrt n-m\); if \(m\) is odd, \(d_n=m+1-\sqrt n\). Hence the sum of \(e^{2\pi ikd_n}\) on each complete block is a geometric sum with terms \(e^{\pm2\pi ikr/(2m)}\), plus total error \(O_k(1)\). For all sufficiently large \(m\), that geometric sum is 1, so the block contribution is \(O_k(1)\). There are \(O(\sqrt N)\) full blocks and the final partial block has \(O(\sqrt N)\) terms. The full sum is therefore \(O_k(\sqrt N)\). Since \(w_n-d_n\) is integral, the same estimate holds for \(w_n\).

Thus all nonzero integer harmonics vanish, although consecutive gaps converge to 1. In the form of AH used in [2], this sequence has \(h_n=1\) and gap error \(o(1)\). In particular, all sufficiently late gaps exceed \(3/4\). For each fixed positive integer \(j\), it also has \(w_{n+j}-w_n\to j\).

This example respects even bounded counting discrepancy. It shows that full global phase equidistribution alone cannot refute a drifting AH, prove arbitrarily small gaps, or establish GUE-type local correlations.

## 9. Gram-interval counts are likewise not determined by phase moments

The preceding sequence \(w_n=n+d_n\) places one point in each integer interval apart from a negligible proportion of boundary exceptions.

For the opposite behavior, take the strictly increasing clustered sequence
\[
u_{2n}=2n+d_n,\qquad
u_{2n+1}=2n+d_n+\frac1{10n},\qquad n\ge1.
\]
It has counting function \(N_u(x)=x+O(1)\), and every fixed nonzero integer harmonic again has limiting mean zero: both points of a pair have phase \(d_n+o(1)\).

Except when a pair straddles an integer boundary, one integer interval contains both points and the companion interval is empty. The straddling pairs have density zero. To see this, for any fixed \(\eta>0\), sufficiently late such pairs have \(d_n\in[1-\eta,1]\); equidistribution of \(d_n\) bounds their upper density by \(\eta\), and then \(\eta\downarrow0\). Exact boundary values occur with density zero as well. Therefore the proportion of integer intervals containing exactly one point tends to zero.

These two comparison sequences show that global phase moments, even all of them, are compatible with both limiting extremes for Gram-type interval counts. Positive mean squared distance from every half lattice also does not imply a positive minimum distance, absence of zeros at Gram points, or simplicity of zeros.

## References

1. *An upper bound for the second harmonic of the zeros of the Riemann zeta function*, December 2026 manuscript, [PDF](https://marbinner.github.io/documents/second_harmonic.pdf).
2. Jeffrey C. Lagarias and Brad Rodgers, *Higher Correlations and the Alternative Hypothesis*, Quarterly Journal of Mathematics 71 (2020), 257–280; [arXiv:1905.12123](https://arxiv.org/abs/1905.12123), especially Section 2.3.
