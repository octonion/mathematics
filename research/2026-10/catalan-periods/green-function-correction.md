# Green-function correction to the Catalan sheet estimate

The sheet estimate remains a conditional route to an irrationality measure. This source explains the sign correction and the outstanding operator inequality. Recovered from the October discussion “Branch · Evaluate Claude's Analysis”.

Claude’s revised strategy identifies the correct object to bound, but the proposed proof of that bound is still not valid. There is one decisive sign error, followed by two subtler uniformity issues.

The uploaded draft itself remains appropriately conditional: it says that the $220.94$ perturbation radius would yield $4442$, but that the many-complex-node sheet estimate is still open, the shifted $s$-fields are uncertified, and the many-column calculation is numerical.

## 1. The corrected joint functional is the right target

Retaining
$$
Q_\beta(y,z)
=
-g_{\Omega_\beta}(y,z)-\log|y-z|
$$
is necessary. The Pick bound replaces the original sheet Vandermonde interaction
$$
\log|y-z|
$$
by
$$
\log|y-z|+Q_\beta(y,z)
=
-g_{\Omega_\beta}(y,z).
$$

Thus the genuinely sufficient target is indeed a joint estimate of the form
$$
\sup_{\tau,\eta}
\left\{
\int \widetilde F_1\,d\eta
+
\tau\left[
\frac12\iint(K+Q_\beta)\,d\eta d\eta
-\int H\,d\eta
\right]
\right\}
\le M.
\tag{1}
$$
This is the correct repair of the earlier attempt to declare the Pick factors automatically favorable. The draft already had the relative correction
$$
-g_\Omega(y,z)-\log|y-z|
$$
before that term was inadvertently lost.

## 2. The Green-function monotonicity in Claude’s argument is reversed

Use the positive Green-function convention
$$
g_{\mathbb H}(y,z)
=
\log\left|\frac{y-\bar z}{y-z}\right|>0.
$$

If $D_1\subset D_2$, then
$$
g_{D_1}(y,z)\le g_{D_2}(y,z).
\tag{2}
$$
Indeed, after the logarithmic singularities cancel,
$$
g_{D_2}(\,\cdot\,,z)-g_{D_1}(\,\cdot\,,z)
$$
is harmonic in $D_1$ and has nonnegative boundary values.

Since
$$
\Omega_\beta\subset\mathbb H,
$$
the correct inequality is
$$
g_{\Omega_\beta}(y,z)\le g_{\mathbb H}(y,z),
$$
not the reverse. Consequently
$$
\boxed{
Q_\beta(y,z)
\ge
-\log|y-\bar z|,
}
\tag{3}
$$
whereas Claude needs an upper bound.

Therefore the proposed central-region estimate
$$
Q_\beta(y,z)\le\log2
$$
does not follow, and neither does its claimed absorption by
$$
-\frac{\tau}{2}\log2.
$$

This is not a cosmetic sign error. It invalidates the proposed analytic closure of the central region.

### Correct monotonicity-based replacement

To upper-bound $Q_{\Omega_\beta}$, one needs an **inner comparison domain**
$$
D\subset\Omega_\beta.
$$
Then
$$
g_D\le g_{\Omega_\beta},
$$
so
$$
\boxed{
Q_{\Omega_\beta}(y,z)\le Q_D(y,z).
}
\tag{4}
$$

For example, if
$$
D=D(c,R)=\{\,|y-c|<R\,\},
\qquad
a=\frac{y-c}{R},\quad b=\frac{z-c}{R},
$$
then
$$
\boxed{
Q_D(y,z)
=
-\log R-\log|1-a\bar b|.
}
\tag{5}
$$
This is explicit and has the expansion
$$
Q_D(y,z)
=
-\log R+
\Re\sum_{k\ge1}\frac{a^k\bar b^{\,k}}k.
\tag{6}
$$

Thus a rigorous central-region repair can be based on disks, lenses, or other explicitly mapped domains contained in $\Omega_\beta$. The required geometry is an **inscribed-domain** problem, not a comparison with the containing upper half-plane.

## 3. The $\tau\downarrow0$ argument is only pointwise

Claude writes that
$$
\tau Q_\beta\longrightarrow0
$$
as $\tau\downarrow0$, so the first-insertion value is unchanged. This is true for fixed interior $y,z$, but it is not enough after taking the supremum over probability measures.

On the diagonal,
$$
Q_\beta(y,y)
=
-\log r_{\Omega_\beta}(y),
\tag{7}
$$
where $r_{\Omega_\beta}(y)$ is the conformal radius. Near an endpoint or any part of the boundary,
$$
r_{\Omega_\beta}(y)\to0,
\qquad
Q_\beta(y,y)\to+\infty.
$$

Therefore one cannot infer
$$
\tau\sup_\eta\iint Q_\beta\,d\eta d\eta\to0
$$
without proving that the one-point deficit prevents $\eta$ from moving into a $\tau$-dependent boundary layer.

The desired conclusion is still plausible, but it must be proved jointly:
$$
\widetilde F_1(y)-M
$$
has to dominate the conformal-radius blow-up in the endpoint regions.

## 4. The Grunsky representation is useful, but formula (7) is incomplete

Let
$$
f:\mathbb D\to\Omega_\beta
$$
be conformal, and put
$$
y=f(a),\qquad z=f(b).
$$
Then
$$
Q_\beta(y,z)
=
-\log|1-a\bar b|
-\Re\log\frac{f(a)-f(b)}{a-b}.
\tag{8}
$$
This part is correct.

However, the second term is not purely a two-variable Grunsky series. It contains one-variable terms.

Define
$$
\ell(a)
=
\log\frac{f(a)-f(0)}a,
\qquad
\ell(0)=\log f'(0),
$$
and define $b_{jk}$ by
$$
\log\frac{f(a)-f(b)}{a-b}
=
\ell(a)+\ell(b)-\ell(0)
-\sum_{j,k\ge1}b_{jk}a^j b^k.
\tag{9}
$$

Let $\nu=f^{-1}_*\eta$, and put
$$
M_k=\int_{\mathbb D}a^k\,d\nu(a),
\qquad
m_k=\frac{M_k}{\sqrt{k}}.
$$
Then the exact integrated identity is
$$
\boxed{
\begin{aligned}
\frac12\iint Q_\beta\,d\eta d\eta
={}&
-\int\Re\ell(a)\,d\nu(a)
+\frac12\Re\ell(0)\\
&+\frac12\sum_{k\ge1}\frac{|M_k|^2}{k}
+\frac12\Re\sum_{j,k\ge1}b_{jk}M_jM_k.
\end{aligned}
}
\tag{10}
$$

The normalized Grunsky matrix
$$
\mathcal G_\beta
=
\bigl(\sqrt{jk}\,b_{jk}\bigr)_{j,k\ge1}
$$
is a contraction. This is the classical Grunsky inequality for univalent functions.

It follows that
$$
\left|
\sum_{j,k}b_{jk}M_jM_k
\right|
\le
\sum_k\frac{|M_k|^2}{k}.
\tag{11}
$$

But (10) and (11) give only
$$
\frac12\iint Q_\beta\,d\eta d\eta
\le
-\int\Re\ell\,d\nu
+\frac12\Re\ell(0)
+
\sum_k\frac{|M_k|^2}{k}.
\tag{12}
$$

So the Grunsky contraction does **not** by itself make the correction nonpositive. It leaves a positive Dirichlet moment norm.

There is also a notation issue: the Grunsky form is complex symmetric,
$$
\sum b_{jk}M_jM_k,
$$
rather than the usual Hermitian form
$$
\langle \mathcal G M,M\rangle.
$$
The contraction applies to its modulus after the $\sqrt{k}$-normalization.

## 5. The exact operator inequality that would close the quadratic part

The Grunsky idea can still work, but the required operator must include the maps connecting the new conformal coordinate $a=f^{-1}(y)$ to the two old moment coordinates
$$
\Phi(y)^{-1},
\qquad
\Phi(1/u)^{-1}.
$$

After centering constants into $\widetilde F_1$, let

- $R_\beta$ send the $a$-moment vector $m$ to the old $y$-moment vector $A$;
- $S_\beta$ send $m$ to the old $1/u$-moment vector $C$;
- $T$ be the already-solved screening operator, with
  $$
  T^*T\le\frac12I.
  $$

The original Dirichlet completion gives the quadratic form
$$
-\frac12\|A+TC\|^2
+
\left\langle
\left(T^*T-\frac12I\right)C,C
\right\rangle,
\tag{13}
$$
apart from additional negative Green energies.

Adding the Pick correction gives, on the realified moment space,
$$
\begin{aligned}
\mathcal Q_\beta(m)
={}&
\frac12\|m\|^2
+\frac12\Re\langle\mathcal G_\beta m,\bar m\rangle\\
&-\frac12\|(R_\beta+TS_\beta)m\|^2\\
&+
\left\langle
\left(T^*T-\frac12I\right)S_\beta m,
S_\beta m
\right\rangle.
\end{aligned}
\tag{14}
$$

Thus a clean sufficient condition is
$$
\boxed{
\frac12(I+\Re\mathcal G_\beta)
\preceq
\frac12(R_\beta+TS_\beta)^*(R_\beta+TS_\beta)
+
S_\beta^*
\left(\frac12I-T^*T\right)
S_\beta.
}
\tag{15}
$$

Equation (15), not merely
$$
\|\mathcal G_\beta\|\le1,
$$
is the operator statement that would make the corrected pair form nonpositive.

The exact theorem
$$
\|T\|^2=\frac12
$$
remains valuable, and the draft correctly records how it closes the old free-species quadratic form before the Pick correction is introduced.  But once $Q_\beta$ is added, a second operator estimate such as (15) is needed.

## 6. A fixed-domain issue must be resolved first

The Pick determinant estimate applies to one bounded analytic vector function on one domain.

If each free node is assigned its own minimal budget level $\beta(y)$, then there is no single domain $\Omega_\beta$, no single conformal map $f_\beta$, and no single symmetric kernel $Q_\beta(y,z)$.

There are two rigorous options:

1. choose one global $\beta$ for all nodes in a configuration;
2. divide the contour into finitely many budget bands and use one nested domain per band, treating the cross-band Gram–Schmidt factors separately.

The second option is likely sharper. But formula (1) is not fully defined until this domain-selection issue is settled.

## 7. The most efficient repair

The next proof attempt should use a hybrid of inner-domain comparison and Grunsky operators.

### Central bands

For each compact central band $\Gamma_j$, construct an explicit domain
$$
D_j\subset\Omega_j
$$
containing $\Gamma_j$. Prefer disks or rational circular lenses. Then
$$
Q_{\Omega_j}\le Q_{D_j}
$$
by the correct monotonicity.

For a disk, (5)–(6) reduce the sheet correction to:

- an explicit one-point constant $-\log R_j$;
- a standard positive moment norm.

This is easier to combine with the existing $T$-operator than a general Grunsky matrix.

### Transition and endpoint bands

Here the conformal radius becomes small, so retain:

- the exact $F_1$-deficit;
- the full $Q$-kernel;
- endpoint logarithmic repulsion.

Prove a weighted-capacity inequality on each fixed contour band, either through:

- a finite trial potential;
- a bandwise Grunsky block inequality;
- or a rational interval certificate for the corresponding Euler–Lagrange majorant.

### Small $\tau$

Prove a coercive estimate of the form
$$
Q_\beta(y,z)
\le
C+
c\bigl(D(y)+D(z)\bigr),
\tag{16}
$$
where
$$
D(y)=M-\widetilde F_1(y)\ge0.
$$
Then
$$
\tau\frac12\iint Q_\beta\,d\eta d\eta
\le
\frac{\tau C}{2}
+
c\tau\int D\,d\eta.
$$
For sufficiently small $\tau$, the second term is absorbed by the one-point deficit. This is the uniform version of Claude’s pointwise observation that the correction disappears as $\tau\to0$.
