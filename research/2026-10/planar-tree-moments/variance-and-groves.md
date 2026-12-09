# Variance and groves

## 1. The exact variance theorem

Let $J$ be a finite connected graph with unit edge conductances, embedded in a closed disk. Suppose

$$
v_0=u,v_1,\ldots,v_m=v
$$

is a simple path along the boundary of the outer face.

Choose a uniform spanning tree $T$ of $J$. Define

$$
I_i=\mathbf1\{v_iv_{i+1}\in\operatorname{Path}_T(u,v)\},
\qquad
Y=\sum_{i=0}^{m-1}I_i.
$$

Let $G$ be the Green function obtained by grounding $v$, and write

$$
\begin{aligned}
E&=G(u,u)=R_{\mathrm{eff}}(u,v),\\
\psi_i&=G(u,v_i),\\
g_i&=G(v_i,v_i),\\
p_i&=\psi_i-\psi_{i+1},\\
W_i&=g_i-\psi_i,\\
r_i&=R_{\mathrm{eff}}(v_i,v_{i+1}).
\end{aligned}
$$

By the transfer-current identity and the planar boundary-path property,

$$
p_i=\mathbb EI_i,\qquad
\sum_i p_i=E.
$$

### Theorem 1 — Exact variance

Under these assumptions,

$$
\boxed{
\operatorname{Var}(Y)
=
\sum_{i=0}^{m-1}
p_i\left[
1-r_i+3(W_i+W_{i+1})
\right].
}
\tag{1}
$$

In particular,

$$
\boxed{
3\sum_i p_i(W_i+W_{i+1})
\le
\operatorname{Var}(Y)
\le
E+3\sum_i p_i(W_i+W_{i+1}).
}
\tag{2}
$$

The formula is a new explicit consequence of the calculations in Lemmas 8.1–8.2; the paper states the upper bound but does not isolate this equality.

### Proof

Write $G_{ij}=G(v_i,v_j)$, and put

$$
Q=\sum_{0\le i<j<m}\mathbb E(I_iI_j).
$$

The signed grove identity (8.2), summed over $i<j$, telescopes to

$$
Q=
\sum_{i=0}^{m-1}
\left(
\psi_i g_{i+1}
-\psi_{i+1}g_i
+p_iG_{i,i+1}
\right).
\tag{3}
$$

This is an exact equality established in the proof of Lemma 8.2.

Since $p_i=\psi_i-\psi_{i+1}$,

$$
\begin{aligned}
&p_i(g_i+g_{i+1})
-\left(\psi_i g_{i+1}-\psi_{i+1}g_i\right)\\
&\qquad=\psi_i g_i-\psi_{i+1}g_{i+1}.
\end{aligned}
$$

Summing and telescoping, with $\psi_0=g_0=E$ and $\psi_m=g_m=0$, gives

$$
Q=\sum_i p_i(g_i+g_{i+1}+G_{i,i+1})-E^2.
\tag{4}
$$

Now the resistance identity is

$$
r_i=g_i+g_{i+1}-2G_{i,i+1}.
$$

Therefore

$$
g_i+g_{i+1}+G_{i,i+1}
=\frac32(g_i+g_{i+1})-\frac12r_i.
$$

Substitute $g_i=\psi_i+W_i$, and observe that

$$
\sum_i p_i(\psi_i+\psi_{i+1})
=\sum_i(\psi_i^2-\psi_{i+1}^2)
=E^2.
$$

Equation (4) becomes

$$
\boxed{
Q=\frac12E^2
+\frac32\sum_i p_i(W_i+W_{i+1})
-\frac12\sum_i p_ir_i.
}
\tag{5}
$$

Finally, $I_i^2=I_i$, so

$$
\mathbb EY^2=\sum_i p_i+2Q=E+2Q.
$$

Subtracting $(\mathbb EY)^2=E^2$ and using (5) proves (1). $\square$

## 2. A particularly nice interpretation using only effective resistances

The quantities $W_i$ admit a simple geometric meaning:

$$
\boxed{
W_i=\frac12\left[
R_{\mathrm{eff}}(u,v_i)
+R_{\mathrm{eff}}(v_i,v)
-R_{\mathrm{eff}}(u,v)
\right].
}
\tag{6}
$$

Indeed,

$$
R_{\mathrm{eff}}(u,v_i)=E+g_i-2\psi_i,
\qquad
R_{\mathrm{eff}}(v_i,v)=g_i.
$$

Thus $2W_i$ is precisely the **triangle-inequality slack in the effective-resistance metric** for the triple $(u,v_i,v)$.

Also, Kirchhoff's theorem gives

$$
r_i=\Pr(v_iv_{i+1}\in T).
$$

Consequently, every summand of (1) is nonnegative:

$$
p_i\ge0,\qquad 1-r_i\ge0,\qquad W_i\ge0.
$$

This yields a useful structural conclusion:

**The variance decomposes into local edge-absence contributions and electrical resistance triangle slacks.**

In particular, if the original graph is itself a path from $u$ to $v$, then $r_i=1$ and $W_i=0$ for every $i$, correctly giving $\operatorname{Var}(Y)=0$.

## 3. Exact formulas for all higher moments

We can extend the calculation to every moment through an exact tree–forest bijection.

The result is valid for arbitrary finite planar graphs satisfying the boundary-path assumptions above.

### Theorem 2 — All factorial moments

Fix indices

$$
0\le i_1<i_2<\cdots<i_k<m
$$

and write $f_j=v_{i_j}v_{i_j+1}$.

Define $k+1$ blocks of boundary vertices:

$$
\begin{aligned}
B_0&=\{u,v_{i_1}\},\\
B_1&=\{v_{i_1+1},v_{i_2}\},\\
&\ \vdots\\
B_{k-1}&=\{v_{i_{k-1}+1},v_{i_k}\},\\
B_k&=\{v_{i_k+1},v\}.
\end{aligned}
\tag{7}
$$

When two vertices in a block coincide, treat the block as a singleton.

Let $Z_{B_0|\cdots|B_k}$ denote the number of spanning forests of $J$ with exactly $k+1$ components, one for each block, such that each component contains precisely the distinguished boundary vertices belonging to its assigned block.

Then

$$
\boxed{
\Pr(I_{i_1}=\cdots=I_{i_k}=1)
=
\frac{Z_{B_0|\cdots|B_k}}{\tau(J)},
}
\tag{8}
$$

where $\tau(J)$ is the number of spanning trees of $J$.

Consequently, for $(Y)_k=Y(Y-1)\cdots(Y-k+1)$,

$$
\boxed{
\mathbb E(Y)_k
=
\frac{k!}{\tau(J)}
\sum_{0\le i_1<\cdots<i_k<m}
Z_{B_0|\cdots|B_k}.
}
\tag{9}
$$

This is an exact identity for every $1\le k\le m$.

### Proof

A geometric observation from Section 8.1 of the paper is essential: any simple path from $u$ to $v$ traverses the boundary edges it uses in increasing index order, always in the forward direction. This follows from planarity, since a backward traversal or an out-of-order traversal would force two disjoint paths to connect alternating boundary terminals.

Suppose $T$ is a spanning tree whose $u$\-to-$v$ path contains the selected edges $f_1,\ldots,f_k$.

Delete those $k$ edges.

Because each lies on the same tree path, the result is a spanning forest with exactly $k+1$ components.

The first contains $u$ and $v_{i_1}$, the next contains $v_{i_1+1}$ and $v_{i_2}$, and so forth. The final component contains $v_{i_k+1}$ and $v$. The component partition is exactly (7).

Conversely, take any forest counted by $Z_{B_0|\cdots|B_k}$.

Adding the edges $f_1,\ldots,f_k$ joins its components consecutively in a chain:

$$
B_0\longleftrightarrow B_1
\longleftrightarrow\cdots
\longleftrightarrow B_k.
$$

The resulting graph is connected and has exactly $|V(J)|-1$ edges, hence is a spanning tree. Its $u$\-to-$v$ path contains all the selected edges.

These operations are inverses. Therefore the number of trees satisfying the joint event is exactly $Z_{B_0|\cdots|B_k}$, proving (8).

Finally,

$$
\binom Yk
=
\sum_{i_1<\cdots<i_k}I_{i_1}\cdots I_{i_k}.
$$

Take expectations and use (8). Since $(Y)_k=k!\binom Yk$, equation (9) follows. $\square$

### Corollary — The complete probability generating function

Define

$$
a_0=1,\qquad
a_k=\frac1{\tau(J)}
\sum_{i_1<\cdots<i_k}Z_{B_0|\cdots|B_k}
\quad(k\ge1).
$$

Then

$$
\boxed{
\mathbb E[z^Y]
=
\sum_{k=0}^m a_k(z-1)^k.
}
\tag{10}
$$

Indeed,

$$
z^Y=\prod_{i=0}^{m-1}\left(1+(z-1)I_i\right),
$$

and expanding the product gives (10).

Even the complete distribution follows:

$$
\boxed{
\Pr(Y=j)=
\sum_{k=j}^m(-1)^{k-j}\binom kj a_k,
\qquad 0\le j\le m.
}
\tag{11}
$$

Thus the hierarchy of grove partition functions determines not just all moments, but the entire law of the boundary-intersection count.

## 4. The third moment explicitly

As the first nontrivial example beyond variance, the third moment becomes

$$
\begin{aligned}
\mathbb EY^3
={}&\mathbb EY\\
&+6\sum_{i<j}\Pr(I_i=I_j=1)\\
&+6\sum_{i<j<k}\Pr(I_i=I_j=I_k=1).
\end{aligned}
$$

Substituting our two-point identity (5) and the new three-point grove formula gives

$$
\boxed{
\begin{aligned}
\mathbb EY^3
={}&3E^2-2E\\
&+9\sum_i p_i(W_i+W_{i+1})\\
&-3\sum_i p_ir_i\\
&+\frac6{\tau(J)}
\sum_{i<j<k}
Z_{B_0|B_1|B_2|B_3}.
\end{aligned}
}
\tag{12}
$$

The four blocks in the last sum are those defined by the particular triple $i,j,k$.

This illustrates exactly what changes at higher orders:

- First moments involve currents.
- Second moments involve three-component grove partition functions, which telescope to effective resistance quantities.
- Third moments involve four-component groves.
- The $k$th factorial moment involves $(k+1)$\-component groves.

The all-minors matrix-tree theorem and planar grove identities provide a route for expressing these higher partition functions through Laplacian minors. But no similarly short resistance-only identity for the third moment follows automatically from the paper's calculations.

## 5. Extension to weighted networks

There is also a useful extension of Theorem 1.

Suppose $J$ has arbitrary positive edge conductances, but all the edges of the chosen boundary path have the same conductance $c>0$.

Let $G$ now be the Green function of the weighted Laplacian, with the same definitions of $E,\psi_i,g_i,W_i,r_i$. Put

$$
p_i=c(\psi_i-\psi_{i+1})=\mathbb EI_i.
$$

The weighted signed grove identity introduces a factor $c^2$ into the two-edge calculation. The same telescoping proof therefore gives

$$
\boxed{
\operatorname{Var}(Y)
=
\sum_i p_i
\left[
1-cr_i+3c(W_i+W_{i+1})
\right].
}
\tag{13}
$$

In particular, the internal conductances need not be equal.

For arbitrary, nonconstant boundary-edge conductances $c_i$, the full factorial-moment theorem continues to hold after weighting each forest by the product of its edge conductances and multiplying each grove numerator in (8) by $\prod_{j=1}^k c_{i_j}$.

The simple telescoped form (13), however, no longer follows when the boundary conductances differ.

## 6. Do these identities give higher-moment concentration?

Not on their own. A small example reveals why.

Consider a cycle $C_{m+1}$, with $u$ and $v$ joined by a boundary path of length $m$ and by one complementary edge.

A uniform spanning tree is obtained by deleting one uniformly chosen cycle edge.

Therefore,

$$
Y=
\begin{cases}
m,&\text{with probability }1/(m+1),\\
0,&\text{with probability }m/(m+1).
\end{cases}
$$

In particular,

$$
\mathbb EY=\frac{m}{m+1},
$$

but for every positive integer $k$,

$$
\boxed{
\mathbb EY^k=\frac{m^k}{m+1}.
}
$$

Hence, while $\mathbb EY$ stays bounded, the higher moments grow like $m^{k-1}$.

This proves that no universal bound of the form

$$
\mathbb EY^k\le C_k(1+\mathbb EY)^k
$$

can hold over all finite planar graphs with a boundary path.

The geometry and local structure of the lattice domains in the sandpile paper must enter any higher-moment estimate.
