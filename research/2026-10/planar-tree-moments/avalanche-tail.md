# Avalanche tail

## 1. An improved avalanche-tail exponent

(Proof-level strengthening)

The multiscale argument in Section 7 contains more information than its final estimate uses.

Let $q,\delta$ be the fixed scale-growth and success-probability constants from that section, and put

$$
\beta=\frac{-\log(1-\delta/2)}{\log q}>0.
$$

The paper's proof chooses the exponent $a=\beta/2$. I believe the same estimates yield the stronger bound

$$
\boxed{
\mu(\rho>R)
\le
C\left(
\frac{\log\log(R+e^e)}
{\log(R+e^e)}
\right)^\beta .
}
\tag{A}
$$

In particular, for every $a'<2a$,

$$
\boxed{\mu(\rho>R)\le C_{a'}(\log(R+2))^{-a'}.}
$$

Thus, relative to the exponent explicitly constructed in the paper, **the allowable logarithmic exponent can be almost doubled without a new probabilistic estimate.**

The improvement comes from varying the starting scale and integrating the resulting lower-tail bounds for the spanning-tree count $L$, instead of controlling $\mathbb E[1/L]$ at a single threshold. The argument uses the conditional success and escape estimates already established in Section 7.

This does not establish the conjectured polynomial avalanche-radius decay. It does, however, give an immediate quantitative improvement and suggests that the reciprocal-count estimate is a particularly useful place to seek further gains.

## 2. A sharper second-moment theorem: an exact variance identity

This is the most interesting self-contained improvement I found.

Section 8 studies a uniform spanning tree of a finite planar graph with an outer-boundary path

$$
u=v_0,v_1,\ldots,v_m=v.
$$

Let $I_i$ indicate whether the tree path from $u$ to $v$ uses the boundary edge $v_iv_{i+1}$, and set

$$
Y=\sum_{i=0}^{m-1}I_i.
$$

Write $G$ for the Green function grounded at $v$, and define

$$
\begin{aligned}
E&=G(u,u),\\
p_i&=G(u,v_i)-G(u,v_{i+1}),\\
W_i&=G(v_i,v_i)-G(u,v_i),\\
r_i&=R_{\mathrm{eff}}(v_i,v_{i+1}).
\end{aligned}
$$

Here $E$ is the effective resistance from $u$ to $v$, and $p_i=\mathbb E I_i$. The paper proves a second-moment inequality using the signed grove identities.

### Exact variance theorem

For the unit-conductance planar networks considered in Lemma 8.2, its calculation actually gives

$$
\boxed{
\operatorname{Var}(Y)
=
\sum_{i=0}^{m-1}
p_i\left[
1-r_i+3(W_i+W_{i+1})
\right].
}
\tag{B}
$$

This is an equality, not merely an estimate.

To see it, retain the terms discarded in the last Cauchy–Schwarz step of Lemma 8.2. The paper's telescoping calculation gives

$$
2\sum_{i<j}\mathbb E(I_iI_j)
=
E^2+3\sum_i p_i(W_i+W_{i+1})
-\sum_i p_ir_i.
$$

Now use $\mathbb EY=E$ and $I_i^2=I_i$. Subtracting $E^2$ proves (B).

Since $0\le r_i\le1$ and $W_i\ge0$, every summand in (B) is nonnegative. In particular,

$$
3\sum_i p_i(W_i+W_{i+1})
\le \operatorname{Var}(Y)
\le E+3\sum_i p_i(W_i+W_{i+1}).
$$

I independently checked the identity by enumerating spanning trees of small planar graphs and computing their Green functions.

**Why this matters:** Equation (B) decomposes the fluctuations into local edge-resistance deficits and the response conductances created by splitting a boundary vertex. It gives a more precise starting point for concentration arguments than the paper's upper bound alone.

## 3. An entropy-sensitive variance bound

The proof of Proposition 6.2 can be sharpened further without changing its electrical square-tiling argument.

Set

$$
\theta=\min(1,E),\qquad
w_i=\frac{p_i}{E},\qquad
H(w)=-\sum_i w_i\log w_i.
$$

Because $\sum_i p_i=E$, the $w_i$ form a probability distribution.

Equations (8.3) and (8.12) yield

$$
\boxed{
\operatorname{Var}(Y)
\le
CE\left[
1+\log\frac{\theta}{E}+H(w)
\right].
}
\tag{C}
$$

The paper uses $H(w)\le\log m$ to arrive at its stated variance bound.

Formula (C) retains information about how electrical current is distributed across the boundary.

The connection to our restricted averaging method is particularly clean: at fixed total current $E$, pairwise averaging of the currents increases their Shannon entropy. Thus **the upper-bound certificate is worst for a uniform current profile**, not necessarily for an arbitrary irregular boundary.

This does not assert that the actual variance increases under current averaging; the geometric response terms also change. But it identifies exactly what additional monotonicity statement we would need for a genuine electrical-network averaging theorem.

## 4. Proof of the improved logarithmic exponent

Here is a more detailed argument for (A).

Let $D=\operatorname{diam}_\infty K$, and retain the scales

$$
r_j=r_0^{q^j},\qquad h_j=r_j^6
$$

from Section 7.

The proof's conditional-success argument works not only for the interval of scales $n,\ldots,2n-1$, but for **any consecutive interval** $s,\ldots,s+k-1$, provided

$$
16h_{s+k-1}\le D.
$$

Consequently, Steps 3–5 give

$$
\Pr\left(L<\frac c2\log r_s\right)
\le
(1-\delta/2)^k+Cr_s^{-1/2}.
\tag{1}
$$

The constants are independent of $s,k,K,\gamma$.

Put $x=\log r_s$ and $\Lambda=\log(D/16)$. We may choose $k$ approximately equal to

$$
1+\log_q\frac{\Lambda}{6x}.
$$

Using the definition of $\beta$, (1) yields

$$
\Pr\left(L<\frac c2x\right)
\le C\left(\frac{x}{\Lambda}\right)^\beta
+Ce^{-x/2}.
\tag{2}
$$

Because the allowed values of $x$ increase geometrically, choosing the first such value above a given threshold $t$ gives, for an absolute $t_0$ and $t_0\le t\le c_0\Lambda$,

$$
\boxed{
\Pr(L<t)\le
C\left(\frac{t}{\Lambda}\right)^\beta+Ce^{-ct}.
}
\tag{3}
$$

This small-deviation estimate is stronger than the one used in the paper's final step.

Now use the layer-cake identity

$$
\mathbb E\frac1L
=
\int_1^\infty \Pr(L<t)\frac{dt}{t^2}.
$$

Split the integral at $T=A\log\Lambda$, taking $A$ sufficiently large, and at $c_0\Lambda$. For $1\le t<T$, use the bound at $T$. For $T\le t\le c_0\Lambda$, use (3). For larger $t$, use the trivial probability bound one.

Since $0<\beta<1$, this gives

$$
\boxed{
\mathbb E_{\nu_{K,\gamma^+}}\frac1{L(K,\gamma)}
\le
C\left(
\frac{\log\log(D+e^e)}
{\log(D+e^e)}
\right)^\beta .
}
\tag{4}
$$

Substituting into Proposition 3.1 with $r=\lfloor R^{1/6}\rfloor$ proves (A).

This is a proof conditional on the validity of the paper's input estimates, rather than an independent audit of those estimates. I see no additional probabilistic lemma needed.

## 5. Extensions to multiple additions and avalanche observables

There is another useful consequence of the finiteness theorem.

Let $A_x$ denote stabilization after adding one grain at $x$. Because finite-volume grain addition preserves the uniform recurrent measure, and because the probability of an avalanche escaping a fixed box tends to zero, a local-limit argument shows

$$
(A_x)_*\mu=\mu.
$$

Indeed, for a fixed local observable, restrict first to avalanches contained in a large box. The resulting update depends on finitely many initial heights, so finite-volume stationarity passes to the limit. The discarded event has probability tending to zero.

It follows that for any nonnegative, finitely supported integer configuration

$$
\xi=\sum_xm_x\delta_x,
$$

the configuration $\eta+\xi$ stabilizes almost surely under $\mu$. If $\operatorname{supp}\xi\subseteq B_D$ and $N=\sum_xm_x$, sequential stabilization and stationarity give

$$
\boxed{
\mu(\rho_\xi>R)
\le
NC\left(
\frac{\log\log(R-D+e^e)}
{\log(R-D+e^e)}
\right)^\beta
}
\tag{5}
$$

for $R>D$, after adjusting the constant.

Thus arbitrary finite nonnegative perturbations admit finite stabilizations, and their avalanche tails have the same logarithmic exponent.

There are also quantitative consequences for avalanche size. If an avalanche is contained in $B_R$, its odometer satisfies

$$
-\Delta u=\eta+\delta_0-\eta'\le4.
$$

Comparison with the Dirichlet Green function and the $O(R^2)$ exit-time bound for planar random walk gives

$$
u(x)\le CR^2.
$$

Hence the number of waves is at most $CR^2$, and the total number of topplings is at most $CR^4$.

Writing $N_{\mathrm{top}}$ for the total number of topplings, we consequently obtain, for every $0<s<\beta$,

$$
\boxed{
\mathbb E_\mu
\left[\bigl(\log(2+N_{\mathrm{top}})\bigr)^s\right]<\infty.
}
$$

The same holds for the logarithm of the avalanche radius, number of waves, and number of distinct toppled sites.

These are useful integrability statements even though the corresponding ordinary expectations can be infinite.
