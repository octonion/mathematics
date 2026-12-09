# The cubic simplex Gram calculation

The one-variable Gram calculation is an auxiliary result. The general collision estimate for cubic approximation remains open.

The $m=1$ test actually succeeds, in a stronger form than the raw numerical Gram comparison suggested. There is an **adapted arithmetic column frame in which the three cubic conjugate full-Gram determinants are exactly equal**.

The qualification is important: this settles the $m=1$ noncancellation mechanism, but it does **not** by itself close $\mu(\log2/\sqrt[3]2)=2$, because the large-dimensional collision step uses parameters for which the $m=1$ flattening mechanism eventually ceases to be available.

## 1. The $m=1$ matrix

Write

$$
x_j=2^j,\qquad 0\le j<K,
$$

and let $y=\alpha p/q$, with $\alpha=\sqrt[3]2$. For one transverse variable the interpolation entries are

$$
A_H(y)_{(j,s,b),(h,a)}
=
[t^su^b]\,
x_j^h(1+t)^h
\bigl(jy+G(t)+u\bigr)^a,
\tag{1}
$$

with

$$
w_0h+wa\le H,
\qquad
v_0s+\frac w\theta b<H.
\tag{2}
$$

This is precisely the actual coefficient-matrix architecture in the formalized logarithm-two argument.

Put

$$
v_1=\frac w\theta .
$$

The crucial condition will be the existence of an integer $L$ satisfying

$$
\boxed{Lv_0\ge v_1,\qquad (KL-1)w_0\le w.}
\tag{3}
$$

Equivalently, asymptotically in the successively chosen weight $w$,

$$
v_0>\frac{K w_0}{\theta}.
\tag{4}
$$

---

# 2. Hermite-flatten the centre motion

Choose the unique polynomial $J_L(Y)\in\mathbf Q[Y]$, of degree $<KL$, satisfying

$$
J_L(x_j)=j,
\tag{5}
$$

and

$$
J_L^{(r)}(x_j)=0,
\qquad 1\le r<L,\quad 0\le j<K.
\tag{6}
$$

This is ordinary confluent Hermite interpolation at the distinct rational points $1,2,\ldots,2^{K-1}$.

Hence

$$
J_L(x_j(1+t))
=
j+\delta_j(t),
\qquad
\operatorname{ord}_t\delta_j\ge L.
\tag{7}
$$

Because of (3),

$$
\operatorname{wt}\delta_j
\ge Lv_0\ge v_1.
\tag{8}
$$

This is the key inequality.

Now replace $X$ by the **centred coordinate**

$$
Z_y=X-yJ_L(Y).
\tag{9}
$$

Because

$$
w_0\deg J_L\le w,
$$

both $X$ and $yJ_L(Y)$ have weighted column degree at most $w$. Consequently

$$
Y^h Z_y^a,
\qquad
w_0h+wa\le H,
\tag{10}
$$

form another basis of exactly the same polynomial column space. The change from $X^a$ to $Z_y^a$ is triangular in $a$.

At the $j$-th interpolation centre,

$$
\begin{aligned}
Z_y
&=
jy+G(t)+u-yJ_L(x_j(1+t))\\
&=
G(t)+u-y\delta_j(t).
\end{aligned}
\tag{11}
$$

So the large algebraic centre $jy$ has disappeared completely.

---

# 3. Conjugation becomes a high-weight row shear

Let

$$
\sigma_0(\alpha)=\alpha,\qquad
\sigma_1(\alpha)=\omega\alpha,\qquad
\sigma_2(\alpha)=\omega^2\alpha,
$$

with $\omega^3=1$.

At $\sigma_k$, use the conjugate column basis

$$
Y^h Z_{\omega^k y}^a
=
Y^h\bigl(X-\omega^k yJ_L(Y)\bigr)^a.
$$

Equation (11) becomes

$$
G(t)+u-\omega^k y\delta_j(t).
\tag{12}
$$

Between two embeddings $k,\ell$, make the row-coordinate substitution

$$
u\longmapsto
u+
(\omega^k-\omega^\ell)y\delta_j(t).
\tag{13}
$$

Every monomial of the added series has weight at least $v_1$. Therefore replacing one occurrence of $u$, itself of weight $v_1$, by that series can never lower weighted order.

Hence (13) preserves the ideal

$$
\left\langle
t^su^b:
v_0s+v_1b\ge H
\right\rangle
$$

and induces an automorphism

$$
T_{k\ell,H}
$$

of the finite weighted jet quotient.

Its inverse is obtained by changing the sign. Moreover its matrix in the monomial jet basis is unitriangular, so

$$
\boxed{\det T_{k\ell,H}=1.}
\tag{14}
$$

Thus, if $A_H^{(k)}$ denotes the entire interpolation matrix at the $k$-th embedding **written in the conjugate adapted column basis**, then

$$
\boxed{
A_H^{(\ell)}
=
T_{k\ell,H}\,A_H^{(k)}.
}
\tag{15}
$$

No column transformation remains.

This is the point that was missing from the earlier Kummer approach: by centring the *arithmetic column lattice* first, conjugation is pushed entirely into a filtration-preserving row shear.

---

# 4. Exact full-Gram equality

Let

$$
\mathcal G_H^{(k)}
=
A_H^{(k)}A_H^{(k)*}.
$$

From (15),

$$
\mathcal G_H^{(\ell)}
=
T_{k\ell,H}\,
\mathcal G_H^{(k)}
T_{k\ell,H}^*.
$$

Therefore

$$
\det\mathcal G_H^{(\ell)}
=
|\det T_{k\ell,H}|^2
\det\mathcal G_H^{(k)}
=
\det\mathcal G_H^{(k)}.
$$

Hence

$$
\boxed{
\det\mathcal G_H^{(0)}
=
\det\mathcal G_H^{(1)}
=
\det\mathcal G_H^{(2)}.
}
\tag{16}
$$

Equivalently, for the full Plücker vectors in these adapted bases,

$$
\boxed{
\|\mathbf p_H^{(0)}\|_2
=
\|\mathbf p_H^{(1)}\|_2
=
\|\mathbf p_H^{(2)}\|_2.
}
\tag{17}
$$

So the $m=1$ full-Gram asymptotic is actually an **exact equality**, not merely

$$
\ell_1-\ell_0=o(M_HH).
$$

---

# 5. This is compatible with the arithmetic lattice

The adapted frame can be made integral.

Choose $d_L\in\mathbf Z_{>0}$ such that

$$
d_LJ_L(Y)\in\mathbf Z[Y].
$$

Define

$$
\mathcal Z
=
d_L\bigl(qX-\alpha pJ_L(Y)\bigr).
\tag{18}
$$

Then

$$
\mathcal Z\in\mathcal O_F[Y,X],
\qquad
F=\mathbf Q(\alpha),
$$

because $\alpha$ is an algebraic integer.

The columns

$$
Y^h\mathcal Z^a
\tag{19}
$$

are obtained triangularly from $Y^hX^a$, with diagonal factor

$$
(d_Lq)^a.
$$

Thus they incorporate precisely the denominator-clearing $q^a$ which appeared in the original arithmetic argument, plus the fixed Hermite denominator $d_L^a$.

At the embedding $\sigma_k$,

$$
\mathcal Z^{\sigma_k}
=
d_Lq
\left(
G(t)+u-\omega^k y\delta_j(t)
\right).
\tag{20}
$$

The common rational factor $d_Lq$ is identical at all embeddings. Consequently the exact Gram equality (16) survives denominator clearing.

After the usual LCM clearing for $G$, the full Plücker vector is integral over $\mathcal O_F$. If it is nonzero—and eventual full row rank is already supplied by the interpolation theorem—choose any nonzero Plücker coordinate $z_I$.  Then

$$
|z_I^{(0)}z_I^{(1)}z_I^{(2)}|
=
|N_{F/\mathbf Q}(z_I)|
\ge1.
$$

Since all three full Plücker norms are equal,

$$
|z_I^{(k)}|\le\|\mathbf p_H^{(k)}\|_2=L_H,
$$

and therefore

$$
1\le L_H^3.
$$

Hence

$$
\boxed{\|\mathbf p_H^{(0)}\|_2\ge1.}
\tag{21}
$$

There are only $\binom{N_H}{M_H}$ coordinates, so some distinguished-real minor satisfies

$$
|\Delta_{H,I}|
\ge
\binom{N_H}{M_H}^{-1/2}.
$$

Since $M_H,N_H\asymp H^2$,

$$
\log\binom{N_H}{M_H}=O(M_H)=o(M_HH).
$$

Thus the $m=1$ adapted construction gives the optimal one-place lower bound

$$
\boxed{
\log|\Delta_{H,I}|
\ge-o(M_HH).
}
\tag{22}
$$

No degree-three norm loss occurs.

---

# 6. Cost of using the adapted columns analytically

We also need to know whether these new columns destroy the analytic collision estimate.

They do not, at leading order.

For the normalized column

$$
P_{h,a}^{(y)}
=
Y^h\bigl(X-yJ_L(Y)\bigr)^a,
$$

the coefficient norm is bounded by

$$
\|P_{h,a}^{(y)}\|_1
\le
(1+|y|\|J_L\|_1)^a.
\tag{23}
$$

For fixed $K$ and bounded $y$, ordinary Hermite interpolation gives

$$
\log\bigl(1+\|J_L\|_1\bigr)
\le C_K L.
\tag{24}
$$

One elementary proof constructs the cardinal Hermite polynomials from

$$
\prod_{r\ne j}
\left(\frac{Y-x_r}{x_j-x_r}\right)^L
$$

and a truncated inverse Taylor series; all binomial coefficients involved are bounded exponentially in $L$.

Since

$$
a\le\frac Hw,
$$

the additional logarithmic column-growth cost is

$$
C_K\frac{HL}{w}.
\tag{25}
$$

Take

$$
L=\left\lceil\frac{w}{\theta v_0}\right\rceil.
$$

Then

$$
\frac Lw
\le
\frac1{\theta v_0}+\frac1w.
$$

So the adapted-frame penalty is only

$$
\boxed{
H\,O_K\!\left(\frac1{v_0}+\frac1w\right).
}
\tag{26}
$$

This is exactly the correct type of error for the separated-weight determinant method.

The analytic collision machinery is column-linear; the formalized logarithm-two proof already expands the same selected determinant for arbitrary chosen admissible columns once their weighted support and growth are controlled.

---

# 7. Feasibility in $m=1$

Condition (3) is feasible iff, asymptotically,

$$
\frac{w}{\theta v_0}
<
\frac{w}{K w_0},
$$

i.e.

$$
\boxed{v_0>\frac{K w_0}{\theta}.}
\tag{27}
$$

For the specialization of the original parameter formula to $m=1$,

$$
v_0=2K\theta w_0.
$$

Therefore (27) becomes

$$
2\theta^2>1,
$$

or

$$
\boxed{\theta>1/\sqrt2.}
\tag{28}
$$

The scalar construction may certainly choose $\theta$ sufficiently close to $1$, so the $m=1$ test passes. The original proof indeed fixes the scalar parameters first and only afterwards chooses the approximation weights and finally lets $H\to\infty$.

---

# 8. But this still does not close the cubic irrationality exponent

Here is the important negative part.

The actual proof of exponent $2$ gets its huge collision saving by sending the auxiliary dimension $m$ large. Its parameter choice is

$$
v_0=2K\theta^m w_0.
\tag{29}
$$

The Hermite-flattening criterion in any coordinate remains

$$
v_0>\frac{K w_0}{\theta}.
$$

Combining with (29) requires

$$
2\theta^{m+1}>1.
\tag{30}
$$

But in the large-$m$ regime used to make the collision term diverge,

$$
\theta^{m+1}\longrightarrow0.
$$

Thus (30) eventually fails.

So the decisive test has produced a very clean diagnosis:

$$
\boxed{
\begin{array}{c}
m=1:\ \text{arithmetic conjugate noncancellation can be made exact};\\[1mm]
m\gg1:\ \text{the simple $Y$-Hermite flattening is too expensive}.
\end{array}}
$$

The earlier tensor obstruction was therefore **not** the fundamental problem. The actual obstruction is quantitative: in high dimension there is insufficient $Y$-degree budget to make the conjugate shift simultaneously

1. flat enough to preserve the weighted row filtration, and
2. low-degree enough to preserve the weighted column simplex.

That is much more informative.

The next target is now precise: find a **multivariate flattening** in the large-$m$ separated-weight simplex which realizes the same construction at weighted cost $<w_i$ without requiring $v_0>K w_0/\theta$. If the successively separated $X_1,\ldots,X_{i-1}$ directions can be used to manufacture the high-order flat interpolants for $X_i$, the exact $m=1$ argument above would extend to the regime where the collision saving diverges—and that would close the cubic case.
