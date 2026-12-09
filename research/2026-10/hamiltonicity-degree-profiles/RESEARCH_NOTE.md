# Degree profiles at the Hamiltonicity hitting time

Recovered from the October 11, 2026 discussion “Hamiltonicity degree-profile laws”. The transfer to Hamiltonicity uses the hitting-time inputs stated in the draft. The final clustering example indicates where the assumptions matter.

**The proposed Hamiltonicity degree-profile laws are valid.** They admit a uniform version, a classification of the possible centered limit laws, and a marked refinement identifying the host degree of the last obstructing vertex. The Hamilton-cycle packing law also holds throughout the stated range of the pseudorandom-graph theorem, including bounded-degree hosts.

The structural inputs are the cited hitting-time theorems. Everything transferring those theorems to the distributional laws is proved below.

## 1. The full degree-profile theorem

Let $G_n$ be a deterministic balanced bipartite graph with $n$ vertices on each side, and suppose
$$
\delta(G_n)\ge \alpha n,
\qquad
\alpha=\frac12+\varepsilon,
\qquad
0<\varepsilon\le\frac12.
$$
Write $d_v$ for its host degrees and $M_n=|E(G_n)|$.

Let $G_{n,p}$ retain each host edge independently with probability $p$. Define the **degree-defect intensity**
$$
\Lambda_n(p)
=
\sum_{v\in V(G_n)}
\Pr\!\left(\operatorname{Bin}(d_v,p)\le1\right).
$$
Equivalently, with $q=1-p$,
$$
\Lambda_n(p)
=
\sum_v\left(q^{d_v}+d_vp\,q^{d_v-1}\right).
$$

### Theorem 1

For every such host sequence,
$$
\boxed{
\sup_{0\le p\le1}
\left|
\Pr(G_{n,p}\text{ is Hamiltonian})
-
e^{-\Lambda_n(p)}
\right|
\longrightarrow0.
}
\tag{1}
$$

If $G_{n,m}$ is a uniformly chosen $m$-edge subgraph of $G_n$, then also
$$
\boxed{
\sup_{0\le m\le M_n}
\left|
\Pr(G_{n,m}\text{ is Hamiltonian})
-
e^{-\Lambda_n(m/M_n)}
\right|
\longrightarrow0.
}
\tag{2}
$$

These are uniform additive approximations. In particular, for any sequence $p_n$,
$$
\Lambda_n(p_n)\longrightarrow \lambda\in[0,\infty]
\quad\Longrightarrow\quad
\Pr(G_{n,p_n}\text{ is Hamiltonian})
\longrightarrow e^{-\lambda},
$$
where $e^{-\infty}=0$.

Thus the entire degree profile determines the asymptotic Hamiltonicity probability. No assumption that linearly many vertices attain the minimum degree is needed.

The structural input is Wang’s Theorem 1.2: under the displayed bipartite minimum-degree hypothesis, the random edge process becomes Hamiltonian when its minimum degree reaches two, with probability tending to one.

We first prove the probabilistic statement that makes this transfer possible.

## 2. A quantitative theorem for degree defects

Let $G=(V,E)$ be any finite simple graph. Retain edges independently with probability $p\in(0,1)$, and put $q=1-p$.

Give each vertex an integer threshold $1\le r_v\le d_v$, and define
$$
I_v=\mathbf1_{\{\deg_{G_p}(v)<r_v\}},
\qquad
W=\sum_v I_v,
$$
$$
a_v=\Pr(\operatorname{Bin}(d_v,p)<r_v),
\qquad
b_v=\Pr(\operatorname{Bin}(d_v-1,p)=r_v-1),
\qquad
\Lambda=\sum_v a_v.
$$

### Lemma 2: degree-defect Poisson bound

We have
$$
\boxed{
d_{\mathrm{TV}}\!\left(
\mathcal L(W),\operatorname{Pois}(\Lambda)
\right)
\le
\frac{1-e^{-\Lambda}}{\Lambda}
\left(
\sum_v a_v^2
+
2pq\sum_{uv\in E}b_ub_v
\right).
}
\tag{3}
$$

Consequently, writing $a_{\max}=\max_v a_v$,
$$
\boxed{
d_{\mathrm{TV}}
\le
(1-e^{-\Lambda})
\left(a_{\max}+\frac pq\Lambda\right),
}
\tag{4}
$$
and
$$
\boxed{
\operatorname{Var}W
\le
\Lambda+\frac pq\Lambda^2.
}
\tag{5}
$$

The graph enters the sharper bound (3) only through the adjacency-weighted boundary term.

### Proof: exact covariance

If $u,v$ are nonadjacent, their incident edge sets are disjoint. Hence $I_u$ and $I_v$ are independent.

Suppose $uv\in E$. Delete the shared edge temporarily, and let $A_u,A_v$ be the remaining random degrees. These are independent, and are independent of the Bernoulli variable indicating whether $uv$ is retained.

Put
$$
c_v=\Pr(A_v<r_v).
$$
When the shared edge is present, the corresponding defect probability is
$$
\Pr(A_v<r_v-1)=c_v-b_v.
$$
Therefore
$$
a_v=qc_v+p(c_v-b_v),
$$
and
$$
\mathbb E[I_uI_v]
=
qc_uc_v+p(c_u-b_u)(c_v-b_v).
$$
Subtracting $a_ua_v$ gives the exact identity
$$
\boxed{
\operatorname{Cov}(I_u,I_v)=pq\,b_ub_v
\qquad(uv\in E).
}
\tag{6}
$$

### Proof: the required monotone coupling

Fix $v$. Generate its retained incident edges by taking a uniform ordering of its $d_v$ incident edges and retaining the first
$$
K\sim\operatorname{Bin}(d_v,p).
$$

The conditional variable
$$
K'\sim\mathcal L(K\mid K<r_v)
$$
is stochastically dominated by $K$. Couple them so that $K'\le K$, use the same ordering, and leave every edge not incident to $v$ unchanged.

The resulting graph has the law of $G_p$ conditional on $I_v=1$, and is a subgraph of the original graph. Its defect indicators $J_u^{(v)}$ therefore satisfy
$$
J_v^{(v)}=1,
\qquad
J_u^{(v)}\ge I_u\quad(u\ne v).
$$

For completeness, the standard Poisson Stein equation supplies a solution $f$ with
$$
\|\Delta f\|_\infty
\le\frac{1-e^{-\Lambda}}{\Lambda}.
$$
This is the usual Stein factor; it is proved, for example, in Ross’s Lemma 4.4.

Let $W^{(v)}=\sum_uJ_u^{(v)}$. Then
$$
\mathbb E[\Lambda f(W+1)-Wf(W)]
=
\sum_v a_v\,
\mathbb E[f(W+1)-f(W^{(v)})].
$$
Since
$$
W+1-W^{(v)}
=
I_v-\sum_{u\ne v}(J_u^{(v)}-I_u),
$$
the coupling gives
$$
a_v\mathbb E|W+1-W^{(v)}|
\le
a_v^2+\sum_{u\ne v}\operatorname{Cov}(I_u,I_v).
$$
Summing and using (6) proves (3).

Finally,
$$
qb_v\le a_v,
$$
because an absent distinguished edge, together with exactly $r_v-1$ other present edges, makes $v$ defective. Hence
$$
2pq\sum_{uv\in E}b_ub_v
\le
\frac{2p}{q}\sum_{uv\in E}a_ua_v
\le
\frac pq\Lambda^2.
$$
This proves (4), and the variance decomposition proves (5). $\square$

## 3. Proof of the uniform Hamiltonicity law

Return to the dense bipartite setting and take $r_v=2$. Then
$$
W_n(p)=\#\{v:\deg_{G_{n,p}}(v)\le1\},
\qquad
\mathbb EW_n(p)=\Lambda_n(p).
$$

We first prove
$$
\sup_p
\left|
\Pr(W_n(p)=0)-e^{-\Lambda_n(p)}
\right|\longrightarrow0.
\tag{7}
$$

### The nontrivial window

Suppose
$$
\Lambda_n(p_n)\longrightarrow\lambda\in(0,\infty).
$$
Then
$$
p_n=\Theta\!\left(\frac{\log n}{n}\right).
\tag{8}
$$

For the lower bound, since every $d_v\le n$,
$$
\Lambda_n(p)\ge 2nq^n.
$$
Bounded intensity therefore forces $np\ge(1-o(1))\log n$.

For the upper bound, every $d_v\ge\alpha n$, and binomial lower tails decrease with the number of trials. At $p=C\log n/n$, for sufficiently large fixed $C$,
$$
\Lambda_n(p)
\le
2n\,\Pr(\operatorname{Bin}(\lfloor\alpha n\rfloor,p)\le1)
=o(1).
$$
Monotonicity proves the other half of (8).

These estimates also give
$$
a_{\max}
=
\max_v q^{d_v}\left(1+\frac{d_vp}{q}\right)
=O(\log n\,n^{-\alpha})
=o(1),
$$
when the intensity stays in a fixed compact subinterval of $(0,\infty)$. Thus (4) yields
$$
d_{\mathrm{TV}}\!\left(
\mathcal L(W_n(p_n)),
\operatorname{Pois}(\Lambda_n(p_n))
\right)\longrightarrow0.
\tag{9}
$$

### The two outer regimes

If $\Lambda_n(p_n)\to0$, Markov’s inequality gives
$$
\Pr(W_n(p_n)>0)\le\Lambda_n(p_n)\to0.
$$

If $\Lambda_n(p_n)\to\infty$, the preceding upper-window argument still implies
$$
p_n=O(\log n/n).
$$
By (5),
$$
\Pr(W_n(p_n)=0)
\le
\frac{\operatorname{Var}W_n(p_n)}
{\Lambda_n(p_n)^2}
\le
\frac1{\Lambda_n(p_n)}+\frac{p_n}{1-p_n}
\longrightarrow0.
$$

Every sequence of intensities has a subsequence converging in $[0,\infty]$. The three cases therefore prove the uniform statement (7).

### Transfer from minimum degree to Hamiltonicity

Assign independent uniform $[0,1]$ labels to all host edges. Their increasing order is a uniform random edge ordering, and the edges with labels at most $p$ form $G_{n,p}$.

Let
$$
\mathcal E_n=\{\tau_H=\tau_2\}
$$
be the event that the Hamiltonicity and minimum-degree-two hitting indices agree. On $\mathcal E_n$,
$$
G_{n,p}\text{ is Hamiltonian}
\quad\Longleftrightarrow\quad
W_n(p)=0
$$
**simultaneously for every $p$**.

Writing $\eta_n=\Pr(\mathcal E_n^c)=o(1)$, we obtain the useful quantitative bound
$$
\left|
\Pr(G_{n,p}\text{ is Hamiltonian})-e^{-\Lambda_n(p)}
\right|
\le
\eta_n+
\frac{1-e^{-\Lambda_n(p)}}{\Lambda_n(p)}
\left(
\sum_v a_v(p)^2+
2pq\sum_{uv\in E(G_n)}b_u(p)b_v(p)
\right).
\tag{10}
$$
Together with the outer-regime arguments, this proves (1).

The same probabilistic proof applies to any host sequence with minimum degree proportional to its number of vertices. Consequently it also gives the corresponding degree-profile law for ordinary super-Dirac graphs, using Johansson’s hitting-time theorem.

The fixed-edge-count transfer proving (2) appears in Section 7.

## 4. All centered limits, and the degree of the last obstruction

There is a natural way to encode precisely which host degrees matter at completion.

Let $p_n^*$ be the unique solution of
$$
\Lambda_n(p_n^*)=1,
$$
and define a probability measure on $[\alpha,1]$ by
$$
\boxed{
\nu_n
=
\sum_v a_v(p_n^*)\,\delta_{d_v/n}.
}
\tag{11}
$$

This weights each host degree by the vertex’s probability of still being defective at the central time. The ordinary empirical degree distribution would lose the effect of small exceptional classes.

Let $T_{H,n}$ be the uniform-label time at which Hamiltonicity first appears.

### Theorem 3: centered degree-profile limits

If
$$
\nu_n\Rightarrow\nu,
$$
then
$$
\boxed{
n(T_{H,n}-p_n^*)\Rightarrow Z_\nu,
\qquad
\Pr(Z_\nu\le x)
=
F_\nu(x)
:=
\exp\left\{
-\int_{\alpha}^{1}e^{-\beta x}\,\nu(d\beta)
\right\}.
}
\tag{12}
$$

Since the measures $\nu_n$ lie on a compact interval, every subsequence has a further subsequence with a limit of this form.

Moreover, **$F_\nu$ is an affine Gumbel law if and only if $\nu$ is a point mass.**

### Proof of the limit profile

We know
$$
p_n^*=\Theta(\log n/n).
$$
For $a_d(p)=\Pr(\operatorname{Bin}(d,p)\le1)$,
$$
a_d(p)=(1-p)^{d-1}\bigl(1+(d-1)p\bigr).
$$
Thus
$$
\frac{a_d(p_n^*+x/n)}{a_d(p_n^*)}
=
\left(
\frac{1-p_n^*-x/n}{1-p_n^*}
\right)^{d-1}
\frac{1+(d-1)(p_n^*+x/n)}
{1+(d-1)p_n^*}.
$$

Uniformly over $\alpha n\le d\le n$ and bounded $x$, the first factor is
$$
e^{-(d/n)x}(1+o(1)),
$$
and the second is
$$
1+O(1/\log n).
$$
Therefore
$$
\frac{a_v(p_n^*+x/n)}{a_v(p_n^*)}
=
e^{-(d_v/n)x}(1+o(1))
\tag{13}
$$
uniformly over vertices. Summing,
$$
\Lambda_n(p_n^*+x/n)
\longrightarrow
\int e^{-\beta x}\nu(d\beta).
$$
Theorem 1 proves (12).

For the Gumbel criterion, put
$$
L_\nu(x)=\int e^{-\beta x}\nu(d\beta),
\qquad
\nu_x(d\beta)=\frac{e^{-\beta x}\nu(d\beta)}{L_\nu(x)}.
$$
Then
$$
\frac{d^2}{dx^2}\log L_\nu(x)
=
\operatorname{Var}_{\nu_x}(\beta).
\tag{14}
$$
For an affine Gumbel distribution, $\log(-\log F(x))$ is affine. Equation (14) shows this happens exactly when $\nu$ is a point mass. If $\nu=\delta_\beta$, the limit is
$$
F_\nu(x)=e^{-e^{-\beta x}}.
\qquad\square
$$

### The marked strengthening

Let $U_v^{(2)}$ be the arrival time of the second incident edge at $v$. Consider the point process
$$
\Xi_n
=
\sum_v
\delta_{\left(d_v/n,\ n(U_v^{(2)}-p_n^*)\right)}.
$$

On regions bounded below in the time coordinate,
$$
\boxed{
\Xi_n\Rightarrow\operatorname{PPP}(\eta),
\qquad
\eta(d\beta\,dx)
=
\beta e^{-\beta x}\nu(d\beta)\,dx.
}
\tag{15}
$$

Here is the additional argument needed to justify the marks.

Fix distinct vertices $v_1,\ldots,v_s$, and thresholds
$$
p_i=p_n^*+x_i/n.
$$
Let $e$ be the number of host edges within this selected set, let $h_i$ be the number incident to $v_i$ within the set, and let $p_{\max}=\max_i p_i$.

Delete these internal edges. The remaining incident edge sets of the selected vertices are disjoint, so their external degrees are independent. Also,
$$
a_d(p)\le a_{d-h}(p)\le(1-p)^{-h}a_d(p).
$$
Ignoring the internal edges gives an upper bound; requiring all internal edges to arrive after $p_{\max}$ gives a lower bound. Consequently,
$$
\begin{aligned}
(1-p_{\max})^e\prod_i a_{d_i}(p_i)
&\le
\Pr(U_{v_i}^{(2)}>p_i\ \forall i)\\
&\le
\prod_i(1-p_i)^{-h_i}\prod_i a_{d_i}(p_i).
\end{aligned}
$$
Because $s$ is fixed and $p_{\max}\to0$,
$$
\boxed{
\Pr(U_{v_i}^{(2)}>p_i\ \forall i)
=
(1+O_s(p_{\max}))\prod_i a_{d_i}(p_i).
}
\tag{16}
$$

Equation (13) identifies the limiting mean measure on sets
$$
B\times(x,\infty).
$$
Summing (16) over distinct tuples gives the corresponding mixed factorial moments. Repeated-vertex terms vanish because $\max_v a_v(p_n^*)\to0$. For bounded time intervals, express each interval indicator as a difference of two tail indicators.

Thus disjoint rectangle counts have limiting mixed factorial moments equal to those of independent Poisson variables. Their means are bounded on every region bounded below in time. This proves (15).

The maximum time-coordinate of the limiting process is almost surely unique. If $B_\nu$ is its degree mark, then
$$
\boxed{
\Pr(B_\nu\in d\beta,\ Z_\nu\in dx)
=
F_\nu(x)\,
\beta e^{-\beta x}\nu(d\beta)\,dx.
}
\tag{17}
$$
In particular,
$$
\boxed{
\Pr(B_\nu\in d\beta\mid Z_\nu=x)
=
\frac{\beta e^{-\beta x}\nu(d\beta)}
{\int \gamma e^{-\gamma x}\nu(d\gamma)}.
}
\tag{18}
$$

On the high-probability hitting-time event, this is the normalized host degree of the last vertex obstructing Hamiltonicity.

## 5. The explicit non-Gumbel example

Fix
$$
\frac12+\varepsilon<\beta<1,
\qquad K>0.
$$
Start from $K_{n,n}$. Choose
$$
s_n\sim
K n^\beta(\log n)^{\beta-1}
$$
exceptional left vertices, and restrict each to the same
$$
b_n=\lfloor\beta n\rfloor
$$
right neighbors.

The host degrees are exactly:

| Vertex class | Number | Host degree |
|---|---:|---:|
| Exceptional left | $s_n$ | $b_n$ |
| Ordinary left | $n-s_n$ | $n$ |
| Right, in the retained neighborhood | $b_n$ | $n$ |
| Right, outside that neighborhood | $n-b_n$ | $n-s_n$ |

The required minimum-degree condition holds for all sufficiently large $n$.

Set
$$
L_n(x)=\log n+\log\log n+x,
\qquad
p_n(x)=\frac{L_n(x)}n.
$$
We have
$$
np_n(x)^2=o(1),
\qquad
s_np_n(x)=o(1).
\tag{19}
$$

### Ordinary contribution

Using
$$
a_d(p)=q^d\left(1+\frac{dp}{q}\right),
$$
we obtain
$$
a_n(p_n(x))\sim\frac{e^{-x}}n.
$$
The degree loss $s_n$ on some right vertices is negligible because
$$
\frac{a_{n-s_n}(p_n(x))}{a_n(p_n(x))}
=
q^{-s_n}
\left(1-\frac{s_np_n(x)}{q+np_n(x)}\right)
\longrightarrow1.
$$
The ordinary vertices therefore contribute
$$
2e^{-x}+o(1).
$$

### Exceptional contribution

Since
$$
b_np_n(x)=\beta L_n(x)+o(1),
$$
we have
$$
\begin{aligned}
a_{b_n}(p_n(x))
&\sim
\beta\log n\,e^{-\beta L_n(x)}\\
&=
\beta n^{-\beta}(\log n)^{1-\beta}e^{-\beta x}.
\end{aligned}
$$
Hence
$$
s_na_{b_n}(p_n(x))
\longrightarrow K\beta e^{-\beta x}.
$$

Combining the contributions gives
$$
\Lambda_n(p_n(x))
\longrightarrow
2e^{-x}+K\beta e^{-\beta x}.
$$
Theorem 1 now proves
$$
\boxed{
\Pr(G_{n,p_n(x)}\text{ is Hamiltonian})
\longrightarrow
\exp\{-2e^{-x}-K\beta e^{-\beta x}\}.
}
\tag{20}
$$

This is not an affine Gumbel distribution. Equivalently, its random variable can be represented as
$$
\boxed{
\max\left\{
G_0+\log2,\,
\frac{G_1+\log(K\beta)}{\beta}
\right\},
}
\tag{21}
$$
where $G_0,G_1$ are independent standard Gumbels. The two degree classes have different disappearance rates, and both survive in the limit.

The marked argument also gives the density for completion at normalized time $x$ with the exceptional class supplying the last obstruction:
$$
\boxed{
K\beta^2e^{-\beta x}
\exp\{-2e^{-x}-K\beta e^{-\beta x}\}\,dx.
}
\tag{22}
$$

### Several competing classes

For finitely many pairs $(\beta_j,K_j)$, choose disjoint exceptional left classes of sizes
$$
s_{n,j}\sim K_jn^{\beta_j}(\log n)^{\beta_j-1},
$$
and give each class-$j$ vertex exactly $\lfloor\beta_jn\rfloor$ right neighbors.

Every ordinary right degree lies between $n-\sum_j s_{n,j}$ and $n$, and
$$
p_n(x)\sum_j s_{n,j}\to0.
$$
The same calculation proves
$$
\boxed{
\Pr(G_{n,p_n(x)}\text{ is Hamiltonian})
\longrightarrow
\exp\left\{
-2e^{-x}
-\sum_jK_j\beta_j e^{-\beta_jx}
\right\}.
}
\tag{23}
$$
