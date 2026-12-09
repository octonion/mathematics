# Hathcock–Strogatz: new resolutions, crossover theorems, and remaining cases

**Working research note for Christopher D. Long — 23 October 2026**

## Status and conventions

This note develops arguments for the open questions in Hathcock–Strogatz (2019), its supplement, and Hathcock–Strogatz (2022), together with the future directions in Chapter 3 of Hathcock's dissertation. It is not a claim to have settled every proposed extension to every network or every joint parameter scaling. The unresolved scopes are listed explicitly in Section 13. No exhaustive claim of publication priority is made. Numerical checks support, but do not replace, the proofs below.

The 2019 main text presents the weighted two-Gumbel law prominently, but Supplement S4.1 explicitly proves the finite-fitness skew and conjectures the all-orders extension. Thus its all-orders justification is a legitimate target, even though the candidate law itself is not new.

Unless otherwise indicated, fixation starts with one mutant, is conditioned on reaching the all-mutant state before extinction, and uses the Moran birth–death update rule. We first Poissonize global updates at rate one. A centered standard Gumbel is denoted by

\[
G=G_0-\gamma_E,\qquad \Pr(G_0\le x)=e^{-e^{-x}},
\quad \kappa_k(G)=(k-1)!\zeta(k)\ (k\ge2).
\]

All independently named Gumbels and normals are independent. For ordinary full-fixation limits below, the same limits hold for the discrete update count. Section 6 treats the important exception: in the high-fitness partial-fixation window, the Poisson clock contributes Gaussian variance at leading order.

## 1. The conditional spectral identity

Let a birth–death chain on \(\{0,\ldots,N\}\) have both endpoints absorbing and positive interior birth and death rates \(b_i,d_i\). Let \(A=-Q\), where \(Q\) is the transient backward generator on \(1,\ldots,N-1\). Start at 1. Cramer's rule in the backward equations gives

\[
\mathbb E_1[e^{-s\tau_N};\tau_N<\tau_0]
=\frac{\prod_{i=1}^{N-1}b_i}{\det(A+sI)}.
\]

Dividing by the value at \(s=0\),

\[
\mathbb E[e^{-sT_N}\mid\mathrm{fixation}]
=\frac{\det A}{\det(A+sI)}.
\tag{1.1}
\]

The tridiagonal generator is diagonally symmetrizable. If its positive eigenvalues are \(\lambda_1,\ldots,\lambda_{N-1}\), then

\[
T_N\overset d=\sum_{j=1}^{N-1}\lambda_j^{-1}E_j,
\qquad E_j\stackrel{\mathrm{iid}}\sim\operatorname{Exp}(1),
\quad
\kappa_k(T_N)=(k-1)!\operatorname{tr}(A^{-k}).
\tag{1.2}
\]

This is an application of the classical birth–death passage-time representation; the conditioning is a Doob similarity and does not change the killed spectrum. It does not extend to general graph configurations simply by counting mutants.

### Constant-ratio Green matrix

If \(b_i=r/c_i\), \(d_i=1/c_i\), set

\[
B_N=\operatorname{tridiag}(-\sqrt r,r+1,-\sqrt r).
\]

The symmetric inverse is

\[
K_N=\operatorname{diag}(\sqrt{c_i})B_N^{-1}
       \operatorname{diag}(\sqrt{c_i}).
\tag{1.3}
\]

For \(r>1\) and \(i\le j\),

\[
(B_N^{-1})_{ij}=
\frac{r^{-(j-i)/2}(1-r^{-i})(1-r^{-(N-j)})}
{(r-1)(1-r^{-N})}.
\tag{1.4}
\]

Multiplication by the tridiagonal matrix verifies this identity directly. It is the main tool for Sections 2–6.

### Spectral-array lemma

If positive symmetric Green matrices converge in Hilbert–Schmidt norm after a specified scaling, their sorted eigenvalue arrays converge in \(\ell^2\). Coupling the associated centered exponential sums with the same \(E_j\) then gives convergence in Wasserstein distance of order two. All fixed cumulants of order at least two converge when the Hilbert–Schmidt norms are bounded. Centered exponential moments in a fixed neighborhood of zero are bounded as well: expand

\[
\log\mathbb E e^{t\sum_jw_j(E_j-1)}
=\sum_{k\ge2}\frac{t^k}{k}\sum_jw_j^k
\]

and use a uniform bound on \(\max_jw_j\) and \(\sum_jw_j^2\).

More generally, if normalized spectral weights converge coordinatewise while some squared mass escapes to infinitely many vanishing weights, that mass gives an independent Gaussian component. This is the origin of the mixed Gaussian–Gumbel law in Section 6.

## 2. Ring: replace the empirical skew interpolation by an exact coefficient

For the Moran process on the ring,

\[
c_i=N+(r-1)i.
\]

**Theorem 2.1.** Fix \(r>1\). For every integer \(k\ge1\),

\[
\kappa_k(T_N)
=(k-1)!N^{k+1}I_k(r)J_k(r)+O_{r,k}(N^k),
\tag{2.1}
\]

where

\[
I_k(r)=\int_0^1[1+(r-1)x]^k\,dx
=\frac{r^{k+1}-1}{(k+1)(r-1)},
\]

\[
J_k(r)=\frac1\pi\int_0^\pi
[r+1-2\sqrt r\cos u]^{-k}\,du.
\tag{2.2}
\]

*Proof.* In the trace of \(K_N^k\), formula (1.4) gives exponential decay in the total distance between successive indices. Replace the finite-interval inverse by the whole-line convolution kernel

\[
h_\ell=\frac{r^{-|\ell|/2}}{r-1}.
\]

The boundary error is \(O(N^k)\), because its sum over the distance from either endpoint is geometric. In a product with one base index \(i\), replacing the nearby factors \(c_j\) by \(c_i\) produces an error bounded by \(C N^{k-1}\) times the total index displacement. Its displacement-weighted geometric sum is finite; summing over \(i\) again gives \(O(N^k)\). The convolution trace per base index is the zeroth Fourier coefficient of

\[
[r+1-2\sqrt r\cos u]^{-k},
\]

which is \(J_k(r)\). Finally \(\sum_i c_i^k=N^{k+1}I_k(r)+O(N^k)\). Equation (1.2) finishes the proof. \(\square\)

Since

\[
J_2=\frac{r+1}{(r-1)^3},\qquad
J_3=\frac{r^2+4r+1}{(r-1)^5},
\]

the standardized skew is

\[
\boxed{
\gamma_1(T_N)=\frac{C(r)}{\sqrt N}+O_r(N^{-3/2}),
\quad
C(r)=\frac{3\sqrt3}{2}
\frac{(r^2+4r+1)(r^2+1)}
{\sqrt{r^2-1}(r^2+r+1)^{3/2}}.
}
\tag{2.3}
\]

The exact correction to the paper's random-walk coefficient is

\[
\frac{C(r)}{C_{\rm RW}(r)}
=\frac{3\sqrt3}{4}
\frac{(r+1)(r^2+1)}{(r^2+r+1)^{3/2}}.
\tag{2.4}
\]

This resolves the leading-coefficient interpolation question behind equation (19), rather than fitting its exponent. The empirical ansatz is not an exact asymptotic identity: the derivative of (2.4) at \(r=1\) is zero, whereas the ansatz has nonzero derivative for every fixed positive fitted exponent. The limiting checks are

\[
C(r)\sim\frac{3\sqrt2}{\sqrt{r-1}}\quad(r\downarrow1),
\qquad C(r)\longrightarrow\frac{3\sqrt3}{2}\quad(r\to\infty).
\]

Fitness \(r<1\) follows by the exact reversal symmetry of the conditioned ring spectrum. The error bound in (2.3) is asserted for fixed \(r\), not uniformly at neutrality.

## 3. Complete graph: the all-orders two-Gumbel theorem

Here

\[
c_i=(N-1)\left(\frac1i+\frac r{N-i}\right).
\tag{3.1}
\]

**Theorem 3.1.** For fixed \(r>1\),

\[
\boxed{
\frac{T_N-\mathbb ET_N}{N}
\Rightarrow\frac{G_1+rG_2}{r-1}.
}
\tag{3.2}
\]

All fixed centered moments converge. In particular, for every \(k\ge2\),

\[
\boxed{
N^{-k}\kappa_k(T_N)
\longrightarrow
(k-1)!\zeta(k)\frac{1+r^k}{(r-1)^k}.
}
\tag{3.3}
\]

*Proof.* Formula (1.4) and (3.1) show that the left-end block of \(K_N/N\) converges to

\[
(A_r)_{ij}=
\frac{r^{-|i-j|/2}-r^{-(i+j)/2}}
{(r-1)\sqrt{ij}},\qquad i,j\ge1.
\tag{3.4}
\]

After reversing indices, the right-end block converges to \(rA_r\). The two blocks asymptotically decouple. More precisely, outside the first and last \(L\) indices, the squared Hilbert–Schmidt mass is at most \(C_r/L\): use exponential off-diagonal decay and the summable tail of \(i^{-2}\). Entries between fixed opposite endpoint windows vanish exponentially in \(N\). Thus the sorted eigenvalue array converges in \(\ell^2\) to that of \(A_r\oplus rA_r\).

The eigenvalues of \(A_r\) are

\[
\frac1{(r-1)j},\qquad j=1,2,\ldots.
\tag{3.5}
\]

One verification is to invert (3.4). Its inverse is the symmetric Jacobi matrix with diagonal \((r+1)i\) and adjacent entries \(-\sqrt{r i(i+1)}\). This is the symmetrization of the killed subcritical linear branching generator with birth rate \(i\), death rate \(ri\). The generator preserves polynomials vanishing at zero. Its degree-\(j\) eigenpolynomial has eigenvalue \(-j(r-1)\). These eigenpolynomials are complete in the reversible space with weight proportional to \(r^{-(i-1)}/i\): if a vector is orthogonal to every polynomial vanishing at zero, its exponentially integrable generating function has all derivatives zero and hence is zero. This identifies the full spectrum.

Finally,

\[
\sum_{j\ge1}\frac{E_j-1}{j}\overset d=G
\]

by the Euler product for the gamma function. The spectral-array lemma proves (3.2) and all-order convergence. \(\square\)

The candidate two-Gumbel law was already stated by the authors. The additional resolution here is a distributional and all-orders proof for every fixed \(r>1\), without extrapolating from a third-cumulant calculation.

### General endpoint-slope theorem

The same proof works without constant fitness ratios. Suppose all interior ratios are uniformly on one side of neutrality, and

\[
b_i+d_i\asymp\frac{i(N-i)}{N^2}
\]

uniformly. Suppose, at every fixed positive integer \(i,j\),

\[
Nb_i\to\beta_0 i,\quad Nd_i\to\delta_0 i,
\qquad
Nb_{N-j}\to\beta_1 j,\quad Nd_{N-j}\to\delta_1 j,
\]

with nonzero endpoint gaps and the same drift sign throughout. Uniform bias bounds give

\[
|K_{ij}|\le
\frac{C\rho^{|i-j|/2}}{\sqrt{(b_i+d_i)(b_j+d_j)}},\qquad \rho<1.
\]

The endpoint localization proof then gives

\[
\frac{T_N-\mathbb ET_N}{N}
\Rightarrow
\frac{G_1}{|\beta_0-\delta_0|}
+\frac{G_2}{|\beta_1-\delta_1|}.
\tag{3.6}
\]

This includes fixed strict-dominance evolutionary games satisfying the displayed clock and bias hypotheses. It is not a theorem for games with an interior drift zero.

## 4. Two-fitness models: the noncritical law and the critical family

Let \(r>0\) be birth fitness, \(v>0\) replacement resilience, and \(R=rv\). On the complete graph the exact rates are

\[
b_i=\frac{ri}{ri+N-i}\,
\frac{v(N-i)}{v(N-i)+i-1},
\qquad
d_i=\frac{N-i}{ri+N-i}\,
\frac{i}{v(N-i-1)+i}.
\tag{4.1}
\]

### Noncritical effective fitness

For fixed \(r,v\) with \(R\ne1\), (3.6) gives

\[
\boxed{
\frac{T_N-\mathbb ET_N}{N}
\Rightarrow
\frac{vG_1+rG_2}{|rv-1|}.
}
\tag{4.2}
\]

Indeed, the endpoint slope pairs are \((r,1/v)\) and \((v,1/r)\). The interior ratio equals

\[
\frac{b_i}{d_i}=R\frac{H_{i+1}}{H_i},
\qquad H_i=Nv+(1-v)i-1,
\tag{4.3}
\]

so it is uniformly separated from one for large \(N\), and its products differ from those of a constant-ratio field only by a telescoping bounded factor. All fixed centered moments converge. This proves the supplement's proposed all-orders weighting \(G+(r/v)G'\) for fixed noncritical parameters, not only in a large-fitness approximation.

### Critical effective fitness

Set \(v=1/r\), and define

\[
f(x)=1+(r-1)x,\qquad
 a(x)=\frac{r x(1-x)}{f(x)^2},
\]

\[
s(x)=
\begin{cases}
\log(f(x))/(r-1),&r\ne1,\\
x,&r=1.
\end{cases}
\tag{4.4}
\]

**Theorem 4.1.** At \(rv=1\),

\[
T_N/N^2\Rightarrow\mathcal C_r,
\qquad
\mathcal C_r\overset d=\sum_{j\ge1}\mu_jE_j,
\tag{4.5}
\]

where \(\mu_j\) are the eigenvalues of the positive trace-class integral kernel

\[
\boxed{
\mathcal K_r(x,y)=
\frac{\sqrt{f(x)f(y)}}{\sqrt{a(x)a(y)}}
\frac{s(\min(x,y))[s(1)-s(\max(x,y))]}{s(1)}.
}
\tag{4.6}
\]

This specifies the whole critical family, including all moments and its Laplace transform \(\prod_j(1+s\mu_j)^{-1}\).

*Proof.* At criticality, (4.3) telescopes exactly. The scale weights converge, after normalization, to \(1/f(x)\). Expanding the exact rates, the limiting killed diffusion generator is

\[
\mathcal L_r u=a(x)\left[u''+\frac{f'(x)}{f(x)}u'\right].
\tag{4.7}
\]

The first-order term must not be discarded: a per-state ratio error of order \(1/N\) accumulates across \(N\) states. The scale function is \(s\) in (4.4). Its Dirichlet Green function, symmetrized in Lebesgue measure, is exactly (4.6). The exact discrete scale sums converge to this kernel on compact subintervals. Endpoint bounds by a constant multiple of

\[
\frac{\min(x,y)[1-\max(x,y)]}
{\sqrt{x(1-x)y(1-y)}}
\]

give Hilbert–Schmidt and trace convergence. Equation (1.1) then proves convergence in law and of all fixed moments. \(\square\)

At \(r=1\), the spectral means are \(1/[j(j+1)]\), recovering the ordinary neutral complete graph. The kernels also show the symmetry under \(r\leftrightarrow1/r\), after reflecting \(x\).

A weak effective-selection extension holds when \(r_N\to r\) and \(N\log(r_Nv_N)\to\theta\). Replace the drift in (4.7) by \(\theta+f'/f\), the scale function by \(s_\theta(x)=\int_0^x e^{-\theta u}/f(u)\,du\), and the factor \(\sqrt{f(x)f(y)}\) in (4.6) by \(e^{\theta(x+y)/2}\sqrt{f(x)f(y)}\).

For the ring at critical effective fitness, the interior rates in the supplement's convention instead yield a zero-drift diffusion with a linear, state-dependent clock. Its Dirichlet Green kernel is proportional to \(\sqrt{f(x)f(y)}\min(x,y)[1-\max(x,y)]\). Changing between the supplement's rate convention and actual two-boundary global updates changes the overall time factor, not this standardized family.

## 5. Ring weak selection: a complete crossover with likelihood-ratio monotonicity

**Theorem 5.1.** If \(r_N=e^{\theta/N}\), with fixed real \(\theta\), and \(a=|\theta|/2\), then

\[
\boxed{
T_N/N^3\Rightarrow
\mathcal R_\theta=
\sum_{j\ge1}\frac{E_j}{\pi^2j^2+a^2}.
}
\tag{5.1}
\]

All fixed moments converge, and

\[
\boxed{
\mathbb E e^{-s\mathcal R_\theta}
=\frac{\sinh a}{a}
\frac{\sqrt{a^2+s}}{\sinh\sqrt{a^2+s}}.
}
\tag{5.2}
\]

Values at \(a=0\) are interpreted by continuity.

*Proof.* The scaled symmetric killed Green matrices converge in Hilbert–Schmidt norm and trace to the inverse of the Dirichlet operator

\[
-\frac{d^2}{dx^2}+a^2
\]

on \((0,1)\). This follows either from (1.4) or from its hyperbolic-sine form, since \(c_i/N\to1\) uniformly. Its inverse eigenvalues are those in (5.1). Euler's product for \(\sinh\) gives (5.2). \(\square\)

### Stronger monotonicity

The densities satisfy the exact exponential-tilt relation

\[
\boxed{
f_\theta(t)=\frac{e^{-a^2t}f_0(t)}{\mathbb E e^{-a^2\mathcal R_0}}
=\frac{\sinh a}{a}e^{-a^2t}f_0(t).
}
\tag{5.3}
\]

Consequently,

\[
|\theta_2|>|\theta_1|
\quad\Longrightarrow\quad
\boxed{\mathcal R_{\theta_2}\le_{\rm lr}\mathcal R_{\theta_1}}.
\tag{5.4}
\]

This implies hazard-rate and usual stochastic ordering. It is a distribution-level strengthening, not merely monotonicity of moments. The parameter is the **absolute** selection strength, because time is conditioned on fixation and the spectrum is invariant under reversal. The statement is not claimed for arbitrary finite-chain bias perturbations, and it does not survive separate normalization of each distribution to the same mean.

Each raw cumulant is completely monotone in \(a^2\):

\[
\kappa_k(\mathcal R_\theta)
=(k-1)!\sum_{j\ge1}(\pi^2j^2+a^2)^{-k}.
\]

The limiting family itself becomes Gaussian after centering and variance standardization as \(|\theta|\to\infty\). This is a nested limit; arbitrary diverging \(\theta_N\) requires a uniform estimate rather than the fixed-parameter limit alone.

## 6. A new high-fitness partial-fixation crossover

Fix \(0<\alpha<1\), stop at \(M=\lfloor\alpha N\rfloor\), and condition on reaching \(M\) before extinction. Let \(r_N\to\infty\), and write \(G\) for a centered Gumbel.

**Theorem 6.1 (Poissonized time).** If \(r_N/\sqrt N\to c\in(0,\infty)\), then

\[
\boxed{
\frac{T_{\alpha,N}-\mathbb ET_{\alpha,N}}{\sqrt N}
\Rightarrow
\sqrt{\frac{\alpha}{1-\alpha}}\,Z+\frac1cG.
}
\tag{6.1}
\]

If \(r_N/\sqrt N\to0\), centering and scaling by \(N/r_N\) gives \(G\). If \(r_N/\sqrt N\to\infty\), scaling by \(\sqrt N\) gives just the Gaussian in (6.1).

*Proof.* The conditional determinant identity uses the truncated killed matrix. Let

\[
t_i=\frac{c_i}{r_N}
=(N-1)\left(\frac1{r_Ni}+\frac1{N-i}\right),\quad i<M.
\]

Since \(B_N/r_N=I+O(r_N^{-1/2})\) in operator norm, its inverse obeys the same estimate. The symmetric inverse differs from \(\operatorname{diag}(t_i)\) in Hilbert–Schmidt norm by at most

\[
C r_N^{-1/2}\left(\sum_{i<M}t_i^2\right)^{1/2}.
\]

This follows from the Schatten inequality \(\|D^{1/2}ED^{1/2}\|_2\le\|E\|_{\rm op}\|D\|_2\). At the critical scale,

\[
t_i/\sqrt N\to\frac1{ci}\quad\text{for fixed }i,
\]

\[
\frac1N\sum_{i<M}t_i^2\to
\frac{\zeta(2)}{c^2}+\frac{\alpha}{1-\alpha}.
\]

The cross term is \(O(\log N/r_N)\). The spectral-array lemma gives the Gumbel sequence from the fixed early indices, and the remaining squared mass gives the independent Gaussian. The other two regimes follow by the same normalization argument. \(\square\)

### The discrete update-count correction is essential

Let \(J\) be the actual Moran update count, and \(T\) its rate-one Poissonization. Conditional on \(J\), \(T\) is a sum of \(J\) independent unit exponentials. Hence

\[
\mathbb ET=\mathbb EJ,\quad
\operatorname{Var}T=\operatorname{Var}J+\mathbb EJ,
\]

\[
\kappa_3(J)=\kappa_3(T)-3\operatorname{Var}T+\mathbb ET.
\tag{6.2}
\]

In the critical and strong-fitness regimes, \(J/N\to\mu_\alpha=-\log(1-\alpha)\). The update-clock noise has limiting variance \(\mu_\alpha\) on the \(\sqrt N\) scale and is asymptotically independent of the centered update count. This follows by expanding the conditional characteristic function \((1-it/\sqrt N)^{-J}\). Therefore the original discrete process satisfies

\[
\boxed{
\frac{J_{\alpha,N}-\mathbb EJ_{\alpha,N}}{\sqrt N}
\Rightarrow
\sqrt{\frac{\alpha}{1-\alpha}+\log(1-\alpha)}\,Z+\frac1cG.
}
\tag{6.3}
\]

The Gaussian coefficient is positive for \(0<\alpha<1\). This resolves the interpolation between the paper's finite-fitness Gumbel law and infinite-fitness Gaussian law, for the specified joint limit, and avoids incorrectly identifying Poissonized and discrete variances.


### Full neutral partial-fixation family

There is also an explicit transform for every fixed truncation level, not merely its small-\(\alpha\) skew. At neutral fitness, for \(M=\lfloor\alpha N\rfloor\),

\[
T_{\alpha,N}/N^2\Rightarrow\mathcal U_\alpha,
\quad
\boxed{\mathbb E e^{-s\mathcal U_\alpha}
=\frac1{{}_2F_1(a_s,b_s;2;\alpha)},}
\tag{6.4}
\]

where \(a_s+b_s=1\), \(a_sb_s=s\). Equivalently, \(\mathcal U_\alpha\) is the sum of independent exponential clocks whose means are the eigenvalues of

\[
\mathcal K_\alpha(x,y)=
\frac{\min(x,y)[\alpha-\max(x,y)]}
{\alpha\sqrt{x(1-x)y(1-y)}},\qquad 0<x,y<\alpha.
\]

To prove the transform, the limiting backward equation is
\(x(1-x)u''=su\), with \(u(0)=0,u(\alpha)=1\).
Its solution is \(u(x)=x\,{}_2F_1(a_s,b_s;2;x)/[\alpha\,{}_2F_1(a_s,b_s;2;\alpha)]\).
Divide its derivative at zero by that of the fixation probability \(x/\alpha\).
Convergence from the finite chain follows by the same trace-class Green-kernel argument as in Section 4.
As \(\alpha\downarrow0\), the transform of \(\mathcal U_\alpha/\alpha\) tends to
\(\sqrt s/I_1(2\sqrt s)\), recovering mean \(1/2\), variance \(1/12\), and third cumulant \(1/24\), hence skew \(\sqrt3\).

### A general likelihood-ratio theorem for the target level

Keep one continuous-time birth–death generator fixed, start at state 1, and let \(T_M\) mean passage to level \(M\) conditioned on reaching it before 0. For \(2\le M<L\),

\[
\boxed{T_M\le_{\rm lr}T_L.}
\tag{6.5}
\]

This requires no drift or monotone-clock hypothesis. To see it, the hitting probability has the form \(h_M(i)=S_i/S_M\), where \(S\) is the same positive scale function for every target. The conditioned rates below \(M\) are therefore independent of the target normalization. By the strong Markov property,
\(T_L\overset d=T_M+Y\) with \(Y\ge0\) independent of \(T_M\).
By (1.2), \(T_M\) is a convolution of exponential densities, hence has a log-concave density \(f\). For every \(y\ge0\), \(f(t-y)/f(t)\), extended by zero for \(t\le y\), is nondecreasing in \(t\). Averaging over \(Y\) shows that \(f_{T_L}(t)/f_{T_M}(t)\) is nondecreasing. This proves (6.5).

In particular \(\mathcal U_{\alpha_1}\le_{\rm lr}\mathcal U_{\alpha_2}\) for \(\alpha_1<\alpha_2\); one may prove this directly in the common Doob-transformed diffusion. This is target-level monotonicity, not arbitrary fitness-parameter monotonicity. A discrete-time analogue needs additional hypotheses because lattice periodicity can obstruct likelihood-ratio ordering.

## 7. Star graph: an exact two-state reduction proves the fixed-fitness law

Take a star with \(n\) leaves and one hub. Fix \(r>1\). Write the state as \((k,h)\), where \(k\) is the mutant leaf count and \(h\in\{0,1\}\) the hub type. Put

\[
F_h=n+1+(r-1)(k+h).
\]

The four rates that change state are

\[
(k,0)\to(k-1,0):\ v=\frac{k}{nF_0},
\qquad
(k,0)\to(k,1):\ \alpha=\frac{rk}{F_0},
\]

\[
(k,1)\to(k+1,1):\ u=\frac{r(n-k)}{nF_1},
\qquad
(k,1)\to(k,0):\ \beta=\frac{n-k}{F_1}.
\tag{7.1}
\]

The mutant count alone is not a birth–death chain. The hub variable is retained throughout the proof.

### Exact embedded leaf probabilities

For \(1\le k\le n-1\), let \(p_h\) be the probability that the next change in leaf count is upward, starting with hub type \(h\). Solving the two-state first-step equations gives

\[
\boxed{
p_0=\frac{r^2n}{n(r^2+1)+r},\qquad
p_1=\frac{r^2n+r}{n(r^2+1)+r}.
}
\tag{7.2}
\]

These are independent of \(k\). After an upward leaf change the hub is 1; after a downward change it is 0. Thus the embedded count is a persistent nearest-neighbor walk with a uniformly positive upward drift for fixed \(r>1\) and sufficiently large \(n\). This exact fact replaces an unproved mean-field approximation.

### Uniform first-passage moments

At fixed \(k\), the killed hub matrix before the next leaf change is

\[
C_k=\begin{pmatrix}\alpha+v&-\alpha\\-\beta&\beta+u\end{pmatrix}.
\]

Its Green trace satisfies

\[
\operatorname{tr}(C_k^{-1})\le C_r t_k,
\qquad t_k=\frac{n^3}{k(n-k)}
=n^2\left(\frac1k+\frac1{n-k}\right).
\tag{7.3}
\]

The same trace bounds holding-time moments even after conditioning on the direction of the next leaf change. Indeed, a Doob transform leaves Green diagonals unchanged, and every Green row is bounded by the sum of its diagonals; iterating the Green operator bounds the \(m\)-th moment by \(m!\) times the \(m\)-th power of this trace.

Let \(H_k\) be the first passage from leaf count \(k\) to \(k+1\), conditioned to reach \(k+1\) before extinction. Except for the initial level, its initial hub state is deterministically 1. The number of leaf changes before this passage, or extinction, is dominated by the first upper crossing of an ordinary upward-biased walk, so it has an exponential tail. Conditioning on success loses only a bounded factor, since the first upward probability is bounded away from zero. During a successful path with \(J\) leaf changes, every visited \(j\le k\) satisfies

\[
t_j/t_k\le k/j\le1+(k-j)\le1+J.
\]

Conditioning on the embedded path and applying the moment bounds from (7.3) gives, for every fixed \(m\),

\[
\mathbb E H_k^m\le C_{m,r}t_k^m.
\tag{7.4}
\]

Under eventual fixation the successive \(H_k\) are independent by the strong Markov property: entry at each new level occurs at a deterministic state \((k,1)\), and the remaining fixation probability factors out of the preceding segment. Therefore the centered middle part has

\[
\operatorname{Var}\left(\sum_{k=L}^{n-L}H_k\right)
\le C_r n^4/L.
\tag{7.5}
\]

Rosenthal's inequality together with (7.4) gives analogous vanishing bounds for every fixed centered moment after division by \(n^{2m}\).

### Endpoint limits

The exact joint Laplace transforms of the next-leaf waiting time and exit direction have denominator \(\det(C_k+sI)\). For example, their up numerators are \(\alpha u\) from hub 0 and \(u(s+\alpha+v)\) from hub 1; the down numerators are \(v(s+\beta+u)\) and \(\beta v\), respectively. Substituting \(s/n^2\) gives the following endpoint limits.

Near \(k=0\), the leaf process on the \(n^2\) time scale converges to a linear branching process with birth rate \(r^2k\), death rate \(k\). Conditional on establishment, its centered time to level \(L\), followed by \(L\to\infty\), converges to \(G_1/(r^2-1)\). This follows from its martingale limit: conditional on survival, the limiting martingale is exponential, so minus its logarithm is Gumbel after centering.

Near \(k=n\), write \(j=n-k\). The deficit process converges to subcritical branching with birth rate \(j/r^2\), death rate \(j\). Its extinction time from \(L\) particles, centered and then sent to \(L\to\infty\), converges to \(r^2G_2/(r^2-1)\). This is the maximum of \(L\) independent lineage extinction times with exponential tail rate \(1-r^{-2}\).

The endpoint parts are independent by the level-passage decomposition, and (7.5) makes the centered middle part negligible. The final upward leaf change already has a mutant hub, so fixation occurs at that crossing; no extra terminal hub clock is needed.

**Theorem 7.1.** For fixed \(r>1\),

\[
\boxed{
\frac{T_n-\mathbb ET_n}{n^2}
\Rightarrow\frac{G_1+r^2G_2}{r^2-1}.
}
\tag{7.6}
\]

All fixed centered moments converge. A single initial mutant may be on a leaf or the hub, or placed uniformly: conditional on fixation, a hub-only initial state first seeds a leaf after a negligible waiting time and enters the same limiting early process.

In particular,

\[
n^{-2k}\kappa_k(T_n)
\to(k-1)!\zeta(k)\frac{1+r^{2k}}{(r^2-1)^k},\qquad k\ge2.
\tag{7.7}
\]

This proves the paper's fixed-fitness star prediction without replacing the two-dimensional process by an assumed birth–death approximation. It does not prove the corresponding assertion for superstars, nor is it uniform as \(r\downarrow1\).

## 8. Amplification of fixation probability does not force amplification of skew

The unrestricted finite-graph implication is false, even for an actual amplifier.

Consider the star on five vertices and the complete graph on five vertices, with one mutant placed uniformly. Exact calculation gives the star fixation probability

\[
P_\star(r)=
\frac{r^4(4r+1)^2(4r+13)}
{(r+4)(64r^6+48r^5+76r^4+49r^3+76r^2+48r+64)}.
\]

Its difference from \(P_K(r)=r^4/(1+r+r^2+r^3+r^4)\) is

\[
\frac{9r^4(r-1)(16r^4+24r^3+41r^2+42r+27)}
{(r+4)(1+r+r^2+r^3+r^4)
(64r^6+48r^5+76r^4+49r^3+76r^2+48r+64)}.
\tag{8.1}
\]

It is strictly positive for every \(r>1\); this star is an amplifier under uniform initialization.

At \(r=2\), however,

\[
P_\star=63/107>16/31=P_K,
\]

while the **discrete update-count** conditional fixation skew satisfies

\[
1.59<\gamma_1(T_\star)<1.60,
\qquad
1.72<\gamma_1(T_K)<1.73.
\tag{8.2}
\]

An exact rational certificate is

\[
\gamma_1(T_\star)^2=
\frac{6578640397160870138529481302525025}
{2570791038738427690804675364983916},
\qquad
\gamma_1(T_K)^2=\frac{14503485375}{4886446036}.
\tag{8.3}
\]

Both third cumulants are positive, so comparison of these rational squares proves the strict ordering.

The certificate comes from exact linear algebra. If \(A=-Q\), \(b\) is the vector of rates into full fixation, and \(h=A^{-1}b\), then the defective moments satisfy

\[
u_0=h,\qquad u_k=kA^{-1}u_{k-1}.
\]

Average the appropriate initial states and divide by the averaged \(h\) to obtain conditional moments. Equation (6.2) converts the first three Poissonized cumulants to discrete update cumulants. The supplied SymPy scripts verify (8.1)–(8.3) exactly.

This does **not** disprove an assertion restricted to asymptotic graph families. In fact, the fixed-fitness large-star law in Section 7 is more skewed than the large-complete-graph law. Finite and asymptotic amplification must be distinguished.

## 9. A rigorous random-graph universality region

The graph-count process is generally not Markov, so this section uses comparison of the full process, not an unproved lumping.

### Deterministic rate-comparison theorem

Fix \(r>1\). Let a sequence of graphs have the property that, uniformly over every nonempty proper mutant set \(S\) of size \(m\), its total birth and death rates satisfy

\[
B(S)=(1+O(\delta_N))b_m^{K},\qquad
D(S)=(1+O(\delta_N))d_m^{K},
\tag{9.1}
\]

where \(b_m^{K},d_m^{K}\) are complete-graph Moran rates, the constants are uniform, and

\[
\delta_N\log N\longrightarrow0.
\tag{9.2}
\]

Then, for any single initial mutant vertex, conditional on fixation,

\[
\boxed{
\frac{T_N-\mathbb ET_N}{N}
\Rightarrow\frac{G_1+rG_2}{r-1}.
}
\tag{9.3}
\]

All fixed centered moments converge.

*Proof.* The full fixation probability \(H(S)\) is bracketed by the scalar hitting probabilities with fitness ratios \(r(1\pm C\delta_N)\). The scalar function

\[
h_r(m)=\frac{1-r^{-m}}{1-r^{-N}}
\]

is uniformly relatively Lipschitz in \(r\) on a compact subinterval of \((1,\infty)\), including all \(1\le m<N\). Consequently

\[
H(S)=(1+O(\delta_N))h_r(m).
\]

The Doob transform of the full configuration chain conditioned on fixation therefore has total count-up and count-down rates within \(1+O(\delta_N)\) of

\[
u_m=b_m^{K}\frac{h_r(m+1)}{h_r(m)},\qquad
v_m=d_m^{K}\frac{h_r(m-1)}{h_r(m)}.
\]

Here \(v_1=0\) and \(v_m/u_m\le1/r<1\). A skip-free graphical coupling sandwiches the conditional count process between scalar birth–death processes with rates \(((1\pm\varepsilon)u_m,(1\mp\varepsilon)v_m)\), \(\varepsilon=C\delta_N\). The rates need to be compared only when the coupled counts agree; no Markov property of the count is assumed.

For an upward passage, the mean increments obey

\[
e_m=u_m^{-1}+(v_m/u_m)e_{m-1}.
\]

Iterating this recurrence, the geometric bound on \(v/u\) shows that the two comparison-chain means differ by at most

\[
C\varepsilon\sum_m u_m^{-1}=O(\delta_N N\log N).
\tag{9.4}
\]

For example, differentiate each product of length \(\ell\) in the recurrence; its error is bounded by \(C\varepsilon(\ell+1)\rho^\ell\), whose sum is finite. Stochastic sandwiching and quantile coupling give the same bound on Wasserstein distance from the complete-graph fixation time. After division by \(N\), (9.2) and Theorem 3.1 prove convergence, also when each variable is centered by its own mean.

For moment convergence, the scalar comparison chains have uniformly controlled upward bias and reciprocal clock sums of order \(N^k\) for every \(k\ge2\). Their centered moments of order \(k\) are therefore \(O(N^k)\), by the cyclic Green bounds. The same quantile sandwich gives uniform integrability for the centered graph times at every fixed order. \(\square\)

### Erdős–Rényi consequence

For \(G_N\sim G(N,p_N)\), Chernoff bounds and a union bound over all subsets give, with probability tending to one,

\[
\deg(v)=Np_N(1+O(\delta_N)),\qquad
e(S,S^c)=p_N|S|(N-|S|)(1+O(\delta_N)),
\]

uniformly, with

\[
\delta_N=C\sqrt{\frac{\log N}{Np_N}}.
\]

For a cut of size \(m\le N/2\), the concentration exponent is at least a large constant times \(m\log N\), sufficient to sum over \(\binom Nm\) choices. These degree and cut estimates imply (9.1) directly from the Moran edge rates.

Thus a sufficient region is

\[
\boxed{\frac{Np_N}{(\log N)^3}\longrightarrow\infty,
\qquad r>1\text{ fixed}.}
\tag{9.5}
\]

For graphs in this probability-one-asymptotic set, the conditional law, centered by its graph-specific mean, has the two-Gumbel limit. This is a quenched statement and includes every fixed positive edge density. The logarithmic condition is sufficient, not asserted sharp.

### Why constant expected degree needs a different model

At \(p_N=c/N\), the number of isolated vertices has mean \(Ne^{-c}(1+o(1))\) and variance \(O(N)\). Hence the graph is disconnected with probability tending to one. A single mutant cannot reach other components, so full-graph fixation is impossible on such a graph.

The original sparse-network question therefore needs a choice: condition on connectivity, restrict fixation to the giant component, or change the dynamics. Those are different problems. The present theorem does not settle them, nor does it cover neutral/weak selection or arbitrary varying fitness on random graphs.

## 10. The 2022 cumulant conjectures and internal-sink branch

The earlier audit already gives the following resolutions for a chain reflected at \(N\), absorbed at 0, and started at \(N\). They must not be confused with arbitrary graph configurations or arbitrary initial distributions.

### All-order positive coefficients and absolute monotonicity

For occupation times \(L_i\) and \(G=(-Q)^{-1}\),

\[
\mathbb E e^{-\sum s_iL_i}
=\frac{\det(-Q)}{\det(-Q+\operatorname{diag}s)}.
\]

Expanding its logarithm yields, for a sorted index multiset \(I\),

\[
w_I^{(k)}=(k-1)!\sum_{(j_1,\ldots,j_k)\in\operatorname{Perm}(I)}
V_{j_1j_2}\cdots V_{j_kj_1},
\]

\[
V_{ij}=(1+r_i)\sum_{a=1}^{\min(i,j)}\prod_{m=a}^{i-1}r_m.
\tag{10.1}
\]

All coefficients are nonnegative polynomials in the bias ratios. This proves every mixed derivative is nonnegative. It resolves the all-order positivity, positive-representation, and monotonicity conjectures, strengthening the last to absolute monotonicity.

### Unrestricted off-diagonal exponential decay is false

For \(r_i=i/(i+1)\),

\[
w_{1j}^{(2)}=\frac{3(2j+1)}{j(j+1)}\sim6/j.
\tag{10.2}
\]

Under the stronger block-product hypothesis

\[
\prod_{m=a}^{b}r_m\le C\rho^{b-a+1},\qquad\rho<1,
\]

one has \(w_I^{(k)}\le C_k\rho^{\max I-\min I}\). This hypothesis permits individual upward-biased states. The counterexample does not contradict a theorem that explicitly assumes a uniform drift bound.

### Gaussian criterion and full spectral class

Under the same controlled-drift hypothesis, with arbitrary nonmonotone clocks,

\[
\frac{T_N-\mathbb ET_N}{\sqrt{\operatorname{Var}T_N}}
\Rightarrow\mathcal N(0,1)
\quad\Longleftrightarrow\quad
\frac{\max_iD_i^{-1}}{(\sum_iD_i^{-2})^{1/2}}\to0.
\tag{10.3}
\]

Without a drift hypothesis, all endpoint spectral subsequential limits have the form

\[
\sqrt{1-\sum a_j^2}\,Z+\sum_j a_j(E_j-1),\quad a_j\ge0,
\quad\sum a_j^2\le1.
\tag{10.4}
\]

This is a classification in terms of the spectral weights, not a rate-level solution of every family.

### A general regenerative criterion

For a finite continuous-time chain regenerating at \(M\), let \(p_N\) be the probability that one departure-and-return attempt reaches the target first. Delete the target and \(M\) to obtain the excursion generator \(Q_N^{\rm exc}\); put

\[
B_N=\operatorname{tr}(-Q_N^{\rm exc})^{-1},\qquad
\eta_N=p_N(1+D_{M,N}B_N).
\]

Then

\[
\boxed{\eta_N\to0\quad\Longrightarrow\quad
T_N/\mathbb ET_N\Rightarrow\operatorname{Exp}(1),}
\tag{10.5}
\]

with Wasserstein-1 error \(O(\sqrt{\eta_N})\). The proof uses the geometric number of failed cycles, the unchanged conditioned Green diagonals, and

\[
\mathbb EF^2\le2(D_M^{-1}+B)\mathbb EF,
\qquad\mathbb ES\le D_M^{-1}+B.
\]

This is valid beyond one dimension. For a one-well birth–death model, exact scale probabilities and a polynomial excursion trace establish the usual positive-action cases, including the repaired SIS/logistic/autocatalytic applications.

A useful extension is **exit-mark independence**. If a successful cycle can end at different targets, its target mark is independent of the number and durations of failed cycles. The same uniform Green bound makes the final successful duration negligible even after conditioning on a particular mark. Therefore the normalized exit time is asymptotically exponential conditional on either exit target, including a target whose exit probability tends to zero. This gives conditional fixation laws for positive-barrier stable-coexistence games once their initial establishment segment is shown negligible.

The criterion is sufficient, not necessary for every initial state and basin geometry. For endpoint passage alone, a necessary-and-sufficient spectral condition is

\[
T_N/\mathbb ET_N\Rightarrow\operatorname{Exp}(1)
\quad\Longleftrightarrow\quad
\frac{\lambda_{1,N}^{-1}}{\sum_j\lambda_{j,N}^{-1}}\to1.
\]

A separated first-to-second eigenvalue ratio alone is insufficient; the total mean in all other modes matters.

## 11. An additional mixed-rate crossover: the intermediate drift scale

The earlier note treats fixed downward bias and the bounded critical window \(N(1-r_N)=O(1)\). The following fills a different regime.

Let

\[
r_N=e^{-1/\ell_N},\quad \ell_N\to\infty,\quad N/\ell_N\to\infty,
\]

\[
D_{i,N}=i^p+\varepsilon_N i^q,
\quad 0\le p<2,\quad q>p,
\quad\eta_N=\varepsilon_N\ell_N^{q-p}\to\eta\in[0,\infty).
\tag{11.1}
\]

This is an extinction chain reflected at \(N\), absorbed at 0, started at \(N\), with ratio \(r_N\) below the reflecting endpoint.

**Theorem 11.1.** Suppose either \(\eta=0,p>1/2\), or \(\eta>0,q>1/2\). Then

\[
\boxed{
\frac{T_N-\mathbb ET_N}{\ell_N^{2-p}}
\Rightarrow\sum_{j\ge1}\mu_j(E_j-1),
}
\tag{11.2}
\]

where \(\mu_j\) are the eigenvalues of the positive Hilbert–Schmidt kernel on \(L^2(0,\infty)\)

\[
\boxed{
\mathcal K_{p,q,\eta}(x,y)=
\frac{2(1-e^{-\min(x,y)})e^{-|x-y|/2}}
{\sqrt{(x^p+\eta x^q)(y^p+\eta y^q)}}.
}
\tag{11.3}
\]

The series converges in \(L^2\); its mean need not exist without centering if the effective outer power is at most one.

*Proof.* Insert \(r_N\) and the rates into the exact symmetric Green formula from the earlier audit. Embed the scaled matrix as a step kernel with mesh \(1/\ell_N\). On compact subsets of \((0,\infty)^2\), it converges to (11.3). Near zero, the squared bound is proportional to

\[
\frac{\min(x,y)^2}{x^py^p},
\]

which is locally integrable for \(p<2\). At infinity, the exponential factor localizes \(x\) and \(y\) to bounded separation. Square integrability is therefore equivalent to square integrability of \((x^p+\eta x^q)^{-1}\) at infinity: the asserted \(p>1/2\) or \(q>1/2\) condition. These bounds establish Hilbert–Schmidt convergence; the spectral-array lemma proves (11.2). \(\square\)

In the complementary cases \(\eta=0,p\le1/2\), or \(\eta>0,q\le1/2\), the centered, variance-standardized law is Gaussian. Indeed, the rescaled operator norms remain bounded by comparison with the pure-\(p\) kernel, whereas their squared Hilbert–Schmidt norms diverge. The largest spectral clock is then negligible compared with total variance.

This identifies the mixed parameter at the **drift length**, \(\varepsilon_N\ell_N^{q-p}\), rather than automatically at the system size. It adds a genuine crossover regime but is not a proof for \(\eta_N\to\infty\), arbitrary spatial drift fields, or every competing-barrier geometry.

## 12. Why terminal rates alone cannot classify unrestricted models

A simple pure-death construction shows why a completely local universality claim needs a bulk-control hypothesis.

Let the death rates be \(d_i=i\), except at \(m_N=\lfloor N/2\rfloor\), where set \(d_{m_N}=a>0\). For every fixed terminal state, the rates eventually agree exactly with the standard linear terminal field. Yet independence of holding times gives

\[
T_N-\mathbb ET_N
\Rightarrow G+\frac{E-1}{a},
\tag{12.1}
\]

not just \(G\). The removed ordinary holding time has centered variance \(m_N^{-2}\to0\), and the inserted independent clock survives. Taking the inserted rate of order \(1/N\) instead creates a dominant exponential clock.

This does not contradict the original results under their global hypotheses. It disproves an unrestricted extension based only on fixed terminal-state behavior. Likewise, specifying an internal deterministic sink alone does not exclude a second long clock or another metastable well.

## 13. Closure ledger and genuine remaining gaps

### Resolved by the arguments above or the audited earlier note

- The ring's leading skew coefficient, replacing the empirical equation (19) interpolation.
- The fixed-fitness complete-graph all-orders two-Gumbel conjecture.
- The complete-graph two-fitness all-orders law for fixed noncritical effective fitness.
- The complete-graph two-fitness critical family, specified by an explicit trace-class kernel, including its accumulated weak drift.
- The ring's finite weak-selection crossover, with likelihood-ratio monotonicity in absolute selection strength.
- A high-fitness partial-fixation crossover, with distinct correct discrete and Poissonized Gaussian variances; the full neutral truncation transform; and continuous-time likelihood-ratio monotonicity in the target level.
- The fixed-advantageous-fitness star law, proved using the exact hub process.
- The random-graph two-Gumbel law for fixed advantageous fitness and \(Np_N/(\log N)^3\to\infty\).
- A negative answer to the unrestricted finite-graph amplifier-implies-skew-amplifier question, with an actual amplifier and exact rational certificate.
- All-order positive cumulant weights and absolute monotonicity in the 2022 endpoint setting.
- A counterexample to unrestricted off-diagonal exponential decay, and a corrected averaged-drift theorem.
- A quantitative regenerative criterion and the fixed positive-barrier one-well applications under explicit clock control.
- Fixed-bias mixed-power limits, bounded weak-bias limits from the earlier audit, and the intermediate drift-length mixed-power limits in Section 11.

### Not proved by this package

1. **Superstars:** no general asymptotic law is established for arbitrary branch lengths and reservoir/branch scalings. An exact finite-state formula would not settle that question.
2. **Finite-fitness lattices in dimensions at least two:** no control of interface geometry sufficient to derive the full fixation-time law is supplied. A spherical mean-field substitute is not a proof.
3. **The full sparse random-graph phase diagram:** connectivity-conditioned constant-degree models, giant-component fixation, weak/neutral selection, and arbitrary joint \(r_N,p_N\) scalings remain outside Section 9.
4. **Complete-graph finite-size skew minimization:** the exact spectrum and weak-selection kernels make it computable, but this package does not prove uniqueness of the finite-size minimum or an asymptotic formula for its location. Numerical optimization in `check_minimum.py` is exploratory only.
5. **Asymptotic amplification of skew for all amplifier families:** the finite counterexample does not decide a separately formulated large-graph implication.
6. **All frequency-dependent games:** strict dominance and suitably controlled positive-barrier coexistence are covered; general coordination, degenerate critical selection, and graph-valued games are not.
7. **Unrestricted mixed-rate and internal-sink classification:** arbitrary diverging mixed parameters, spatial near-neutral fields, multiple independently scaled bottlenecks/wells, and arbitrary initial distributions are not all reduced to verified rate-level conditions here.

Thus this is a substantial additional resolution of the explicit conjectures and canonical cases, not a resolution of every broad future direction in both papers.

## 14. Reproducibility and source notes

The accompanying scripts use NumPy, SciPy, SymPy, and mpmath; the optional small-graph enumeration also uses NetworkX. They calculate finite killed spectra, exact conditional moments, and independent continuum-kernel approximations. The finite-state counterexample and the amplifier inequality are checked with exact rational/symbolic arithmetic; the asymptotic checks are numerical and are not substitutes for the proofs.

Files:

- `check_ring.py`: finite ring skew against (2.3).
- `check_complete.py`: complete-graph cumulants of orders two through six against (3.3).
- `check_two_fitness.py`: finite critical spectra against (4.6), and noncritical cumulants against (4.2).
- `check_crossovers.py`: ring weak-selection transforms and partial-fixation cumulants in both clock conventions.
- `check_neutral_truncation.py`: finite neutral spectra versus the hypergeometric transform.
- `check_star.py`: exact star generator and finite conditional moments.
- `exact_counterexample.py`: rational skew comparison for five vertices.
- `check_star_amplifier_symbolic.py`: positivity of the full fixation-probability difference for every \(r>1\).
- `check_graphs.py`: additional small-graph numerical checks.
- `check_minimum.py`: exploratory numerical minimization only; not part of a proof.

References:

[HS19] D. Hathcock and S. H. Strogatz, *Fitness dependence of the fixation-time distribution for evolutionary dynamics on graphs*, Physical Review E **100**, 012408 (2019), arXiv:1812.05652v3. Relevant locations: equation (19), Supplement S4.1 and S5, Sections VI.2 and VIII.

[HS22] D. Hathcock and S. H. Strogatz, *Asymptotic absorption-time distributions in extinction-prone Markov processes*, Physical Review Letters **128**, 218301 (2022), arXiv:2103.08522v3. Relevant locations: cumulant-weight discussion and supplement.

[H22] D. Hathcock, *Fluctuations, Scaling, and Universality in First-Passage Processes*, Cornell dissertation (2022), Sections 3.2.2 and 3.7, especially printed pages 68–70 and 83.

[F] J. A. Fill, *The passage time distribution for a birth-and-death chain: Strong stationary duality gives a first stochastic proof*, arXiv:0707.4042v4. This discusses the classical Karlin–McGregor/Keilson passage-time theorem and the multivariate occupation-time determinant method.

[K] J. T. Kent, *The appearance of a multivariate exponential distribution in sojourn times for birth-death and diffusion processes*, London Mathematical Society Lecture Note Series **79**, 161–179 (1983).

The source papers' suggested laws and open questions are distinguished above from the new proof arguments. Historical novelty of each derived consequence requires a separate comprehensive literature review.
