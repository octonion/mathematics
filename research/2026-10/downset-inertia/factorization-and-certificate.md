# 3. A useful exact factorization

For a downset $\mathcal F$, let

$$
K_{\mathcal F}(A,B)
=
\mathbf 1_{\{A\cap B=\varnothing\}},
\qquad A,B\in\mathcal F,
$$

be its disjointness matrix.

Let

$$
L_{\mathcal F}(A,C)=\mathbf 1_{\{C\subseteq A\}},
\qquad
\Sigma_{\mathcal F}(C,C)=(-1)^{|C|}.
$$

Because $\mathcal F$ is a downset,

$$
\begin{aligned}
(L_{\mathcal F}\Sigma_{\mathcal F}L_{\mathcal F}^{T})(A,B)
&=
\sum_{C\subseteq A\cap B}(-1)^{|C|}\\
&=
\mathbf1_{\{A\cap B=\varnothing\}}.
\end{aligned}
$$

Hence

$$
\boxed{
K_{\mathcal F}
=
L_{\mathcal F}\Sigma_{\mathcal F}L_{\mathcal F}^{T}.
}
\tag{1}
$$

Since $L_{\mathcal F}$ is triangular with diagonal $1$,

$$
\boxed{
K_{\mathcal F}\text{ is nonsingular,}\qquad
n_+(K_{\mathcal F})=\#\{A\in\mathcal F:|A|\text{ even}\},
}
$$

and similarly the number of negative eigenvalues is the number of odd members.

This tiny identity seems to be exactly the right linear-algebraic analogue of the conserved-row identity in our multinomial proof.

---

# 4. Split at a maximum star

Fix a coordinate $i$. Put

$$
\mathcal S_i=\{A\in\mathcal D:i\in A\},
\qquad
\mathcal T_i=\{A\in\mathcal D:i\notin A\},
$$

and identify the star with

$$
\mathcal E_i
=
\{A\in\mathcal T_i:A\cup\{i\}\in\mathcal D\}.
$$

Thus

$$
|\mathcal E_i|=|\mathcal S_i|=:\alpha.
$$

Both $\mathcal E_i$ and $\mathcal T_i$ are downsets and

$$
\mathcal E_i\subseteq\mathcal T_i.
$$

Now take the rectangular cross-disjointness matrix

$$
B(E,T)=\mathbf1_{\{E\cap T=\varnothing\}},
\qquad
E\in\mathcal E_i,\quad T\in\mathcal T_i.
$$

Its columns indexed by $\mathcal E_i$ contain exactly $K_{\mathcal E_i}$. By (1),

$$
\boxed{\operatorname{rank}B=\alpha.}
\tag{2}
$$

This is already useful: the maximum-star part supplies a full-rank off-diagonal block automatically.

Consider now

$$
M=
\begin{pmatrix}
0&B\\
B^T&C
\end{pmatrix},
\tag{3}
$$

where $C$ is indexed by $\mathcal T_i$ and satisfies

$$
C(A,B)=0\qquad\text{whenever }A\cap B\ne\varnothing.
$$

Then $M$ is a legitimate weighted adjacency matrix of the Kneser graph $\operatorname{Kn}(\mathcal D)$.

Here is the key reduction.

### Saddle-point reduction

If

$$
\boxed{
x^TCx<0
\quad
\text{for every }
0\ne x\in\ker B,
}
\tag{4}
$$

then

$$
\boxed{
n_+(M)=\alpha,\qquad
n_-(M)=|\mathcal T_i|,\qquad
n_0(M)=0.
}
\tag{5}
$$

Indeed, choose coordinates in $\mathbb R^{\mathcal T_i}$ splitting off $\ker B$. Since $B$ has full row rank, the complementary $2\alpha$-dimensional saddle block has inertia $(\alpha,\alpha,0)$, regardless of its lower-right block. Condition (4) supplies another $|\mathcal T_i|-\alpha$ negative directions.

Therefore:

$$
\boxed{
\text{Conjecture I reduces to constructing an edge-supported }
C<0\text{ on }\ker B.
}
\tag{6}
$$

That is a much smaller problem than searching over an arbitrary $|\mathcal D|\times|\mathcal D|$ weighted adjacency matrix.

---

# 5. A nontrivial class where this completely works

There is a particularly clean choice:

$$
C=\pm K_{\mathcal T_i}.
$$

For $x\in\mathbb R^{\mathcal T_i}$, define its upper-zeta transform

$$
y_R=\sum_{\substack{A\in\mathcal T_i\\R\subseteq A}}x_A.
$$

The same factorization gives

$$
x^T K_{\mathcal T_i}x
=
\sum_{R\in\mathcal T_i}(-1)^{|R|}y_R^2.
\tag{7}
$$

But the factorization of $B$ gives something stronger. Since

$$
B(E,A)
=
\sum_{R\subseteq E\cap A}(-1)^{|R|},
$$

and the lower-zeta matrix of $\mathcal E_i$ is invertible,

$$
x\in\ker B
\quad\Longleftrightarrow\quad
y_R=0
\quad\forall R\in\mathcal E_i.
\tag{8}
$$

Consequently, on $\ker B$,

$$
\boxed{
x^T K_{\mathcal T_i}x
=
\sum_{R\in\mathcal T_i\setminus\mathcal E_i}
(-1)^{|R|}y_R^2.
}
\tag{9}
$$

Since the complete zeta transform is invertible, the surviving $y_R$'s cannot all vanish for nonzero $x$.

We therefore get:

> **Parity-boundary theorem.**
> Suppose there is a coordinate $i$ such that every set in
> $$
> \mathcal T_i\setminus\mathcal E_i
> =
> \{A\in\mathcal D:i\notin A,\ A\cup\{i\}\notin\mathcal D\}
> $$
> has the same parity. Then Ellis–Filmus–Friedgut **Conjecture I holds for $\mathcal D$**, with the $i$-star giving the tight inertia bound.

If all those sets have even size, take

$$
C=-K_{\mathcal T_i};
$$

if all have odd size, take

$$
C=K_{\mathcal T_i}.
$$

Equation (9) makes (4) strict, and the saddle-point reduction finishes the proof.

This is not merely a restatement of Chvátal. It provides the actual **weighted adjacency matrix whose inertia certifies the star bound**, which is exactly what Conjecture I requests.

I have not found this partial result in the literature; given that Conjecture I was published only days ago, it may genuinely be new. It still needs an independent audit and a focused prior-art check before being called novel.

There is also a nice combinatorial interpretation. Since $\mathcal E_i$ is a downset within $\mathcal T_i$, its complement $\mathcal T_i\setminus\mathcal E_i$ is upward closed there. If it is parity-pure, it cannot contain a proper containment chain, because adjacent ranks have opposite parity. Thus the obstruction consists only of top boundary faces of a common parity.

---

# 6. The next structural step is stronger

Using the now-proved original Chvátal theorem, one can establish an unexpectedly useful Hall property.

Take $i$ to be a largest star and let $\mathcal J\subseteq\mathcal T_i$ be any intersecting family. Define

$$
N(\mathcal J)
=
\{S\in\mathcal S_i:
S\cap A=\varnothing
\text{ for some }A\in\mathcal J\}.
$$

Then

$$
\boxed{|N(\mathcal J)|\ge|\mathcal J|.}
\tag{10}
$$

Proof: every member of $\mathcal S_i\setminus N(\mathcal J)$ intersects every member of $\mathcal J$, and those star members intersect each other at $i$. Hence

$$
\mathcal J\cup
(\mathcal S_i\setminus N(\mathcal J))
$$

is intersecting. Maximality of the $i$-star gives

$$
|\mathcal J|+\alpha-|N(\mathcal J)|
\le\alpha.
$$

So Hall's theorem gives a disjointness matching from **every intersecting $\mathcal J$** into the maximum star.

This means we can replace the $0/1$ matrix $B$ above by a generic weighted matrix having the same cross-disjointness zero pattern such that

$$
\boxed{
\text{every intersecting set of columns of }B
\text{ is linearly independent}.
}
\tag{11}
$$

Equivalently,

$$
\boxed{
0\ne x\in\ker B
\implies
\operatorname{supp}x
\text{ is not intersecting}.
}
\tag{12}
$$
