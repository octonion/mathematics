# Unequal interpolation dimensions for vector sunflowers

This October working note develops the dimension-count suggestion in Bucić, He and Lee, [*Proof of the Erdős–Szemerédi sunflower conjecture*](https://arxiv.org/abs/2610.26686). The diagonal-tensor and set-family reductions are inputs from their paper. The entropy allocation, graphical detector, and finite checks below concern the refinement in the discussion. The parameter ranges in the examples have $k\ge3$ and all displayed low-space dimensions strictly between zero and the alphabet size.

Run `python3 verify.py` to check every rooted graph on one to four non-root vertices over a four-letter alphabet, and to reproduce the five numerical savings.

## 1. A general diagonal-tensor principle

Let $A$ be an alphabet of size $D$, let $\mathbb F$ be a field, and suppose

$$
q:A^k\longrightarrow\mathbb F
$$

has a decomposition

$$
\boxed{
q(a_0,\ldots,a_{k-1})
=
\sum_{i=1}^{m}\sum_{j=1}^{r_i}
u_{i,j}(a_i)
G_{i,j}(a_0,\ldots,\widehat{a_i},\ldots,a_{k-1}),
}
\tag{1}
$$

where $m=k-1$, and the functions $u_{i,j}$ span a space $U_i$ of dimension $r_i$.

For $n\ge1$, define the coordinatewise tensor power

$$
T_n(x_0,\ldots,x_{k-1})
=
\prod_{t=1}^n q(x_{0,t},\ldots,x_{k-1,t}).
$$

Suppose $V\subseteq A^n$ has the property that $T_n$ is nonzero on $V^k$ exactly when all $k$ inputs coincide.

The original paper effectively uses a common dimension for all the $U_i$. Instead, we can preserve their individual dimensions.

### Theorem A — Entropy-profile diagonal bound

Choose positive real numbers $p_1,\ldots,p_m$ satisfying

$$
\sum_{i=1}^m p_i=1,
\qquad
p_i\ge\frac{r_i}{D}.
$$

Then

$$
\boxed{
|V|\le
\left[
\max_{1\le i\le m}
e^{H(p_i)}r_i^{p_i}(D-r_i)^{1-p_i}
\right]^n,
}
\tag{2}
$$

where

$$
H(p)=-p\log p-(1-p)\log(1-p).
$$

Equivalently, with $q_i=r_i/D$,

$$
\boxed{
|V|\le
D^n\exp\left(
-n\min_i D_{\mathrm{KL}}
\bigl(\operatorname{Bern}(p_i)\|
\operatorname{Bern}(q_i)\bigr)
\right).
}
\tag{3}
$$

This immediately gives the criterion

$$
\boxed{\sum_{i=1}^m r_i<D}
\tag{4}
$$

for obtaining a strict exponential saving by this method.

Condition (4) is sufficient for the theorem; it is not a necessary condition for exponential bounds by other methods.

### Proof

Extend a basis of each $U_i$ to a basis of the full $D$\-dimensional function space $\mathbb F^A$.

Call the first $r_i$ basis functions *low* for variable $i$. Expanding (1) in these bases, every local tensor term has a low factor in at least one variable.

After taking $n$ tensor powers, every resulting term has an associated sequence of variable indices $i_1,\ldots,i_n$. Since the $p_i$ sum to one, some index $i$ occurs in at least $p_i n$ coordinates.

Therefore the term has, in variable $x_i$, a tensor-product factor with at least $p_i n$ low coordinates.

Let $W_i$ be the span of all such factors. Its dimension is bounded by

$$
\dim W_i\le
\sum_{\ell\ge p_i n}
\binom n\ell r_i^\ell(D-r_i)^{n-\ell}.
$$

A binomial Chernoff estimate, using $p_i\ge r_i/D$, gives

$$
\dim W_i
\le
\left[
e^{H(p_i)}
r_i^{p_i}(D-r_i)^{1-p_i}
\right]^n.
$$

The decomposition of $T_n$ now has all its single-variable factors in the common space

$$
W=W_1+\cdots+W_m.
$$

Applying the paper's diagonal-dimension argument (Lemma 3) yields

$$
|V|\le\dim W\le\sum_{i=1}^m\dim W_i.
$$

Initially this gives an additional factor $m$. But we can eliminate it.

Indeed, $V^t\subseteq A^{nt}$ also has the diagonal property, because $T_{nt}$ factors across its $t$ blocks. Hence

$$
|V|^t\le m C^{nt},
$$

where $C$ is the maximum in (2). Taking $t$\-th roots and letting $t\to\infty$ proves the theorem.

This last tensor-power argument is what turns an asymptotic dimension estimate into a bound valid for every $n$.

---

## 2. Application: improved bounds for vector sunflowers

In the paper's successive interpolation construction, the low-degree spaces have dimensions

$$
r_i=i,\qquad 1\le i\le k-1.
$$

This is explicit in Lemma 6. The authors note in their concluding remarks that retaining these different dimensions could improve their bound, but do not carry out that optimization.

Putting $m=k-1$, Theorem A therefore gives

$$
\boxed{
V_k(D,n)\le C_k(D)^n
}
\tag{5}
$$

with

$$
C_k(D)=D e^{-\Lambda_k(D)},
$$

where

$$
\boxed{
\Lambda_k(D)=
\max_{\substack{\sum_{i=1}^{m}p_i=1\\p_i\ge i/D}}
\min_{1\le i\le m}
D_{\rm KL}\left(
\operatorname{Bern}(p_i)\|
\operatorname{Bern}(i/D)
\right).
}
\tag{6}
$$

This is valid when $D\ge k(k-1)/2$.

In particular, it gives a strict saving $C_k(D)<D$ whenever

$$
\boxed{D>\frac{k(k-1)}2.}
\tag{7}
$$

The original paper obtains such a saving by choosing $D=16k^2$. At equality the entropy saving is zero.

### Exact optimization by an entropy-balancing rule

The optimization in (6) is especially simple.

For each $i$, set $q_i=i/D$, and define $p_i(\lambda)\ge q_i$ by

$$
D_{\rm KL}\bigl(
\operatorname{Bern}(p_i(\lambda))
\|
\operatorname{Bern}(q_i)
\bigr)=\lambda.
$$

When the dimension sum is strictly below $D$, the optimal $\lambda=\Lambda_k(D)$ is the unique positive solution of

$$
\boxed{
\sum_{i=1}^{k-1}p_i(\lambda)=1.
}
\tag{8}
$$

Indeed, binary relative entropy is strictly increasing in $p$ for $p>q_i$. Hence demanding an exponent saving of at least $\lambda$ forces $p_i\ge p_i(\lambda)$. The budget constraint is feasible precisely until the sum of those minimum allocations reaches one.

This is a useful general optimization principle: **equalize the relative-entropy costs, rather than the numbers of low-degree coordinates.**

### Asymptotic improvement

For fixed $k$ and $D\to\infty$, expansion of (6) gives

$$
\boxed{
C_k(D)=
\left[
e^{H(1/(k-1))}
((k-1)!)^{1/(k-1)^2}
+o(1)
\right]
D^{1-1/(k-1)}.
}
\tag{9}
$$

For example, at $k=3$,

$$
\boxed{
V_3(D,n)\le
\left[(2^{5/4}+o(1))\sqrt D\right]^n.
}
$$

The leading constant is $2^{5/4}\approx2.3784$, compared with the constant $6$ supplied by Theorem 2 of the paper.

Thus the exponent of $D$ remains unchanged, but its leading constant improves.

## 3. Consequence for the Erdős–Szemerédi bound

We can insert (5) into Proposition 8 of the paper. Since

$$
\rho=\frac{C_k(D)}D=e^{-\Lambda_k(D)},
$$

the resulting set-family estimate is

$$
\boxed{
|\mathcal F|
\le
(1+e^{\Lambda_k(D)})
\left(
1+e^{-\Lambda_k(D)/(D-1)}
\right)^N.
}
\tag{10}
$$

The exponential base is $2-\delta$, where

$$
\delta=1-e^{-\Lambda_k(D)/(D-1)}.
$$

Here are numerical examples obtained by solving the one-dimensional balancing equation (8).

| $k$ | Alphabet $D$ | Improved $\delta$ | Paper's $\delta=1/(16k^3)$ |
|--------|--------|--------|--------|
| 3 | 11 | 0.03802 | 0.002315 |
| 4 | 25 | 0.01123 | 0.000977 |
| 5 | 44 | 0.004809 | 0.000500 |
| 6 | 67 | 0.002499 | 0.000289 |
| 8 | 128 | 0.000931 | 0.000122 |

These choices give approximately a 7–16-fold improvement in the stated exponential saving for the displayed values of $k$.

For $k=3$, this still does not improve the best-known set-family bound of Naslund–Sawin. For $k\ge4$, however, it sharpens the new paper's explicit estimate.

The table evaluates the refinement of the interpolation construction in the cited version of the paper. Priority for these refinements has not been established.

---

## 4. A new application: graph-constrained sunflower patterns

There is also a natural extension of the interpolation argument beyond ordinary sunflowers.

Let $G$ be a graph on vertices $\{1,\ldots,m\}$, where $m=k-1$. Call a tuple $(a_0,a_1,\ldots,a_m)$ *rooted $G$\-rainbow* if

$$
a_i\ne a_0\quad(1\le i\le m),
$$

and

$$
a_i\ne a_j\qquad\text{whenever }ij\in E(G).
$$

For complete $G$, this is exactly the ordinary rainbow condition.

We seek a local detector supported precisely on monochromatic tuples and rooted $G$\-rainbow tuples.

### Theorem B — Graphical interpolation

Embed the alphabet as distinct elements of the field (or pass to an extension field of sufficient size). There exists such a detector with a decomposition of the form (1), where

$$
\boxed{
r_i=1+|\{j<i:ij\in E(G)\}|.
}
$$

Consequently,

$$
\boxed{
\sum_{i=1}^{m}r_i=m+|E(G)|.
}
$$

**Proof.** Follow the paper's successive interpolation argument, but at step $h$ interpolate only at $a_0$ and the earlier neighbors of $h$.

For a valid prefix, put

$$
P_h(t)=
\prod_{\substack{j<h\\jh\in E(G)}}
\frac{t-a_j}{a_0-a_j}.
$$

This polynomial has degree equal to the number of earlier neighbors of $h$. It equals one at $a_0$ and zero at each earlier neighboring value.

Writing

$$
R_h=R_{h-1}\bigl(
\mathbf1_{a_h=a_0}-P_h(a_h)
\bigr),
\qquad R_0=1,
$$

and setting the interpolation contribution to zero on invalid prefixes, we see inductively that $R_h$ is nonzero exactly on rooted $G$\-rainbow prefixes.

Thus

$$
q=\mathbf1_{a_0=\cdots=a_m}-R_m
$$

has the required support. The extracted term at stage $h$ has degree at most the number of earlier neighbors, giving the claimed dimensions. $\square$

Combining this with Theorem A yields:

**Corollary.** If

$$
D>m+|E(G)|,
$$

then there exists $C_G(D)<D$ such that every $V\subseteq[D]^n$ containing no nonconstant coordinatewise monochromatic-or-rooted-$G$\-rainbow tuple satisfies

$$
|V|\le C_G(D)^n.
$$

For example, a path on the three non-root vertices of a four-variable pattern has local dimensions $(1,2,2)$. Thus the method already gives an exponential saving when $D\ge6$.

There is a qualification: when $G$ is not complete, allowed tuples may have globally repeated vectors. The corollary therefore excludes *nonconstant* allowed tuples, not merely tuples of $k$ pairwise distinct vectors. The distinction is necessary.

This gives a general family of algebraically detectable equality patterns, with complexity governed by the graph's number of edges.

## 5. An optimality result for three-variable detectors

We can also establish a limitation of the original construction.

### Proposition — Minimum local dimension for $k=3$

Let $D\ge3$, and let $q:A^3\to\mathbb F$ be nonzero exactly on monochromatic or rainbow triples.

Suppose $q$ admits a decomposition involving single-variable spaces $U_1,U_2$, as in (1). Then

$$
\boxed{\dim U_1+\dim U_2\ge3.}
$$

**Proof.** Choose distinct $a,b,c\in A$. Fix the first argument to be $a$, and consider the matrix

$$
M_{uv}=q(a,u,v).
$$

Its submatrix indexed by rows and columns $a,b,c$ has the form

$$
\begin{pmatrix}
q(a,a,a)&0&0\\
0&0&q(a,b,c)\\
0&q(a,c,b)&0
\end{pmatrix}.
$$

Its determinant is nonzero by the prescribed support of $q$, so

$$
\operatorname{rank}M\ge3.
$$

On the other hand, fixing the first argument in (1) expresses $M$ as a sum of at most $\dim U_1+\dim U_2$ rank-one matrices. The claimed inequality follows. $\square$

Since the interpolation construction has dimensions $(1,2)$, **its total local dimension is optimal for $k=3$**.

This helps explain why reducing the alphabet-size dependence further will require something beyond simply finding smaller local spaces for the same three-variable detector.

It does not rule out more sophisticated, globally coupled polynomial certificates.

## 6. A fully inhomogeneous version

The argument behind Theorem A also works when different coordinates have different alphabets and different local detectors.

Suppose coordinate $t$ has alphabet size $D_t$, and its detector has local space dimensions $r_{i,t}$. For any $p_i\ge0$ with $\sum_i p_i=1$, the same proof gives

$$
\boxed{
|V|\le
\max_i\inf_{z\ge1}
\left[
z^{-np_i}
\prod_{t=1}^n
(D_t-r_{i,t}+zr_{i,t})
\right],
}
\tag{11}
$$

provided the product of local detectors is diagonal on $V$.

The proof is the same dimension count, now using the generating polynomial

$$
\prod_{t=1}^n
(D_t-r_{i,t}+zr_{i,t})
$$

for the number of low factors. Tensor-power amplification again removes the finite prefactor.

This is perhaps the cleanest reusable form of the theorem: **it applies to arbitrary finite alphabets, heterogeneous coordinate relations, and any collection of local detectors admitting controlled single-variable decompositions.**
