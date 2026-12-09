# Marked edge cut

## 2. A new reduction: cut the spanning tree at one marked edge

There is a more promising approach than expanding the four-component grove identities directly.

It reduces the third moment to **first and second moments of two smaller spanning-tree problems**.

### Proposition — Conditional bridge decomposition

Fix a boundary edge $f_i=v_iv_{i+1}$, and condition on $I_i=1$.

Delete $f_i$ from the uniform spanning tree. This produces two components with vertex sets $A,B$, containing respectively

$$
u,v_i\in A,
\qquad
v_{i+1},v\in B.
$$

Conditional on $A,B$, the trees $T_A,T_B$ are independent uniform spanning trees of the induced graphs $J[A]$ and $J[B]$.

Define

$$
\begin{aligned}
Y^-&=\#\{j<i:f_j\in\operatorname{Path}_{T_A}(u,v_i)\},\\
Y^+&=\#\{j>i:f_j\in\operatorname{Path}_{T_B}(v_{i+1},v)\}.
\end{aligned}
$$

Then

$$
\boxed{Y=1+Y^-+Y^+.}
\tag{2}
$$

Moreover,

$$
\boxed{
\begin{aligned}
\mathbb E[(Y-1)_2\mid I_i=1,A,B]
={}&\mathbb E[(Y^-)_2\mid A]\\
&+\mathbb E[(Y^+)_2\mid B]\\
&+2\mathbb E[Y^-\mid A]\mathbb E[Y^+\mid B].
\end{aligned}
}
\tag{3}
$$

**Proof.** Every tree containing $f_i$ on its $u$\-to-$v$ path is obtained uniquely by choosing the two components and a spanning tree of each induced graph, then joining them by $f_i$. For a fixed partition, every pair of trees has equal weight. This proves conditional independence.

The planar ordering property guarantees that boundary edges used before $f_i$ have smaller indices, and those used afterward have larger indices, proving (2).

Finally,

$$
(a+b)_2=(a)_2+(b)_2+2ab.
$$

Apply this identity to $Y^-+Y^+$ and use conditional independence. $\square$

### Corollary — A recursive cubic identity

Since

$$
(Y)_3=\sum_i I_i(Y-1)_2,
$$

we obtain

$$
\boxed{
\begin{aligned}
\mathbb E(Y)_3
=\sum_i p_i\,\mathbb E_{A,B\mid I_i=1}
\bigl[
&\mathbb E_A(Y^-)_2\\
&+\mathbb E_B(Y^+)_2\\
&+2\mathbb E_A Y^-\,\mathbb E_B Y^+
\bigr].
\end{aligned}
}
\tag{4}
$$

This is an exact identity, and it is potentially much more useful than the eight-terminal grove expansion.

Instead of evaluating a complicated four-component grove probability directly, we can study two independent conditional UST paths, each requiring only first- and second-moment estimates.

The difficulty is that the random induced domains $J[A]$ and $J[B]$ need not retain the regularity of the original square-lattice electrical domain. Thus Proposition 6.2 cannot simply be reapplied without further work.

## 3. A precise sufficient condition for the cubic bound

The decomposition suggests the following local estimate.

Conditional second-moment target — not yet proved

For square-lattice-derived networks of Proposition 6.2, can we establish, uniformly in $i$,

$$
\boxed{
\mathbb E[(Y-1)_2\mid I_i=1]
\le
C\left(
E+\log\frac{\theta}{p_i}
\right)^2,
}
\tag{5}
$$

where $\theta=\min(1,E)$ and $p_i>0$ is the electrical current through the corresponding dual boundary edge?

This is a meaningful local problem. The logarithmic correction arises naturally from the paper's square-tiling response-conductance estimate, which controls a vertex split by the logarithm of the inverse local current.

Crucially, (5) would imply the desired third-moment bound by an elementary argument.

### Lemma — Current-weighted logarithmic moments

Let $p_1,\ldots,p_m\in(0,\theta]$, with $\sum_i p_i=E$. Set

$$
L_i=\log\frac{\theta}{p_i},
\qquad
w_i=\frac{p_i}{E}.
$$

For any $t\ge0$,

$$
\begin{aligned}
\sum_{i:L_i>t}w_i
&=\frac1E\sum_{i:p_i<\theta e^{-t}}p_i\\
&\le\min\left(1,\frac{m\theta}{E}e^{-t}\right).
\end{aligned}
$$

Writing $b=\log(m\theta/E)\ge0$, integration of this tail gives

$$
\boxed{
\sum_iw_iL_i^2
\le b^2+2b+2.
}
\tag{6}
$$

Hence, by (5),

$$
\begin{aligned}
\mathbb E(Y)_3
&=\sum_i p_i\mathbb E[(Y-1)_2\mid I_i=1]\\
&\le CE\sum_i w_i(E+L_i)^2\\
&\le C'E\left(E+1+\log\frac{m\theta}{E}\right)^2.
\end{aligned}
$$

Therefore we have proved the following conditional implication.

**If (5) holds, then**

$$
\boxed{
\mathbb EY^3
\le C E\left(E+1+\log\frac{m\theta}{E}\right)^2.
}
\tag{7}
$$

Here we also use the paper's second-moment bound to control the lower factorial-moment terms.

In the one-scale sandpile application,

$$
E\ge c\log r,\qquad m\le Cr^2,
$$

so $\log(m\theta/E)=O(E)$. Consequently, (7) gives exactly

$$
\boxed{\mathbb EY^3\le C'E^3.}
$$

The remaining task is to prove (5), or a suitably averaged variant. This is a more focused objective than handling all four-component groves at once.
