# Spectral bounds for special hereditary set families

November 2026 working proof for special cases of Conjectures H and I of Ellis, Filmus and Friedgut. Both general conjectures remain open in this draft. The finite checker reconstructs the seven-point downset and the inertia counts.

## 1. Precise statements

Let $\mathcal D\subseteq 2^{[n]}$ be a downset, and let $G_{\mathcal D}$ be its Kneser graph: vertices are members of $\mathcal D$, with two vertices adjacent exactly when their corresponding sets are disjoint.

The empty set is included as a vertex with a loop.

Define

$$
s(\mathcal D)=\max_{i\in[n]}
|\{A\in\mathcal D:i\in A\}|.
$$

The now-proved Chvátal conjecture states that

$$
\alpha(G_{\mathcal D})=s(\mathcal D).
$$

The two proposed strengthenings are:

**Conjecture H — Weighted Hoffman tightness.** There exists a real symmetric matrix $M$, supported on disjoint pairs, satisfying $M\mathbf1=\mathbf1$, for which

$$
\boxed{
\frac{-\lambda_{\min}(M)}
{1-\lambda_{\min}(M)}
|\mathcal D|=s(\mathcal D).
}
$$

Equivalently, the Lovász theta number of the loopless graph obtained by deleting $\varnothing$ equals $s(\mathcal D)$.

**Conjecture I — Inertia tightness.** There exists a real symmetric matrix $M$, with $M_{A,B}=0$ whenever $A\cap B\ne\varnothing$, such that

$$
\boxed{
n_{\ge0}(M)=s(\mathcal D),
}
$$

where $n_{\ge0}$ counts nonnegative eigenvalues, including multiplicities.

The authors tested both conjectures on thousands of structured and random downsets, without finding a counterexample. Their existing spectral proof of Chvátal, although strong enough to establish projection-packing optimality, does not furnish either required matrix. 

## 2. An exact inertia theorem

There is a particularly useful matrix that gives Conjecture I for substantial classes of downsets.

Define the disjointness matrix

$$
K_{\mathcal D}(A,B)=
\begin{cases}
1,&A\cap B=\varnothing,\\
0,&A\cap B\ne\varnothing.
\end{cases}
$$

Let $e(\mathcal D)$ and $o(\mathcal D)$ denote the numbers of even- and odd-cardinality sets in $\mathcal D$.

**Theorem 1.** For every finite downset,

$$
\boxed{
\operatorname{Inertia}(K_{\mathcal D})
=(e(\mathcal D),o(\mathcal D),0).
}
$$

Here the entries count positive, negative, and zero eigenvalues, respectively.

**Proof.** Define the zeta matrix

$$
Z_{A,S}=\mathbf1_{\{S\subseteq A\}},
\qquad A,S\in\mathcal D,
$$

and the diagonal matrix

$$
J_{S,S}=(-1)^{|S|}.
$$

Because $\mathcal D$ is a downset,

$$
\begin{aligned}
(ZJZ^{\mathsf T})_{A,B}
&=\sum_{S\subseteq A\cap B}(-1)^{|S|}\\
&=\mathbf1_{\{A\cap B=\varnothing\}}.
\end{aligned}
$$

Consequently,

$$
\boxed{K_{\mathcal D}=ZJZ^{\mathsf T}.}
$$

Ordering sets by inclusion makes $Z$ triangular with diagonal entries one. It is therefore invertible. Sylvester's law of inertia proves the assertion. $\square$

Since both $K_{\mathcal D}$ and $-K_{\mathcal D}$ are admissible for Conjecture I, we obtain

$$
s(\mathcal D)\le
\min\{e(\mathcal D),o(\mathcal D)\}.
$$

Moreover, **Conjecture I is proved whenever**

$$
s(\mathcal D)=\min\{e(\mathcal D),o(\mathcal D)\}.
$$

This gives an explicit integer matrix certificate and does not require numerical eigenvalue optimization.

## 3. Both conjectures for complete rank downsets

Consider

$$
\mathcal D_{n,r}=\{A\subseteq[n]:|A|\le r\}.
$$

I can establish both spectral conjectures for every $n$ and $0\le r\le n$.

**Theorem 2.** For every complete rank downset,

$$
\boxed{
\vartheta(G_{\mathcal D_{n,r}}-\varnothing)
=s(\mathcal D_{n,r})
=\sum_{j=0}^{r-1}\binom{n-1}{j},
}
$$

and the optimal inertia bound has the same value.

### Proof of Conjecture I

Pascal's identity gives

$$
|\mathcal D_{n,r}|
=2s(\mathcal D_{n,r})+\binom{n-1}{r},
$$

with the convention that out-of-range binomial coefficients vanish.

The alternating binomial identity gives

$$
e(\mathcal D_{n,r})-o(\mathcal D_{n,r})
=(-1)^r\binom{n-1}{r}.
$$

It follows immediately that

$$
\min\{e(\mathcal D_{n,r}),o(\mathcal D_{n,r})\}
=s(\mathcal D_{n,r}).
$$

Theorem 1 supplies the optimal matrix.

### Proof of Conjecture H

Partition the nonempty subsets into cardinality levels.

For $k\le n/2$, the ordinary Kneser graph $KG(n,k)$ has

$$
\vartheta(KG(n,k))=\binom{n-1}{k-1}.
$$

This follows from the classical spectral ratio bound, with equality attained by a star.

Now pair any two levels $k$ and $n-k$ that are both present, for $k<n/2$. The complement pairs

$$
\{A,A^c\},\qquad |A|=k,
$$

partition these two levels into $\binom nk$ cliques. Consequently, their combined theta number is at most $\binom nk$, exactly the number of sets in a star across these two levels.

Any unpaired level necessarily lies below $n/2$, where its theta number is already the corresponding star size. The middle level, when $n$ is even, is handled by complementary matching. If $[n]$ occurs, its vertex is isolated after deleting $\varnothing$ and contributes one.

Finally, theta is subadditive under a partition of the vertex set, so

$$
\vartheta(G_{\mathcal D_{n,r}}-\varnothing)
\le\sum_{k=1}^r\binom{n-1}{k-1}
=s(\mathcal D_{n,r}).
$$

The reverse inequality follows from the star. $\square$

In particular, the authors' example

$$
\mathcal D=\{A\subseteq[7]:|A|\le3\}
$$

has

$$
\alpha=\vartheta=22,
\qquad
\alpha_f=22.75.
$$

Thus the failure of fractional-independence tightness at this example is compatible with exact Hoffman and inertia certificates. The fractional value $22.75$ is also reported in the original paper. 

## 4. A different method: both conjectures for every downset of rank at most two

The canonical disjointness matrix is not always optimal. For instance, take the downset consisting of the empty set, five singletons, and the five edges of a cycle $C_5$.

Here,

$$
|\mathcal D|=11,\qquad
s(\mathcal D)=3,\qquad
\min(e,o)=5.
$$

The preceding matrix only gives an inertia bound of five, whereas the conjecture requires three.

Nevertheless, both conjectures hold, for a different reason.

**Theorem 3.** If $\mathcal D$ contains no sets of cardinality greater than two, then both Conjectures H and I hold.

**Proof.** Regard the two-element members of $\mathcal D$ as the edges of a simple graph $F$. Let $\Delta$ be its maximum degree. Including isolated ground-set vertices, we have

$$
s(\mathcal D)=\Delta+1.
$$

By Vizing's edge-coloring theorem, the edges of $F$ admit a proper coloring using at most $\Delta+1$ colors.

Assign each singleton $\{v\}$ a color absent from the edges incident with $v$. Such a color exists because $\deg(v)\le\Delta$.

Each resulting color class is a collection of pairwise disjoint subsets:

- Distinct two-element sets in a class are disjoint by proper edge coloring.
- A singleton is disjoint from every edge of its assigned color.
- Distinct singletons are disjoint.

Put $\varnothing$ into any class. We have partitioned $\mathcal D$ into $\Delta+1=s(\mathcal D)$ cliques of its Kneser graph.

This immediately proves the Hoffman claim by the theta clique-cover bound.

For inertia, on each clique of size $m$, use the matrix $J_m-I_m$, and make the full matrix block diagonal across cliques. Its eigenvalues are

$$
m-1,\quad
\underbrace{-1,\ldots,-1}_{m-1}.
$$

Thus there is exactly one nonnegative eigenvalue per clique, giving exactly $s(\mathcal D)$ nonnegative eigenvalues. Every nonzero off-diagonal entry corresponds to a disjoint pair, so this is an admissible inertia matrix. $\square$

For the $C_5$ example, this produces an explicit $11\times11$ matrix with spectrum

$$
\boxed{
3,3,2,\underbrace{-1,\ldots,-1}_{8}.
}
$$

I independently constructed this matrix and checked its eigenvalues numerically. It certifies the optimal inertia bound of three, improving substantially on the canonical disjointness matrix.

## 5. A useful reduction of Conjecture I

The most promising general structural reduction comes from splitting a downset according to a coordinate.

Fix $i$, and write

$$
\begin{aligned}
\mathcal E&=\{A\in\mathcal D:i\notin A\},\\
\mathcal S&=\{A\setminus\{i\}:A\in\mathcal D,\ i\in A\}.
\end{aligned}
$$

Then $\mathcal S\subseteq\mathcal E$ and $|\mathcal S|=s_i$, the size of the $i$\-th star.

Every admissible inertia matrix has block form

$$
M=
\begin{pmatrix}
A&B\\
B^{\mathsf T}&0
\end{pmatrix},
$$

where the lower-right block is zero because every two sets containing $i$ intersect.

**Theorem 4 — Hyperbolic reduction.** If $B$ has full column rank $s_i$, then

$$
\boxed{
\operatorname{Inertia}(M)
=(s_i,s_i,0)+
\operatorname{Inertia}
\left(A\big|_{\ker B^{\mathsf T}}\right).
}
$$

This follows by a congruence transformation that splits off $s_i$ nonsingular hyperbolic planes.

Therefore, choosing $i$ with $s_i=s(\mathcal D)$, Conjecture I reduces to finding admissible blocks $A,B$ such that

$$
\boxed{
A\big|_{\ker B^{\mathsf T}}\prec0.
}
$$

This is a precise matrix-completion problem.

It is especially attractive computationally: **once $B$ is fixed, the remaining task is a convex semidefinite feasibility problem in the entries of $A$.**

A natural first choice is

$$
B_{X,Y}=\mathbf1_{\{X\cap Y=\varnothing\}},
\qquad X\in\mathcal E,\ Y\in\mathcal S.
$$

This $B$ automatically has full column rank, because its $\mathcal S\times\mathcal S$ submatrix is an invertible disjointness matrix by Theorem 1.

The remaining challenge is whether this canonical $B$, or some explicitly parametrized modification of it, always admits a negative-definite completion. The general assertion has not been proved here.

## 6. A genuinely harder test case

The preceding results solve the conjectures for several infinite classes, but leave the central difficulty untouched.

We can construct a small, explicit downset where neither the canonical inertia matrix nor a clique-cover argument is sufficient.

Take all subsets of $[7]$ of cardinality at most three, except the three triples

$$
\{1,2,3\},\qquad
\{4,5,6\},\qquad
\{1,2,7\}.
$$

Call the resulting downset $\mathcal D_*$.

Total sets **61**

Largest star **21**

Canonical inertia **22**

Indeed, each coordinate occurs in at least one deleted triple, and some occur in exactly one. Hence $s(\mathcal D_*)=21$.

Its parity counts are

$$
e(\mathcal D_*)=22,\qquad o(\mathcal D_*)=39.
$$

The canonical disjointness matrix therefore misses Conjecture I by exactly one.

For Conjecture H, assign fractional independence weights

$$
x_A=
\begin{cases}
1/4,&|A|=2,\\
1/2,&|A|=3,\\
0,&\text{otherwise}.
\end{cases}
$$

These weights satisfy every clique inequality because disjoint sets with sizes two and three occupy at most seven ground-set elements. Their objective value is

$$
21\cdot\frac14+32\cdot\frac12
=\frac{85}{4}=21.25.
$$

Consequently,

$$
\boxed{
\alpha_f(G_{\mathcal D_*})\ge21.25
>21=s(\mathcal D_*).
}
$$

This establishes that the fractional clique relaxation is insufficient, while the unweighted disjointness inertia construction is also insufficient.

**This 61-vertex example is a useful next benchmark for both conjectures.** It is substantially more informative than retesting complete rank downsets.
