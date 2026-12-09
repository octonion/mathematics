# Anchored switches

## 1. Exact restricted-switch monotonicity

Let $X\in\Omega_n$, and select rows $i\ne j$ and columns $a\ne b$. Define

$$
D=(e_i-e_j)(e_a-e_b)^{\mathsf T}.
$$

The deformation $X+sD$ preserves every row and column sum.

Set

$$
F(s)=\operatorname{per}(X+sD).
$$

Because each permutation can use at most two of the four altered entries, $F$ is quadratic. More precisely,

$$
\boxed{
F(s)=F(0)+s\Phi_D(X)+2s^2 M_D(X),
}
\tag{1}
$$

where

$$
\Phi_D(X)=
\operatorname{per}X(i\mid a)
-\operatorname{per}X(i\mid b)
-\operatorname{per}X(j\mid a)
+\operatorname{per}X(j\mid b)
$$

and

$$
M_D(X)=\operatorname{per}X[\widehat{i,j}\mid\widehat{a,b}]\ge0.
$$

Consequently,

$$
F''(s)=4M_D(X)\ge0.
$$

### Theorem — adaptive four-cycle monotonicity

At every feasible matrix $X$, choose the orientation of an elementary switch according to the sign of $\Phi_D(X)$.

If $\Phi_D(X)>0$, move in the positive direction; if $\Phi_D(X)<0$, move in the negative direction. If $\Phi_D(X)=0$ and $M_D(X)>0$, either direction works.

Then the permanent is nondecreasing throughout that motion, and strictly increasing whenever the corresponding derivative is positive.

For example, when $\Phi_D(X)\ge0$,

$$
\frac{d}{ds}\operatorname{per}(X+sD)
=\Phi_D(X)+4sM_D(X)\ge0
\qquad(s\ge0)
$$

as long as the switch remains feasible.

This provides a precise analogue of our restricted Robin Hood rule:

**Do not average arbitrary coordinates. Choose a mass-transfer direction certified by the marginal permanents.**

Unlike radial monotonicity, this theorem applies in every dimension and at every doubly stochastic matrix. It does not, by itself, guarantee that a prescribed endpoint can be reached.

## 2. A stronger global theorem: anchored-coordinate monotonicity

There is a more substantial result. We can construct a full $(n-1)^2$\-parameter family on which not only the permanent, but **every sum of subpermanents is coordinatewise nondecreasing**.

This goes beyond the radial theorem and the single-switch convexity identity.

### Theorem — anchored positive-coefficient monotonicity

Fix a row $r$ and a column $c$. For each $i\ne r$, $j\ne c$, let $t_{ij}\ge0$, and define

$$
\boxed{
X(T)=J_n+
\sum_{\substack{i\ne r\\j\ne c}}
t_{ij}(e_i-e_r)(e_j-e_c)^{\mathsf T}.
}
\tag{4}
$$

Assume $X(T)$ is entrywise nonnegative. It is then automatically doubly stochastic.

For $1\le m\le n$, let

$$
\sigma_m(X)=
\sum_{\substack{|I|=m\\|S|=m}}
\operatorname{per}X[I,S].
$$

**Claim.** Every polynomial

$$
T\longmapsto \sigma_m(X(T))
$$

has nonnegative coefficients. Consequently, if $S\le T$ entrywise and both matrices are feasible, then

$$
\boxed{
\sigma_m(X(S))\le\sigma_m(X(T)),
\qquad 1\le m\le n.
}
\tag{5}
$$

For $m\ge2$, the inequality is strict whenever $S\ne T$.

In particular,

$$
\boxed{
\operatorname{per}X(S)
<
\operatorname{per}X(T)
}
$$

whenever $0\le S\le T$, $S\ne T$, and both matrices are feasible.

This is a global nonradial monotonicity order, not merely an infinitesimal condition.

### Proof

Write

$$
B(T)=X(T)-J_n
=\sum_{\ell}t_\ell u_\ell v_\ell^{\mathsf T},
$$

where

$$
u_\ell=e_i-e_r,\qquad v_\ell=e_j-e_c.
$$

The essential observation is a general signed-injection inequality.

Suppose $u_1,\ldots,u_k$ are zero-sum vectors, each nonnegative outside the same exceptional coordinate $r$. Define

$$
E(u_1,\ldots,u_k)=
\sum_{\substack{a_1,\ldots,a_k\\\text{distinct}}}
\prod_{\ell=1}^k u_\ell(a_\ell).
$$

Then

$$
\boxed{
E(u_1,\ldots,u_k)\le0
\qquad(k\ge2).
}
\tag{6}
$$

To prove this, separate the injections according to whether the exceptional coordinate $r$ is used.

Let $P\ge0$ be the sum over injections avoiding $r$. Every term of $P$ appears $k$ times, with the opposite sign, in the expansion obtained by assigning $r$ to one of the $k$ positions and using

$$
u_\ell(r)=-\sum_{a\ne r}u_\ell(a).
$$

There may also be additional negative terms from repeated indices in the expanded sum. Therefore

$$
E(u_1,\ldots,u_k)\le P-kP\le0.
$$

The same argument applies to the $v_\ell$, with exceptional column $c$.

Now expand the sum of $k\times k$ subpermanents of $B(T)$. Multilinearity gives

$$
\boxed{
\sigma_k(B(T))
=
\frac1{k!}
\sum_{\ell_1,\ldots,\ell_k}
\left(\prod_{s=1}^k t_{\ell_s}\right)
E(u_{\ell_1},\ldots,u_{\ell_k})
E(v_{\ell_1},\ldots,v_{\ell_k}).
}
\tag{7}
$$

For $k\ge2$, the two injection sums are nonpositive, so their product is nonnegative. For $k=1$, both sums vanish because all the vectors are centered.

Hence every coefficient of $\sigma_k(B(T))$ is nonnegative.

Finally, expanding the subpermanents of $J_n+B(T)$ gives

$$
\boxed{
\sigma_m(J_n+B(T))
=
\sum_{k=0}^m
\binom{n-k}{m-k}^{\!2}
\frac{(m-k)!}{n^{m-k}}
\sigma_k(B(T)).
}
\tag{8}
$$

Every multiplier is nonnegative, proving coefficientwise positivity and (5).

For strictness, the degree-two term is

$$
\frac{(m-2)!}{2n^{m-2}}
\binom{n-2}{m-2}^{\!2}
\|B(T)\|_F^2.
$$

It is strictly increasing under a nonzero coordinatewise increase of $T$, since $B(T)$ consists of nonnegative anchored switch parameters with the same sign pattern. This proves the theorem. $\square$

### A concrete two-parameter example

For $n=3$, take $r=c=3$ and allow two switch parameters $x,y\ge0$:

$$
X(x,y)=
\begin{pmatrix}
\frac13+x&\frac13&\frac13-x\\
\frac13&\frac13+y&\frac13-y\\
\frac13-x&\frac13-y&\frac13+x+y
\end{pmatrix},
\qquad 0\le x,y\le\frac13.
$$

Direct calculation gives

$$
\boxed{
\begin{aligned}
\operatorname{per}X(x,y)
={}&\frac29+\frac23(x^2+y^2)
+\frac13xy\\
&+2x^2y+2xy^2.
\end{aligned}
}
$$

All nonconstant coefficients are positive. We may increase $x$, increase $y$, or alternate between them in any manner, and the permanent cannot decrease.

The paths need not be radial. They can turn, follow coordinate directions, or move along nonlinear curves.

This is the precise sort of **restricted foliation phenomenon** that we were seeking.

## 3. A sharp quadratic lower bound on this cone

The proof yields an additional result.

**Corollary.** For every feasible $X(T)$ in (4),

$$
\boxed{
\operatorname{per}X(T)\ge
\frac{n!}{n^n}
+
\frac{(n-2)!}{2n^{n-2}}
\|X(T)-J_n\|_F^2.
}
\tag{9}
$$

For $n\ge3$, equality holds precisely when the positive entries of $T$ are confined to a single row or a single column, including $T=0$.

Indeed, the quadratic term in the permanent expansion is exactly

$$
\frac{(n-2)!}{2n^{n-2}}\|B(T)\|_F^2,
$$

and every higher-degree term is nonnegative.

If the positive support of $T$ contains two entries $t_{ij},t_{k\ell}>0$ with $i\ne k$ and $j\ne\ell$, the cubic expansion contains the strictly positive contribution

$$
\frac{2(n-3)!}{n^{n-3}}
\left(t_{ij}^2t_{k\ell}
+t_{ij}t_{k\ell}^2\right).
$$

Conversely, if $T$ is supported in one row or column, $B(T)$ is rank one with one factor supported on just two coordinates, and every homogeneous term of degree at least three vanishes.

Thus (9) is sharp, including its constant and equality classification.

## 4. Why this is promising

The anchored cone has dimension $(n-1)^2$, exactly the dimension of the Birkhoff polytope. Hence it is a **full-dimensional region**, not merely a low-dimensional family of symmetric or positive-semidefinite matrices.

Moreover, the result is stronger than ordinary monotonicity: all mixed partial derivatives of the polynomials $\sigma_m(X(T))$ are nonnegative for $T\ge0$. This is multivariate absolute monotonicity.

The comparison with our three techniques is revealing:

| Technique | Role here |
|--------|--------|
| Restricted averaging | Select compatible $2\times2$ mass transfers |
| Foliation | Replace a single radial parameter with an ordered multivariate sector |
| Flux calculus | Represent directional derivatives through permanental minors |
| MDS-style positivity | Use a common exceptional coordinate to force products of signed pivotal sums to be nonnegative |

Existing literature establishes radial monotonicity for several special families, including Hwang's block-structured cases. The more general boundary-classification problem remains open.  I have not established whether the anchored positive-coefficient theorem has appeared previously in another form.

## 5. The next conjecture I would investigate

The limitation is that not every doubly stochastic matrix belongs to an anchored cone after permuting rows and columns.

Our counterexamples to radial monotonicity necessarily fall outside all these anchored sectors.

The natural next step is a **piecewise anchored-foliation conjecture**:

> Determine which matrices can be connected to $J_n$ by a finite sequence of paths that are coordinatewise monotone within anchored sectors, allowing the distinguished row and column to change between stages.

There are two different questions here. A path constrained to the anchored sectors based at $J_n$ cannot reach every matrix. A more flexible version, with translated cones and permanental-minor certificates at each stage, might.

That distinction matters, because the latter would require a new accessibility theorem rather than following automatically from our coefficient-positivity argument.

**My assessment:** We now have a rigorous nonradial replacement on a full-dimensional sector, valid simultaneously for every subpermanent statistic, plus exact adaptive $2\times2$ monotonicity everywhere. The most interesting remaining problem is whether these local positivity regions can be joined into a substantially larger monotone geometry—potentially one that reaches matrices where the original Friedland–Minc radial path fails.
