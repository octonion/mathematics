# Swap tilt

## 1. An exact simplex reformulation of MMS

Put

$$
p=\frac{k}{n}.
$$

Starting with a zero-sum population

$$
x_1+\cdots+x_n=0,
$$

choose $\varepsilon>0$ small enough that

$$
w_i=\frac1n+\varepsilon x_i\ge0.
$$

Then $w\in\Delta_n$, and for every $k$-set $S$,

$$
\sum_{i\in S}w_i-p
=
\varepsilon\sum_{i\in S}x_i.
$$

Conversely, every $w\in\Delta_n$ gives a zero-sum population $x_i=w_i-1/n$.

Hence MMS is **exactly equivalent** to

$$
\boxed{
\Pr_{S\in\binom{[n]}k}
\left(
\sum_{i\in S}w_i\ge \frac{k}{n}
\right)
\ge \frac{k}{n}
\qquad
\forall w\in\Delta_n,
\quad n\ge4k.
}
\tag{M}
$$

So MMS is a threshold extremization problem over the simplex—much closer to our MDS problem than it first appeared.

The extremal MMS example corresponds to

$$
w=(1,0,\ldots,0),
$$

for which the event is simply $1\in S$, giving probability $k/n$.

There is already one useful reduction:

$$
\max_i w_i\ge p
\quad\Longrightarrow\quad
\Pr(w(S)\ge p)\ge p,
$$

because every $S$ containing that coordinate succeeds. Thus a counterexample must satisfy

$$
\boxed{0\le w_i<p\quad\text{for every }i.}
\tag{1}
$$

For $n\ge4k$, this forces support size at least $5$.

---

# 2. The striking part: Aydinian–Blinovsky = active-uniformity

Sort the associated zero-sum population:

$$
x_1\ge x_2\ge\cdots\ge x_n,
$$

and put

$$
d_q=x_q-x_{q+1}\ge0.
$$

Define the fundamental zero-sum rays

$$
a^{(q)}
=
\mathbf 1_{[q]}-\frac qn\mathbf1.
$$

A direct telescoping calculation gives

$$
\boxed{
x=\sum_{q=1}^{n-1}d_q a^{(q)}.
}
\tag{2}
$$

Now, for a uniformly random $k$-set $S$, put

$$
R_q=|S\cap[q]|.
$$

Then

$$
\boxed{
\sum_{i\in S}x_i
=
\sum_{q=1}^{n-1}
d_q
\left(R_q-\frac{qk}{n}\right).
}
\tag{3}
$$

Thus MMS asks us to prove

$$
\Pr\left(
\sum_q d_q Z_q\ge0
\right)\ge p,
\qquad
Z_q=R_q-qp,
\qquad
d_q\ge0.
\tag{4}
$$

Now look at an **extreme ray** $d=e_q$. Then

$$
R_q\sim\operatorname{Hyp}(n,q,k),
$$

so

$$
\Pr(Z_q\ge0)
=
\Pr\left(
\operatorname{Hyp}(n,q,k)\ge\frac{qk}{n}
\right).
$$

And the corresponding simplex point can be scaled to precisely

$$
u_q=
(\underbrace{1/q,\ldots,1/q}_{q},0,\ldots,0).
$$

Therefore the Aydinian–Blinovsky conjecture can be rewritten as

$$
\boxed{
\min_{w\in\Delta_n}
\Pr(w(S)\ge p)
=
\min_{1\le q<n}
\Pr(u_q(S)\ge p).
}
\tag{AB}
$$

That is:

> **Every global minimizer can be replaced by a distribution uniform on its positive support.**

This is essentially the **minimization/Johnson-slice analogue of our active-uniformity theorem**.

The 2026 paper states Aydinian–Blinovsky in exactly this hypergeometric form and notes that it would reduce general MMS to the hypergeometric populations $P_q$.

That changes my assessment substantially. **I would now attack Aydinian–Blinovsky first.**

---

# 3. Why our technique really does transfer

The handoff mechanism is

$$
\text{positive pivot}
\to
\text{swap exponential tilt}
\to
\text{conditional ordering}
\to
\text{conservation}
\to
\text{curvature contradiction}.
$$



The Johnson slice has exactly the conservation law we want:

$$
X_i=\mathbf1_{\{i\in S\}},
\qquad
\sum_iX_i=k
$$

**deterministically**.

The difficulty is that the hard functional in (M) is piecewise constant in $w$. So smooth it:

$$
F_\sigma(w)
=
\frac1{\binom nk}
\sum_{|S|=k}
\Phi\left(
\frac{w(S)-p}{\sigma}
\right).
\tag{5}
$$

Write

$$
h(t)=\Phi(t/\sigma),\qquad
t_S=w(S)-p.
$$

Then

$$
\partial_iF_\sigma
=
\frac1{\binom nk}
\sum_{S\ni i}h'(t_S).
\tag{6}
$$

At a relative-interior stationary point on a support face,

$$
\partial_iF_\sigma=\partial_jF_\sigma.
$$

Now pair every $S\ni i,\ j\notin S$ with

$$
S'=S-i+j.
$$

If

$$
d=w_j-w_i,
$$

then

$$
t_{S'}=t_S+d.
$$

For the Gaussian kernel,

$$
h'(t)=
\frac{1}{\sigma\sqrt{2\pi}}
e^{-t^2/(2\sigma^2)},
$$

and therefore

$$
\boxed{
\frac{h'(t+d)}{h'(t)}
=
\exp\left\{
-\frac d{\sigma^2}
\left(t+\frac d2\right)
\right\}.
}
\tag{7}
$$

This is an **exact exponential swap tilt**.

Define the positive pivotal measure on $S\ni i,j\notin S$,

$$
Q_{i\bar j}(S)
\propto h'(t_S).
$$

Stationarity makes the two exclusive normalizers equal, hence

$$
\boxed{
\mathbb E_{Q_{i\bar j}}
\exp\left[
-\frac d{\sigma^2}Z
\right]=1,
\qquad
Z=t_S+\frac d2.
}
\tag{8}
$$

If $d>0$ and $Z$ is nonconstant, strict convexity of its log-MGF gives

$$
\boxed{
\mathbb E_Q Z>0,
\qquad
\mathbb E_{Q^{\rm tilt}}Z<0.
}
\tag{9}
$$

So the central new ingredient from the MDS proof survives **verbatim**.

This is not just an analogy.

---

# 4. A second exact identity: an Ornstein–Uhlenbeck equation

There is another rather beautiful consequence of the Johnson-slice conservation.

Set

$$
y_S=\mathbf1_S-p\mathbf1
\in\mathbf1^\perp.
$$

For every $k$-set,

$$
\|y_S\|^2
=
k(1-p).
\tag{10}
$$

Thus all hypersimplex vertices lie on a common sphere about their centroid.

For $x\in\mathbf1^\perp$,

$$
F_\sigma(x)
=
\sum_{|S|=k}
\Phi\left(\frac{\langle x,y_S\rangle}{\sigma}\right).
$$

Since

$$
h''(t)
=
-\frac{t}{\sigma^2}h'(t),
$$

we obtain

$$
\begin{aligned}
\Delta F_\sigma
&=
\sum_S \|y_S\|^2h''(\langle x,y_S\rangle)\\
&=
-\frac{k(1-p)}{\sigma^2}
\sum_S
\langle x,y_S\rangle
h'(\langle x,y_S\rangle).
\end{aligned}
$$

But the last sum is $x\cdot\nabla F_\sigma$. Hence

$$
\boxed{
\Delta F_\sigma
+
\frac{k(1-p)}{\sigma^2}
\,x\cdot\nabla F_\sigma
=0.
}
\tag{11}
$$

So the Gaussian-smoothed MMS functional is harmonic for an **unstable Ornstein–Uhlenbeck operator** on $\mathbf1^\perp$.

One immediate consequence is:

> **No nonconstant $F_\sigma$ has an interior local minimum or maximum on the full affine hyperplane.**

In particular, a smoothed global minimizer on the simplex must lie on its boundary.

This is a real structural theorem, although by itself it does not finish AB: when we restrict to a face, the projected Johnson vertices no longer all have the same norm, because $|S\cap\operatorname{supp}w|$ varies.

That is precisely where the minimum-block machinery must enter.

---

# 5. I found the exact obstruction

A tempting claim would be

$$
\text{stationary point}\Longrightarrow
w_i=w_j.
$$

That is **too strong**.

It is also the type of problem that appears in older smoothing approaches to MMS: nonuniform stationary configurations can occur. Blinovsky's smoothing work itself discusses extra smoothing-dependent extrema, and the modern status of MMS confirms that this route has not supplied the missing rigidity. Current sources still list the sharp problem as open.

Our MDS proof teaches exactly the correct repair:

$$
\boxed{
\text{do not prove nonuniform stationary points don't exist;}
\quad
\text{prove they cannot be minima.}
}
$$

That is a much more plausible statement.

For the smoothed Johnson functional,

$$
D_v^2F_\sigma
=
-\frac1{\sigma^2}
\sum_{|S|=k}
t_S h'(t_S)\,v(S)^2.
\tag{12}
$$

Thus at a hypothetical local minimum we would need

$$
\sum_S t_Sh'(t_S)v(S)^2\le0
$$

for every tangent direction $v$.

The swap identity (8) gives the cross-block sign information. The fixed-cardinality law

$$
\sum_iX_i=k
\tag{13}
$$

is available to perform the global cancellation.

What I have **not yet closed** is the analogue of the exact row-sum cancellation in the multinomial proof, because the Hessian contains the extra factor $t_S$. That is the present mathematical bottleneck.

---

# 6. The precise lemma that would break the problem open

I would formulate the next target as follows.

### Johnson active-uniformity lemma

For

$$
F_\sigma(w)
=
\mathbb E
\Phi\left(\frac{w(S)-k/n}{\sigma}\right),
\qquad S\sim\binom{[n]}k,
$$

every relative-interior local **minimum** on any simplex face, if one exists, is the barycenter of that face.

Equivalently,

$$
w_i>0,\ w_j>0
\quad\Longrightarrow\quad
w_i=w_j
$$

at every local minimum.

If this holds uniformly enough as $\sigma\downarrow0$, then

$$
\boxed{\text{Johnson active-uniformity}\Longrightarrow
\text{Aydinian--Blinovsky}.}
$$

And consequently

$$
\min_w\Pr(w(S)\ge p)
=
\min_q
\Pr\left(
H_q\ge\frac{qk}{n}
\right),
\qquad
H_q\sim\operatorname{Hyp}(n,q,k).
\tag{14}
$$

This is exactly analogous to the reduction of the $n$-dimensional MDS optimization to a finite search over support sizes.

---

# 7. There would still be one final, one-dimensional barrier

Aydinian–Blinovsky does not alone prove full MMS. We would then have to establish

$$
\boxed{
\Pr\left(
H_q\ge\frac{qk}{n}
\right)
\ge\frac kn
\quad
\forall q,
\qquad n\ge4k.
}
\tag{15}
$$

Ai–Kuželka–Pelekis state that the hypergeometric optimization is known for $n\ge8k$, but not for smaller $n$; this is exactly the residual $4k\le n<8k$ range relevant to sharp MMS.

So the attack naturally factors MMS into two sharply defined problems:

$$
\boxed{
\begin{array}{ll}
\textbf{A.}&
\text{Pivotal-tilt rigidity: arbitrary weights }\to
\text{ uniform positive support};\$$2mm]
\textbf{B.}&
\text{Sharp hypergeometric mean-tail inequality for }n\ge4k.
\end{array}
}
$$

The 2026 entropic analogue is encouraging: it proves that the analogous extremal reduction to hypergeometric/two-level populations **is true for entropy**, using strong Sperner/majorization methods.

---

## Where I would push next

The central thing to derive is a **reservoir-corrected minimum-block Hessian identity** for (12).

Let $I$ be the block of smallest positive weights. As in our multinomial proof, use:

1. within-$I$ directions to constrain the common internal curvature;
2. one collective direction increasing every $w_i,\ i\in I$, while decreasing the complement proportionally;
3. the exclusive swap tilt (8) to sign the cross-block pieces;
4. $\sum X_i=k$ to cancel the uncontrolled row terms.

If that cancellation works, it should give

$$
D_v^2F_\sigma<0
$$

at every nonuniform stationary point, contradicting local minimality.

That would prove the smooth active-uniformity lemma and, after taking the hard-threshold limit carefully, likely **Aydinian–Blinovsky**.

So the attack has not closed MMS, but it has considerably sharpened the problem: **the technique lands almost perfectly on the stronger Aydinian–Blinovsky extremizer conjecture, and we now have the exact swap-tilt identity and the exact conservation/PDE structure needed for a serious curvature attack.** The missing step is no longer vague—it is one specific Hessian cancellation.
