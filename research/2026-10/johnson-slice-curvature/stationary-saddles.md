# Stationary saddles

## 1. The proposed strict lemma is false

Recall

$$
F_\sigma(w)
=
\mathbb E\Phi\!\left(\frac{w(S)-p}{\sigma}\right),
\qquad
S\sim\binom{[n]}k,
\qquad
p=\frac kn,
$$

and write

$$
t=w(S)-p,\qquad H(t)=h_\sigma'(t)
=\frac1{\sigma\sqrt{2\pi}}e^{-t^2/(2\sigma^2)}.
$$

The proposed lemma was that at a nonuniform stationary point, with $I$ the minimum block,

$$
\boxed{
\mathbb E\left[
tH(t)
\left(\frac Mr-\frac Lq\right)^2
\right]>0.
}
\tag{T}
$$

This is false even with **full support**, so reservoir conditioning cannot repair it.

### Exact counterexample family

Let

$$
n=2r,\qquad r>k,
$$

split the coordinates into two equal blocks

$$
[n]=I\sqcup J,\qquad |I|=|J|=r,
$$

and take

$$
w_i=a\quad(i\in I),
\qquad
w_j=b\quad(j\in J),
$$

where

$$
0<a<b,\qquad a+b=\frac1r.
\tag{1}
$$

Since $r(a+b)=1$, this is a probability vector.

Put

$$
\delta=b-a>0,
\qquad
M=|S\cap I|.
$$

Because $L=k$ at full support,

$$
\begin{aligned}
t
&=aM+b(k-M)-\frac{k}{2r}\\
&=\delta\left(\frac k2-M\right).
\end{aligned}
\tag{2}
$$

Now

$$
M\sim\operatorname{Hypergeom}(2r,r,k),
$$

so

$$
\Pr(M=m)=\Pr(M=k-m).
\tag{3}
$$

Under $m\mapsto k-m$,

$$
t\mapsto-t.
$$

Since $H$ is even,

$$
H(t)=H(-t).
\tag{4}
$$

The minimum-block factor is

$$
\frac Mr-\frac Lq
=
\frac Mr-\frac{k}{2r}
=
\frac{M-k/2}{r},
$$

whose square is invariant under $M\mapsto k-M$. Consequently the summand in (T) is odd under this involution:

$$
tH(t)
\left(\frac Mr-\frac{k}{2r}\right)^2
\mapsto
-
tH(t)
\left(\frac Mr-\frac{k}{2r}\right)^2.
$$

Hence

$$
\boxed{
\mathbb E\left[
tH(t)
\left(\frac Mr-\frac Lq\right)^2
\right]=0.
}
\tag{5}
$$

So strict positivity fails.

For the sharp MMS boundary $n=4k$, simply take $r=2k$. Thus the obstruction occurs exactly where we most need the argument.

---

# 2. These vectors really are stationary

This is not merely a cancellation at arbitrary points.

By symmetry inside each block,

$$
\partial_iF_\sigma
=
\frac1r\,\mathbb E[M H(t)]
\qquad(i\in I),
$$

whereas

$$
\partial_jF_\sigma
=
\frac1r\,\mathbb E[(k-M)H(t)]
\qquad(j\in J).
$$

Using (3) and the evenness of $H$,

$$
\mathbb E[M H(t)]
=
\mathbb E[(k-M)H(t)].
$$

Therefore

$$
\boxed{
\partial_1F_\sigma=\cdots=\partial_nF_\sigma.
}
\tag{6}
$$

Every point of the one-parameter family (1) is a relative-interior stationary point.

In fact,

$$
\Phi(z)+\Phi(-z)=1
$$

and (3) imply

$$
\boxed{F_\sigma(w)=\frac12}
\tag{7}
$$

throughout this entire two-level line. Thus the collective direction transferring mass between the two blocks is genuinely flat.

This explains exactly why (T) vanished.

---

# 3. But the stationary points are saddles

The missing negative curvature occurs by **splitting the larger block**, not by collectively moving the minimum block.

Choose distinct $j,h\in J$ and

$$
v=e_j-e_h.
$$

The Hessian identity gives

$$
D_v^2F_\sigma
=
-\frac1{\sigma^2}
\mathbb E\left[
tH(t)(X_j-X_h)^2
\right].
\tag{8}
$$

We will prove the expectation on the right is strictly positive.

Only subsets containing exactly one of $j,h$ contribute. Conditional on $X_j\ne X_h$, let again

$$
M=|S\cap I|.
$$

Ignoring a common positive normalization, the number of such subsets having $M=m$ is

$$
c_m=
\binom rm
\binom{r-2}{k-1-m}.
\tag{9}
$$

The corresponding threshold displacement remains

$$
t_m=\delta\left(\frac k2-m\right).
\tag{10}
$$

Pair $m$ with $k-m$. Because

$$
t_{k-m}=-t_m,
\qquad
H(t_{k-m})=H(t_m),
$$

we only need compare $c_m$ and $c_{k-m}$.

A direct factorial calculation gives

$$
\frac{c_m}{c_{k-m}}
=
\frac{(k-m)(r-k+m)}
     {m(r-m)}.
\tag{11}
$$

For $0<m<k/2$,

$$
\begin{aligned}
&(k-m)(r-k+m)-m(r-m)\\
&\qquad=(r-k)(k-2m)>0,
\end{aligned}
\tag{12}
$$

because $r>k$.

Therefore

$$
c_m>c_{k-m}
\qquad(m<k/2).
\tag{13}
$$

Also the endpoint $m=0$ contributes positively while its would-be partner $m=k$ is impossible after exactly one of $j,h$ has already been selected.

Hence

$$
\begin{aligned}
&\mathbb E[
tH(t)(X_j-X_h)^2]\\
&\quad\propto
\sum_{m<k/2}
(c_m-c_{k-m})
\,
\delta\left(\frac k2-m\right)
H\!\left(\delta\left(\frac k2-m\right)\right)
>0.
\end{aligned}
\tag{14}
$$

Substitution into (8) gives

$$
\boxed{
D_{e_j-e_h}^2F_\sigma<0.
}
\tag{15}
$$

Thus every nonuniform member of (1) is a saddle.

So we have the exact phenomenon

$$
\boxed{
\begin{array}{c}
\text{collective minimum-block curvature}=0,\$$1mm]
\text{within-maximum-block curvature}<0.
\end{array}}
\tag{16}
$$

That is why the previous target was too strong.

---

# 4. There is a more general trace-zero theorem

The counterexample suggests replacing the single-direction lemma by an **indefiniteness argument**.

At any full-support stationary point $w$, stationarity gives

$$
g_i:=\mathbb E[H(t)X_i]=\lambda
\qquad\forall i.
$$

Summing over $i$,

$$
n\lambda
=
k\,\mathbb E H(t),
$$

so

$$
\lambda=p\,\mathbb E H(t).
\tag{17}
$$

On the other hand,

$$
\begin{aligned}
\lambda
&=\sum_iw_ig_i\\
&=\mathbb E[H(t)w(S)]\\
&=p\,\mathbb EH(t)+\mathbb E[tH(t)].
\end{aligned}
$$

Comparing with (17),

$$
\boxed{\mathbb E[tH(t)]=0.}
\tag{18}
$$

Let $P$ denote orthogonal projection onto

$$
\mathbf1^\perp.
$$

The tangent Hessian is

$$
\nabla_T^2F_\sigma
=
-\frac1{\sigma^2}
P\,\mathbb E[tH(t)XX^\top]\,P.
$$

Its trace is

$$
-\frac1{\sigma^2}
\mathbb E[
tH(t)\|PX\|^2].
$$

But every $k$-slice vector satisfies

$$
\|PX\|^2
=
k-\frac{k^2}{n}
=
k(1-p)
$$

deterministically. Hence, using (18),

$$
\boxed{
\operatorname{tr}\bigl(\nabla_T^2F_\sigma\bigr)=0.
}
\tag{19}
$$

Therefore:

> **Full-support trace-zero lemma.**
> At every full-support stationary point of the Gaussian-smoothed MMS functional, the tangent Hessian has trace zero.

Consequently, if the tangent Hessian is nonzero, it cannot be positive semidefinite:

$$
\boxed{
\nabla_T^2F_\sigma\ne0
\quad\Longrightarrow\quad
\text{the stationary point is not a local minimum.}
}
\tag{20}
$$

Equivalently, a full-support local minimum would have to satisfy the much stronger degeneracy condition

$$
\boxed{
\nabla_T^2F_\sigma\equiv0.
}
\tag{21}
$$

This is a better global structural statement than the failed minimum-block inequality.

---

# 5. The corrected target

The right conjectural lemma is therefore not

$$
\text{minimum-block collective direction always has negative curvature}.
$$

The exact counterexample kills that.

The correct form should be a **curvature alternative**:

$$
\boxed{
\begin{array}{l}
\text{At every nonuniform stationary point, either}\$$1mm]
\quad\text{(A) the collective minimum-block direction has negative curvature,}\\
\text{or}\\
\quad\text{(B) some equal-weight block admits a negative splitting direction.}
\end{array}}
\tag{22}
$$

More invariantly, what we actually need is simply

$$
\boxed{
w\text{ nonuniform and stationary}
\quad\Longrightarrow\quad
\exists\,v\perp\mathbf1:
D_v^2F_\sigma<0.
}
\tag{23}
$$

For full support, the trace-zero theorem reduces this further:

$$
\boxed{
w\text{ nonuniform stationary}
\quad\Longrightarrow\quad
\nabla_T^2F_\sigma\not\equiv0.
}
\tag{24}
$$

If (24) can be proved, then (19) immediately produces a negative eigenvalue. No explicit minimum-block direction is needed.

For proper-support faces the reservoir prevents the trace from being zero, so there the corrected minimum-block decomposition is still relevant; but we now know it must include **block-splitting curvatures**, rather than only the collective block-transfer moment.

The equal-half family is especially informative: it is not an exceptional nuisance to discard. It demonstrates exactly which extra Hessian mode the proof must retain.

So the previous target lemma is refuted, but the attack has improved: **full-support MMS smoothing now reduces to proving nonvanishing of the tangent Hessian at a nonuniform stationary point, while the boundary case requires a reservoir-corrected “collective-or-splitting” curvature theorem.**
