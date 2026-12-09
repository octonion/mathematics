# Absorption-time universality: audit, simplification, and extensions

Research note for Christopher D. Long — 23 October 2026

## Scope and status

This note audits the October 23 reassessment and the May manuscript *A Regenerative-Entry Branch for Exponential Absorption Times in One-Dimensional Birth–Death Chains*. It distinguishes deductions proved here from historical priority claims. The spectral exponential representation and occupation-time determinant formula are classical [3,4]. The all-order coefficient formula is an application to the explicit conjecture in [1]. No exhaustive claim of publication priority is made for the consequences below.

There are two settings. Sections 1–8 concern passage from the reflecting endpoint N to the absorbing endpoint 0 of a finite birth–death chain. Section 9 concerns regeneration at an interior state and applies more generally to finite continuous-time Markov chains. The endpoint spectral formulas must not be silently applied to arbitrary initial distributions, two-target exit problems, or environment-augmented chains.

## 1. Audit of the earlier arguments

The occupation-time determinant formula, cyclic cumulant formula, independent downcrossing decomposition, continued fraction, Gaussian criterion under its original hypotheses, fixed-bias two-power phase diagram, and truncated-first-moment regenerative theorem are correct. The finite-N boundary convention is essential: b_N=0 and d_N=D_N, whereas below N one has b_i=r_i D_i/(1+r_i), d_i=D_i/(1+r_i).

The earlier note unnecessarily required nondecreasing D_i for the Gaussian clock criterion. Section 4 removes this assumption entirely. Its word “smoothly” for the mixed-law dependence should be replaced by “weakly continuously,” unless differentiability of distributions is proved separately.

The May manuscript needs more substantial repairs:

1. The Riemann-sum lemma is false under merely convergent scaled endpoints and continuous interior log-ratio. Even g=1 and an endpoint displaced by sqrt(N) give a sqrt(N) error. Even with fixed endpoints, continuity alone does not give an O(log N) Riemann-sum remainder. One can take a uniformly convergent lacunary cosine series with frequencies n_k=2^(2^k) and coefficients 1/k^2: at N=n_k, the unnormalized Riemann-sum error is N times the tail sum of the coefficients. Bounded variation or appropriate piecewise smoothness, endpoint control, and a summable discrete approximation error are sufficient repairs. For a fixed positive action, an o(N) error is usually all that is needed.
2. Local uniform convergence away from basin endpoints does not control a shrinking boundary layer. A layer of sqrt(N) states can contain an extra stable well with an exp(c sqrt(N)) residence time, while all compact-subinterval hypotheses and polynomial lower bounds on individual transition probabilities hold. The one-well certificate requires a global discrete condition, not only local convergence of rates.
3. A bound on a single Green row does not, by itself, imply the uniform row bound used by the second-moment lemma. This is repairable: conditioned Green diagonals do not change, and every conditioned row is bounded by their sum. Section 9 supplies the missing general argument.
4. A lower bound on the mean failed-cycle duration must be retained. The initial holding time gives mu >= 1/D_M; therefore an upper control on D_M, or the exact criterion in Section 9, is needed.
5. An upper reflecting boundary outside the deterministic well need not remain unvisited on the extinction time scale. Its effect should be bounded through excursion durations, not dismissed by that assertion.
6. Separation of just the first two killed eigenvalues does not by itself imply exponentiality after normalization by the mean. The complete spectral criterion is in Section 5.

None of these objections invalidates the abstract geometric-regeneration theorem.

## 2. One determinant identity and two independent-sum representations

Let Q be the backward transient generator on {1,...,N}, let G=(-Q)^(-1), and assume d_i>0, b_i>=0, b_N=0. Start at N. Let L_i denote the occupation time of i before absorption at 0, and T=sum L_i.

### 2.1 Occupation-time determinant

For nonnegative s_i,

\[
\mathbb E_N\exp\{-\sum_i s_iL_i\}
 =\frac{\det(-Q)}{\det(-Q+\operatorname{diag}(s))}.
\tag{2.1}
\]

Indeed, the backward Feynman–Kac equations are

\[
(-Q+\operatorname{diag}(s))u=d_1e_1.
\]

Cramer's rule for the last coordinate gives numerator d_1...d_N. At s=0, absorption is certain and this numerator equals det(-Q). This also gives the scalar formula in (2.1). The multivariate identity is classical; see [3, §6] and [4].

Writing the eigenvalues of -Q as 0<lambda_1<=...<=lambda_N, one obtains

\[
T\overset d=\sum_{j=1}^N\frac{E_j}{\lambda_j},\qquad
E_j\stackrel{\mathrm{iid}}\sim\operatorname{Exp}(1).
\tag{2.2}
\]

The eigenvalues are positive and real by reversibility when the interior birth rates are positive; zero birth rates follow by approximation. This is the classical birth–death passage-time theorem [3]. These exponential variables are spectral clocks, not the individual physical holding times and not the successive downcrossing times.

### 2.2 Downcrossings

If H_i is the passage time from i to i-1, with the original reflecting boundary N retained, the strong Markov property gives independent successive increments and

\[
T\overset d=\sum_{i=1}^N H_i.
\]

These H_i are generally not exponential. With phi_i(s)=E exp(-sH_i), first-step conditioning gives

\[
\phi_N(s)=\frac{D_N}{D_N+s},\qquad
\phi_i(s)=\frac{d_i}{D_i+s-b_i\phi_{i+1}(s)},\qquad
\mathbb Ee^{-sT}=\prod_i\phi_i(s).
\tag{2.3}
\]

This remains a useful O(N)-arithmetic transform algorithm. Spectral clocks are better for universal limit classifications; downcrossings are better for local path constructions and sequential computations.

## 3. All-order positive cumulant coefficients

Expanding (2.1) near the origin gives

\[
\log\mathbb E e^{\sum_i t_iL_i}
=\sum_{n\ge1}\frac1n\operatorname{tr}
       [(G\operatorname{diag}(t))^n].
\tag{3.1}
\]

Let V_ij be the expected number of visits to i in the embedded chain, starting at j. Then G_ji=V_ij/D_i. For a weakly increasing multi-index I=(i_1,...,i_n), let Perm(I) denote its distinct ordered permutations. The coefficient in the nth cumulant of T is

\[
w_I^{(n)}=(n-1)!\sum_{(j_1,\ldots,j_n)\in\operatorname{Perm}(I)}
 V_{j_1j_2}V_{j_2j_3}\cdots V_{j_nj_1}.
\tag{3.2}
\]

This includes repeated indices with the correct multiplicities. For example, w_ii^(2)=V_ii^2 and w_ij^(2)=2V_ij V_ji for i<j.

The exact visit formula is

\[
V_{ij}=(1+r_i)\sum_{a=1}^{\min(i,j)}\prod_{m=a}^{i-1}r_m,
\qquad r_i=b_i/d_i,\quad r_N=0.
\tag{3.3}
\]

Consequently every weight is a polynomial with nonnegative coefficients in r_1,...,r_(N-1). In particular, all mixed derivatives of all orders are nonnegative. This proves the all-order positive-sum, nonnegativity, and coordinatewise monotonicity conjecture in [1], and strengthens monotonicity to absolute monotonicity. The assertion is valid even when some interior ratios exceed one.

If 0<=r_i<=r<1, then

\[
V_{ij}\le C_r r^{(i-j)_+},\qquad C_r=(1+r)/(1-r).
\]

Along a cyclic word, the sum of positive increments is at least the span of the indices. Thus

\[
0\le w_I^{(n)}\le C_{n,r}r^{\max I-\min I}.
\tag{3.4}
\]

The strict uniform bias hypothesis cannot be discarded. At r_i=1 below the reflecting endpoint, V_ij=2 min(i,j) for i<N, and for i<j<N,

\[
w_{ij}^{(2)}=8i^2,
\]

which does not decay with j-i. Even requiring every interior ratio to be strictly below one does not suffice for exponential span decay: take r_i=i/(i+1), i<N. For 1<j<N, direct substitution gives

\[
w_{1j}^{(2)}=\frac{3(2j+1)}{j(j+1)}\sim\frac6j.
\]

Thus an arbitrary inhomogeneous subcritical field can have only polynomial off-diagonal decay. A uniform or averaged drift assumption is essential.

A useful extension replaces r_i<=r<1 by a block-product condition

\[
\prod_{m=a}^{b}r_m\le C_0\rho^{b-a+1},\qquad 0<\rho<1.
\tag{3.5}
\]

It permits locally upward-biased states. Formula (3.3) still gives uniform bounded diagonal visits and exponential off-diagonal decay, with constants depending on C_0,rho.

## 4. Exact Gaussian criterion without monotone clocks

Put t_i=D_i^(-1). Under uniform downward bias, or the block-product assumption (3.5), for each fixed n>=1,

\[
(n-1)!\sum_i t_i^n\le\kappa_n(T)
                  \le C_n\sum_i t_i^n.
\tag{4.1}
\]

The lower bound comes from diagonal cyclic terms. For the upper bound, apply (3.4) to the ordered-index expansion, use

\[
\prod_{k=1}^n t_{i_k}\le\frac1n\sum_{k=1}^n t_{i_k}^{\,n},
\]

and sum the exponentially decaying span weight over the remaining indices. With one index fixed, that sum is finite, uniformly in N: at span l the number of choices is polynomial in l, while the weight is geometric.

For a sequence of such chains, with the drift constants uniform in N,

\[
\boxed{
\frac{T_N-\mathbb ET_N}{\sqrt{\operatorname{Var}(T_N)}}
\Rightarrow N(0,1)
\quad\Longleftrightarrow\quad
\frac{\max_i D_{i,N}^{-1}}
 {\bigl(\sum_iD_{i,N}^{-2}\bigr)^{1/2}}\longrightarrow0.}
\tag{4.2}
\]

No monotonicity, regular variation, smoothness, or lower comparability between different clock speeds is required.

Proof: use (2.2), and write w_j=1/lambda_j, sigma^2=sum w_j^2. The independent-exponential Berry–Esseen inequality is bounded by a universal constant times

\[
\frac{\sum_jw_j^3}{(\sum_jw_j^2)^{3/2}}
=\frac{\kappa_3(T)/2}{\kappa_2(T)^{3/2}}
\le C\frac{\sum_i t_i^3}{(\sum_i t_i^2)^{3/2}}.
\]

The latter is at most C max(t)/||t||_2. Conversely, (4.1) gives standardized third cumulant at least c(max(t)/||t||_2)^3. Standardized fourth moments are uniformly bounded: from (2.2) they are at most 9. Thus normal convergence would force the standardized third moment to tend to zero.

In particular,

\[
d_{\rm Kol}(Z_N,N(0,1))
\le C\frac{\sum_iD_{i,N}^{-3}}
              {(\sum_iD_{i,N}^{-2})^{3/2}}.
\tag{4.3}
\]

## 5. Complete spectral classification of centered subsequential limits

This section requires no drift bound at all. Define sorted spectral clock means

\[
w_{1,N}\ge w_{2,N}\ge\cdots>0,\quad
\sigma_N^2=\sum_jw_{j,N}^2,\quad a_{j,N}=w_{j,N}/\sigma_N.
\]

After taking a subsequence, every coordinate converges: a_(j,N)->a_j. Necessarily sum a_j^2<=1. Then

\[
\boxed{
Z_N\Rightarrow
\sqrt{1-\sum_{j\ge1}a_j^2}\,Z+
\sum_{j\ge1}a_j(E_j-1),}
\tag{5.1}
\]

where all variables on the right are independent and the series converges in L^2.

Proof: the characteristic logarithm of a(E-1) is

\[
-ita-\log(1-ita)=-\tfrac12t^2a^2+O_t(a^3).
\]

Keep the first K coordinates. The remainder's cubic error is at most C_t a_(K+1,N) times its variance. Take N->infinity and then K->infinity. Since a_(K+1)->0, the residual variance becomes Gaussian and gives (5.1). Uniform fourth-moment bounds ensure that the limiting variance is one. At the stage where the logarithmic expansion is used, K is chosen sufficiently large that the tail coefficients are uniformly small for the fixed transform argument. Conversely, any law of the form (5.1) can be approximated by finite exponential arrays, hence by pure-death chains.

This class includes Gaussian laws, centered exponentials, gamma laws, Gumbel exponential series, and convolutions with a Gaussian component. It is a distributional classification, not a rate-level solution of every model.

In particular,

\[
Z_N\Rightarrow N(0,1)\quad\Longleftrightarrow\quad
\frac{\lambda_{1,N}^{-1}}
 {\sqrt{\sum_j\lambda_{j,N}^{-2}}}\to0.
\tag{5.2}
\]

### Mean-normalized exponentiality

For endpoint passage times there is also an exact necessary-and-sufficient condition:

\[
\boxed{
\frac{T_N}{\mathbb ET_N}\Rightarrow\operatorname{Exp}(1)
\quad\Longleftrightarrow\quad
\frac{\lambda_{1,N}^{-1}}{\sum_j\lambda_{j,N}^{-1}}\to1.}
\tag{5.3}
\]

Equivalently, lambda_(1,N) sum_(j>=2) lambda_(j,N)^(-1)->0. To prove necessity, normalize the positive clock means to weights b_j summing to one. The fourth moments of sum b_j E_j are at most 24 by convexity. Exponential convergence therefore forces sum b_j^2->1, which forces max b_j->1. Sufficiency follows by coupling to E_1; the L^1 error is at most 2(1-b_1).

A first-to-second eigenvalue gap is insufficient. In a pure-death chain take one rate equal to 1 and N-1 rates equal to N. Then lambda_1/lambda_2=1/N, but

\[
T_N\Rightarrow E+1,\qquad T_N/\mathbb ET_N\Rightarrow(E+1)/2.
\]

For comparison, centered exponential convergence is governed by dominance in squared means, not in the means themselves.

## 6. Symmetric Green kernels and terminal-profile universality

Let

\[
A_i=\sum_{a=1}^{i}\prod_{m=a}^{i-1}r_m.
\]

The Green matrix is diagonally similar to a symmetric positive matrix K with entries, for i<=j,

\[
\boxed{
K_{ij}=A_i
\sqrt{\frac{(1+r_i)(1+r_j)}{D_iD_j}}
\prod_{m=i}^{j-1}\sqrt{r_m},\qquad K_{ji}=K_{ij}.}
\tag{6.1}
\]

Its eigenvalues are the w_j=1/lambda_j. Formula (6.1) follows directly from K_ij=sqrt(G_ij G_ji). Zero birth rates follow by continuity.

Under a uniform strict downward-bias bound,

\[
|K_{ij}|\le C\sqrt{t_it_j}\rho^{|i-j|/2}.
\tag{6.2}
\]

Now extend t_(i,N)=0 for i>N. Suppose t_N->t in ell^2, t is nonzero and nonnegative, and r_(i,N)->r_i for every fixed i, with uniform strict downward bias. Then K_N converges in Hilbert–Schmidt norm to the infinite kernel K defined by (6.1). To see this, first truncate to a fixed coordinate block; there entrywise convergence suffices. The remaining Hilbert–Schmidt mass is uniformly small by (6.2), the ell^2 tail condition, and Cauchy–Schwarz for geometric convolutions.

Sorted eigenvalues therefore converge in ell^2. Coupling the associated centered exponential sums gives

\[
T_N-\mathbb ET_N\Rightarrow
\sum_{j\ge1}\mu_j(E_j-1),\qquad
\operatorname{Var}(T_N)\to\sum_j\mu_j^2,
\tag{6.3}
\]

where mu_j are the eigenvalues of K. The limit is non-Gaussian, since its third cumulant is 2 sum mu_j^3>0. In fact the centered laws converge in Wasserstein distance of order two. This is a terminal-profile theorem permitting nonmonotone and oscillating rates.

### Consequence for the previous two-power model

For fixed r<1 and D_(i,N)=i^p+epsilon_N i^q, 0<=p<q, the earlier phase diagram remains correct:

- q<=1/2: Gaussian for every nonnegative epsilon_N.
- q>1/2, epsilon_N->0, p<=1/2: Gaussian.
- q>1/2, epsilon_N->epsilon in (0,infinity): the finite-variance mixed terminal law.
- p>1/2, epsilon_N->0: the pure-p terminal law.
- q>1/2, epsilon_N->infinity: after dividing the rates by epsilon_N, the pure-q terminal law.

The Gaussian cases follow from (4.2), and the other cases from ell^2 convergence in (6.3). For r=0 the unstandardized centered mixed law is exactly

\[
\sum_{i\ge1}\frac{E_i-1}{i^p+\epsilon i^q}.
\]

The same argument handles any pointwise-convergent inhomogeneous bias field bounded away from neutrality; the limiting law then depends on that full field. It does not automatically depend only on a single terminal ratio.

## 7. A joint near-neutral and mixed-rate crossover

The previous fixed-bias theorem does not cover this result.

Fix 0<=p<2 and q>p. Below the reflecting endpoint set

\[
D_{i,N}=i^p+\epsilon_Ni^q,\qquad
r_{i,N}=\exp(-\theta_N/N),
\]

and at N set b_N=0, d_N=D_N. Suppose

\[
\theta_N\to\theta\in\mathbb R,\qquad
\eta_N:=\epsilon_NN^{q-p}\to\eta\in[0,\infty).
\tag{7.1}
\]

Define a(x)=x^p+eta x^q and B_theta(z)=(1-e^(-theta z))/theta, with B_0(z)=z. Then

\[
\boxed{
\frac{T_N}{N^{2-p}}\Rightarrow\mathcal T_{p,q}(\theta,\eta),}
\tag{7.2}
\]

where the limit has the spectral representation

\[
\mathcal T_{p,q}(\theta,\eta)
\overset d=\sum_{j\ge1}\mu_jE_j
\tag{7.3}
\]

and mu_j are the eigenvalues of the positive integral operator on L^2(0,1) with kernel

\[
\boxed{
\mathcal K_{\theta,\eta}(x,y)
=\frac{2B_\theta(\min(x,y))e^{-\theta|x-y|/2}}
       {\sqrt{a(x)a(y)}}.}
\tag{7.4}
\]

The operator is trace class. Its factorization is

\[
\mathcal K=LL^*,\qquad
L(x,z)=\frac{\sqrt2 e^{-\theta(x-z)/2}}{\sqrt{a(x)}}\,
          \mathbf1_{0<z<x<1}.
\]

Indeed, the trace is

\[
\int_0^1\frac{2B_\theta(x)}{a(x)}\,dx<\infty
\]

because the integrand is O(x^(1-p)) at zero and p<2.

### Proof of the discrete-to-continuum passage

For the constant interior ratio r_N, A_i=(1-r_N^i)/(1-r_N). Embed the symmetric matrix N^(p-2)K_N as a step-kernel integral operator, with step values N^(p-1)(K_N)_ij on cells of side 1/N. Formula (6.1) gives uniform convergence to (7.4) away from zero. The reflecting-endpoint correction affects one row and column and vanishes in Hilbert–Schmidt norm.

Near zero the kernels are bounded in their discrete sums by a constant times min(x,y)/(x^(p/2)y^(p/2)). Its square is integrable precisely for p<2. More explicitly, the part with min(i,j)<=delta N is bounded by O(delta^(4-2p)) when 1<p<2, by O(delta^2 log(1/delta)) when p=1, and by O(delta^(3-p)) when p<1, up to terms vanishing with N. Thus the step kernels converge in Hilbert–Schmidt norm. Their traces converge by the corresponding integrable diagonal bound.

Consequently the spectral means converge in ell^2 and their sums converge. Couple the centered exponential sums, then add their converging means to obtain (7.2). Uniform exponential moments in a fixed neighborhood of zero also follow from bounded operator norm and bounded trace, so all fixed moments converge.

### Equivalent diffusion description

The limiting random variable is the absorption time at 0, starting at 1 and reflected at 1, for the diffusion with generator

\[
\mathcal L f=\tfrac12a(x)[f''(x)-\theta f'(x)].
\]

Its transform u_s(x) is the bounded solution of

\[
\tfrac12a(x)[u_s''-\theta u_s']=s u_s,\qquad
u_s(0)=1,\quad u_s'(1)=0,
\]

Thus \(\mathbb E\exp(-s\mathcal T)=u_s(1)\). The integral-kernel derivation above establishes the limit without relying on an unproved hitting-time continuous-mapping step at the singular endpoint.

The two crossover parameters are N times the microscopic bias and epsilon_N N^(q-p). They can remain finite simultaneously. In particular, epsilon_N->0 alone does not identify the limiting law when the bias also approaches neutrality.

For p=0, eta=theta=0,

\[
\mathbb Ee^{-s\mathcal T}=\operatorname{sech}\sqrt{2s}.
\]

For p=0 and eta=0, a closed transform is available for all finite theta. Put kappa=sqrt(theta^2/4+2s). Then

\[
\mathbb E e^{-s\mathcal T_{0,q}(\theta,0)}
=\frac{e^{\theta/2}}
 {\cosh\kappa+\frac{\theta}{2\kappa}\sinh\kappa}.
\]

The expression at theta=s=0 is interpreted by continuity. Within this diffusion family, theta->+infinity gives Gaussian fluctuations after centering and variance normalization; theta->-infinity gives an exponential law after normalization by the mean. These are nested limits of the limiting family, not a claim of uniform convergence for arbitrary diverging theta_N.

### Spatially varying weak bias

The same proof permits

\[
r_{i,N}=\exp\{-\beta(i/N)/N+e_{i,N}\},
\qquad \sum_{i=1}^{N-1}|e_{i,N}|\longrightarrow0,
\]

where beta is a bounded continuous function. Let B(x)=integral_0^x beta(z) dz. The limiting kernel is

\[
\mathcal K(x,y)=
\frac{2e^{-[B(x)+B(y)]/2}}
     {\sqrt{a(x)a(y)}}
\int_0^{\min(x,y)}e^{B(z)}\,dz.
\]

Its factorization uses

\[
L(x,z)=\frac{\sqrt2 e^{-[B(x)-B(z)]/2}}{\sqrt{a(x)}}
\mathbf1_{0<z<x<1},
\]

and the limiting generator is a(x)(f''-beta(x)f')/2. The summable error assumption controls every cumulative discrete log-ratio, including shrinking boundary layers. Finite critical profiles with changes in drift sign are therefore included.

The theorem is not yet a uniform classification for diverging theta_N or eta_N, unbounded drift profiles, or several independently scaled boundary layers.

## 8. Exact neutral pure-power classification

Take r_i=1 for i<N and D_i=i^p. Then, away from the last row and column,

\[
K_{ij}=\frac{2\min(i,j)}{i^{p/2}j^{p/2}}.
\tag{8.1}
\]

The endpoint convention multiplies the last row and column of this expression by 1/sqrt(2).

There are three regimes:

- 0<=p<2: T_N/N^(2-p) converges to the non-Gaussian reflected-diffusion passage law of Section 7 with theta=eta=0.
- p=2: a Gaussian critical regime occurs.
- p>2: T_N itself converges to a finite, non-Gaussian terminal law with mean 2 zeta(p-1).

For p>2, (8.1) defines a positive trace-class operator on ell^2; finite truncations converge in Hilbert–Schmidt norm and trace, proving the assertion by the same spectral coupling.

### The critical quadratic case

At p=2, before the final-state modification, K_ij=2/max(i,j). A weighted Schur bound with weights i^(-1/2) gives norm at most 8: split the row sum at j=i, use sum_(j<=i) j^(-1/2)<=2 sqrt(i), and sum_(j>i) j^(-3/2)<=2/sqrt(i). The actual reflecting-endpoint matrix has no larger norm.

Write h_N=sum_(i<=N)1/i and h_N^(2)=sum_(i<=N)1/i^2. Direct summation gives

\[
\mathbb ET_N=2h_N-1/N,
\]

\[
\operatorname{Var}(T_N)
=8h_N-4h_N^{(2)}-4/N+1/N^2.
\tag{8.2}
\]

The largest spectral mean is bounded while the variance tends to infinity. Therefore

\[
\boxed{\frac{T_N-2\log N}{\sqrt{8\log N}}\Rightarrow N(0,1).}
\tag{8.3}
\]

With exact mean and variance the Berry–Esseen error is O((log N)^(-1/2)). Centering by 2 log N gives the same order. This verifies a genuinely different boundary from the uniform-downward-bias threshold p=1/2.

### Robustness in the bounded mixed critical window

The p=2 and p>2 conclusions persist for the mixed rates and bounded weak biases of Section 7. More precisely, take q>p, epsilon_N N^(q-p) bounded, and |log r_(i,N)|<=C/N below N. Then:

- At p=2, ET_N=2 log N+O(1), Var(T_N)=8 log N+O(1), and (T_N-2 log N)/sqrt(8 log N) converges to a standard normal, with error O((log N)^(-1/2)).
- At p>2, T_N converges to the same neutral pure-p terminal law, with mean 2 zeta(p-1).

For the first assertion, write alpha=q-2>0. Away from the final-state correction, the symmetric Green matrix differs from 2/max(i,j) by at most

\[
\frac{C}{\max(i,j)}
\left[\frac{\max(i,j)}N+
\left(\frac{\max(i,j)}N\right)^\alpha\right].
\]

Summing diagonal differences gives O(1), and summing their products with the original entries gives an O(1) variance correction. The norm is uniformly bounded by comparison in the weighted Schur estimate, so the spectral Gaussian criterion applies. For p>2, all diagonals are bounded by C i^(1-p), which is summable, and fixed-coordinate kernels converge to the neutral pure-power kernel. Hilbert–Schmidt and trace convergence finish the proof.

“Neutral” here means an unbiased embedded birth–death walk. It must not be confused with a zero-drift environmental walk in logarithmic population coordinates.

## 9. A shorter and stronger regenerative certificate

### 9.1 Conditional Green diagonals

Consider any finite continuous-time chain killed on reaching a target set C. Let Q^exc be its transient generator and G^exc=(-Q^exc)^(-1). For an exit event of positive probability, its Doob h-transform has Green kernel

\[
G^h(x,y)=G^{\rm exc}(x,y)\frac{h(y)}{h(x)}.
\]

In particular G^h(y,y)=G^exc(y,y). The strong Markov property at the first hit of y gives

\[
G^h(x,y)=\mathbb P_x^h(\tau_y<\tau_C)G^h(y,y)
             \le G^{\rm exc}(y,y).
\]

Writing B=tr G^exc, one obtains uniformly over starting states and exit conditioning

\[
\mathbb E_x^h\tau_C\le B,\qquad
\mathbb E_x^h\tau_C^2\le2B\,\mathbb E_x^h\tau_C.
\tag{9.1}
\]

More generally E tau_C^k<=k! B^(k-1) E tau_C. This follows either by iterating Green operators or by integrating residual-life moments and applying the Markov property. No reversibility is needed.

### 9.2 Regenerative exponential theorem

Let M be a regeneration state and A an absorption target. A cycle consists of the holding time at M, departure, and passage to A union {M}. Let p be its true success probability, F the failed duration with mean mu, and S the successful duration. Remove A and M to form Q^exc, restricting to transient states accessible during excursions. Let D_M be the departure rate and put

\[
B=\operatorname{tr}(-Q^{\rm exc})^{-1},\qquad
L=D_M^{-1}+B.
\]

The holding time at M is independent of the outcome. Hence

\[
\mu\ge D_M^{-1},\qquad ES\le L,\qquad EF^2\le2L\mu.
\tag{9.2}
\]

The last inequality follows by adding the independent initial exponential holding time to (9.1).

Therefore the single checkable condition

\[
\boxed{\eta_N:=p_N[1+D_{M,N}B_N]\longrightarrow0}
\tag{9.3}
\]

implies

\[
T_A/\mathbb E_MT_A\Rightarrow\operatorname{Exp}(1),\qquad
\mathbb E_MT_A\sim\mu_N/p_N.
\tag{9.4}
\]

This replaces the many conditioned-excursion moment lemmas in the May manuscript. It is valid for any finite-state chain regenerating at a state, not only birth–death chains.

There is a quantitative Wasserstein-1 bound O(sqrt(eta_N)). To see this, set a=p/mu and let K be the number of failed cycles, so K is geometric on {0,1,...}. Couple the centered fluctuation of a sum_(j<=K) F_j to pK. Its L^1 norm is at most sqrt(p Var(F)/mu^2)<=sqrt(2pL/mu). Couple pK to a unit exponential using K=floor(E/[-log(1-p)]), giving O(p) error. The final successful cycle costs a ES<=pL/mu. Replacing a by the inverse actual mean costs at most p+pL/mu. Since pL/mu<=eta_N, the asserted bound follows.

### 9.3 One-dimensional verification without nondegenerate equilibria

On a killed interval {0,...,M} with positive interior birth and death rates, write

\[
\rho_0=1,\quad\rho_k=\prod_{j=1}^k d_j/b_j,\quad
S_j=\sum_{k=0}^{j-1}\rho_k.
\]

The continuous-time diagonal Green function is

\[
G(j,j)=\frac{S_j(S_M-S_j)}{d_j\rho_{j-1}S_M}.
\tag{9.5}
\]

It is bounded by min(S_j,S_M-S_j)/(d_j rho_(j-1)). If the scale sequence first increases and then decreases, then on the increasing portion G(j,j)<=j/d_j, and on the decreasing portion G(j,j)<=(M-j)/b_j, with the split interpreted according to the increments of rho. Thus appropriate polynomial lower bounds on d_j and b_j give polynomial B. A purely increasing or decreasing scale sequence is included.

This handles an unstable threshold between absorption and the regeneration state without a separate conditioned-path analysis. Above the regeneration state, a reflecting interval with inward drift has diagonal Green values bounded by interval length divided by the appropriate downward rate. Consequently B is polynomial whenever the excursion domains contain no additional stable wells and the relevant rates are polynomially controlled. Degenerate deterministic zeros are allowed; a C^2 expansion at a stable point is not required.

Vanishing birth rates, such as the pure-death boundary state in the reaction example, are handled by splitting off that state rather than using a ratio with a zero denominator. The success probability, when the displayed ratios are defined, remains exact:

\[
p_N=\frac{d_M}{D_M}
\frac{\rho_{M-1}}{\sum_{k=0}^{M-1}\rho_k}.
\tag{9.6}
\]

In particular p_N<=exp(-H_N), where H_N is the discrete barrier. If D_M B_N is polynomial and H_N dominates its logarithm, (9.3) applies. A fixed positive action is a convenient sufficient special case, not the theorem's essential hypothesis.

For fixed-parameter supercritical SIS and the truncated logistic model, the exact drift has the required inward sign on each side of the regeneration level and the relevant rates are polynomially bounded. Their exponential laws therefore follow directly from (9.3), (9.5), and (9.6), without the defective general local-convergence lemma. For the stated autocatalytic rates, splitting off state 1 leaves a rate ratio with two threshold crossings and a unimodal scale sequence below the stable point; the same polynomial trace bound applies. The action integral lies between the two positive roots, where the log-ratio is smooth. Stable-coexistence game models likewise have inward drift on both sides, but the ratio of rates alone does not specify the holding times: a polynomial clock bound must be included explicitly before claiming the model-level conclusion.

### 9.4 The previous truncated-first-moment refinement survives

The identity

\[
Ee^{-sT}=\frac{p Ee^{-sS}}{1-(1-p)Ee^{-sF}}
\]

shows that p->0, a=p/mu,

\[
E[F\mathbf1_{aF>\varepsilon}]/\mu\to0
\quad\text{for every }\varepsilon>0,
\qquad aS\to0\text{ in probability},
\]

imply aT=>Exp(1). Indeed, divide 1-E exp(-saF) by sp and use the size-biased tail condition to get a limit of one. Mean normalization additionally requires a ES->0. The new trace certificate is an easily checked sufficient condition, not a replacement for this more flexible abstract formulation.

## 10. Kessler–Shnerb and current literature

Kessler–Shnerb [5] distinguish demographic from environmental noise and treat neutral and stable regimes as well as extinction-prone systems. Their environmental model uses a diffusion approximation in logarithmic abundance; it is not obtained simply by changing the D_i in a uniformly downward-biased chain. Their stable-population discussion explicitly uses earlier metastability work. These points constrain novelty and the scope of any rate-only classification.

An important clarification concerns normalization. In their log-population Brownian approximation, write the distance to extinction as ell>0, the drift toward extinction as v>0, and the diffusion amplitude as sigma. The passage-time transform is

\[
Ee^{-s\tau}=\exp\left\{\frac{\ell}{\sigma^2}
(v-\sqrt{v^2+2\sigma^2s})\right\}.
\tag{10.1}
\]

For fixed v,sigma and ell->infinity the centered, variance-standardized law is Gaussian, despite the inverse-Gaussian finite-distance first-passage formula. If rho=v ell/sigma^2 remains finite, then

\[
E\exp\{-s\sigma^2\tau/\ell^2\}
=\exp\{\rho-\sqrt{\rho^2+2s}\}.
\tag{10.2}
\]

This is the Brownian inverse-Gaussian crossover, with the driftless hitting law at rho=0. It is not a proof for arbitrary temporally correlated environments. In the arXiv version of [5], kappa is called negative immediately before a formula using it as a positive decline magnitude; using v>0 avoids that sign inconsistency.

A current-literature check also found Hou–Yan–Zhou [6], posted September 25, 2026. Its stated results include sharp metastable eigenvalue asymptotics with prefactors, quasi-stationary approximations, and a Gaussian initial-state transition layer at an Allee threshold. This note has checked its abstract and main-results discussion, not audited its full proof. Its relation to an autocatalytic/threshold application must be assessed before claiming novelty for such an application.

## 11. Reproducible checks and remaining scope

The accompanying Python script verifies the finite determinant/continued-fraction/spectral agreement on 100 random, deliberately nonmonotone rate fields; derives the three-state determinant identity and cumulants through order four symbolically; checks the exact neutral-quadratic mean and variance; compares the joint mixed/weak-bias transform to its limiting boundary-value problem, and checks the bounded mean/variance corrections in the mixed quadratic critical regime. Numerical checks are supplementary, not proofs.

Observed maximum absolute Laplace-transform discrepancy across random finite chains: 1.17e-15. Symbolic identities passed exactly. The joint-limit transform error decreased from approximately 8.07e-5 at N=30 to 2.84e-8 at N=1600 for the tested parameters.

The proved results do not amount to a complete rate-level classification of all near-neutral fields, all simultaneous extreme crossover scalings, arbitrary environmental stochasticity, or all multiple-well geometries. They do give: all-order cumulant positivity; a sharp Gaussian criterion for arbitrary clock fields under controlled downward bias; all possible endpoint spectral subsequential laws; a mixed-rate weak-bias crossover with explicit kernel; an exact neutral power-law classification; and a shorter finite-chain regenerative certificate.

## References

[1] D. Hathcock and S. H. Strogatz, *Asymptotic absorption-time distributions in extinction-prone Markov processes*, Physical Review Letters 128, 218301 (2022). arXiv:2103.08522. See main-text conjectures and supplementary §S2.

[2] D. Hathcock, *Fluctuations, Scaling, and Universality in First-Passage Processes*, Cornell dissertation (2022), §3.7, printed p.83, for the mixed-decay and internal-sink directions.

[3] J. A. Fill, *The passage time distribution for a birth-and-death chain: Strong stationary duality gives a first stochastic proof*, arXiv:0707.4042v4 (2009), Theorem 1.1 and §6. This discusses the earlier Karlin–McGregor and Keilson passage-time theorem.

[4] J. T. Kent, *The appearance of a multivariate exponential distribution in sojourn times for birth-death and diffusion processes*, in *Probability, Statistics and Analysis*, London Mathematical Society Lecture Note Series 79, 161–179 (1983).

[5] D. A. Kessler and N. M. Shnerb, *Extinction time distributions of populations and genotypes*, Physical Review E 108, 044406 (2023), arXiv:2307.08435. See §III and §VI; the preprint was checked directly.

[6] T. Hou, K. Yan, and D. Zhou, *Quasi-stationary distributions and sharp metastable asymptotics for birth–death processes with a strong Allee effect*, arXiv:2609.31807v1, September 25, 2026. Main claims inspected; full proof not independently audited here.
