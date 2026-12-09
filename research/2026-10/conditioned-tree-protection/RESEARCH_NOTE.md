# A protection-count law in conditioned Galton–Watson trees

Recovered from the October 11, 2026 discussion “Protected vertices in conditioned trees”. This proof draft uses the hypotheses and threshold estimates specified below.

**Both conjectured count laws can be proved, and the argument gives the joint law of the entire protection profile above the threshold.** The decisive step is an exact contraction identity: once highly protected components are unary chains, contracting each chain to its bottom vertex produces a factor $(1-\mu _1z)^{-r}$ in the size generating function. A finite coefficient inversion then recovers independent geometric chain lengths under conditioning on the total size.

This supplies the refinement proposed in §7.4 of Kortchemski–Vetter. The proof uses their established **scalar** Poisson approximation and microscopicity results as inputs.

# 1. The theorem

Let $\mu=(\mu_d)_{d\ge0}$ be a nondegenerate critical offspring distribution:
$$
\sum_{d\ge0}d\mu_d=1,\qquad \mu_1<1.
$$
Assume that $\mu$ belongs to the domain of attraction of a stable law of index
$$
\alpha\in(1,2].
$$

Let $\mathcal T$ be an unconditioned $\mu$-Galton–Watson tree, and let $\mathcal T^n$ denote its law conditioned on having $n$ vertices. All limits are along admissible sizes.

For a vertex $v$, write $H(v)$ for its distance to the nearest **descendant leaf**. Thus
$$
H(v)=
\begin{cases}
0,&v\text{ is a leaf},\$$2mm]
1+\min\limits_{u\text{ child of }v}H(u),&\text{otherwise}.
\end{cases}
$$

Set
$$
p=\mu_1,\qquad
\pi_k=\Pr(H(\varnothing)\ge k),\qquad
\ell_k=\pi_k-\pi_{k+1}.
$$
In $\mathcal T^n$, define
$$
E_{n,k}=\#\{v:H(v)=k\},\qquad
N_{n,k}=\#\{v:H(v)\ge k\}.
$$

## Theorem — joint protection-count law

Suppose $k_n\to\infty$ and
$$
\lambda_n:=n\ell_{k_n}
$$
remains bounded. Let
$$
P_n\sim\operatorname{Pois}(\lambda_n),
$$
independently of iid random variables $J_1,J_2,\ldots$ with
$$
\Pr(J_i=j)=(1-p)p^{j-1},\qquad j\ge1.
$$
When $p=0$, this means $J_i=1$ almost surely.

Then
$$
\boxed{
d_{\mathrm{TV}}\!\left(
\mathcal L(E_{n,k_n},N_{n,k_n}),
\mathcal L\!\left(P_n,\sum_{i=1}^{P_n}J_i\right)
\right)\longrightarrow0.
}
\tag{1}
$$

Consequently, if $p>0$,
$$
\boxed{
E_{n,k_n}\approx_{\mathrm{TV}}\operatorname{Pois}(n\ell_{k_n}),
\qquad
N_{n,k_n}\approx_{\mathrm{TV}}
\operatorname{CP}(n\ell_{k_n},\gamma_p).
}
\tag{2}
$$

If $p=0$,
$$
\boxed{
E_{n,k_n}\approx_{\mathrm{TV}}\operatorname{Pois}(n\ell_{k_n}),
\qquad
N_{n,k_n}\approx_{\mathrm{TV}}\operatorname{Pois}(n\pi_{k_n}).
}
\tag{3}
$$

**No separate growth restriction on $k_n$ is needed.** The conclusion includes offspring laws of infinite variance.

For example, the joint probability-generating function satisfies, for $0\le s,z\le1$,
$$
\mathbb E\!\left[s^{E_{n,k_n}}z^{N_{n,k_n}}\right]
=
\exp\!\left\{
\lambda_n\left(
s\frac{(1-p)z}{1-pz}-1
\right)
\right\}+o(1).
\tag{4}
$$

We prove the theorem and then state the stronger profile result.

# 2. The conditioned-tree inputs

Write
$$
g(x)=\sum_{d\ge1}\mu_dx^d.
$$
The branching property gives
$$
\pi_0=1,\qquad \pi_{k+1}=g(\pi_k).
\tag{5}
$$
Since $\mu_0>0$,
$$
g(x)\le(1-\mu_0)x\qquad(0\le x\le1),
$$
so $\pi_k\to0$ geometrically. Expanding at zero,
$$
\frac{\pi_{k+1}}{\pi_k}\longrightarrow p,
\qquad
\ell_k\sim(1-p)\pi_k.
\tag{6}
$$
In particular, boundedness of $n\ell_{k_n}$ is equivalent to boundedness of $n\pi_{k_n}$.

We use the following consequences of the scalar conditioned-tree theory.

A sequence of marks $G_n$, with unconditioned probability
$$
q_n=\Pr(G_n(\mathcal T)=1),
$$
is *microscopic* if, for a suitable $M_n\to\infty$, $M_n=o(n)$,
$$
\mathbb E\sum_{v\in\mathcal T^n}G_n(\mathcal T_v^n)
\sim nq_n
\tag{7}
$$
and
$$
\mathbb E\sum_{v\in\mathcal T^n}
G_n(\mathcal T_v^n)
\mathbf1_{\{|\mathcal T_v^n|>M_n\}}
=o(nq_n).
\tag{8}
$$

The raw protection marks $G_k=\mathbf1_{\{H\ge k\}}$ have this property whenever
$$
k_n=n^{o(1)}\quad\text{if }p>0,
$$
or
$$
\kappa^{k_n}=n^{o(1)},\qquad
\kappa=\min\{d\ge1:\mu_d>0\},
\quad\text{if }p=0.
\tag{9}
$$

For $p>0$, the anchor mark
$$
\widehat G_k(T)
=
\mathbf1_{\{D(\varnothing)\ge2\}}
\mathbf1_{\{\text{some child has protection at least }k\}}
\tag{10}
$$
is also microscopic, and its count satisfies
$$
\widehat N_{n,k_n}
\approx_{\mathrm{TV}}
\operatorname{Pois}\bigl((1-p)n\pi_{k_n}\bigr)
\tag{11}
$$
when $n\pi_{k_n}$ is bounded and the growth condition above holds. These are the protection and declumping applications already established in the paper.

For $p=0$, we will verify the missing non-clustering condition directly and apply their scalar Poisson criterion. That criterion requires
$$
\sum_{\ell=1}^{M_n}A_n(\ell)=o(nq_n^2),
\tag{12}
$$
where $A_n(\ell)$ is the probability that both the root and its $(\ell+1)$-st depth-first vertex are marked.

## A consequence: negligible subevents remain negligible after conditioning

Suppose $G_n$ is microscopic, $nq_n=O(1)$, and $B_n$ is a subevent of $G_n$ satisfying
$$
\Pr(B_n(\mathcal T))=o(q_n).
$$
Then
$$
\boxed{
\mathbb E\#\{v\in\mathcal T^n:B_n(\mathcal T_v^n)\}=o(1).
}
\tag{13}
$$

Here is the conditioning argument.

Let
$$
\Psi_m(x)=\Pr\!\left(\sum_{i=1}^{m}(D_i-1)=x\right),
\qquad D_i\overset{\mathrm{iid}}{\sim}\mu.
$$
For a uniform vertex $U_n$, the cyclic fringe formula gives, for a fixed tree $t$,
$$
\Pr(\mathcal T^n_{U_n}=t)
=
\Pr(\mathcal T=t)\,
\frac{\Psi_{n-|t|}(0)}{\Psi_n(-1)}.
\tag{14}
$$
The stable local limit theorem makes the ratio $1+o(1)$, uniformly on admissible $|t|\le M_n=o(n)$.

Thus the expected contribution of small $B_n$-marked fringes is at most
$$
(1+o(1))n\Pr(B_n(\mathcal T))=o(1).
$$
The large-fringe contribution is bounded by (8), also $o(1)$. This proves (13).

Microscopicity also gives
$$
\boxed{\Pr(G_n(\mathcal T^n)=1)=o(1).}
\tag{15}
$$
Indeed, a marked root has fringe size $n>M_n$, so its indicator is bounded by the number of large marked fringes in (8).

These two observations will control all exceptional configurations.

# 3. Reduction to positive bounded intensity

It suffices to work along subsequences on which
$$
\lambda_n\longrightarrow\lambda.
$$

First dispose of $\lambda=0$, including thresholds so large that the microscopicity conditions in (9) need not hold.

If $p>0$, take
$$
b_n=\left\lceil(\log(n+2))^2\right\rceil.
$$
The geometric bound following (5) gives
$$
n\pi_{b_n}\longrightarrow0.
$$

If $p=0$, then $\kappa\ge2$, and
$$
g(x)\le x^\kappa,
\qquad
\pi_k\le \pi_1^{\,\kappa^{k-1}}.
\tag{16}
$$
Take
$$
b_n=\left\lceil2\log_\kappa\log(n+2)\right\rceil.
$$
Again $n\pi_{b_n}\to0$, while $\kappa^{b_n}=O((\log n)^2)$.

In either case put
$$
h_n=\min(k_n,b_n).
$$
Then $h_n$ satisfies the microscopicity growth condition and
$$
n\pi_{h_n}
=
\max(n\pi_{k_n},n\pi_{b_n})
\longrightarrow0.
$$
By (7),
$$
\mathbb E N_{n,h_n}\longrightarrow0.
$$
Since $N_{n,k_n}\le N_{n,h_n}$,
$$
\Pr(N_{n,k_n}>0)\longrightarrow0.
\tag{17}
$$
The approximating model is also empty with probability tending to one because $\lambda_n\to0$. Hence the theorem holds on these subsequences.

We may therefore assume
$$
\lambda_n\longrightarrow\lambda>0.
\tag{18}
$$
By (6),
$$
n\pi_{k_n}\longrightarrow \frac{\lambda}{1-p}\in(0,\infty).
\tag{19}
$$
The geometric bound forces $k_n=O(\log n)$ when $p>0$; the stronger bound (16) forces $\kappa^{k_n}=O(\log n)$ when $p=0$. Thus all microscopicity inputs apply automatically.

# 4. When $p>0$, the protected components are unary chains

Fix the threshold $k=k_n$.

Call a tree *good at level $k$* if:

1. its root has protection below $k$;
2. every vertex with protection at least $k$ has exactly one child;
3. no vertex has two children whose protection is at least $k$.

We first prove
$$
\Pr(\mathcal T^n\text{ is good at }k_n)\longrightarrow1.
\tag{20}
$$

### Protected branching vertices disappear

By the branching property,
$$
\begin{aligned}
\Pr(H(\varnothing)\ge k,\ D(\varnothing)\ge2)
&=\sum_{d\ge2}\mu_d\pi_{k-1}^{\,d}\\
&\le \pi_{k-1}^2\\
&\le p^{-2}\pi_k^2
=o(\pi_k).
\end{aligned}
\tag{21}
$$
The last inequality uses $\pi_k\ge p\pi_{k-1}$.

This event is a subevent of the raw protection mark. Equation (13) shows that there are no such vertices with probability tending to one.

### Two high children at the same parent disappear

Conditional on root degree $D$, the number of children with protection at least $k$ is $\operatorname{Bin}(D,\pi_k)$.

For each fixed $d$,
$$
\frac{\Pr(\operatorname{Bin}(d,q)\ge2)}q\longrightarrow0,
$$
and the ratio is bounded by $d$. Since $\mathbb ED=1$, dominated convergence gives
$$
\Pr(\operatorname{Bin}(D,\pi_k)\ge2)=o(\pi_k).
\tag{22}
$$

Meanwhile,
$$
\begin{aligned}
\widehat\pi_k
&:=\Pr(\widehat G_k(\mathcal T)=1)\\
&=\sum_{d\ge2}\mu_d\bigl(1-(1-\pi_k)^d\bigr)
\sim(1-p)\pi_k.
\end{aligned}
\tag{23}
$$
Thus (22) is a negligible subevent of the anchor mark. Applying (13) again proves the third good-tree condition.

This argument uses only the first offspring moment.

### The root is not highly protected

This is (15), applied to the raw protection mark. Together, these estimates establish (20).

## The deterministic structure on a good tree

The vertices with protection at least $k$ form disjoint connected components, each a unary chain.

If such a component has length $J$, its protection values, from bottom to top, are
$$
k,k+1,\ldots,k+J-1.
\tag{24}
$$
In particular, it contains exactly one vertex of protection exactly $k$.

Its top vertex has a parent because the root is not protected. That parent is nonunary: a unary parent would itself have protection at least $k$. The third good-tree condition makes the parents of different components distinct.

Therefore, if $R_k$ denotes the number of components, then on a good tree
$$
\boxed{
R_k=E_{n,k}=\widehat N_{n,k}.
}
\tag{25}
$$

Combining (11), (20), (25), and
$$
n\ell_k-(1-p)n\pi_k=o(1),
$$
already proves
$$
E_{n,k_n}\approx_{\mathrm{TV}}\operatorname{Pois}(n\ell_{k_n}).
\tag{26}
$$

The remaining task is to identify the component lengths jointly. That is where the exact contraction identity enters.

# 5. Exact chain contraction

Order the protected components by the depth-first order of their bottom vertices.

**Contract each component to its bottom vertex**, deleting its other $J-1$ unary vertices.

The essential point is that this operation preserves all protection numbers outside the deleted chain.

Let $b$ be the parent of the top vertex of a component. It is nonprotected, so
$$
H(b)<k.
$$
One child—the top of the component—has protection at least $k$. Therefore some **other** child of $b$ has protection at most $k-2$.

After contraction, the modified child has protection exactly $k$. It still cannot attain the minimum among the children of $b$. Hence $H(b)$ is unchanged, and consequently all ancestors of $b$ retain their protection numbers.

The bottom vertex and its descendants are untouched.

This also handles components whose fringe subtrees are nested: contraction of an inner component preserves the protection number of every ancestor. The contractions commute, and the depth-first order of the retained bottoms is preserved.

Conversely, starting from a good tree in which every protected component is a singleton, insert an arbitrary number of unary vertices immediately above each singleton. The same minimum argument shows that the resulting tree remains good. Contraction and expansion are mutually inverse.

## The generating-function identity

For fixed $k$ and $r\ge0$, define
$$
f_{m,r}^{(k)}
=
\Pr\bigl(
|\mathcal T|=m,\
\mathcal T\text{ good at }k,\
R_k=r
\bigr),
$$
and let
$$
a_{m,r}^{(k)}
$$
denote the same probability with the additional condition that all $r$ components have length one.

Write their formal size generating functions as
$$
F_{k,r}(z)=\sum_m f_{m,r}^{(k)}z^m,
\qquad
A_{k,r}(z)=\sum_m a_{m,r}^{(k)}z^m.
$$

Every inserted unary vertex adds one vertex and multiplies the Galton–Watson tree weight by $p=\mu_1$. The $r$ canonically ordered components can be expanded independently. Thus
$$
\boxed{
F_{k,r}(z)=\frac{A_{k,r}(z)}{(1-pz)^r}.
}
\tag{27}
$$

This is an exact identity of formal power series. Equivalently,
$$
\boxed{
a_{m,r}^{(k)}
=
\sum_{i=0}^{r}\binom ri(-p)^i f_{m-i,r}^{(k)}.
}
\tag{28}
$$

For prescribed ordered lengths $j_1,\ldots,j_r\ge1$, put
$$
s=\sum_{\nu=1}^{r}(j_\nu-1).
$$
The unconditioned mass of good size-$n$ trees with precisely these component lengths is exactly
$$
\boxed{p^s a_{n-s,r}^{(k)}.}
\tag{29}
$$

The finite inversion (28) is what makes the size conditioning manageable.

# 6. Recovering the geometric marks under size conditioning

Let
$$
w_m=\Pr(|\mathcal T|=m).
$$
Since $p>0$ and $\mu_0>0$, every positive size is admissible: a unary path ending at a leaf has positive probability.

Dwass’ formula and the stable local limit theorem give
$$
w_m\sim\frac{c_\mu}{m a_m},
$$
where $a_m$ is regularly varying. Consequently,
$$
\frac{w_{n-d}}{w_n}\longrightarrow1
\qquad\text{for every fixed }d\ge0.
\tag{30}
$$

Recall that we are working along a subsequence with
$$
n\ell_{k_n}\longrightarrow\lambda>0.
$$
For every fixed $d,r$, the scalar anchor theorem and the good-tree estimate apply to a tree of size $n-d$, **with the threshold kept fixed at $k_n$**. Therefore
$$
\frac{f_{n-d,r}^{(k_n)}}{w_{n-d}}
\longrightarrow
q_r(\lambda):=e^{-\lambda}\frac{\lambda^r}{r!}.
\tag{31}
$$

Keeping the threshold fixed matters: the coefficient identity compares
$$
f_{n,r}^{(k_n)},\ f_{n-1,r}^{(k_n)},\ldots,
$$
rather than quantities evaluated at different thresholds.

Finite size shifts preserve the hypotheses, since $n-d\sim n$ and
$$
(n-d)\ell_{k_n}\longrightarrow\lambda.
$$
Combining (30) and (31),
$$
\frac{f_{n-d,r}^{(k_n)}}{w_n}\longrightarrow q_r(\lambda).
\tag{32}
$$

Apply (28) at $m=n-s$:
$$
\begin{aligned}
\frac{a_{n-s,r}^{(k_n)}}{w_n}
&=
\sum_{i=0}^{r}\binom ri(-p)^i
\frac{f_{n-s-i,r}^{(k_n)}}{w_n}\\
&\longrightarrow
q_r(\lambda)\sum_{i=0}^{r}\binom ri(-p)^i\\
&=(1-p)^r q_r(\lambda).
\end{aligned}
\tag{33}
$$

Equation (29) now gives
$$
\begin{aligned}
&\Pr_{\mathcal T^n}\bigl(
\text{good},\ R_k=r,\
(J_1,\ldots,J_r)=(j_1,\ldots,j_r)
\bigr)\\
&\qquad=
\frac{p^s a_{n-s,r}^{(k_n)}}{w_n}\\
&\qquad\longrightarrow
e^{-\lambda}\frac{\lambda^r}{r!}
\prod_{\nu=1}^{r}(1-p)p^{j_\nu-1}.
\end{aligned}
\tag{34}
$$

Thus the limiting number of components is Poisson, and conditional on that number their ordered lengths are independent geometric variables.

## Why this is convergence in total variation

The component list takes values in the countable space
$$
\bigsqcup_{r\ge0}\bigl(\{r\}\times\mathbb N_+^r\bigr),
$$
with an extra cemetery state assigned on the bad event.

The limiting masses in (34), including the empty list $r=0$, sum to one. Pointwise convergence of probability masses to a probability distribution on a countable space implies convergence in total variation.

In particular, no probability mass escapes to arbitrarily many components or arbitrarily long chains. The normalization of (34) supplies the required control.

Applying the map
$$
(r,j_1,\ldots,j_r)
\longmapsto
\left(r,\sum_{\nu=1}^{r}j_\nu\right)
$$
proves the joint theorem (1) for $p>0$.

For bounded, nonconvergent $\lambda_n$, apply the argument on convergent subsequences. The corresponding Poisson–geometric-list laws are continuous in their Poisson parameter in total variation, by the usual Poisson coupling. This gives the stated varying-parameter approximation.

# 7. When $p=0$, a conditional skeleton estimate gives Poisson convergence

Now assume
$$
\mu_1=0,\qquad
\kappa=\min\{d\ge1:\mu_d>0\}\ge2.
$$

There are no unary chains to contract. Instead, we show that a protected root has a vanishing expected number of nearby protected descendants.

Let
$$
Q_k=\{H(\varnothing)\ge k\},
\qquad
\mathbb E_k=\mathbb E[\;\cdot\mid Q_k].
$$
Under $Q_k$, reveal the first $k$ generations, and let $Z_a$ be the population at generation $a$.

A vertex required to remain protected for another $s$ generations has conditional offspring distribution
$$
\widetilde\mu_s(d)
=
\frac{\mu_d\pi_{s-1}^{\,d}}{\pi_s},
\qquad d\ge1,
$$
with mean
$$
m_s=\frac{\pi_{s-1}g'(\pi_{s-1})}{\pi_s}.
$$
Since
$$
g(x)=\mu_\kappa x^\kappa(1+O(x)),
$$
we have
$$
m_s=\kappa+O(\pi_{s-1}).
$$
The summability of $\pi_s$ therefore gives
$$
\boxed{
\mathbb E_k Z_a
=
\prod_{s=k-a+1}^{k}m_s
\le C\kappa^a,\qquad 0\le a\le k.
}
\tag{35}
$$

## The additional descendant identity

For $0\le a\le k$,
$$
\boxed{
\mathbb E_k\!\left[
\sum_{|v|=a}\mathbf1_{\{H(v)\ge k\}}
\right]
=
\mathbb E_k Z_a\,
\frac{\pi_k}{\pi_{k-a}}.
}
\tag{36}
$$

To prove this, condition on the tree above generation $a$. Under $Q_k$, each generation-$a$ subtree is independently conditioned to have root protection at least $k-a$. Its conditional probability of having protection at least $k$ is
$$
\frac{\pi_k}{\pi_{k-a}}.
$$
Summing the conditional expectations proves (36).

It follows that the expected number of further $k$-protected vertices in the **internal** skeleton is at most
$$
\begin{aligned}
R_k
&:=C\sum_{a=1}^{k-1}\kappa^a
\frac{\pi_k}{\pi_{k-a}}\\
&\le C'\kappa^k\frac{\pi_k}{\pi_{k-1}}.
\end{aligned}
\tag{37}
$$
But
$$
\frac{\pi_k}{\pi_{k-1}}
\le \pi_{k-1}^{\,\kappa-1},
$$
and $\pi_{k-1}$ decays doubly exponentially by (16). Hence
$$
\boxed{R_k\longrightarrow0.}
\tag{38}
$$
