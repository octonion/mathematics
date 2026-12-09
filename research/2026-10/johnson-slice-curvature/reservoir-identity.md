# Reservoir identity

## 1. Correct the lost conservation law

Let

$$
A=\operatorname{supp}(w),\qquad |A|=q,
$$

and let

$$
R=|S\cap A^c|,
\qquad
L=|S\cap A|=k-R.
$$

Thus $R$ is the number of sampled points lost into the zero-weight reservoir.

For $i\in A$, define the reservoir-corrected indicator

$$
\boxed{
\widehat X_i=X_i-\frac Lq.
}
\tag{13}
$$

Then, **pointwise**,

$$
\boxed{
\sum_{i\in A}\widehat X_i=0.
}
\tag{14}
$$

Moreover, every tangent direction to the $q$-face satisfies

$$
\sum_{i\in A}v_i=0,
$$

and hence

$$
v\cdot X
=
\sum_{i\in A}v_i\widehat X_i.
\tag{15}
$$

This is the missing conservation law.

Define the symmetric matrix

$$
\boxed{
\Gamma_{ij}
=
\mathbb E\!\left[
t\,h'(t)\widehat X_i\widehat X_j
\right],
\qquad i,j\in A.
}
\tag{16}
$$

By (14),

$$
\boxed{
\sum_{j\in A}\Gamma_{ij}=0
\qquad(i\in A).
}
\tag{17}
$$

So $\Gamma$ is an exact signed Laplacian matrix.

From (12),

$$
\sigma^2D_v^2F_\sigma=-v^\top\Gamma v.
$$

Using (17),

$$
v^\top\Gamma v
=
-\sum_{\{i,j\}\subset A}
\Gamma_{ij}(v_i-v_j)^2.
$$

Therefore:

$$
\boxed{
\sigma^2D_v^2F_\sigma
=
\sum_{i<j,\ i,j\in A}
\Gamma_{ij}(v_i-v_j)^2.
}
\tag{18}
$$

This is the **reservoir-corrected Hessian identity**.

It is the Johnson-slice analogue of the common-row-sum cancellation in our multinomial proof.

---

# 2. Apply it to the minimum block

Let

$$
x=\min_{i\in A}w_i,
\qquad
I=\{i\in A:w_i=x\},
\qquad
r=|I|,
$$

and

$$
J=A\setminus I,\qquad s=q-r.
$$

Write

$$
M=|S\cap I|.
$$

The clean collective perturbation is actually slightly different from the proportional-complement direction I suggested previously:

$$
\boxed{
v_i=\frac{s}{r}\quad(i\in I),
\qquad
v_j=-1\quad(j\in J).
}
\tag{19}
$$

It raises every minimum coordinate equally and lowers every other positive coordinate equally. Of course

$$
\sum_{i\in A}v_i
=
r\frac{s}{r}-s=0.
$$

The advantage is decisive: $v$ is constant on each block, so every within-block term in (18) vanishes. For $i\in I,j\in J$,

$$
v_i-v_j=\frac{s}{r}+1=\frac qr.
$$

Hence

$$
\sigma^2D_v^2F_\sigma
=
\frac{q^2}{r^2}
\sum_{i\in I,j\in J}\Gamma_{ij}.
\tag{20}
$$

But

$$
\sum_{i\in I}\widehat X_i
=
M-\frac{rL}{q},
$$

while by (14)

$$
\sum_{j\in J}\widehat X_j
=
-\left(M-\frac{rL}{q}\right).
$$

Consequently

$$
\begin{aligned}
\sum_{i\in I,j\in J}\Gamma_{ij}
&=
\mathbb E\!\left[
t h'(t)
\left(\sum_{i\in I}\widehat X_i\right)
\left(\sum_{j\in J}\widehat X_j\right)
\right]\\
&=
-\mathbb E\!\left[
t h'(t)
\left(M-\frac{rL}{q}\right)^2
\right].
\end{aligned}
$$

Substituting into (20) gives the sought minimum-block identity:

$$
\boxed{
D_v^2F_\sigma
=
-\frac{q^2}{\sigma^2}
\mathbb E\!\left[
t\,h'(t)
\left(
\frac Mr-\frac Lq
\right)^2
\right].
}
\tag{21}
$$

This is much cleaner than (12).

At a hypothetical local minimum we therefore necessarily have

$$
\boxed{
\mathbb E\!\left[
t\,h'(t)
\left(
\frac Mr-\frac Lq
\right)^2
\right]
\le0.
}
\tag{22}
$$

So to destroy every nonuniform local minimum it is enough to prove the opposite strict inequality from the min-to-large swap tilts.

---

# 3. Why $L/q$ is exactly the reservoir correction

Write

$$
\rho=\frac Lq-p.
$$

Since

$$
\mathbb ER=k-\frac{qk}{n}=(n-q)p,
$$

we have

$$
\boxed{
\rho=\frac{\mathbb ER-R}{q}.
}
\tag{23}
$$

Thus

$$
\frac Mr-\frac Lq
=
\left(\frac Mr-p\right)-\rho.
\tag{24}
$$

If $w$ has full support, $q=n$, then $R=0$, $L=k$, and therefore

$$
\frac Lq=\frac kn=p.
$$

Equation (21) reduces to the ideal full-support expression

$$
\boxed{
D_v^2F_\sigma
=
-\frac{n^2}{\sigma^2}
\mathbb E\!\left[
t h'(t)
\left(\frac Mr-p\right)^2
\right].
}
\tag{25}
$$

For a proper face, the naive centering by $p$ is wrong because the number of active sampled coordinates fluctuates. Replacing $p$ by $L/q$ removes that fluctuation **pointwise**, rather than merely in expectation.

That is precisely the correction we needed.

---

# 4. The originally proposed proportional-complement direction

There is also an exact identity for the direction I originally proposed.

Let

$$
u_I=\frac1r\mathbf1_I,
\qquad
v^\star=u_I-w.
\tag{26}
$$

If

$$
d_j=w_j-x>0,\qquad j\in J,
$$

then

$$
v_i^\star=\frac1r-x\quad(i\in I),
\qquad
v_j^\star=-w_j\quad(j\in J).
$$

Hence

$$
v_i^\star-v_j^\star=\frac1r+d_j
\qquad(i\in I,j\in J),
$$

and

$$
v_j^\star-v_\ell^\star=d_\ell-d_j.
$$

Because the minimum coordinates are symmetric, write $\Gamma_{Ij}$ for $\Gamma_{ij}$, $i\in I$. Equation (18) gives

$$
\boxed{
\begin{aligned}
\sigma^2D_{v^\star}^2F_\sigma
={}&
r\sum_{j\in J}
\Gamma_{Ij}
\left(\frac1r+d_j\right)^2\\
&+
\sum_{\substack{j<\ell\\j,\ell\in J}}
\Gamma_{j\ell}(d_j-d_\ell)^2.
\end{aligned}
}
\tag{27}
$$

There is also a direct scalar form. Since $w(S)=p+t$,

$$
v^\star\cdot X
=
\frac Mr-p-t.
$$

Using (23),

$$
v^\star\cdot X
=
\left(\frac Mr-\frac Lq\right)+\rho-t.
$$

Therefore

$$
\boxed{
D_{v^\star}^2F_\sigma
=
-\frac1{\sigma^2}
\mathbb E\!\left[
t h'(t)
\left(
\frac Mr-\frac Lq+\rho-t
\right)^2
\right].
}
\tag{28}
$$

Equation (27) reveals something important: **the proportional direction was not the optimal choice.** It leaves the uncontrolled $J$-$J$ term

$$
\sum_{j<\ell}\Gamma_{j\ell}(d_j-d_\ell)^2.
$$

The equal-lowering direction (19) annihilates that term identically. So I would replace the earlier proposed strategy with (19).

---

# 5. The within-minimum-block constraint

For $i,h\in I$, use

$$
v=e_i-e_h.
$$

Equation (12) gives

$$
\boxed{
\sigma^2D_{e_i-e_h}^2F_\sigma
=
-\mathbb E\!\left[
t h'(t)(X_i-X_h)^2
\right].
}
\tag{29}
$$

At a local minimum,

$$
\mathbb E[t h'(t)(X_i-X_h)^2]\le0.
\tag{30}
$$

Summing over all pairs $i<h$ in $I$, and using

$$
\sum_{i<h\in I}(X_i-X_h)^2=M(r-M),
$$

we obtain

$$
\boxed{
\mathbb E\!\left[
t h'(t)M(r-M)
\right]\le0.
}
\tag{31}
$$

So the analogue of the first stage of the multinomial minimum-block proof survives exactly.

---

# 6. There is also an exact first-order reservoir correction

Suppose now that $w$ is a local minimum in the **whole simplex**, not merely on its support face.

Let

$$
g_i=\partial_iF_\sigma.
$$

At stationarity on $A$,

$$
g_i=\lambda,\qquad i\in A.
$$

All inactive coordinates have the same derivative by symmetry; call it $\gamma$. The KKT condition for minimization gives

$$
\gamma\ge\lambda.
$$

Put

$$
H_0=\mathbb E[h'(t)],
\qquad
T=\mathbb E[t h'(t)].
$$

Since $\sum_iX_i=k$,

$$
q\lambda+(n-q)\gamma=kH_0.
\tag{32}
$$

On the other hand,

$$
\lambda
=
\sum_iw_i g_i
=
\mathbb E[h'(t)w(S)]
=
pH_0+T.
\tag{33}
$$

Combining (32)–(33),

$$
\boxed{
T
=
-\frac{n-q}{n}(\gamma-\lambda)
\le0.
}
\tag{34}
$$

Thus the failure of

$$
\mathbb E[t h'(t)]=0
$$

on a proper face is **exactly** the inactive-reservoir KKT gap.

For full support $q=n$,

$$
\boxed{\mathbb E[t h'(t)]=0.}
\tag{35}
$$

---

# 7. A strong full-support corollary

Define the pair curvature moments

$$
C_{ij}
=
\mathbb E\!\left[
t h'(t)(X_i-X_j)^2
\right].
\tag{36}
$$

At a local minimum,

$$
C_{ij}\le0
\tag{37}
$$

for every pair, by (29).

But on the fixed $k$-slice,

$$
\sum_{i<j}(X_i-X_j)^2=k(n-k)
$$

deterministically. Therefore

$$
\sum_{i<j}C_{ij}
=
k(n-k)\mathbb E[t h'(t)].
\tag{38}
$$

At a full-support stationary point, (35) gives

$$
\sum_{i<j}C_{ij}=0.
$$

Since every term is nonpositive at a local minimum,

$$
\boxed{
C_{ij}=0
\quad\text{for every }i\ne j.
}
\tag{39}
$$

Hence

$$
D_{e_i-e_j}^2F_\sigma=0
$$

for every pair direction. These directions span the simplex tangent space, and a positive-semidefinite Hessian that vanishes on all of them must vanish on the entire tangent space.

So we have proved:

$$
\boxed{
\text{Every full-support local minimum of }F_\sigma
\text{ has identically zero tangent Hessian.}
}
\tag{40}
$$

In particular, **there is no nondegenerate full-support local minimum**. Every full-support nonuniform stationary point with nonzero Hessian is necessarily a saddle.

That is already a substantive rigidity statement.

---

# 8. What remains to close active-uniformity

The clean target is now extremely specific.

For a nonuniform stationary point, take its minimum block $I$. By (21), it suffices to prove

$$
\boxed{
\mathbb E\!\left[
t h'(t)
\left(\frac Mr-\frac Lq\right)^2
\right]>0.
}
\tag{41}
$$

Then $D_v^2F_\sigma<0$, contradicting local minimality.

For $i\in I,j\in J$, put

$$
d_j=w_j-x>0.
$$

On the exclusive event $X_i=1,X_j=0$, swapping $i,j$ leaves $L$ unchanged and gives the exact Gaussian tilt

$$
\frac{h'(t+d_j)}{h'(t)}
=
\exp\!\left[
-\frac{d_j}{\sigma^2}
\left(t+\frac{d_j}{2}\right)
\right].
$$

Thus the reservoir variable $L/q$—and therefore $\rho$—is **swap invariant**. This is very favorable.

The remaining obstruction is narrower than before: first-order stationarity gives equality of the two exclusive normalizers only after summing over all reservoir levels $L$. It does not presently give the equality **conditional on $L$** that would let us apply the strict log-MGF sign lemma independently at every reservoir level.

So the next lemma I would target is:

$$
\boxed{
\text{an aggregate or conditional-reservoir tilt inequality strong enough to imply (41).}
}
$$

The important advance is that the Hessian algebra itself is now finished: **random active-count centering gives exact row-sum cancellation, the equal-lowering minimum-block direction eliminates all within-complement curvature, and the entire problem reduces to the single signed moment (41).**
