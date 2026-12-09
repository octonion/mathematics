# Linear spaces through a given noninjective Keller map

November derivation motivated by [Bernal-González, Calderón-Moreno and Prado-Bassas](https://arxiv.org/abs/2611.03572). Write $\mathcal C_n(K)$ for polynomial maps $K^n\to K^n$ with nonzero constant Jacobian determinant and a collision over $K$. The lower bounds below require a member of this set as input. A map and a collision are not constructed here. The real matrix-space dimension uses the classical Adams–Lax–Phillips theorem.

### Theorem A — Exact real lineability

Suppose $n\ge3$ and a noninjective real Keller map in this dimension is given. Write

$$
n=2^{4a+b}m,\qquad m\text{ odd},\quad 0\le b\le3,
$$

and define the Hurwitz–Radon number

$$
\rho(n)=8a+2^b.
$$

Then

$$
\boxed{\operatorname{lin}(\mathcal C_n(\mathbb R))=\rho(n).}
$$

Furthermore, every counterexample lies in a $\rho(n)$\-dimensional linear subspace whose nonzero elements are all counterexamples.

The relevant classical matrix theorem states that the largest dimension of a real linear subspace of $M_n(\mathbb R)$ consisting entirely of invertible matrices apart from zero is exactly $\rho(n)$. 

### Proof: lower bound

Take any real Keller counterexample $F_0$ and a $\rho(n)$\-dimensional nonsingular matrix subspace $V\subset M_n(\mathbb R)$.

Consider

$$
W=\{AF_0:A\in V\}.
$$

For every nonzero $A\in V$,

$$
\det J(AF_0)=\det(A)\det(JF_0)\ne0.
$$

Also, if $F_0(x)=F_0(y)$ for distinct $x,y$, then $AF_0(x)=AF_0(y)$.

Thus every nonzero element of $W$ is a counterexample.

The mapping $A\mapsto AF_0$ is injective because $JF_0$ is invertible. Consequently,

$$
\dim W=\rho(n).
$$

By multiplying the matrix space by the inverse of one of its nonzero elements, we may arrange that $I\in V$. The construction then passes through the prescribed $F_0$.

### Proof: upper bound

Suppose $W$ is any linear subspace of polynomial maps with

$$
W\setminus\{0\}\subset\mathcal C_n(\mathbb R).
$$

Fix $x_0\in\mathbb R^n$. The evaluation map

$$
T:W\longrightarrow M_n(\mathbb R),
\qquad T(F)=JF(x_0)
$$

is linear.

Every nonzero element of $W$ has an invertible Jacobian at $x_0$. Hence $T$ is injective, and $T(W)$ is a nonsingular matrix subspace.

The Hurwitz–Radon theorem gives

$$
\dim W\le\rho(n).
$$

Together these establish the theorem.

This proof uses the established Hurwitz–Radon matrix-space theorem; it is a deduction from that theorem, not a new proof of it.

### Consequences for dimensions of particular interest

| Dimension $n$ | Exact real lineability |
|--------|--------|
| 3 | 1 |
| 4 | 4 |
| 6 | 2 |
| 8 | 8 |
| 12 | 4 |
| 16 | 9 |
| 18 | 2 |
| 36 | 4 |
| 90 | 2 |


## 3. Second new result: the higher punctured-lineability question has a negative answer

The paper's Question 1 asks whether $\mathcal C_n(\mathbb C)$ can be countably dimensional with a subspace of codimension $k>1$ removed, such that every remaining map is a counterexample.

Their definition says that a set $A$ is $\alpha\ominus\beta$\-punctured-lineable if

$$
V\setminus Y\subset A
$$

for some vector space $V$ of dimension $\alpha$ and subspace $Y\subset V$ of codimension $\beta$.

Here is the decisive elementary observation.

### Proposition B

For any subset $A$ of any vector space,

$$
\boxed{
\alpha\ominus\beta\text{-punctured-lineability}
\ \Longrightarrow\
\beta\text{-lineability}.
}
$$

Indeed, choose a $\beta$\-dimensional complement $U$ to $Y$ in $V$. Then

$$
U\cap Y=\{0\},
$$

and hence

$$
U\setminus\{0\}\subset V\setminus Y\subset A.
$$

For $\mathcal C_n(\mathbb C)$, the paper's Theorem 2.1 already rules out 2-lineability. Therefore

$$
\boxed{
\mathcal C_n(\mathbb C)
\text{ is not }\alpha\ominus\beta
\text{-punctured-lineable for any }\beta\ge2.
}
$$

This settles their Question 1 completely, including its pointwise version.

The obstruction is purely linear-algebraic and does not require any additional property of Keller maps.

## 4. A stronger theorem over arbitrary fields

The preceding argument suggests a useful generalization that goes beyond both open questions.

For a field $K$, let

$$
\mu_K(n)=\max\left\{
\dim_K V:
V\subset M_n(K),\
V\setminus\{0\}\subset GL_n(K)
\right\}.
$$

This is the maximum dimension of a *nonsingular matrix space* over $K$.

### Theorem C — Lineability is exactly a matrix-space problem

Suppose $\mathcal C_n(K)\ne\varnothing$. Then

$$
\boxed{
\operatorname{lin}(\mathcal C_n(K))=\mu_K(n).
}
$$

Moreover, this maximum is attainable through every prescribed counterexample.

The proof is exactly the pair of constructions above: postcompose a counterexample with every matrix in a maximal nonsingular subspace to obtain the lower bound; evaluate Jacobians at a single point to obtain the upper bound.

This requires no special structural property of the counterexample beyond having an invertible Jacobian everywhere.


### Three strikingly different answers

$$
\boxed{
\begin{aligned}
\mu_{\mathbb C}(n)&=1,\\
\mu_{\mathbb R}(n)&=\rho(n),\\
\mu_{\mathbb Q}(n)&=n.
\end{aligned}
}
$$

The complex result follows because every matrix pencil between two independent invertible matrices has a singular member over an algebraically closed field.

The real result is Hurwitz–Radon.

The rational result has a very simple proof using field extensions.

Take the companion matrix $C$ of the Eisenstein-irreducible polynomial

$$
p(X)=X^n-2\in\mathbb Q[X].
$$

Then

$$
V=\operatorname{span}_{\mathbb Q}
\{I,C,\ldots,C^{n-1}\}
$$

has dimension $n$, and every nonzero element is invertible. Indeed, these matrices represent multiplication by elements of the field

$$
\mathbb Q(2^{1/n}).
$$

Multiplication by a nonzero field element is invertible.

Conversely, a nonsingular matrix space cannot have dimension greater than $n$: evaluation at any nonzero vector $v\in K^n$ defines an injective linear map from that space into $K^n$.

Therefore $\mu_{\mathbb Q}(n)=n$.
