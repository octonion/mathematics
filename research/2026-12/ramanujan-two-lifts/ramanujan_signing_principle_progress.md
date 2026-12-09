# Two-sided Ramanujan signing: a constructive criterion and exact obstructions

**Research notes — 5 December 2026**

## Status

The requested implication is

\[
G\text{ connected, simple, nonbipartite and }d\text{-regular},\quad d\ge3,
\qquad
\left\|A_G-\frac dnJ\right\|\le R:=2\sqrt{d-1}
\quad\Longrightarrow\quad
\exists s\;\|A_s\|\le R.
\]

**This implication has not been proved in this work.** It is equivalent to the connected nonbipartite Ramanujan two-lift assertion. These notes give a genuine conditional sign-selection theorem without special graph-block assumptions, and exact examples explaining why several natural attempts do not provide the missing existence argument.

| Result | What is established |
|---|---|
| Constructive insertion theorem | A resolvent trace-and-variance condition selects one sign vector satisfying both endpoint bounds; conditional expectations give a deterministic construction. |
| Strict ten-vertex dead end | A strictly good signed principal submatrix of a strictly Ramanujan cubic base may have no jointly good extension, although either endpoint can be met separately. |
| Squared-polynomial obstruction | On the Ramanujan base K5, no nondegenerate common independent edge bias makes the squared-characteristic average real-rooted. |
| Finite-rank repair criterion | A proposed negative-edge set works exactly when two explicit unsigned-resolvent compressions have the specified inertias. Existence of an eligible set is unproved. |
| Local-optimization limitations | Every fixed radius of strict norm descent can be trapped above the threshold, even on complete Ramanujan bases. |
| Consequence of the unsigned inequality | A signed outlier eigenvector must carry a quantifiable amount of Perron mass; the bound degenerates at the sharp threshold. |

The sections below are self-contained and number displayed statements independently. All counterexamples concern proposed proof mechanisms, not the unrestricted existence assertion. The numerical examples have exact algebraic certificates; numerical eigenvalue approximations are not used in their verification. Novelty relative to the literature has not been established.

For source context, [Xu, *A 3-regular counterexample to the Bilu–Linial signing conjecture*](https://arxiv.org/html/2609.15591v4), explicitly leaves the Ramanujan-base version open. [Marcus–Spielman–Srivastava, *Interlacing Families I*](https://arxiv.org/html/1304.4132v2), proves the one-sided signing theorem. The two endpoints require the same signing; two independent one-sided choices do not establish the requested conclusion.

## Part I. A constructive two-endpoint insertion lemma

### Statement and scope

The result below selects real signs controlling both spectral endpoints for a single vertex insertion. It assumes no decomposition of the graph into special blocks. Its hypothesis is a computable resolvent condition; the unsigned Ramanujan inequality alone has not been shown to guarantee that condition along a sequence of insertions.

Let \(B\) be a real symmetric matrix with \(\|B\|<R\), where \(R>0\). Let \(U\) be a set of its indices. For signs \(\varepsilon_i\in\{-1,1\}\), \(i\in U\), let \(b\) have entries \(b_i=\varepsilon_i\) on \(U\) and zero elsewhere. We seek

\[
\left\|\begin{pmatrix}B&b\\b^{\mathsf T}&0\end{pmatrix}\right\|\le R.
\]

Define

\[
M=(R^2I-B^2)^{-1},\qquad N=BM,
\]

and let \(M_U,N_U\) denote their principal compressions to \(U\). Set

\[
T=\operatorname{tr}M_U,
\qquad
V=(\operatorname{tr}N_U)^2+2\sum_{\substack{i,j\in U\\i\ne j}}N_{ij}^2.
\]

**Theorem.** If

\[
\boxed{T+\frac{\sqrt V}{R}\le1,}
\tag{1}
\]

then signs \(\varepsilon\) exist for which the bordered matrix has norm at most \(R\). They can be chosen deterministically by conditional expectations of a polynomial of degree at most four. A strict inequality in (1) gives a strict output bound.

### 1. Exact simultaneous Schur criterion

Because \(\|B\|<R\), both \(RI-B\) and \(RI+B\) are positive definite. The identities

\[
(RI-B)^{-1}=RM+N,
\qquad
(RI+B)^{-1}=RM-N
\]

follow by multiplication, since \(B\) commutes with \(M\). Put

\[
X=b^{\mathsf T}Mb,
\qquad Y=b^{\mathsf T}Nb.
\]

The two Schur complements of \(RI\mp\begin{pmatrix}B&b\\b^{\mathsf T}&0\end{pmatrix}\) are

\[
R-b^{\mathsf T}(RI-B)^{-1}b=R(1-X)-Y,
\]

\[
R-b^{\mathsf T}(RI+B)^{-1}b=R(1-X)+Y.
\]

Consequently, the desired two-sided bound is equivalent to

\[
\boxed{X+\frac{|Y|}{R}\le1.}
\tag{2}
\]

This criterion uses the same attachment vector at both endpoints.

### 2. Selecting one sign vector for both bounds

First take the coordinates of \(\varepsilon\) independently and uniformly in \(\{-1,1\}\). Then

\[
\mathbb E X=\operatorname{tr}M_U=T.
\]

Writing

\[
Y=\operatorname{tr}N_U+2\sum_{i<j}N_{ij}\varepsilon_i\varepsilon_j,
\]

orthogonality of distinct sign monomials gives

\[
\mathbb E Y^2
=(\operatorname{tr}N_U)^2+4\sum_{i<j}N_{ij}^2
=V.
\]

Suppose \(V>0\), and put \(\tau=\sqrt V\). Consider

\[
\Psi(\varepsilon)=X+\frac{Y^2+\tau^2}{2R\tau}.
\]

For every sign vector,

\[
\Psi(\varepsilon)-\left(X+\frac{|Y|}{R}\right)
=\frac{(|Y|-\tau)^2}{2R\tau}\ge0.
\]

Also,

\[
\mathbb E\Psi=T+\frac{\tau}{R}\le1.
\]

Thus some sign vector satisfies \(\Psi\le1\), and therefore (2).

If \(V=0\), all off-diagonal entries of \(N_U\) vanish and \(\operatorname{tr}N_U=0\). Hence \(Y\equiv0\), and some sign vector has \(X\le\mathbb EX=T\le1\). This proves the existence assertion in all cases. \(\square\)

### 3. Explicit deterministic implementation

At each step, fix the next sign to whichever value has no larger conditional expectation of \(\Psi\). Such a value exists because the current conditional expectation is the average of the two next conditional expectations. After all signs are assigned, \(\Psi\) is no larger than its initial expectation.

These conditional expectations are finite algebraic expressions. Let \(F\subseteq U\) be the fixed indices with assigned signs \(\eta_i\), and write \(W=U\setminus F\). Define

\[
c=\operatorname{tr}N_U+2\sum_{\substack{i<j\\i,j\in F}}N_{ij}\eta_i\eta_j,
\qquad
\ell_i=2\sum_{j\in F}N_{ij}\eta_j\quad(i\in W).
\]

Then

\[
\mathbb E[Y^2\mid \varepsilon_F=\eta]
=c^2+\sum_{i\in W}\ell_i^2
+4\sum_{\substack{i<j\\i,j\in W}}N_{ij}^2,
\]

and

\[
\mathbb E[X\mid \varepsilon_F=\eta]
=\operatorname{tr}M_U+2\sum_{\substack{i<j\\i,j\in F}}M_{ij}\eta_i\eta_j.
\]

This supplies a direct polynomial-time conditional-expectation implementation. When \(B\) is an integer signed adjacency matrix and \(R^2=4(d-1)\), the matrices \(M,N\) and the number \(V\) are rational. The remaining comparisons use algebraic numbers of bounded degree.

### 4. The unresolved implication

The theorem supplies a valid conditional selection rule. It does not prove that every unsigned Ramanujan graph has an ordering and a sequence of earlier sign choices for which (1) holds at every step. In fact, the strict dead end in the accompanying note shows that even the necessary-and-sufficient condition (2) can fail for every attachment of a strictly good partial signing in a Ramanujan base.

There is a second boundary issue: the hypothesis requires \(\|B\|<R\), while the conclusion allows equality. An equality case cannot automatically be fed into the same inverse-resolvent formula at the identical radius. Working at \(R+\epsilon\) resolves the inversion issue but does not supply the missing globally consistent sign choices.

## Part II. Exact local endpoint obstructions

These examples concern finite connected simple cubic Ramanujan graphs, with
\(R=2\sqrt2\). They do not disprove the Ramanujan-base signing conjecture. They
show that two specific proposed induction invariants are insufficient, even
when the current partial signing satisfies a strict two-sided bound.

### 1. Exact one-vertex extension criterion

Let \(B\) be a real symmetric matrix with \(\|B\|<R\), let \(b\) be a column
vector, and put

\[
C(b)=\begin{pmatrix}B&b\\b^{\mathsf T}&0\end{pmatrix},\qquad
M=(R^2I-B^2)^{-1}.
\]

Then

\[
\boxed{\|C(b)\|\le R
\iff
b^{\mathsf T}Mb+\frac1R\left|b^{\mathsf T}BMb\right|\le1.}
\tag{1}
\]

Indeed, the upper-left blocks of both \(RI-C(b)\) and \(RI+C(b)\) are positive
definite. Their Schur complements show that the two required inequalities are

\[
b^{\mathsf T}(RI-B)^{-1}b\le R,
\qquad
b^{\mathsf T}(RI+B)^{-1}b\le R.
\]

Since

\[
(RI-B)^{-1}=(RI+B)M,
\qquad
(RI+B)^{-1}=(RI-B)M,
\]

these become \(X+Y/R\le1\) and \(X-Y/R\le1\), where
\(X=b^{\mathsf T}Mb\) and \(Y=b^{\mathsf T}BMb\). This proves (1).
Strict inequalities characterize \(\|C(b)\|<R\).

In a graph-signing extension, the entries of \(b\) at neighbors of the new
vertex are signs and its remaining entries are zero. Thus (1) is a finite
Boolean quadratic feasibility condition, with both endpoints imposed on the
same vector \(b\).

### 2. A strict partial signing with no simultaneous extension

#### 2.1. The Ramanujan base

Let \(G\) have vertices \(0,\ldots,9\) and edges

\[
\begin{split}
E(G)=\{&(3,7),(1,7),(0,5),(2,3),(0,6),\\
       &(2,6),(5,8),(8,9),(4,5),(0,2),\\
       &(7,9),(4,9),(1,4),(3,6),(1,8)\}.
\end{split}
\]

The graph is connected and cubic. It contains the triangle \(0,2,6\), hence is
nonbipartite. Its unsigned adjacency matrix \(A\) has characteristic polynomial

\[
\det(xI-A)=
x^2(x-3)(x+1)(x+2)(x^2-2x-1)
(x^3+2x^2-3x-2).
\tag{2}
\]

The quadratic roots are \(1\pm\sqrt2\), both in \((-R,R)\). Write
\(g(x)=x^3+2x^2-3x-2\). Its three roots lie in the disjoint intervals

\[
(-2\sqrt2,-14/5),\qquad(-1,0),\qquad(1,2).
\]

To check this, use

\[
g(-2\sqrt2)=14-10\sqrt2<0,
\quad g(-14/5)=16/125>0,
\]
\[
g(-1)=2,\quad g(0)=-2,\quad g(1)=-2,\quad g(2)=8.
\]

There are three sign-changing intervals and the polynomial has degree three.
Equation (2) therefore proves that every eigenvalue other than the simple
eigenvalue \(3\) lies strictly in \((-R,R)\).

#### 2.2. The strictly good partial signing

Delete vertex \(0\), index the remaining vertices in the order \(1,2,\ldots,9\),
and sign only edge \((3,6)\) negatively. Let \(B\) be this signed adjacency
matrix. Its characteristic polynomial is

\[
\det(xI-B)=x^2(x-1)
(x^6+x^5-11x^4-9x^3+26x^2+10x-8).
\]

More usefully, the leading principal minors of \(8I-B^2\), in this vertex order,
are exactly

\[
5,\ 30,\ 139,\ 695,\ 3590,\ 19880,\ 74816,\ 35840,\ 14336.
\tag{3}
\]

All are positive. Sylvester's criterion gives \(8I-B^2\succ0\), hence
\(\|B\|<2\sqrt2\). Numerically, \(\|B\|=2.808493583996\ldots\).

#### 2.3. Every completion fails, although either endpoint can be met separately

The omitted vertex \(0\) has neighbors \(2,5,6\). Normalize \(b_2=1\): replacing
all three entries of \(b\) by their negatives gives a similar matrix \(C(b)\).
For \(M=(8I-B^2)^{-1}\), exact rational calculation gives

| \((b_5,b_6)\) | \(X=b^{\mathsf T}Mb\) | \(Y=b^{\mathsf T}BMb\) |
|---|---:|---:|
| \((-1,-1)\) | \(13/4\) | \(-7\) |
| \((-1,+1)\) | \(43/28\) | \(-5/7\) |
| \((+1,-1)\) | \(5/4\) | \(1\) |
| \((+1,+1)\) | \(43/28\) | \(-5/7\) |

Every value of \(X\) exceeds one. Criterion (1) therefore proves that no choice
of signs on the three remaining edges gives \(\|C(b)\|\le R\).

This obstruction is genuinely simultaneous. The first row gives

\[
X+Y/R=\frac{13-7\sqrt2}{4}<1,
\]

so an extension with \(\lambda_{\max}(C(b))<R\) exists. The third row gives

\[
X-Y/R=\frac{5-\sqrt2}{4}<1,
\]

so an extension with \(\lambda_{\min}(C(b))>-R\) exists. No single extension
satisfies both inequalities.

The entire graph nevertheless has a strictly good signing: make only edge
\((1,7)\) negative. For its signed adjacency matrix \(S\), the leading principal
minors of \(8I-S^2\), in the order \(0,1,\ldots,9\), are

\[
5,\ 25,\ 120,\ 431,\ 2040,\ 8136,\ 16884,\ 56700,\ 101696,\ 121856.
\tag{4}
\]

Thus \(\|S\|<R\). The obstruction is to extending the fixed partial signing;
changing earlier signs removes it.

### 3. One edge flip can create outliers at both ends

Let \(G_{12}\) have vertices \(0,\ldots,11\) and edges

\[
\begin{split}
\{&(2,11),(3,6),(0,10),(4,8),(4,10),(1,10),\\
  &(4,5),(1,6),(6,9),(3,5),(0,11),(1,7),\\
  &(2,8),(3,7),(0,9),(5,8),(9,11),(2,7)\}.
\end{split}
\]

This is connected, simple, cubic, and nonbipartite. Its unsigned adjacency
matrix \(A_{12}\) has characteristic polynomial

\[
\det(xI-A_{12})=(x-3)(x-1)(x+1)^3(x^2-3)f(x),
\]

where

\[
f(x)=x^5+x^4-8x^3-4x^2+15x-1.
\]

The five roots of \(f\) lie respectively in

\[
(-8/3,-5/2),\quad(-2,-11/6),\quad(0,1/10),\quad
(4/3,7/5),\quad(2,13/6).
\tag{5}
\]

For an exact sign certificate, the successive endpoint values in (5) are

\[
\begin{split}
&-491/243,\ 93/32;\qquad 1,\ -16037/7776;\\
&-1,\ 45211/100000;\qquad 73/243,\ -1788/3125;\\
&-3,\ 8851/7776.
\end{split}
\]

All these intervals lie in \((-R,R)\). Together with the remaining factors,
this proves that \(G_{12}\) is strictly Ramanujan away from its trivial
eigenvalue \(3\).

Flip only edge \((0,9)\). The resulting signed matrix \(T\) has

\[
\det(xI-T)=(x^2-1)q(x^2),
\]
\[
q(t)=t^5-17t^4+98t^3-238t^2+225t-41.
\]

Since \(q(8)=-161\) and \(q(9)=1660\), the polynomial \(q\) has a root
\(t_0\in(8,9)\). Consequently \(T\) has eigenvalues \(\pm\sqrt{t_0}\), both
outside the Ramanujan interval. Numerically these are
\(\pm2.856355356782\ldots\).

The original unsigned matrix has exactly one eigenvalue outside \([-R,R]\),
namely \(3\). A single edge flip creates an outlier at each endpoint. Therefore
the unsigned Ramanujan hypothesis does not preserve a one-total-outlier
invariant under arbitrary elementary edge flips.

### 4. Logical boundary

The one-vertex extension lemma is exact and general. The ten-vertex example
shows that the invariant \(\|B\|<R\), even for an induced signed subgraph of a
strictly Ramanujan base, does not ensure that a good extension exists. It also
shows that two separate one-sided extension choices need not be compatible.
The twelve-vertex example rules out a simpler unrestricted edge-flip inertia
invariant. Neither example rules out a global selection theorem, a more
restrictive family of partial signings, or a carefully chosen path.

All displayed characteristic polynomials, rational quadratic forms, and
positive-definiteness certificates are checked by
`verify_endpoint_path_obstruction.py` using exact SymPy arithmetic.

## Part III. Failure of squared-characteristic interlacing on K5

The graph \(K_5\) is connected, nonbipartite, 4-regular and Ramanujan, with unsigned spectrum \(4,(-1)^{(4)}\) and Ramanujan radius \(R=\sqrt{12}\). This section proves that a direct squared-characteristic interlacing strategy fails on this base for every identical independent edge bias. It does not disprove the existence of a good signing; such signings of \(K_5\) exist.

For a signing \(s\), define

\[
q_s(t)=\det(tI-A_s^2).
\]

Every individual \(q_s\) is real-rooted with nonnegative roots. That property does not survive the proposed average.

### 1. Uniform signs

Vertex switching fixes a spanning star positively without changing the squared spectrum. There are therefore \(2^{10-5+1}=64\) switching classes of equal size. Enumerating their six remaining independent signs gives the following exact histogram:

| Multiplicity | Squared characteristic polynomial |
|---:|---|
| 2 | \((t-16)(t-1)^4\) |
| 20 | \((t-1)^3(t^2-17t+64)\) |
| 30 | \((t-9)(t-1)^2(t^2-9t+16)\) |
| 12 | \(t(t-5)^4\) |

This finite identity is reproduced directly by the accompanying script, using integer characteristic polynomials. Averaging gives

\[
P_0(t)=t^5-20t^4+130t^3-340t^2+365t-88.
\]

Its discriminant is

\[
\operatorname{Disc}_t P_0=-1{,}476{,}403{,}200{,}000<0.
\]

In particular, it is not real-rooted. An exact Sturm count gives three real roots. Thus the unsigned Ramanujan hypothesis does not make the family \(\det(tI-A_s^2)\) into an ordinary interlacing family under uniform signs.

### 2. Every common independent bias

More generally, take independent signs with

\[
\mathbb E s_e=\theta,\qquad -1\le\theta\le1.
\]

All edges have the same bias. This includes every edge-independent distribution invariant under all automorphisms of \(K_5\), because that automorphism group is edge-transitive.

Summing the exact characteristic polynomials with the product weights gives

\[
\begin{aligned}
P_\theta(t)={}&t^5-20t^4+(130-60\theta^4)t^3\\
&+(-120\theta^6+360\theta^4-340)t^2\\
&+(240\theta^6-540\theta^4+365)t\\
&-48\theta^{10}+120\theta^6-88.
\end{aligned}
\]

Its discriminant factors exactly as

\[
\operatorname{Disc}_t P_\theta
=-16{,}588{,}800{,}000\,
(\theta^2-1)^9(\theta^4+3\theta^2+1)H(\theta^2),
\]

where

\[
\begin{aligned}
H(u)={}&15047u^9+18462u^8+102u^7-18323u^6\\
&-23223u^5-14874u^4-6814u^3-2154u^2-534u-89.
\end{aligned}
\]

For \(0\le u\le1\), replacing each of \(u^9,u^8,u^7\) by \(u^6\), and then replacing the remaining positive term \(15288u^6\) by \(15288u^5\), yields

\[
H(u)\le-7935u^5-14874u^4-6814u^3-2154u^2-534u-89<0.
\]

Therefore the discriminant is strictly negative whenever \(|\theta|<1\). None of these nondegenerate product averages is real-rooted.

At \(\theta=\pm1\), the distribution is concentrated on the all-positive or all-negative signing, and

\[
P_{\pm1}(t)=(t-16)(t-1)^4.
\]

Its largest root is \(16>12=R^2\). Thus no common independent bias repairs this particular squared-characteristic interlacing approach.

The scope is specific: correlated distributions, other polynomials, and other selection methods are not excluded. Indeed, the twelve classes in the last row of the histogram already have norm \(\sqrt5<R\). The example identifies a failure of the averaging mechanism despite ample good signings.

### 3. Exact reproducibility

The file `squared_interlacing_obstruction.py` verifies the 64-class histogram, the uniform polynomial and discriminant, the exact real-root count, the full 1024-signing product-weight average, the factorized biased discriminant, and the algebraic upper bound on \(H\). All checks passed using exact SymPy arithmetic.

## Part IV. Exact unsigned-resolvent repair criteria

### Scope

This note gives an exact, conditional signing principle with no block-decomposition hypothesis. It converts the two endpoint inequalities for a specified negative-edge set into inertia conditions on two resolvent compressions of the unsigned adjacency matrix. It does **not** prove that an eligible negative-edge set exists for every Ramanujan graph.

For a real symmetric matrix \(B\), write

\[
\operatorname{In}(B)=(n_+(B),n_-(B),n_0(B))
\]

for its inertia, listing positive, negative, and zero eigenvalue counts.

### 1. The finite-rank inertia identity

Let \(B\) be nonsingular and symmetric, let \(U\) be an \(n\times k\) real matrix, and let \(D\) be a nonsingular symmetric \(k\times k\) matrix. Consider

\[
\mathcal M=\begin{pmatrix}B&U\\U^{\mathsf T}&-D^{-1}\end{pmatrix}.
\]

Block Gaussian congruence, first eliminating the upper-left block and then eliminating the lower-right block, gives

\[
\operatorname{In}(\mathcal M)
=\operatorname{In}(B)+\operatorname{In}(-D^{-1}-U^{\mathsf T}B^{-1}U)
\]

and

\[
\operatorname{In}(\mathcal M)
=\operatorname{In}(-D^{-1})+
\operatorname{In}(B+UDU^{\mathsf T}).
\]

Consequently

\[
\boxed{
\operatorname{In}(B+UDU^{\mathsf T})
=\operatorname{In}(B)
+\operatorname{In}(-D^{-1}-U^{\mathsf T}B^{-1}U)
-\operatorname{In}(-D^{-1}).
}
\tag{1}
\]

This is an identity of triples, with componentwise addition and subtraction. It remains valid when the updated matrix is singular; only \(B\) and \(D\) must be nonsingular.

### 2. The general signing criterion

Let \(G\) be a finite connected simple nonbipartite \(d\)-regular graph, with adjacency matrix \(A\), and choose a real number \(r\) such that

\[
\max_{i\ge2}|\lambda_i(A)|<r<d.
\tag{2}
\]

The eigenvalues are ordered with \(\lambda_1(A)=d\). Thus

\[
H_-:=rI-A,\qquad H_+:=rI+A
\]

satisfy

\[
\operatorname{In}(H_-)=(n-1,1,0),
\qquad \operatorname{In}(H_+)=(n,0,0).
\tag{3}
\]

For an edge subset \(F\subseteq E(G)\), let \(A_F\) be the adjacency matrix of the graph with edge set \(F\) on the same vertex set. Give precisely the edges in \(F\) negative sign. The signed adjacency is

\[
S_F=A-2A_F.
\]

Suppose \(F\ne\varnothing\). Factor the nonzero part of \(2A_F\) as

\[
2A_F=UDU^{\mathsf T},
\tag{4}
\]

where the columns of \(U\) form an orthonormal basis for the range of \(A_F\), and \(D\) is its nonsingular symmetric compression multiplied by two. Put

\[
\operatorname{In}(D)=(p,q,0).
\]

Since \(A_F\) is nonzero with zero trace, \(p,q\ge1\). Define

\[
K_-(F;r)=D^{-1}+U^{\mathsf T}H_-^{-1}U,
\qquad
K_+(F;r)=D^{-1}-U^{\mathsf T}H_+^{-1}U.
\tag{5}
\]

**Theorem.** Under (2), the specified signing satisfies \(\|S_F\|<r\) if and only if

\[
\boxed{
\operatorname{In}(K_-(F;r))=(p-1,q+1,0),
\qquad
\operatorname{In}(K_+(F;r))=(p,q,0).
}
\tag{6}
\]

**Proof.** For the upper spectral endpoint,

\[
rI-S_F=H_-+UDU^{\mathsf T}.
\]

If \(\operatorname{In}(K_-)=(a,b,c)\), identity (1) and (3) give

\[
\operatorname{In}(rI-S_F)
=(n-1,1,0)+(b,a,c)-(q,p,0)
=(n-1+b-q,\,1+a-p,\,c).
\]

This equals \((n,0,0)\) exactly when

\[
a=p-1,\qquad b=q+1,\qquad c=0.
\]

For the lower endpoint,

\[
rI+S_F=H_+-UDU^{\mathsf T}.
\]

Apply (1) with \(-D\) in place of \(D\). If
\(\operatorname{In}(K_+)=(a,b,c)\), the result is

\[
\operatorname{In}(rI+S_F)
=(n,0,0)+(a,b,c)-(p,q,0)
=(n+a-p,\,b-q,\,c).
\]

This equals \((n,0,0)\) exactly when
\((a,b,c)=(p,q,0)\). The two positive-definiteness conditions are equivalent to
\(-rI\prec S_F\prec rI\), which proves (6). \(\square\)

The condition on \(K_-\) removes the unique unsigned Perron outlier. The condition on \(K_+\) ensures that the same edge changes introduce no lower outlier. Both are necessary; neither follows from the other.

### 3. One negative edge

For \(F=\{uv\}\), take

\[
U=(e_u\ e_v),\qquad
J_2=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad D=2J_2.
\]

Then \(D^{-1}=J_2/2\) and \((p,q)=(1,1)\). Write

\[
M_-=(rI-A)^{-1}[\{u,v\}],
\qquad
M_+=(rI+A)^{-1}[\{u,v\}]
\]

for the two principal resolvent blocks.

**Corollary.** Giving exactly the edge \(uv\) negative sign yields \(\|S\|<r\) if and only if

\[
\boxed{M_-+\tfrac12J_2\prec0,
\qquad \det(M_+-\tfrac12J_2)<0.}
\tag{7}
\]

Indeed, the first condition is the required inertia \((0,2,0)\). The second condition says that the symmetric two-by-two matrix is indefinite, with inertia \((1,1,0)\); negating it does not change that inertia.

In scalar entries, if

\[
M_-=\begin{pmatrix}a_-&c_-\\c_-&b_-\end{pmatrix},
\qquad
M_+=\begin{pmatrix}a_+&c_+\\c_+&b_+\end{pmatrix},
\]

condition (7) is

\[
a_-<0,
\qquad a_-b_--(c_-+\tfrac12)^2>0,
\qquad a_+b_+-(c_+-\tfrac12)^2<0.
\tag{8}
\]

The first two inequalities already force \(b_-<0\). The last inequality can equivalently be written

\[
1-4c_+-4(a_+b_+-c_+^2)>0.
\]

### 4. A negative matching

If \(F\) is a matching of \(m\) edges, the relevant coordinate space has dimension \(2m\). Choose its endpoints as the columns of \(U\), and let \(D\) be the block diagonal matrix with \(m\) blocks \(2J_2\). Then \(p=q=m\), and (6) becomes

\[
\operatorname{In}(K_-)=(m-1,m+1,0),
\qquad
\operatorname{In}(K_+)=(m,m,0).
\]

Thus collective changes along a matching admit an exact resolvent test of size \(2m\), even when the graph has no structural block decomposition.

### 5. The non-strict Ramanujan threshold

Suppose only

\[
\left\|A-\frac dnJ\right\|\le R,
\qquad R=2\sqrt{d-1}<d.
\]

For every \(r=R+\varepsilon<d\), assumption (2) holds. Consequently, for a fixed negative-edge set \(F\),

\[
\|S_F\|\le R
\]

is equivalent to (6) holding for all sufficiently small positive \(\varepsilon\). It is also equivalent to (6) holding along some (equivalently, every) sequence of such \(\varepsilon\) tending to zero. One implication follows from \(\|S_F\|\le R<r\); the other follows by taking the limit in \(\|S_F\|<R+\varepsilon\).

This limiting formulation handles unsigned or signed eigenvalues exactly at the Ramanujan endpoints without incorrectly inverting a singular matrix at \(r=R\).

### 6. Why a qualifying edge is an additional hypothesis: K6

The complete graph \(K_6\) is 5-regular and Ramanujan, with spectrum

\[
5,(-1)^{(5)}.
\]

Its Ramanujan threshold is \(R=4\). All one-negative-edge signings are equivalent by a vertex permutation. Split the vertices into the negative pair and the remaining four vertices. On vectors constant on each part, the signed adjacency is represented by

\[
Q=\begin{pmatrix}-1&4\\2&3\end{pmatrix},
\qquad \det(xI-Q)=x^2-2x-11.
\]

Its larger eigenvalue is

\[
1+2\sqrt3>4.
\]

The other eigenvalues are \(1\), from the difference on the negative pair, and \(-1\) with multiplicity three, from zero-sum vectors on the remaining vertices. Thus no single-edge flip gives a Ramanujan signing.

The resolvent criterion detects the failure immediately. Here \(A=J-I\), so

\[
(4I-A)^{-1}=(5I-J)^{-1}=\frac15I-\frac15J.
\]

For any edge,

\[
M_-+\frac12J_2
=\begin{pmatrix}0&3/10\\3/10&0\end{pmatrix},
\]

which is indefinite, not negative definite. The unsigned Ramanujan inequality therefore does not force eligibility in the single-edge criterion.

### Conclusion

Theorem (6) is a complete equivalence, and it controls both endpoints for the same signing. It isolates the needed global choice: find an edge set \(F\) for which the upper resolvent compression changes inertia by one while the lower compression preserves its inertia. The unsigned Ramanujan hypothesis determines the initial inertia in (3), but the existence of such an \(F\) at \(R=2\sqrt{d-1}\) has not been proved here. Asserting that existence would restate the unresolved signing conjecture rather than resolve it.

## Part V. Limitations of local spectral optimization

These are obstructions to particular proof strategies. They do not disprove
the existence of a Ramanujan signing of a Ramanujan base.

### 1. Any fixed number of edge flips can be trapped above the threshold

**Proposition.** For every integer \(r\ge1\), there is a complete graph
\(G=K_N\) and a signing \(S\) with
\[
\|S\|>2\sqrt{N-2},
\]
such that changing at most \(r\) edge signs never strictly lowers its norm.
The base is connected, nonbipartite and Ramanujan.

**Proof.** Set \(t=2r+1\), and choose a power of two \(k\ge8t^2\).
Let \(H\) be the symmetric Sylvester Hadamard matrix of order \(k/2\),
so \(H^2=(k/2)I\). Define
\[
B=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\otimes H.
\]
This is a symmetric sign matrix of order \(k\), with
\[
B\mathbf1=0,\qquad \|B\|=\sqrt{2k}.
\]
Partition the vertices of \(K_{tk}\) into \(t\) blocks of size \(k\).
Sign every within-block edge positively and every off-diagonal block by
\(B\). The resulting signed adjacency matrix is
\[
S=I_t\otimes(J_k-I_k)+(J_t-I_t)\otimes B.
\]
On the \(t\)-dimensional subspace of block-constant vectors, \(S\) acts as
\((k-1)I\). On its orthogonal complement it acts as
\(-I+(J_t-I_t)\otimes B\), whose norm is at most
\[
1+(t-1)\sqrt{2k}\le1+k/2\le k-1.
\]
Thus \(\|S\|=k-1\). Since \(k>4t+2\),
\[
(k-1)^2-4(tk-2)=k\bigl(k-4t-2\bigr)+9>0,
\]
so this norm exceeds the degree-\((tk-1)\) Ramanujan threshold.

Changing at most \(r\) edge signs involves vertices in at most \(2r\)
blocks. At least one block is untouched. Its indicator vector remains an
eigenvector with eigenvalue \(k-1\): all cross-block row sums into that block
are zero and no relevant matrix entry has changed. The new norm is therefore
at least \(k-1\).

Finally, the nontrivial eigenvalues of \(K_{tk}\) are all \(-1\), so the base
is Ramanujan. \(\square\)

The proposition rules out a conclusion of the form "every signing with no
improving move involving at most r edges is Ramanujan", for any fixed r.
It does not rule out crossing plateaux, optimizing a different objective, or
global norm minimization.

### 2. Fixed even moments can carry no signing information

**Lemma.** If \(G\) has girth greater than \(2k\), then
\(\operatorname{tr}(S^{2j})\) is independent of its edge signing for every
\(j\le k\).

**Proof.** Any closed walk of length at most \(2k\) can be reduced to the
empty walk by deleting consecutive traversals of an edge in opposite
directions. Otherwise a nonempty reduced closed walk would contain a cycle
of length at most \(2k\). Every deletion removes two copies of the same
edge sign. Thus the sign product of every contributing walk is one.
\(\square\)

In particular, when this girth condition holds, even the all-positive
signing is a global minimizer of every objective formed from the first k
even moments. In a d-regular graph with d>=3 that signing has norm d, above
the Ramanujan threshold. A moment proof must therefore use lengths that
actually detect the graph's cycles; a fixed finite set of moments does not
in itself provide the desired norm certificate.

### 3. Exact local optimality for a smooth spectral objective

For \(z>0\), define
\[
F_z(s)=\operatorname{tr}\cosh(zS).
\]
Its finite Fourier expansion on the sign cube can be written as
\[
F_z(s)=\sum_{F\subseteq E}c_F(z)\chi_F(s),
\qquad \chi_F(s)=\prod_{e\in F}s_e,
\qquad c_F(z)\ge0.
\]
The coefficient \(c_F(z)\) sums \(z^{2j}/(2j)!\) over closed walks whose
odd-traversal edge set is F. Such F must be Eulerian and have even cardinality.
The series is absolutely convergent, so grouping by the finitely many F is
valid.

Flipping edge e gives the exact identity
\[
F_z(s^{(e)})-F_z(s)
=-2\sum_{F\ni e}c_F(z)\chi_F(s).
\]
Therefore a local minimum under single-edge flips is characterized by
\[
\sum_{F\ni e}c_F(z)\chi_F(s)\le0\qquad(e\in E).
\]
Summing these necessary inequalities gives
\[
\sum_F |F|c_F(z)\chi_F(s)\le0.
\]
This weighted correlation inequality does not by itself bound the unweighted
sum \(F_z(s)-c_\varnothing(z)\). At the unsigned point, the Ramanujan
hypothesis gives
\[
\sum_F c_F(z)=F_z(+)
\le\cosh(zd)+(n-1)\cosh(zR),
\qquad R=2\sqrt{d-1}.
\]
This bounds the sum of the nonnegative coefficients but does not control the
signed correlations in the local-optimality conditions. No implication from
these displayed conditions to \(\|S\|\le R\) is established here.

### 4. Why the unconditioned smooth average fails at large parameter

Let G be connected, nonbipartite and d-regular, and put
\(\beta=|E|-|V|+1\). Under uniform edge signs, the balanced switching class
and the antibalanced switching class each have probability \(2^{-\beta}\).
They are distinct because G is nonbipartite. Their spectra are those of A
and -A, respectively, and hence both have the same F_z value. Therefore
\[
c_\varnothing(z)=\mathbb E_s F_z(s)
\ge2^{1-\beta}F_z(+)
\ge2^{1-\beta}\cosh(zd).
\]
For d>=3, d>R, so this lower bound eventually exceeds
\(n\cosh(zR)\). Consequently a bound on the unconditioned mean of this
objective cannot certify the exact Ramanujan radius by sending z to infinity.
This does not rule out a suitably selected or reweighted signing family.

### 5. A perfect matching alone does not specify a useful signing

In the Petersen graph every perfect matching leaves two 5-cycles, with all
matching edges joining the two cycles. To check this directly, label the
outer cycle by a_i, the inner star by b_i, and the spokes by a_i b_i, with
indices modulo five. A perfect matching uses an odd number of spokes. Three
spokes would leave two indices adjacent both in the outer cycle (difference
plus or minus one) and the inner star (difference plus or minus two), which
is impossible. Thus there are the all-spoke matching and five matchings
with a single spoke. Up to rotation, the latter is
\[
\{a_0b_0,a_1a_2,a_3a_4,b_2b_4,b_1b_3\}.
\]
Its complementary cycles are
\[
(a_0,a_1,b_1,b_4,a_4),\qquad
(a_2,a_3,b_3,b_0,b_2).
\]
Every listed matching edge crosses this pair of cycles, as do the spokes
in the all-spoke case.

Signing exactly the matching edges negatively is therefore a cut signing. It is
switching-equivalent to the unsigned adjacency matrix, with norm 3, above
\(2\sqrt2\). Thus even when the unsigned Ramanujan condition guarantees a
perfect matching, negating all edges of a chosen matching does not suffice.

For any cubic graph with perfect matching adjacency P and complementary
2-factor adjacency C, the identity
\[
(C-P)^2=2(C^2+I)-(C+P)^2
\]
also shows the difficulty with a direct estimate: the unsigned Ramanujan
condition bounds \((C+P)^2\) above on the nonconstant subspace, while this
identity would need lower information to control \((C-P)^2\) above.

## Part VI. What the unsigned Ramanujan inequality does force

Let \(A\) be the unsigned adjacency matrix of a connected \(d\)-regular Ramanujan graph, with \(R=2\sqrt{d-1}\) and \(d\ge3\). In operator order,

\[
A\preceq RI+\frac{d-R}{n}J.
\]

Let \(S\) be any signing, and suppose \(Sx=\theta x\), with \(\|x\|_2=1\) and \(|\theta|>R\). Put \(u=|x|\) entrywise. The eigenvector equation and the triangle inequality give

\[
Au\ge|\theta|u
\]

coordinatewise. Consequently,

\[
|\theta|\le u^{\mathsf T}Au
\le R+\frac{d-R}{n}\|u\|_1^2.
\]

Thus

\[
\boxed{\frac{\|x\|_1^2}{n}\ge\frac{|\theta|-R}{d-R}.}
\]

If \(x\) is supported on a vertex set \(W\), Cauchy–Schwarz further gives

\[
\boxed{\frac{|W|}{n}\ge\frac{|\theta|-R}{d-R}.}
\]

This is a direct, unconditional consequence of the unsigned spectral hypothesis for every possible signed outlier. However, its right-hand side tends to zero as the outlier approaches R. It does not eliminate an arbitrarily small violation of the sharp threshold and does not choose signs.

## Verification and remaining problem

The complete finite certificates are in `verify_endpoint_path_obstruction.py` and `squared_interlacing_obstruction.py`. Both require Python 3 and SymPy. They check the displayed characteristic polynomials, rational root intervals, positive leading principal minors, extension-cost tables, switching-class histogram, and the uniform and biased discriminants. All checks passed. The insertion theorem and the finite-rank inertia theorem were independently audited algebraically.

The constructive insertion theorem assumes a resolvent condition stronger than the partial norm bound. The strict dead end proves that partial norm control alone cannot preserve extendibility. The finite-rank theorem supplies an exact test for coordinated changes but does not select the required edge set. The squared-polynomial example excludes an otherwise natural independent-sign interlacing scheme.

The outstanding task is therefore genuinely global: derive from the unsigned Ramanujan inequality an invariant or correlated sign-selection argument that guarantees a fully signed matrix at radius R. No such guarantee is proved in these notes. In particular, these notes should not be cited as a proof of the Ramanujan-base signing conjecture.
