# Multiplicative localization and a remaining graph estimate

Recovered from the October 26, 2026 discussion “Audit paper proof”. This draft reduces the proposed prime estimate to a quantitative graph bound. That bound is open here.

## 1. The Helfgott-style simplification: use only one centered prime

Helfgott–Radziwiłł’s original graph uses the centered divisibility factor
$$
\xi_p(n):=\mathbf 1_{p\mid n}-\frac1p
$$
on edges of length $p$. Their theorem gives an essentially optimal square-root bound after removing a small exceptional set. They also explicitly proposed composite-length edges and nonbacktracking methods as directions for extending the argument.

For qualitative cancellation, I would avoid a product of many centered primes. Use instead
$$
\boxed{\text{edge length }hpq,\qquad
\text{edge coefficient }u(q)\mathbf 1_{q\mid n}\xi_p(n),}
$$
where $p$ is the **single centered prime**, while $q$ is a squarefree padding divisor supported on a disjoint prime set.

The distinction matters. The padding supplies many multiplicative scales; the centered prime supplies cancellation. There is no need to demand that the padding itself provide additional centered factors.

Fix $h\ge1$, and write
$$
F(X)=\frac1X\sum_{n\le X}\lambda(n)\lambda(n+h).
$$

For an auxiliary parameter $L\to\infty$, choose
$$
\mathcal P=
\left\{
p\equiv1\pmod5:
e^{L^{1-\delta}}\le p\le e^L,\ p\nmid h
\right\},
\qquad \delta=\frac1{200}.
$$
Its reciprocal mass is
$$
W:=\sum_{p\in\mathcal P}\frac1p
=\frac{\delta}{4}\log L+o(1).
$$

Let $\mathcal Q$ consist of primes at most $e^L$ that are not $1\bmod5$, excluding prime divisors of $h$. For squarefree $q$ supported on $\mathcal Q$, put
$$
u(q)=4^{\omega(q)},\qquad
w(n)=\sum_{\substack{q\mid n\\q\text{ supported on }\mathcal Q}}u(q)
=5^{\omega_{\mathcal Q}(n)},
$$
and
$$
S=\sum_q\frac{u(q)}q
=\prod_{r\in\mathcal Q}\left(1+\frac4r\right).
$$

These are the padding weights used in the newer manuscript; the proposed change is to retain only one centered prime supply and to sharpen the way the padding is localized.

## 2. Multiplicative localization remains exact

Partition the eligible products $pq$ into logarithmic bins
$$
j\eta\le\log(pq)<(j+1)\eta,
\qquad T_j=Xe^{j\eta}.
$$
Restricting, for example, to $\log(pq)\le100L$ and
$\omega(q)\le100\log L$ retains a fixed positive fraction of the reciprocal mass. Thus
$$
S_0:=\sum_j\sum_{(p,q)\in\mathcal S_j}\frac{u(q)}{pq}
\asymp SW.
$$

Define
$$
C_j=
\frac1{T_j}\sum_{n\le T_j}
\sum_{(p,q)\in\mathcal S_j}
u(q)\mathbf 1_{q\mid n}
\left(\mathbf 1_{p\mid n}-\frac1p\right)
\lambda(n)\lambda(n+hpq).
$$

The full-divisibility contribution is particularly simple. Substituting $n=pqm$,
$$
\begin{aligned}
&\frac{u(q)}{T_j}
\sum_{\substack{n\le T_j\\pq\mid n}}
\lambda(n)\lambda(n+hpq)\\
&\qquad=
\frac{u(q)}{pq}F\!\left(\frac{T_j}{pq}\right).
\end{aligned}
$$
Because
$$
Xe^{-\eta}<\frac{T_j}{pq}\le X,
$$
boundedness of the summands gives
$$
F\!\left(\frac{T_j}{pq}\right)=F(X)+O(\eta+X^{-1}).
$$

Therefore
$$
\boxed{\sum_j C_j
=S_0F(X)+O(SW\eta)+\text{centering error}.}
\tag{1}
$$

This is the ordinary-average counterpart of the dilation identity emphasized in Helfgott’s exposition. The multiplicative bins, rather than logarithmic averaging in $n$, keep the terminal scale fixed.

The remaining centering term is controlled by the short-exponential-sum theorem of Matomäki–Radziwiłł–Tao and the rough-shift Fourier argument. Specializing that argument to one centered prime gives
$$
\boxed{
\frac{\text{centering error}}{SW}
\ll_h \frac{L^{-1/20}}{\eta W}.
}
\tag{2}
$$
Here each bin contributes $O_h(SL^{-21/20})$, and there are $O(L/\eta)$ bins. This uses no new graph theorem.

The task is now to control the centered sums $C_j$.

## 3. A sharper multiplication-table estimate

The newer manuscript establishes a unit-window padding estimate and uses it even when the bins have width $\eta\ll1$. Specifically, it bounds the probability that two sampled padding divisors lie in the same bin by the larger event
$$
|\log(q_1/q_2)|\le1.
$$
That is sufficient for its argument, but it discards useful information.

We can retain the actual width.

### Thin-window padding lemma

Work first in the independent-residue model. Tilt its probability law by $w(n)/S$. Conditional on the primes dividing $n$, sample $q_1,q_2$ independently according to
$$
\Pr(q_i=q\mid n)=\frac{u(q)\mathbf 1_{q\mid n}}{w(n)}.
$$
Let
$$
Z=\log(q_1/q_2).
$$

For every fixed $\gamma<1/5$, uniformly for
$$
L^{-\gamma}\le\eta\le1,
$$
one has
$$
\boxed{\Pr^*(|Z|\le\eta)\ll_{h,\gamma}\frac{\eta}{L}.}
\tag{3}
$$

This improves the previous $O(L^{-1})$ estimate by the full bin-width factor.

### Proof

Under the tilted law, a prime $r\in\mathcal Q$ divides $n$ with probability
$$
\frac5{r+4}.
$$
When available, it is selected independently into each sampled divisor with probability $4/5$. Hence its contribution to $Z$ equals $+\log r$ or $-\log r$, each with probability
$$
\frac4{5(r+4)}.
$$

Consequently,
$$
\phi_Z(t)=
\prod_{r\in\mathcal Q}
\left[
1-\frac8{5(r+4)}(1-\cos(t\log r))
\right].
\tag{4}
$$
All factors are nonnegative.

For $|t|\le1$, the fixed-modulus prime number theorem gives
$$
0\le\phi_Z(t)\ll_h(1+L|t|)^{-6/5}.
\tag{5}
$$

We need an additional estimate for
$$
1\le |t|\le2/\eta.
$$
Choose
$$
V=C\bigl(\log(2+|t|)\bigr)^2
$$
with $C$ sufficiently large. Partial summation of the prime number theorem, starting at primes $r>e^V$, gives
$$
\sum_{\substack{r\in\mathcal Q\\e^V<r\le e^L}}
\frac{e^{it\log r}}r=O_h(1).
$$
Indeed, the main integral is
$$
\frac34\int_V^L\frac{e^{itv}}v\,dv=O\!\left(\frac1{|t|V}\right),
$$
and the prime-number-theorem error is bounded uniformly by the choice of $V$.

It follows that
$$
\sum_{r\in\mathcal Q}\frac{1-\cos(t\log r)}r
\ge
\frac34\log(L/V)-O_h(1),
$$
and therefore
$$
\boxed{
0\le\phi_Z(t)
\ll_h
L^{-6/5}\bigl(\log(2+|t|)\bigr)^{12/5}.
}
\tag{6}
$$

Apply the scaled squared-sinc majorant:
$$
\mathbf 1_{\{|z|\le\eta\}}
\ll \left(\frac{\sin(z/\eta)}{z/\eta}\right)^2.
$$
Its Fourier transform is supported on $[-2/\eta,2/\eta]$, so
$$
\begin{aligned}
\Pr^*(|Z|\le\eta)
&\ll
\eta\int_{-2/\eta}^{2/\eta}|\phi_Z(t)|\,dt\\
&\ll_h
\frac{\eta}{L}
+
L^{-6/5}
\bigl(\log(2+\eta^{-1})\bigr)^{12/5}.
\end{aligned}
\tag{7}
$$

If $\eta\ge L^{-\gamma}$, $\gamma<1/5$, the second term is $o(\eta/L)$. This proves (3).

**Thus the multiplication-table mechanism gives the natural thin-bin scale, not merely a unit-bin estimate.**

## 4. Normalize the graph by $L/\eta$, not $L$

For each centered prime $p$, define the conditional padding mass
$$
\rho_j(n,p)=
\frac1{w(n)}
\sum_{\substack{q\mid n\\
j\eta\le\log(pq)<(j+1)\eta}}u(q).
$$

Two independently sampled padding divisors falling in the same bin have logarithmic ratio at most $\eta$. Hence (3) implies
$$
\boxed{
\mathbb E^*\sum_j\rho_j(n,p)^2
\ll\frac{\eta}{L},
}
\tag{8}
$$
uniformly in $p$.

Now remove a site–prime pair whenever
$$
\rho_j(n,p)>K\frac{\eta}{L}.
\tag{9}
$$
Then
$$
\begin{aligned}
\mathbb E^*
\sum_j\rho_j(n,p)
\mathbf 1_{\rho_j(n,p)>K\eta/L}
&\le
\frac{L}{K\eta}
\mathbb E^*\sum_j\rho_j(n,p)^2\\
&\ll\frac1K.
\end{aligned}
\tag{10}
$$

This is important: **we sum over all bins before estimating the deletion cost.** There is no additional number-of-bins factor.

Since the centered-prime coordinates are independent of the padding coordinates and
$$
\mathbb E|\xi_p(n)|\le\frac2p,
$$
the total absolute edge mass removed by this cutoff is
$$
\boxed{O_h(SW/K).}
\tag{11}
$$
The same estimate applies at the other endpoint because translation by $hpq$ preserves divisibility by both $p$ and $q$.

### The normalized edge matrices

On a finite block, define the symmetric matrix $A_{j,p}$ by
$$
A_{j,p}(n,n+hpq)=
\frac{L}{\eta}\,
\frac{u(q)\mathbf 1_{q\mid n}}
{\sqrt{w(n)w(n+hpq)}}
\,\xi_p(n)\,
\tau_j(n,p)\tau_j(n+hpq,p),
\tag{12}
$$
where $\tau_j$ includes the padding cutoff (9). Further vertex deletions may be inserted symmetrically.

For each orientation, the weighted absolute row sum is at most
$$
\frac{L}{\eta}\rho_j(n,p)|\xi_p(n)|
\le K|\xi_p(n)|.
$$
Thus the weighted Schur test gives
$$
\boxed{\|A_{j,p}\|\le2K.}
\tag{13}
$$

Moreover, $\xi_p$ is constant along an edge of length $hpq$. Applying the same bound separately on its level sets gives
$$
\|A_{j,p}v\|^2
\le4K^2\sum_n|\xi_p(n)|^2|v_n|^2.
$$
Let $E$ project onto vertices with
$$
\omega_{\mathcal P}(n)\le C_0W.
$$
For $v=Ev$,
$$
\sum_p|\xi_p(n)|^2\ll W,
$$
and therefore
$$
\boxed{
\sum_{p\in\mathcal P}\|A_{j,p}v\|^2
\ll K^2W\|v\|^2.
}
\tag{14}
$$

These are elementary operator estimates. They do **not** yet bound the norm of the sum, but they establish its correct diagonal variance scale.

The corresponding argument in the manuscript uses normalization $L$ and cutoff $K/L$. The improved concentration estimate permits the matched pair $L/\eta$ and $K\eta/L$.

## 5. A second simplification: slow the auxiliary scale until CRT is exact enough

For a qualitative proof, there is no reason to insist on the auxiliary scale used for a power-of-$\log X$ error term.

Take instead
$$
\boxed{L=\frac12\log\log X.}
\tag{15}
$$
All selected primes are then at most
$$
e^L=\sqrt{\log X}.
$$

Let
$$
\mathfrak m=\prod_{r\in\mathcal P\cup\mathcal Q}r.
$$
We have
$$
\log\mathfrak m\ll e^L,
\qquad
\mathfrak m=\exp(O(\sqrt{\log X}))=X^{o(1)}.
$$

For every $\mathfrak m$-periodic function $H$,
$$
\left|
\frac1N\sum_{n\le N}H(n)
-\frac1{\mathfrak m}\sum_{a\bmod\mathfrak m}H(a)
\right|
\le
\frac{2\mathfrak m}{N}\|H\|_\infty.
\tag{16}
$$
The Chinese remainder theorem identifies the second average with the independent-residue expectation.

This applies directly to the residue-defined deletion events and graph moments. Even the full weight satisfies
$$
\|w\|_\infty
=5^{|\mathcal Q|}
=\exp\!\left(O\!\left(\frac{e^L}{L}\right)\right)
=X^{o(1)}.
$$
The relevant finite-block matrices and moments of order $O(L)$ likewise have crude bounds of size $X^{o(1)}$. Thus their normalized arithmetic comparison errors are $X^{-1+o(1)}$.

**This removes the need for a sophisticated finite-residue comparison in this slower-scale version.**

It does not replace the graph moment estimate itself. It replaces only the passage from arithmetic roots to independently distributed prime residues.

Also, it does not treat the Liouville function as a periodic random variable: the comparison is used for the graph and its exceptional sets, while $|\lambda|\le1$ is used when testing the resulting operator.

## 6. The remaining graph estimate can be substantially weaker

Suppose the one-band graph can be controlled, after deletions of negligible normalized edge mass, by
$$
\boxed{
\left\|E\left(\sum_{p\in\mathcal P}A_{j,p}\right)E\right\|
\ll K W^{1-\sigma}
}
\tag{17}
$$
for some fixed $\sigma>0$.

For a blockwise formulation, exceptional blocks must contribute negligibly to the **weighted quadratic forms**; merely saying that most blocks are good is not enough.

Testing against
$$
f(n)=\sqrt{w(n)}\,\lambda(n)
$$
cancels the two square-root weights in (12). The average squared norm of this test vector is proportional to $S$ times the block length. Consequently, the retained contribution of a bin is bounded by
$$
|C_j^\circ|
\ll
S\frac{\eta}{L}K W^{1-\sigma}.
$$

There are $O(L/\eta)$ bins, so
$$
\sum_j|C_j^\circ|
\ll SKW^{1-\sigma}.
$$
After division by $S_0\asymp SW$, the spectral error is simply
$$
\boxed{K W^{-\sigma}.}
\tag{18}
$$

**The factor $\eta^{-1}$ has disappeared.**

Combining localization, centering, padding deletion, and the graph estimate gives
$$
\boxed{
|F(X)|
\ll_h
\eta+\frac1K+K W^{-\sigma}
+\frac{L^{-1/20}}{\eta W}
+e^{-cW}
+\varepsilon_{\mathrm{graph}}(X)+o(1),
}
\tag{19}
$$
where $\varepsilon_{\mathrm{graph}}$ records the additional weighted cost of the exceptional graph configurations.

Take
$$
K=W^{\sigma/2},
\qquad
\eta=W^{-\sigma/2}.
$$
The first three terms are all $O(W^{-\sigma/2})$, and the centering error tends to zero.

### A concrete weaker target

It is therefore enough to establish
$$
\boxed{
\left\|E\left(\sum_p A_{j,p}\right)E\right\|
\ll K W^{3/4}.
}
\tag{20}
$$
With
$$
K=W^{1/8},\qquad \eta=W^{-1/8},
$$
this would give
$$
F(X)\ll_h W^{-1/8}
+\varepsilon_{\mathrm{graph}}(X)+o(1).
$$

Since $W\asymp\log L\asymp\log\log\log X$, this would yield a slow but genuine every-scale cancellation bound, provided the graph exceptional contribution is correspondingly controlled.

The previous proposed target was $K\sqrt W$. **For a shorter qualitative proof, $KW^{3/4}$ is enough.** More generally, any fixed power saving over $KW$ would do.

## 7. What exactly remains to be proved?

The missing estimate is genuinely about the interaction between different centered primes.

Equations (13)–(14) establish
$$
\max_p\|A_{j,p}\|\ll K,
\qquad
\sum_p\|A_{j,p}v\|^2\ll K^2W\|v\|^2.
$$
They do not control the off-diagonal terms
$$
\sum_{p\ne r}\langle A_{j,p}v,A_{j,r}v\rangle.
$$

A suitable Helfgott-style route is to use the prime-label nonbacktracking operator
$$
\mathscr B_{p,r}=\mathbf1_{p\ne r}A_{j,r}.
$$
The elementary noncommuting transfer lemma in the newer manuscript gives
$$
\left\|E\left(\sum_p A_{j,p}\right)E\right\|
\le
3\max\left\{
\max_p\|A_{j,p}\|,
\left\|\text{square-function bound}\right\|,
\rho(\mathscr B)
\right\}.
$$
Thus our remaining target can be expressed as
$$
\boxed{\rho(\mathscr B)\ll K W^{3/4}.}
\tag{21}
$$
Here consecutive equal **prime labels** are forbidden, even if their padding factors differ. The transfer does not require distinct edge matrices to commute.

This is simpler than the multiple-centered-prime problem: there are no prime tuples, no partial overlaps between tuples, and no separate centered-prime columns. The arithmetic difficulty is now concentrated in one phenomenon:

> A centered prime disappears from a walk and later returns, while the intervening padding factors change.

Rare short-return deletions can be formulated using the same type of congruence witnesses as in the existing graph argument. The source’s prohibited-path construction explicitly addresses these returns; specializing it to one centered prime removes much of its tuple bookkeeping, but does not by itself prove the long-walk bound.

### Why the original prime graph theorem cannot simply be applied separately for each $q$

Fixing $q$ and a bin forces
$$
p\in[D/q,e^\eta D/q].
$$
The reciprocal prime mass in such a short interval is only
$$
\ll\frac{\eta}{\log(D/q)},
$$
which tends to zero. The growing mass $W$ is visible only when the different padding factors are considered together.

Therefore estimating each $q$-fiber separately loses the amplification. The estimate must control the **combined padded operator**.

There is another important trap: independence of the prime residues does not turn an averaged second-moment calculation into a spectral norm bound. For example, on a space indexed by $\sigma\in\{\pm1\}^m$, let
$$
A_i=\varepsilon_i\,\operatorname{diag}(\sigma_i),
$$
with independent fair signs $\varepsilon_i$. Then
$$
\mathbb E\left(\sum_iA_i\right)^2=mI,
$$
but
$$
\left\|\sum_iA_i\right\|=m
$$
for every realization. The missing off-diagonal control cannot be bypassed by averaging alone.
