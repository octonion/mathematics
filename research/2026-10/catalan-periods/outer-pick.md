# Outer weighting for mixed interpolation nodes

This working argument estimates a volume after division by a finite Blaschke product and a scalar outer function. It assumes the source interpolant and the stated operator norm bounds. The Pick determinant still contributes a pair interaction. The [later sign correction](green-function-correction.md) records the direction of domain monotonicity and the unresolved joint-energy inequality. Neither this step nor the numerical one-point budget certifies an irrationality exponent for Catalan’s constant.

## 1. Start from OpenAI’s global interpolant

Let $A$ be the real-node sheet columns and $P$ orthogonal projection onto $\operatorname{span}(A)^\perp$. Write
$$
v(z)=(1,z,\ldots,z^{n-1})^T,
\qquad
v^\vee(z)=(z^{n-1},\ldots,1)^T,
$$
and let $h_*$ be OpenAI’s globally holomorphic interpolant, with
$$
h_*(x_i)=c_i x_i^{D_*},
\qquad
\|h_*\|_\infty\ll n.
$$

Define
$$
a(z)=v^\vee(z)+h_*(z)v(z).
$$
At every real node,
$$
a(x_i)=A_i,
$$
so
$$
Pa(x_i)=0.
$$
Consequently, for
$$
B_X(z)=\prod_i\frac{z-x_i}{1-x_i z},
$$
there is a globally analytic vector function $H_X$ with
$$
\boxed{Pa(z)=B_X(z)H_X(z)}
\tag{1}
$$
and polynomial $H^\infty$-norm.

For a free left-type node the actual column is
$$
b(z)=v^\vee(z)+z^{D_*}v(z).
$$
Hence
$$
Pb(z)=B_X(z)\bigl(H_X(z)+f_X(z)K_X(z)\bigr),
\tag{2}
$$
where
$$
K_X(z)=Pv(z),
\qquad
f_X(z)=\frac{z^{D_*}-h_*(z)}{B_X(z)}.
$$

On the two sides of OpenAI’s gluing segment,
$$
f_X=
\begin{cases}
\mathcal C_X,&\Re z<0,\$$2mm]
\mathcal C_X+6F_X,&\Re z>0,
\end{cases}
\qquad
F_X=\frac{z^{D_*}}{B_X(z)}.
\tag{3}
$$

This is exactly the jump Claude has been treating node by node.

## 2. Work on the upper half-disk

Let
$$
\Omega=\{z:|z|<1,\ \Im z>0\}.
$$
All real poles of $f_X$ lie on $\partial\Omega$, so **$f_X$ is analytic in $\Omega$**. Thus there is no intrinsic left/right analytic obstruction once we use the upper half-disk rather than OpenAI’s vertical gluing domains.

Construct the scalar outer function $O_X$ on $\Omega$ with boundary modulus
$$
\boxed{
|O_X(\zeta)|^2=1+|f_X(\zeta)|^2.
}
\tag{4}
$$

Then
$$
\alpha=\frac1{O_X},
\qquad
\beta=\frac{f_X}{O_X}
$$
are analytic in $\Omega$, and on the boundary
$$
|\alpha|^2+|\beta|^2=1.
$$
Hence the row multiplier
$$
(\alpha,\beta):H^2(\Omega)\oplus H^2(\Omega)\to H^2(\Omega)
$$
is contractive.

Using (2),
$$
Pb(z)
=
B_X(z)O_X(z)
\bigl(\alpha(z)H_X(z)+\beta(z)K_X(z)\bigr).
$$

Since $H_X,K_X$ have only polynomial operator norm, the ordinary Pick/Szegő volume argument gives, for **any** collection of free upper-contour nodes $y_1,\ldots,y_m$, regardless of which side of the imaginary axis they occupy,
$$
\boxed{
\begin{aligned}
&\operatorname{vol}
\bigl(Pb(y_1),\ldots,Pb(y_m)\bigr)\\
&\quad\le
n^{O(m)}
\prod_{a=1}^m
|B_X(y_a)O_X(y_a)|
\,
\sqrt{\det[K_\Omega(y_a,y_b)]_{a,b}}.
\end{aligned}}
\tag{5}
$$

This is the mixed configuration lemma we wanted.

There is:

- no Fischer split;
- no loss of left–right pair factors;
- no non-unitary reversal;
- no need to choose a different analytic function for different free nodes.

The lower contour is its conjugate and is identical.

So the **structural mixed left/right gap is closed**.

## 3. What the outer function actually costs

Formula (5) differs from the pure-left Pick estimate only by
$$
\sum_a\log|O_X(y_a)|.
$$

Because $O_X$ is outer,
$$
\boxed{
\log|O_X(y)|
=
\mathcal P_\Omega
\left[
\frac12\log(1+|f_X|^2)
\right](y),
}
\tag{6}
$$
where $\mathcal P_\Omega$ denotes harmonic extension from the boundary.

On the semicircle and negative real diameter, $f_X$ has only polynomial size, so these pieces are $o(n)$. On the positive real diameter,
$$
f_X=\mathcal C_X+6F_X,
$$
and $\mathcal C_X$ is polynomial. Therefore on the $n$-scale
$$
\boxed{
\frac1n\log|O_X(y)|
\le
\mathcal P_\Omega
\left[
\left(\frac1n\log|F_X|\right)_+
\mathbf1_{(0,1)}
\right](y)
+o(1).
}
\tag{7}
$$

Call the right side
$$
\mathscr O_X(y).
$$

The mixed sheet estimate is consequently the already-understood Pick estimate plus the **single scalar one-point field**
$$
\boxed{48\,\mathscr O_X(y)}
\tag{8}
$$
per $N$.

This is stronger than Claude’s proposed outer correction: it is not a heuristic harmonic spreading argument; it follows directly from scalar inner–outer factorization.
