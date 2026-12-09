# Entropy and curvature in the Ferreira–Simon coupling

November 2026 research draft.

Their [stochastic-order proof](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/ferreira-simon-stochastic/PROOF.md) constructs positive stable variables using one Poisson arrival sequence $T_1<T_2<\cdots$:

$$
W_\alpha=\sum_{j\ge1}T_j^{-1/\alpha},
\qquad
X_\alpha=W_\alpha^{-\alpha},
\qquad 0<\alpha<1.
$$

The marginal law is

$$
X_\alpha\stackrel d=
\frac{Z_\alpha^{-\alpha}}{\Gamma(1-\alpha)},
$$

where $Z_\alpha$ is standard positive $\alpha$-stable. Their theorem proves that $X_\alpha$ decreases strictly with $\alpha$, on the same sample path.

Our entropy perspective makes the monotonicity quantitative.

Set

$$
a_j=T_j^{-1},
\qquad
w_j(\alpha)=
\frac{a_j^{1/\alpha}}{\sum_\ell a_\ell^{1/\alpha}}.
$$

Direct differentiation gives

$$
\boxed{
\frac{d}{d\alpha}\log X_\alpha
=-H(w(\alpha)),
}
\tag{8}
$$

and

$$
\boxed{
\frac{d^2}{d\alpha^2}\log X_\alpha
=
-\frac{\operatorname{Var}_{w(\alpha)}(\log a_j)}
{\alpha^3}<0.
}
\tag{9}
$$

So their simultaneous coupling is **strictly log-concave in the stable parameter**, not merely decreasing.

Furthermore,

$$
\boxed{
\log\frac{X_\alpha}{X_\beta}
=
\int_\alpha^\beta H(w(\gamma))\,d\gamma,
\qquad \alpha<\beta.
}
\tag{10}
$$

The entropy itself increases with the parameter, giving

$$
(\beta-\alpha)H(w(\alpha))
\le
\log\frac{X_\alpha}{X_\beta}
\le
(\beta-\alpha)H(w(\beta)).
$$

The derivation is rigorous on compact subintervals of $(0,1)$: $T_j/j\to1$, and the differentiated series are dominated by summable powers of $j$ times powers of $\log j$.

This connects their comparison directly with our effective-support and discovery-rate language. The abstract entropy identity is classical; its application here is a useful strengthening of the particular stochastic theorem.

Their [diagonal Mittag–Leffler proof](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/ferreira-simon-diagonal/PROOF.md) also contains a broader ordering principle: its reciprocal quantile coupling makes $|\log R_\alpha|$ decrease pathwise, and consequently makes the symmetric variables $\log R_\alpha$ decrease in convex order. That could be useful in our structural monotonicity work, although it does not yet resolve a caching-policy inequality.
