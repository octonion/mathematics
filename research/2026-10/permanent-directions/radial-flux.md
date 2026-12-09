# Radial flux

## 1. An explicit $9\times9$ counterexample

I independently constructed and verified the following integer matrix:

$$
B=\begin{pmatrix}
1&0&2&0&0&0&0&0&0\\
2&1&0&0&0&0&0&0&0\\
0&0&1&0&0&1&0&0&1\\
0&1&0&1&0&0&1&0&0\\
0&0&0&0&2&0&1&0&0\\
0&0&0&0&0&2&0&1&0\\
0&1&0&1&0&0&1&0&0\\
0&0&0&1&0&0&0&2&0\\
0&0&0&0&1&0&0&0&2
\end{pmatrix}.
$$

Every row and column sums to $3$. Thus $A=B/3$ is doubly stochastic.

Exact integer calculations give

$$
\operatorname{per}B=96,
\qquad
\sigma_8(B)=2640,
$$

where

$$
\sigma_{n-1}(B)
=\sum_{i,j}\operatorname{per}B(i\mid j).
$$

Writing

$$
f(\theta)=\operatorname{per}((1-\theta)J_9+\theta A),
$$

the derivative at the endpoint is

$$
\begin{aligned}
f'(1)
&=9\operatorname{per}A-\frac19\sigma_8(A)\\
&=\frac{9\cdot96}{3^9}
-\frac{2640}{9\cdot3^8}\\
&=\boxed{-\frac{16}{19683}<0}.
\end{aligned}
$$

Therefore the permanent actually **decreases as $\theta$ approaches $1$**.

This is an exact counterexample, not merely a numerical observation.

## 2. A useful exact flux identity

Our flux calculus gives a more revealing reformulation.

Let $\sigma_k(A)$ denote the sum of permanents of all $k\times k$ submatrices of $A$, with $\sigma_0(A)=1$. Define

$$
R_k(A)=\frac{\sigma_k(A)}{\sigma_k(J_n)}.
$$

Since

$$
\sigma_k(J_n)=\binom nk^2\frac{k!}{n^k},
$$

multilinearity of the permanent gives the exact identity

$$
\boxed{
f(\theta)=\operatorname{per}(J_n)
\sum_{k=0}^n
\binom nk\theta^k(1-\theta)^{n-k}R_k(A).
}
\tag{1}
$$

Equivalently, for $K_\theta\sim\operatorname{Bin}(n,\theta)$,

$$
\frac{f(\theta)}{\operatorname{per}(J_n)}
=\mathbb E[R_{K_\theta}(A)].
$$

Differentiating yields

$$
\boxed{
f'(\theta)
=n\operatorname{per}(J_n)
\mathbb E\!\left[
R_{K+1}(A)-R_K(A)
\right],
\quad K\sim\operatorname{Bin}(n-1,\theta).
}
\tag{2}
$$

This is a direct connection to our pivotal-event method: the derivative is an average of **discrete marginal gains**, with the binomial distribution supplying the tilt.

It immediately gives a sufficient condition for radial monotonicity:

$$
R_{k+1}(A)\ge R_k(A)
\quad\text{for every }k.
\tag{3}
$$

Condition (3) is precisely the Holens–Đoković inequalities, which are stronger than radial Friedland–Minc monotonicity and were disproved by Wanless in 1999.

Our original conjecture is therefore equivalent to the weaker requirement that the *binomial average* of these increments remain nonnegative, even when individual increments have unfavorable signs.

### A useful consequence: an exact unimodality criterion

Suppose the nonzero increments

$$
\Delta_k=R_{k+1}(A)-R_k(A)
$$

have at most one sign change, from positive to negative.

Then $f'(\theta)$ has at most one zero in $(0,1)$, apart from multiplicities.

Indeed, substituting $z=\theta/(1-\theta)$ into (2) produces

$$
f'(\theta)
=n\operatorname{per}(J_n)(1-\theta)^{n-1}
\sum_{k=0}^{n-1}\binom{n-1}{k}\Delta_kz^k.
$$

The polynomial has at most one positive root by Descartes' rule of signs.

In particular, if the first nonzero increment is positive and the last is negative, the radial permanent has a **unique interior maximum**.

For our explicit $9\times9$ counterexample, exact calculation gives

$$
R_0=R_1=1
<R_2<R_3<\cdots<R_8,
\qquad R_9<R_8.
$$

Thus its radial permanent increases, reaches exactly one maximum, and then decreases. The maximum occurs at approximately

$$
\boxed{\theta_*=0.9937074359.}
$$

So the counterexample itself has a remarkably simple one-transition structure, naturally explained by the pivotal-flux representation.

## 3. A positive theorem from the foliation method

We can recover an important known positive class with a particularly clean argument.

**Theorem.** Suppose $A$ is symmetric, positive semidefinite, and doubly stochastic. Then

$$
\operatorname{per}((1-\theta)J_n+\theta A)
$$

is strictly increasing for $0<\theta\le1$, unless $A=J_n$.

Moreover, every Taylor coefficient about $\theta=0$, except the zero linear coefficient, is nonnegative.

The monotonicity assertion is known from Hwang's work.  Here is a direct tensor proof of the stronger coefficient property.

**Proof.** Put $B=A-J_n$. Since $A$ is positive semidefinite and $A\mathbf1=\mathbf1$, the matrix $B$ is also positive semidefinite.

Choose Gram vectors $v_1,\ldots,v_n$ with

$$
B_{ij}=\langle v_i,v_j\rangle.
$$

By multilinearity,

$$
\operatorname{per}(J_n+\theta B)
=
\sum_{k=0}^n
\frac{(n-k)!}{n^{n-k}}
C_k(B)\theta^k,
$$

where

$$
C_k(B)=
\sum_{\substack{|I|=k\\|S|=k}}
\operatorname{per}B[I,S].
$$

Let $v_I$ denote the symmetrized tensor product of the vectors indexed by $I$. The Gram permanent identity gives

$$
\boxed{
C_k(B)=k!\left\|\sum_{|I|=k}v_I\right\|^2\ge0.
}
$$

Thus all Taylor coefficients are nonnegative.

Furthermore, double stochasticity implies $C_1(B)=0$, while

$$
C_2(B)=\frac12\|B\|_F^2.
$$

Consequently, for $A\ne J_n$, the quadratic coefficient is strictly positive. All higher coefficients are nonnegative, so the derivative is strictly positive for $\theta>0$. $\square$

This is exactly the kind of **geometric positivity certificate** we have sought in the foliation program.

## 4. A further sufficient condition beyond positive semidefiniteness

The same expansion proves another useful theorem.

**Rank-one alignment theorem.** Let $u,v\in\mathbb R^n$ have coordinate sums zero. Suppose

$$
A=J_n+\lambda uv^{\mathsf T},
\qquad\lambda>0,
$$

is entrywise nonnegative.

If

$$
e_k(u)e_k(v)\ge0
\qquad (2\le k\le n),
$$

where $e_k$ denotes the elementary symmetric polynomial, then the radial permanent is nondecreasing.

Indeed,

$$
\boxed{
\operatorname{per}(J_n+\theta\lambda uv^{\mathsf T})
=
\sum_{k=0}^n
\frac{k!(n-k)!}{n^{n-k}}
\lambda^k e_k(u)e_k(v)\theta^k.
}
$$

All nonconstant coefficients are therefore nonnegative.

An explicit family satisfying these conditions is obtained when **each of $u$ and $v$ has exactly one negative coordinate and all other coordinates are positive**.

To verify this, write the exceptional negative coordinate of $u$ as $-L$, where $L$ is the sum of the other coordinates $a_i>0$. Then

$$
e_k(u)=e_k(a)-Le_{k-1}(a)<0
\qquad(k\ge2),
$$

because

$$
k e_k(a)\le Le_{k-1}(a).
$$

The same holds for $v$, so every product $e_k(u)e_k(v)$ is positive.

This supplies a family of nonsymmetric radial-monotone matrices that need not be positive semidefinite even after independent row and column permutations.

## 5. What restricted averaging contributes

There is also a useful second-variation identity.

For distinct rows $i,j$ and columns $a,b$, let

$$
D=(e_i-e_j)(e_a-e_b)^{\mathsf T}.
$$

This is an elementary $2\times2$ switch, preserving every row and column sum.

Whenever $X+sD$ is nonnegative,

$$
\boxed{
\frac{d^2}{ds^2}\operatorname{per}(X+sD)
=
4\operatorname{per}X[\widehat{i,j}\mid\widehat{a,b}]
\ge0.
}
$$

Hence the permanent is convex along every admissible elementary four-cycle switch.

This is a strong local restricted-averaging property. It does not imply convexity along arbitrary radial directions, because mixed second variations can have either sign. Our $9\times9$ counterexample demonstrates the obstruction.

## 6. Where this leaves the research problem

We now have three complementary certificates:

| Technique | What it supplies |
|--------|--------|
| Flux calculus | Exact binomial averages of normalized permanental-minor increments |
| Restricted averaging | Nonnegative curvature along elementary bistochastic switches |
| Pivotal/second-variation method | Binomial smoothing, curvature identities, and sign-variation control of critical points |

The strongest remaining target is not universal radial monotonicity, but a structural theorem characterizing its domain of validity.

A particularly worthwhile question is:

**Can we classify broad classes of doubly stochastic matrices for which the increment sequence $R_{k+1}-R_k$ has at most one sign change?**

That would establish radial unimodality for those classes, even when monotonicity fails. A second target is to find restricted averaging operations that preserve the nonnegativity of all binomially averaged increments, without requiring each increment to be nonnegative.

**Conclusion:** We cannot prove the stated 1978 conjecture because it is false. But we have an explicit counterexample, an exact pivotal-flux representation, a clean tensor proof of the positive-semidefinite case, a rank-one alignment theorem, and a natural route toward a much broader theory of radial permanent extremality.
