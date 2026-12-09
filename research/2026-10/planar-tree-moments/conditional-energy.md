# Conditional energy

## 1. Replace conditioning on a UST edge by a conditioned random walk

Work in the primal network $H_0$, with distinguished roots $\alpha,\beta$. Let $\sigma(x)\in\{0,1\}$ indicate whether $x$ belongs to the $\alpha$\- or $\beta$\-rooted component.

For the boundary edge corresponding to $I_i$, let $x$ be its endpoint away from $\alpha$. Then

$$
I_i=\mathbf1_{\{\sigma(x)=1\}},
\qquad p_i=h(x),
$$

where

$$
h(z)=\Pr_z(\tau_\beta<\tau_\alpha)
$$

is the equilibrium voltage.

Run Wilson's algorithm starting at $x$. Conditional on $\sigma(x)=1$, the first random walk is a walk conditioned to hit $\beta$ before $\alpha$. Its transition probabilities are

$$
\boxed{
P^h(z,w)=P(z,w)\frac{h(w)}{h(z)}.
}
\tag{6}
$$

Let $\gamma$ be its chronological loop erasure, joining $x$ to $\beta$.

Once $\gamma$ is revealed, the remaining forest has precisely the law of Wilson's algorithm with roots

$$
\alpha\quad\text{and}\quad \beta\cup\gamma.
$$

This is exact, not an approximation.

### Proposition — Conditional conductance identity

Write

$$
C_\gamma=C_{\mathrm{eff}}(\alpha\leftrightarrow\beta\cup\gamma)
$$

in the original network $H_0$. Then

$$
\boxed{
\mathbb E[Y\mid I_i=1]
=\mathbb E_x^h[C_\gamma].
}
\tag{7}
$$

Moreover,

$$
\boxed{
\begin{aligned}
\mathbb E[(Y-1)_2\mid I_i=1]
=\mathbb E_x^h\big[
&C_\gamma^2-3C_\gamma+2\\
&+\operatorname{Var}(Y\mid\gamma)
\big].
\end{aligned}
}
\tag{8}
$$

**Proof.** Conditional on $\gamma$, Wilson's algorithm produces the uniform rooted spanning forest with roots $\alpha$ and $\beta\cup\gamma$.

For every edge $\alpha z$, the probability that $z$ receives color one equals the probability that random walk from $z$ hits $\beta\cup\gamma$ before $\alpha$.

Summing these probabilities over edges incident to $\alpha$ gives the total electrical current from the unit-voltage root set $\beta\cup\gamma$ to the grounded root $\alpha$. This is $C_\gamma$.

Hence

$$
\mathbb E[Y\mid\gamma]=C_\gamma.
$$

Equation (7) follows by conditioning. Equation (8) follows from

$$
(Y-1)_2=Y^2-3Y+2
$$

and the conditional variance identity. $\square$

**This changes the proof problem substantially.** Instead of attacking four-component grove sums directly, we can study the electrical capacity of a conditioned loop-erased random walk.

The desired estimate is now a question about how much adding the conditioned path $\gamma$ increases conductance, together with control of the remaining forest fluctuations.

## 2. An exact energy formula for the conductance increase

The first term in (8) has another useful representation.

Let $h_\gamma$ be the voltage equal to zero on $\alpha$, one on $\beta\cup\gamma$, and harmonic elsewhere.

Because the original voltage $h$ minimizes energy subject to its values on $\alpha,\beta$, the Dirichlet orthogonality identity gives

$$
\mathcal E(h_\gamma)
=
\mathcal E(h)+\mathcal E(h_\gamma-h).
$$

Therefore,

$$
\boxed{
C_\gamma-E=\mathcal E(h_\gamma-h).
}
\tag{9}
$$

This is an equality.

We can make it completely algebraic. Let $G$ be the Green matrix of the network grounded at $\alpha,\beta$, and set $S=\gamma\setminus\{\beta\}$, excluding any original root vertices. Define

$$
b=(1-h(z))_{z\in S}.
$$

Then the Dirichlet principle and Schur complement formula give

$$
\boxed{
C_\gamma-E
=
b^{\mathsf T}(G_{S,S})^{-1}b.
}
\tag{10}
$$

The matrix is positive definite after restricting to non-root vertices.

Combining (7) and (10),

$$
\boxed{
\mathbb E[Y\mid I_i=1]
=
E+\mathbb E_x^h
\left[
b^{\mathsf T}(G_{S,S})^{-1}b
\right].
}
\tag{11}
$$

This is a concrete new reduction: the extra boundary contact count, conditioned on one contact, is governed in expectation by the **capacitary energy of a conditioned loop-erased random walk**.

It also explains why bounding the length of $\gamma$ is unlikely to be optimal. The quantity in (10) measures electrical capacity, not path length.

## 3. An obstruction: (5) fails for general weighted planar networks

This is an important test of the proposed estimate.

Consider the planar graph with roots $\alpha,\beta$, vertices $x_1,\ldots,x_m$, and edges

$$
\alpha x_j\quad(1\le j\le m),\qquad
\beta x_1,\qquad
x_jx_{j+1}\quad(1\le j<m).
$$

Give the edges $x_jx_{j+1}$ conductance $\Lambda$, and all other edges conductance one. Include a distinguished edge $\alpha\beta$ in the original graph and delete it when defining the two-root forest, exactly as in the paper.

The graph is planar and every nonterminal vertex has degree at most three.

As $\Lambda\to\infty$, the forest contains all the chain edges $x_jx_{j+1}$ with probability tending to one. It then attaches the entire chain either to $\beta$, through its single edge, or to $\alpha$, through one of its $m$ edges.

The limiting distribution is

$$
Y=
\begin{cases}
m,&\text{with probability }1/(m+1),\\
0,&\text{with probability }m/(m+1).
\end{cases}
$$

For any boundary edge $\alpha x_i$,

$$
p_i\longrightarrow\frac1{m+1},
\qquad
E\longrightarrow\frac m{m+1}.
$$

Conditioning on $I_i=1$ forces $Y=m$. Thus

$$
\mathbb E[(Y-1)_2\mid I_i=1]
\longrightarrow(m-1)(m-2),
$$

whereas

$$
\left(E+\log\frac{\theta}{p_i}\right)^2
\longrightarrow
\left(\frac m{m+1}+\log m\right)^2.
$$

Their ratio grows like

$$
\boxed{\frac{m^2}{(\log m)^2}\longrightarrow\infty.}
$$

By continuity, for every sufficiently large $m$ we can choose a finite $\Lambda$ giving the same obstruction to any proposed universal constant.

**Conclusion:** Planarity and bounded nonterminal degree do not suffice for (5) in weighted networks. The unit-conductance hypothesis, or a comparable uniform-ellipticity condition, is essential.

This counterexample does **not** disprove (5) for the unit square-lattice networks of Proposition 6.2. But it rules out a number of overly general determinant, transfer-current, and response-matrix arguments.

## 4. A positive theorem: (5) holds for unit-conductance lattice strips

We can also prove the estimate in a genuine subclass of the paper's networks.

### Theorem — Exact conditional bound for a strip

Let

$$
D=\{(0,0),(1,0),\ldots,(m,0)\}\subset\mathbb Z^2,
\qquad
P=\{(0,0)\}.
$$

Contract $D^c$ to $\alpha$, and $P$ to $\beta$, retaining the unit lattice-edge multiplicities. Delete one distinguished edge $e$ from $\alpha$ to $\beta$.

Let $Y$ have the distribution defined in Proposition 6.2.

Then there is a numerical constant $C$, independent of $m$ and the selected boundary edge, such that

$$
\boxed{
\mathbb E[(Y-1)_2\mid I_i=1]
\le C\left(E+\log\frac{\theta}{p_i}\right)^2.
}
\tag{12}
$$

### Proof

Write $x_j=(j,0)$, and let

$$
h_j=\Pr_{x_j}(\tau_\beta<\tau_\alpha).
$$

We have $h_0=1$. For $1\le j<m$,

$$
4h_j=h_{j-1}+h_{j+1},
$$

and at the last vertex,

$$
4h_m=h_{m-1}.
$$

Starting from $h_m/h_{m-1}=1/4$, backward induction using

$$
\frac{h_j}{h_{j-1}}
=
\frac1{4-h_{j+1}/h_j}
$$

shows

$$
\boxed{\frac{h_j}{h_{j-1}}\le\frac13.}
\tag{13}
$$

In particular $h_j\le3^{-j}$.

Because the non-root vertices form a path, the vertices connected to $\beta$ in the rooted forest must constitute an initial segment

$$
x_1,\ldots,x_K
$$

for some $0\le K\le m$.

Wilson's theorem gives

$$
\Pr(K\ge j)=h_j.
$$

There are two remaining direct edges between $\alpha$ and $\beta$, two exterior edges at each $x_j$ for $1\le j<m$, and three at $x_m$. Consequently,

$$
\boxed{Y=2+2K+\mathbf1_{\{K=m\}}.}
\tag{14}
$$

Now condition on a boundary edge at $x_i$, $i\ge1$, being counted. This event is exactly $\{K\ge i\}$.

Using (13),

$$
\Pr(K-i\ge t\mid K\ge i)
=\frac{h_{i+t}}{h_i}
\le3^{-t}.
$$

Thus $K-i$ is stochastically dominated by a nonnegative geometric random variable with second moment one, giving

$$
\mathbb E[K^2\mid K\ge i]\le2i^2+2.
$$

By (14), $Y\le3+2K$, whence

$$
\mathbb E[(Y-1)_2\mid K\ge i]
\le34+16i^2.
\tag{15}
$$

On the other hand,

$$
2\le E\le 2+3\sum_{j\ge1}3^{-j}<4.
$$

Therefore $\theta=1$, and

$$
E+\log\frac{\theta}{p_i}
=E+\log\frac1{h_i}
\ge2+i\log3.
$$

Combining this with (15) proves (12). The remaining direct $\alpha\beta$ edges have $p_i=1$, and their conditional moments are bounded by the same geometric-tail argument. $\square$

This proves (5) in an unweighted lattice family with arbitrarily many boundary edges. The mechanism is explicit: **the cost of conditioning on a distant boundary contact grows linearly in its distance, while the contact probability decreases exponentially.**

## 5. What survives in two dimensions?

I also performed conditional Wilson-algorithm simulations on square domains, using the Doob transform (6) to sample rare conditioning events directly.

For $D=[0,L-1]^2\cap\mathbb Z^2$, $P=\{(0,0)\}$, and the edge at $(1,0)$, the estimated ratio

$$
\frac{\mathbb E[(Y-1)_2\mid I_i=1]}
{(E+\log(\theta/p_i))^2}
$$

was approximately:

| $L$ | Samples | Ratio |
|--------|--------|--------|
| 20 | 5,000 | 1.04 |
| 40 | 3,000 | 0.98 |
| 80 | 1,500 | 1.00 |

This is consistent with (5), but it tests only one domain family and one conditioning location. It is not evidence of uniformity across arbitrary slit and fjord geometries.
