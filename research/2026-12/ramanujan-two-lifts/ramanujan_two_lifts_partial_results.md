# Constructive Ramanujan signings for regular line graphs and claw-free cubic graphs

**Proof notes — 5 December 2026**

## Status and exact scope

The unrestricted target is:

> For every finite connected simple nonbipartite \(d\)-regular Ramanujan graph \(G\), with \(d\ge3\), there is a connected nonbipartite Ramanujan two-lift of \(G\).

**These notes do not prove this unrestricted assertion.** They give complete constructive proofs for the following classes, with no Ramanujan assumption needed for the signing bounds themselves.

| Class of base graph | Bound on the signed adjacency norm |
|---|---:|
| Every finite simple regular line graph \(L(H)\), with \(H\) simple and degree \(d\ge3\) | \(2\sqrt{d-1}\) |
| Every finite simple claw-free cubic graph | \(L=(3+\sqrt5+\sqrt{38-2\sqrt5})/4<2\sqrt2\) |
| Every finite simple cubic graph with a triangle factor | \(1+\sqrt3<2\sqrt2\) |

For a connected nonbipartite Ramanujan base in any of these classes, the signing gives precisely the requested kind of two-lift. The two parts below are self-contained and number their statements independently. The proofs have been independently checked for the stated hypotheses and all exceptional cases. Their novelty relative to the literature has not been established.

The assumption \(d\ge3\) is necessary for the proposed universal strengthening. A connected nonbipartite 2-regular graph is an odd cycle \(C_m\). Its only connected two-lift is \(C_{2m}\), which is bipartite.

## Why the signing bound gives the required lift

An edge signing \(s:E(G)\to\{+1,-1\}\) determines a signed adjacency matrix \(A_s=A_+-A_-\) and a two-lift with adjacency matrix

\[
\widetilde A=\begin{pmatrix}A_+&A_-\\A_-&A_+\end{pmatrix}.
\]

The symmetric and antisymmetric fiber subspaces identify its spectrum, with multiplicities, as

\[
\operatorname{Spec}(\widetilde A)=\operatorname{Spec}(A_G)\sqcup\operatorname{Spec}(A_s).
\]

If \(G\) is connected and nonbipartite, \(d\) is simple in its spectrum and \(-d\) is absent. For \(d\ge3\),

\[
2\sqrt{d-1}<d.
\]

Thus a signing satisfying \(\|A_s\|\le2\sqrt{d-1}\) adds neither \(d\) nor \(-d\). The lift is connected and nonbipartite, and it is Ramanujan when the base is Ramanujan. Conversely, a connected nonbipartite Ramanujan two-lift has this signed spectral bound: all new eigenvalues are nontrivial.

For source context, the two-lift identity and the one-sided interlacing theorem are discussed in Marcus, Spielman and Srivastava, [*Interlacing Families I*](https://arxiv.org/html/1304.4132v2). Xu's September 2026 paper [*A 3-regular counterexample to the Bilu–Linial signing conjecture*](https://arxiv.org/html/2609.15591v4) explicitly distinguishes its non-Ramanujan counterexample from the still-open Ramanujan-base assertion. The arguments below establish the displayed subclasses, not a resolution of that remaining assertion.

## Part I. Claw-free cubic graphs and triangle factors

### Scope and notation

This note proves a two-sided signing theorem for every finite simple claw-free cubic graph. It also proves a sharper bound when the graph has a triangle factor. These are complete results for the stated classes; they do not establish the corresponding assertion for arbitrary nonbipartite Ramanujan graphs. No claim of novelty relative to the existing signing literature is made here.

A signing of a finite simple graph \(G=(V,E)\) is a function \(s:E\to\{+1,-1\}\). Its signed adjacency matrix \(A_s\) has entry \(s(uv)\) when \(uv\in E\), and zero otherwise. All matrices and vectors below are real. Since \(A_s\) is symmetric, \(\|A_s\|\) denotes both its operator norm and the largest absolute value of one of its eigenvalues.

A graph is cubic if every vertex has degree three. It is claw-free if it has no induced copy of \(K_{1,3}\). A triangle factor is a partition of its vertex set into triangles; the triangles need not be connected components.

Write

\[
\phi=\frac{1+\sqrt5}{2},
\qquad
L=\frac{1+\phi+\sqrt{(\phi-1)^2+8}}2
=\frac{3+\sqrt5+\sqrt{38-2\sqrt5}}4.
\]

Numerically,

\[
L=2.756598253860067\ldots<2\sqrt2.
\]

### 1. Main signing theorem

**Theorem 1.** Every finite simple claw-free cubic graph \(G\) admits an explicitly constructible signing \(s\) such that

\[
\boxed{\|A_s\|\le L<2\sqrt2.}
\]

The construction and proof do not assume that the unsigned graph is Ramanujan.

#### 1.1. Decomposition into triangles and diamonds

We first give the structural argument needed by the construction. A diamond means the graph \(K_4-e\). Its two vertices of internal degree three will be called its central vertices, and its two vertices of internal degree two its exposed vertices.

**Lemma 2.** Every connected simple claw-free cubic graph is either \(K_4\), or has a vertex partition into induced triangles and induced diamonds. Each triangle has exactly one external edge at each of its three vertices. Each diamond has exactly one external edge at each of its two exposed vertices and no external edge at either central vertex. Consequently the external edges form a matching on the exposed vertices of the blocks.

**Proof.** Every vertex belongs to a triangle. Indeed, if no two of its three neighbors were adjacent, that vertex and its neighbors would induce a claw.

Two distinct triangles that meet must share an edge: if they met only at one vertex, that vertex would have at least four neighbors. Suppose two triangles share the edge \(uv\), and let their third vertices be \(p,q\). The vertices \(u,v\) already have all three neighbors inside \(\{u,v,p,q\}\). If \(p,q\) are adjacent, these four vertices induce \(K_4\), and cubicity makes this an entire connected component. Otherwise they induce a diamond.

No triangle outside this diamond can meet it. The central vertices \(u,v\) have no external neighbors. An additional triangle through an exposed vertex, say \(p\), would have to use its unique external neighbor together with \(u\) or \(v\), but neither central vertex can be adjacent to that external neighbor. Thus all diamonds obtained from overlapping triangles are disjoint and meet no other triangle. The remaining triangles are disjoint and cover all remaining vertices.

The assertions about external degrees now follow directly from cubicity. \(\square\)

Contract the blocks in Lemma 2 to a multigraph \(H\). It is loopless: an external edge inside one triangle would duplicate an existing edge in the simple graph, while an edge joining the two exposed vertices of one diamond would make that component \(K_4\), a case already excluded. Parallel edges between different blocks are allowed. Triangle vertices of \(H\) have degree three, and diamond vertices have degree two, with multiplicities counted.

#### 1.2. A terminating cut algorithm

Color the vertices of \(H\) with signs \(\eta_v\in\{+1,-1\}\). Starting from any coloring, repeatedly flip a vertex whenever that flip strictly increases the number of edges whose endpoints have different colors.

If a vertex has degree \(k\) and \(r\) incident edges to vertices of its own color, flipping it increases the cut size by

\[
r-(k-r)=2r-k.
\]

This remains true in a loopless multigraph, counting edge multiplicities. Every permitted flip increases an integer between zero and \(|E(H)|\) by at least one. Therefore the algorithm terminates after at most \(|E(H)|\) improving flips. At termination, every triangle vertex, which has degree three, has at most one same-color incident edge. No stronger property of the cut is required.

With a queue of vertices eligible for a flip, bounded degree makes this a linear-time procedure in the size of \(H\). A global maximum cut is unnecessary.

#### 1.3. The signing

Let

\[
a=\phi^{-1}=\frac{\sqrt5-1}{2},
\qquad b=\phi.
\]

Thus \(ab=1\), \(b=1+a\), and \(0<a<1<b<2\).

For every triangle block of color \(\eta\), give all three internal edges sign \(\eta\). Its internal signed adjacency matrix is therefore \(\eta C_3\), where \(C_3\) is the adjacency matrix of \(K_3\).

For every diamond, order the vertices as its central vertices \(u,v\), followed by its exposed vertices \(p,q\), and use the fixed internal signing

\[
D=
\begin{pmatrix}
0&1&1&1\\
1&0&1&-1\\
1&1&0&0\\
1&-1&0&0
\end{pmatrix}
=
\begin{pmatrix}
C_2&H_2\\
H_2^{\mathsf T}&0
\end{pmatrix},
\]

where

\[
C_2=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
H_2=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
\]

The color assigned to a diamond is used for the external-edge estimates; its internal matrix is always \(D\). The identities

\[
\|C_2\|=1,
\qquad H_2H_2^{\mathsf T}=2I,
\qquad \|H_2\|=\sqrt2
\]

will be useful.

Give every external edge sign \(+1\). The proof in fact allows arbitrary external signs, a fact used when establishing the lower spectral bound.

#### 1.4. Upper spectral bound

For an external edge with sign \(s\), joining blocks of the same color, use

\[
2sxy\le x^2+y^2.
\]

For an external edge joining a positive block to a negative block, use

\[
2s x_+x_-\le a x_+^2+b x_-^2.
\]

The second inequality follows from \(ab=1\): its difference is the square \((\sqrt a\,x_+-s\sqrt b\,x_-)^2\). Both inequalities hold for either value of \(s\).

Apply these inequalities to all external edges in the quadratic form of \(A_s\). Each external edge is replaced by a diagonal penalty at its two endpoints. Because the external edges are a matching, every exposed vertex receives only one penalty. We now bound the resulting local forms.

**Positive triangles.** At most one incident external edge joins a same-color block. After relabeling, the diagonal penalty is therefore bounded entrywise by \(\operatorname{diag}(1,a,a)\). This also covers the case of no same-color external edge, when the penalty is \(aI\).

The matrix

\[
C_3+\operatorname{diag}(1,a,a)
=
\begin{pmatrix}
1&1&1\\
1&a&1\\
1&1&a
\end{pmatrix}
\]

has eigenvalue \(a-1\) on the antisymmetric vector \((0,1,-1)\). On the orthogonal two-dimensional subspace, in the orthonormal basis \((1,0,0),(0,1,1)/\sqrt2\), it is

\[
M=
\begin{pmatrix}
1&\sqrt2\\
\sqrt2&1+a
\end{pmatrix}
=
\begin{pmatrix}
1&\sqrt2\\
\sqrt2&b
\end{pmatrix}.
\]

The largest eigenvalue of \(M\) is precisely \(L\), and \(a-1<L\). Hence every positive triangle contributes at most \(L\) times its squared Euclidean norm.

**Negative triangles.** Their internal matrix is \(-C_3\), whose largest eigenvalue is \(1\). Every penalty is at most \(b\), so their local form is bounded by \((1+b)I\). Since \(b<2\),

\[
\sqrt{(b-1)^2+8}>1+b,
\]

and therefore \(1+b<L\).

**Diamonds.** Only the exposed vertices receive penalties, each at most \(b\). Let \(x\) denote the two central coordinates and \(y\) the two exposed coordinates. The local form is bounded by

\[
x^{\mathsf T}C_2x+2x^{\mathsf T}H_2y+b\|y\|^2
\le
\|x\|^2+2\sqrt2\,\|x\|\|y\|+b\|y\|^2
\le L(\|x\|^2+\|y\|^2),
\]

where the last inequality again uses the largest eigenvalue of \(M\).

Summing the block inequalities gives

\[
z^{\mathsf T}A_sz\le L\|z\|^2
\]

for every real vector \(z\), or equivalently \(A_s\preceq LI\).

#### 1.5. Lower spectral bound

Apply the same argument to \(-A_s\), reversing every color in \(H\). The cut and its local optimality are unchanged. Each triangle matrix becomes the sign prescribed by its reversed color. The external signs are reversed, but the external-edge inequalities were proved for either sign. Each diamond matrix becomes \(-D\); the diamond estimate still applies because \(-C_2\) has norm \(1\) and \(-H_2\) has norm \(\sqrt2\).

Consequently \(-A_s\preceq LI\), and hence

\[
-LI\preceq A_s\preceq LI.
\]

This establishes \(\|A_s\|\le L\) for components other than \(K_4\).

For \(K_4\), give exactly one edge negative sign. The signed matrix has eigenvalues \(1,-1,\sqrt5,-\sqrt5\), so its norm is \(\sqrt5<L\). To see this directly, the difference vectors on the negatively joined pair and on the remaining pair have eigenvalues \(1,-1\); the complementary two-dimensional quotient is \(\begin{pmatrix}-1&2\\2&1\end{pmatrix}\), with eigenvalues \(\pm\sqrt5\). Disconnected graphs are handled component by component. This proves the norm assertion in Theorem 1.

#### 1.6. Exact comparison with the Ramanujan threshold

For completeness, the strict inequality \(L<2\sqrt2\) can be verified without decimal approximations. We have \(b=\phi<5/3\), so replacing \(b\) by \(5/3\) in \(M\) can only increase its largest eigenvalue. Put \(r=2\sqrt2\). Then

\[
(r-1)\left(r-\frac53\right)-2
=\frac{23-16\sqrt2}{3}>0,
\]

because \(23^2> (16\sqrt2)^2\). Both diagonal entries of \(rI-\begin{pmatrix}1&\sqrt2\\\sqrt2&5/3\end{pmatrix}\) are positive. Its determinant is positive by the displayed inequality, so this matrix is positive definite. Thus its largest eigenvalue, and hence \(L\), is strictly below \(r\). Theorem 1 is proved. \(\square\)

**Remark on the constant.** The golden-ratio choice is optimized within this particular block estimate. For a general \(0<a<1\), with \(b=a^{-1}\), the positive-triangle bound increases with \(a\), while the diamond bound decreases with \(a\). Their controlling matrices have the same largest eigenvalue when \(1+a=a^{-1}\), which gives the chosen value. This does not assert that \(L\) is the best possible signing bound for claw-free cubic graphs.

### 2. Sharper bound for a triangle factor

**Theorem 3.** Every finite simple cubic graph with a triangle factor has an explicitly constructible signing \(s\) satisfying

\[
\boxed{\|A_s\|\le1+\sqrt3<2\sqrt2.}
\]

**Proof.** Contract the specified triangles. The quotient is a loopless cubic multigraph, and the remaining edges of the original graph form a perfect matching. Use the same locally maximal cut and the same triangle signing as above. There are no diamond blocks.

In the quadratic-form proof take

\[
a=\frac1{\sqrt3},\qquad b=\sqrt3.
\]

The positive-triangle matrix \(C_3+\operatorname{diag}(1,a,a)\) has eigenvalues

\[
1+\sqrt3,\qquad 1-\frac2{\sqrt3},\qquad \frac1{\sqrt3}-1.
\]

Indeed, its two-dimensional quotient is \(\begin{pmatrix}1&\sqrt2\\\sqrt2&1+a\end{pmatrix}\), whose eigenvalues are \((2+a\pm\sqrt{a^2+8})/2\); here \(\sqrt{a^2+8}=5/\sqrt3\). A negative triangle is bounded by \((1+b)I=(1+\sqrt3)I\). Reversing the signing and all colors gives the lower bound exactly as before.

Finally, \((1+\sqrt3)^2=4+2\sqrt3<8\), establishing the strict comparison with \(2\sqrt2\). \(\square\)

### 3. Consequence for connected nonbipartite two-lifts

**Corollary 4.** Every connected claw-free cubic Ramanujan graph has a connected nonbipartite Ramanujan two-lift. Its new eigenvalues have absolute value at most \(L\). If the base has a triangle factor, the stronger bound \(1+\sqrt3\) is available.

**Proof.** For a signing \(s\), let \(A_+\) and \(A_-\) be the adjacency matrices of its positive and negative edge sets. The associated two-lift has adjacency matrix

\[
\begin{pmatrix}A_+&A_-\\A_-&A_+\end{pmatrix}.
\]

On vectors of the form \((x,x)\) it acts as \(A_G=A_++A_-\), and on vectors of the form \((x,-x)\) it acts as \(A_s=A_+-A_-\). Its spectrum is therefore the multiset union of the base spectrum and the signed spectrum.

The old eigenvalues satisfy the Ramanujan bounds by hypothesis, and Theorem 1 bounds every new eigenvalue strictly inside \([-2\sqrt2,2\sqrt2]\). The eigenvalue \(3\) is simple in the connected base, and \(A_s\) has no eigenvalue \(3\), so the lift is connected. The base contains triangles, hence is nonbipartite and has no eigenvalue \(-3\); the signing has no eigenvalue \(-3\) either. Thus the connected cubic lift is nonbipartite. \(\square\)

### 4. Boundary of the result: the universal assertion is not proved

The general target is the following assertion: for every finite connected nonbipartite \(d\)-regular Ramanujan graph \(G\), with \(d\ge3\), there is a signing \(s\) such that

\[
\|A_s\|\le2\sqrt{d-1}.
\]

Such a signing gives a connected nonbipartite Ramanujan two-lift, since \(2\sqrt{d-1}<d\). The results proved in this note establish that assertion for the specified cubic subclasses. They do not establish it for an arbitrary Ramanujan base, even in degree three.

The claw-free hypothesis supplies a concrete structural resource: a partition into small blocks whose external edges are a matching. This lets each external quadratic term be assigned to its endpoints exactly once. The cut controls the number of larger penalties received by a positive triangle, while the internal diamond signing supplies an orthogonal \(2\times2\) coupling. Neither of these facts follows from the unsigned Ramanujan inequalities alone.

For example, the Petersen graph is a connected nonbipartite cubic Ramanujan graph with no triangles, so it has induced claws and is outside this decomposition. Its spectrum is \(3,1^{(5)},(-2)^{(4)}\). One direct verification views it as the graph on two-element subsets of a five-element set, with disjointness as adjacency: adjacent vertices have no common neighbor and distinct nonadjacent vertices have one, giving \(A^2=2I-A+J\); the displayed spectrum follows on the constant vector and its orthogonal complement. This example identifies a genuine gap in the scope of the structural proof. It is not a counterexample to the desired signing assertion.

The class is also not automatically preserved by the constructed lift. In particular, a triangle with negative sign product lifts to a six-cycle. The local triangle-and-diamond decomposition can therefore disappear after one step. The corollary proves a two-lift for the stated base; iterating it indefinitely requires an additional argument that the new base satisfies a suitable signing theorem.

The constants in Theorems 1 and 3 are strict spectral bounds for every graph in their stated classes. They are not estimates for arbitrary graphs with a vanishing or unspecified error term. To turn this work into a proof of the universal assertion, one would need a new principle handling vertices outside the triangle-and-diamond decomposition, or a different global signing argument that uses the Ramanujan hypothesis. No such principle is proved in this note.


## Part II. All regular line graphs

### Scope and status

The theorem below is proved here for finite simple graphs. A line graph means the line graph of a finite **simple** graph. The proof uses classical quadratic-character conference matrices and Nagura's prime-interval theorem, together with elementary quadratic-form estimates. The novelty of the resulting combined theorem has **not** been established by a comprehensive literature review. This theorem does not settle the signing problem for arbitrary regular Ramanujan graphs.

**Theorem.** Let \(G=L(H)\) be a finite simple \(d\)-regular line graph, where \(d\ge 3\). Then there is an edge signing \(s\) of \(G\) such that
\[
\|A_s(G)\|\le 2\sqrt{d-1}.
\]
Consequently, if \(G\) is connected, nonbipartite, and Ramanujan, it has a connected nonbipartite Ramanujan two-lift.

We prove the signing statement without assuming that the unsigned line graph is Ramanujan.

### 1. Complete-graph signings from conference matrices

**Lemma 1.** For every integer \(k\ge4\), the complete graph \(K_k\) has a signing \(C_k\) satisfying
\[
\|C_k\|\le\sqrt{2k-3}.
\]
We may also use the following smaller bounds in low orders:
\[
c_1=0,\qquad c_2=1,\qquad c_3=2,
\qquad c_4,c_5,c_6\le\sqrt5,\qquad c_7\le3,
\]
where \(c_k\) denotes an available upper bound on the norm of a signed adjacency matrix of \(K_k\).

**Proof.** We first recall and prove the conference-matrix construction. Let \(q\) be an odd prime power with \(q\equiv1\pmod4\), let \(\mathbb F_q\) be the field of order \(q\), and let \(\chi\) be its quadratic character, extended by \(\chi(0)=0\). Define
\[
Q_{xy}=\chi(x-y),\qquad x,y\in\mathbb F_q.
\]
Because \(\chi(-1)=1\), the matrix \(Q\) is real symmetric. Its diagonal is zero, its off-diagonal entries are signs, and \(Q\mathbf1=0\). The quadratic-character identity
\[
\sum_{z\in\mathbb F_q}\chi(x-z)\chi(y-z)
=\begin{cases}q-1,&x=y,\\-1,&x\ne y\end{cases}
\]
gives \(Q^2=qI-J\).

For completeness, the nontrivial character identity reduces, by an affine change of variable, to \(\sum_t\chi(t(t-1))=-1\). The number of pairs \((t,y)\) satisfying \(y^2=t(t-1)\) is \(q+\sum_t\chi(t(t-1))\). The invertible change of variables
\[
a=2t-1-2y,\qquad b=2t-1+2y
\]
identifies these pairs with solutions of \(ab=1\), of which there are \(q-1\). This proves the identity.

Thus the bordered matrix
\[
C=\begin{pmatrix}0&\mathbf1^{\mathsf T}\\\mathbf1&Q\end{pmatrix}
\]
is a real symmetric conference matrix of order \(q+1\), with
\[
C^2=qI,\qquad \|C\|=\sqrt q.
\]
Every principal \(k\times k\) submatrix, when \(k\le q+1\), is a signing of \(K_k\) with norm at most \(\sqrt q\).

It remains to find, for every \(k\ge4\), an odd prime power \(q\equiv1\pmod4\) such that
\[
k-1\le q\le2k-3. \tag{1}
\]
The following finite list handles every \(4\le k\le842\). Each row lists the integer interval of \(k\) for which that value of \(q\) satisfies (1).

| \(q\) | Prime-power form | Covered \(k\) |
|---:|---:|---:|
| 5 | \(5\) | 4–6 |
| 9 | \(3^2\) | 6–10 |
| 13 | \(13\) | 8–14 |
| 25 | \(5^2\) | 14–26 |
| 49 | \(7^2\) | 26–50 |
| 81 | \(3^4\) | 42–82 |
| 121 | \(11^2\) | 62–122 |
| 169 | \(13^2\) | 86–170 |
| 289 | \(17^2\) | 146–290 |
| 529 | \(23^2\) | 266–530 |
| 841 | \(29^2\) | 422–842 |

Indeed, the interval in each row is \([(q+3)/2,q+1]\), and the displayed intervals overlap or meet.

For \(k\ge843\), apply Nagura's theorem to \(x=\sqrt{k-1}>25\). There is a prime \(p\) with
\[
\sqrt{k-1}<p<\frac65\sqrt{k-1}.
\]
The odd prime power \(q=p^2\) satisfies \(q\equiv1\pmod4\), and
\[
k-1<q<\frac{36}{25}(k-1)<2k-3.
\]
This proves (1) in every order. Taking a principal block of the corresponding conference matrix gives
\(\|C_k\|\le\sqrt q\le\sqrt{2k-3}\).

The low-order improvements follow by taking principal blocks of the conference matrices of orders \(6\) and \(10\), respectively. For \(k=1,2,3\), use the zero matrix, the usual adjacency matrix of \(K_2\), and the usual adjacency matrix of \(K_3\). \(\square\)

### 2. Assembling signings on star cliques

For \(v\in V(H)\), the set \(E_H(v)\) of edges incident with \(v\) induces a clique in \(L(H)\). Because \(H\) is simple, distinct star cliques have disjoint edge sets, and every edge of \(L(H)\) belongs to exactly one star clique.

**Lemma 2.** Choose independently a signing of each star clique at \(v\), with signed adjacency norm at most \(c_v\). Together these choices define a signing \(S\) of \(L(H)\) satisfying
\[
\|S\|\le\max_{uv\in E(H)}(c_u+c_v). \tag{2}
\]

**Proof.** For a vector \(x\in\mathbb R^{E(H)}\), write \(x_v\) for its restriction to \(E_H(v)\), and write \(S_v\) for the signed adjacency matrix on the star clique. Then
\[
x^{\mathsf T}Sx=\sum_{v\in V(H)}x_v^{\mathsf T}S_vx_v.
\]
Consequently,
\[
|x^{\mathsf T}Sx|
\le\sum_v c_v\|x_v\|^2
=\sum_{uv\in E(H)}(c_u+c_v)x_{uv}^2,
\]
which proves (2). \(\square\)

### 3. Line graphs of cubic roots

The independent-clique bound would give \(4\) for cubic roots, which is too large. A cut of the root graph gives a stronger estimate.

**Lemma 3.** If \(H\) is a finite simple cubic graph, its line graph has a signing satisfying
\[
\|S\|\le1+\sqrt5<2\sqrt3.
\]

**Proof.** Choose a cut of \(H\) that is locally maximal under flipping one vertex, and assign colors \(\varepsilon_v\in\{+1,-1\}\). Every vertex has at most one neighbor of its own color: otherwise flipping that vertex increases the cut.

Sign every edge of the star triangle at \(v\) by \(\varepsilon_v\). Put
\[
\Lambda=1+\sqrt5,\qquad \alpha=\Lambda-1=\sqrt5.
\]
We prove \(S\preceq\Lambda I\). Each root edge \(uv\), representing one vertex of the line graph, receives total diagonal budget \(\Lambda\), divided between its two star incidences as follows:

- If \(\varepsilon_u=\varepsilon_v\), give each incidence \(\Lambda/2\).
- If the colors differ, give the positive incidence \(\alpha\) and the negative incidence \(1\).

At a negative star, every allocated diagonal entry is at least \(1\). Therefore its signed triangle \(-A(K_3)\) is bounded above by the allocated diagonal matrix, because \(I+A(K_3)=J\succeq0\).

At a positive star, at most one diagonal entry is \(\Lambda/2\), and the others are \(\alpha\). It is enough to check
\[
\operatorname{diag}(\Lambda/2,\alpha,\alpha)-A(K_3)\succeq0.
\]
On the antisymmetric subspace in the last two coordinates its eigenvalue is \(\alpha+1>0\). On the remaining two-dimensional subspace it is represented by
\[
\begin{pmatrix}\Lambda/2&-\sqrt2\\-\sqrt2&\alpha-1\end{pmatrix}.
\]
Both diagonal entries are positive and the determinant is zero, since
\[
\frac\Lambda2(\alpha-1)=\frac{\Lambda(\Lambda-2)}2=2.
\]
If a positive star has no same-color neighbor, its allocation is \(\alpha I\), which also dominates \(A(K_3)\) because \(\alpha>2\).

Summing the local inequalities gives \(S\preceq\Lambda I\). Interchanging the two colors and applying the same argument to \(-S\) gives \(-S\preceq\Lambda I\). Thus \(\|S\|\le\Lambda\). Finally \(\Lambda^2=6+2\sqrt5<12\). \(\square\)

### 4. The triangle-expansion case

This lemma handles line graphs of \((2,3)\)-biregular roots.

**Lemma 4.** Let \(G\) be a simple cubic graph whose vertices are partitioned into triangles and whose remaining edges form a perfect matching between the triangles. Then \(G\) has a signing with
\[
\|S\|\le\frac{4+\sqrt{19}}3<2\sqrt2.
\]

**Proof.** Contract each triangle to a vertex. The resulting graph \(Q\) is a loopless cubic multigraph: matching edges do not lie within triangles because \(G\) is simple. Choose a locally maximal cut of \(Q\), counting edge multiplicities. Each triangle then has at most one matching edge to a triangle of the same color.

Give all internal edges of a triangle its color \(\varepsilon_T\in\{+1,-1\}\). Give the matching edges sign \(+1\). To bound \(S\) above, use Young's inequality on each matching edge. On an edge joining opposite colors, assign quadratic cost \(a=2/3\) at its positive endpoint and \(b=3/2\) at its negative endpoint. This is valid because \(ab=1\). On a same-color matching edge assign cost \(1\) at each endpoint.

For a positive triangle, its internal adjacency plus assigned diagonal costs is bounded above in largest eigenvalue by
\[
A(K_3)+\operatorname{diag}(1,2/3,2/3),
\]
because there is at most one same-color matching edge. The antisymmetric eigenvalue in the last two coordinates is \(-1/3\); the other two come from
\[
\begin{pmatrix}1&\sqrt2\\\sqrt2&5/3\end{pmatrix}.
\]
Its largest eigenvalue is \((4+\sqrt{19})/3\). An all-crossing positive triangle has the smaller bound \(2+2/3\).

For a negative triangle, every assigned diagonal cost is at most \(3/2\). Hence its local largest eigenvalue is at most
\[
\lambda_{\max}(-A(K_3)) +3/2=5/2.
\]
Summing the triangle inequalities, after paying for each matching edge with Young's inequality, proves
\[
S\preceq\frac{4+\sqrt{19}}3I.
\]
Apply the same proof to \(-S\), interchanging the triangle colors. The matching edges now have negative signs, but Young's inequality still bounds their quadratic contributions by the same positive costs. This proves the lower spectral bound as well. The strict comparison follows from
\[
\left(\frac{4+\sqrt{19}}3\right)^2
=\frac{35+8\sqrt{19}}9<8.
\]
\(\square\)

If \(H\) is simple and \((2,3)\)-biregular, its degree-three star cliques are disjoint triangles in \(L(H)\); its degree-two vertices supply precisely the matching edges between those triangles. Thus Lemma 4 applies.

### 5. Structure of a regular line graph

We may assume \(G\) connected and delete isolated vertices from its root \(H\). Then \(H\) is connected. Since
\[
\deg_{L(H)}(uv)=\deg_H(u)+\deg_H(v)-2,
\]
regularity of \(L(H)\) gives
\[
\deg_H(u)+\deg_H(v)=d+2 \qquad(uv\in E(H)). \tag{3}
\]
Along a path the root degrees therefore alternate between two values \(r\) and \(s=d+2-r\). If \(H\) contains an odd cycle these values coincide, so \(H\) is regular. If \(H\) is bipartite they are constant on the two parts, so \(H\) is biregular. This proves the required classification directly.

### 6. Proof of the theorem: all degree cases

#### Regular roots

Suppose \(H\) is \(k\)-regular. Then \(d=2k-2\), and \(d\ge3\) implies \(k\ge3\).

For \(k=3\), Lemma 3 gives the stronger bound \(1+\sqrt5<2\sqrt3\).

For \(k\ge4\), sign every star clique by Lemma 1 and apply Lemma 2:
\[
\|S\|\le2\sqrt{2k-3}=2\sqrt{d-1}.
\]

#### Biregular roots

Suppose \(H\) is \((r,s)\)-biregular bipartite, with \(1\le r\le s\). Here \(d=r+s-2\).

1. **\(r\ge4\).** Lemmas 1 and 2 and Cauchy--Schwarz give
   \[
   \|S\|\le\sqrt{2r-3}+\sqrt{2s-3}
   \le2\sqrt{r+s-3}=2\sqrt{d-1}.
   \]

2. **\(r=1\).** Connectedness makes \(H\) the star \(K_{1,s}\), so \(G=K_s\). Since \(d=s-1\ge3\), we have \(s\ge4\). Lemma 1 gives
   \[
   \|S\|\le\sqrt{2s-3}\le2\sqrt{s-2}=2\sqrt{d-1}.
   \]

3. **\(r=2,s=3\).** This is Lemma 4.

4. **\(r=2,s\ge4\).** Use \(c_2=1\) and Lemma 1 in (2):
   \[
   \|S\|\le1+\sqrt{2s-3}\le2\sqrt{s-1}=2\sqrt{d-1}.
   \]
   The inequality follows from \(\sqrt{2s-3}\le s-1\), equivalently \((s-2)^2\ge0\), after squaring the displayed comparison.

5. **\((r,s)=(3,3)\) or \((3,4)\).** Sign all star-clique edges positively on the degree-\(r\) part and negatively on the degree-\(s\) part. Every line-graph vertex belongs to one clique of each kind. Since \(\lambda_{\max}(A(K_r))=r-1\) and \(\lambda_{\max}(-A(K_s))=1\), summation gives \(S\preceq rI\). Applying the analogous inequality to \(-S\) gives \(-S\preceq sI\). Therefore
   \[
   \operatorname{Spec}(S)\subseteq[-s,r].
   \]
   The norm bounds are \(3<2\sqrt3\) and \(4=2\sqrt4\), respectively.

6. **\(r=3,s=5\) or \(6\).** Use \(c_3=2\) and \(c_5,c_6\le\sqrt5\). Then
   \[
   \|S\|\le2+\sqrt5<2\sqrt5\le2\sqrt{s}=2\sqrt{d-1}.
   \]
   Here \(2+\sqrt5<2\sqrt5\) is simply \(2<\sqrt5\).

7. **\(r=3,s=7\).** Use \(c_3=2,c_7\le3\), giving \(\|S\|\le5<2\sqrt7\).

8. **\(r=3,s\ge8\).** Lemmas 1 and 2 give
   \[
   \|S\|\le2+\sqrt{2s-3}\le2\sqrt s=2\sqrt{d-1}.
   \]
   To verify the inequality, it suffices to check \(4s^2-36s+49\ge0\): this polynomial is positive at \(s=8\) and strictly increasing for \(s\ge8\). Equivalently one can square the comparison directly, all quantities being positive.

These cases cover every biregular root with \(r+s-2\ge3\). If \(G\) is disconnected, apply the construction separately to its components and take the direct sum. This proves the signing theorem. \(\square\)

### 7. Connected nonbipartite Ramanujan two-lifts

Let \(G\) now be connected, nonbipartite, \(d\)-regular, and Ramanujan, with \(d\ge3\). A signing \(s\) determines a two-lift whose spectrum, with multiplicities, is
\[
\operatorname{Spec}(A(G))\cup\operatorname{Spec}(A_s(G)).
\]
The old eigenvalues already obey the Ramanujan bound except for the simple eigenvalue \(d\); the new eigenvalues obey the bound by the theorem. Since
\[
2\sqrt{d-1}<d,
\]
the new spectrum contains neither \(d\) nor \(-d\). Thus the lift has only one eigenvalue \(d\), so it is connected. The original nonbipartite graph has no eigenvalue \(-d\), and neither does the new spectrum, so the lift is nonbipartite. Its nontrivial eigenvalues all satisfy the Ramanujan bound. This proves the asserted consequence.

The signing construction does not in general make the lift another line graph; no iteration within the line-graph class is asserted.

### References and attribution

- R. E. A. C. Paley, *On Orthogonal Matrices*, Journal of Mathematics and Physics **12** (1933), 311–320. DOI: https://doi.org/10.1002/sapm1933121311. The conference construction used above is proved explicitly in Lemma 1.
- Jitsuro Nagura, *On the Interval Containing at Least One Prime Number*, Proceedings of the Japan Academy **28** (1952), 177–181. Primary text: https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf. The only imported quantitative number-theory statement is the existence of a prime in \((x,6x/5)\) for \(x>25\).
- The two-lift spectral decomposition is the standard Bilu--Linial identity; see also Marcus--Spielman--Srivastava, *Interlacing Families I*, §2.2, https://arxiv.org/pdf/1304.4132.

The complete-graph construction and the basic line-graph identities are classical tools. The status of the combined all-regular-line-graph theorem as a new result is unassessed. The proof above is a derivation of the stated theorem, not a claim that this theorem resolves the unrestricted Ramanujan-base signing problem.

## Exact finite verification

The accompanying file `verify_ramanujan_signing_results.py` uses Python 3 and SymPy. Run:

```sh
python verify_ramanujan_signing_results.py
```

Its checks use exact integer, rational, and algebraic arithmetic. The script verifies the conference identities in orders 6, 10 and 14; the finite prime-power coverage through clique order 842; the charged triangle and diamond characteristic polynomials; independent rational positive-semidefinite certificates for those blocks; the cubic-root diagonal allocations; and the exceptional biregular degree inequalities. All checks passed.

The proofs of the infinite families are the quadratic-form and structural arguments in these notes. In particular, the script does not substitute a finite search for any universal claim. The only imported quantitative number-theoretic input is Nagura's prime-interval theorem, cited with its primary text in Part II.

## What remains for the general strengthening

For an arbitrary connected nonbipartite regular Ramanujan graph, the unsigned spectral hypothesis is

\[
\left\|A_G-\frac dnJ\right\|\le2\sqrt{d-1}.
\]

The results above do not provide a way to turn this condition alone into a signing with the same norm bound. Part I uses the triangle-and-diamond partition and the matching of external edges. Part II uses the decomposition of a line graph into edge-disjoint star cliques and the regular or biregular structure of its root. Neither decomposition follows from the unsigned spectral hypothesis. The Petersen example in Part I is a concrete Ramanujan graph outside both structural arguments; it is not a counterexample to the target assertion.

Consequently these notes prove the connected nonbipartite strengthening for the listed classes, while leaving the unrestricted assertion unproved. They also do not justify indefinite iteration: the constructed lift need not remain a line graph or a claw-free graph.
