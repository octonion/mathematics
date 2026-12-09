# Graph-state torsion and entanglement across a cut

November 2026 research draft for cyclic local dimensions. The general construction, degree bounds, and determinant bounds are analytical claims. The finite check below covers the cube example.

## 1. A complete arithmetic description of one bipartition

Take an invertible integer matrix $B\in\mathbb Z^{N\times N}$. For each local dimension $d\ge2$, form the ordinary complex quantum state
$$
|\Gamma_d(B)\rangle
=
d^{-N}
\sum_{x,y\in(\mathbb Z/d\mathbb Z)^N}
e^{2\pi i x^{\mathsf T}By/d}|x\rangle|y\rangle.
$$

This is a bipartite weighted graph state. When $B$ has entries in $\{0,1\}$, it is an ordinary unweighted graph-state construction: initialize every qudit in the uniform superposition and apply one controlled-phase gate for each edge. Graph states in arbitrary local dimensions are part of the established qudit formalism. 

Throughout this discussion, $d=p^a$ means a **cyclic $\mathbb Z/p^a\mathbb Z$ construction**, not a finite-field $\mathbb F_{p^a}$ construction.

Let
$$
T=\operatorname{coker}B
\cong\bigoplus_{i=1}^N\mathbb Z/s_i\mathbb Z,
$$
where $s_i$ are the Smith invariants. Write
$$
T[d]=\{t\in T:dt=0\}.
$$

The reduced density matrix has a flat nonzero spectrum, with Schmidt rank
$$
R_d=\frac{d^N}{|T[d]|}.
$$
Consequently,
$$
\boxed{
S_d(B)=N\log d-\log|T[d]|.
}
\tag{1}
$$

Thus the entanglement deficit is exactly
$$
\boxed{
\Delta_d(B):=N\log d-S_d(B)=\log|T[d]|.
}
\tag{2}
$$

This is more informative than a collection of exceptional primes: **the complete dimension-dependent entropy profile is a finite abelian group.**

For example, if
$$
T_{(p)}=\bigoplus_i\mathbb Z/p^{e_i}\mathbb Z,
$$
then
$$
\frac{\Delta_{p^a}}{\log p}
=\sum_i\min(a,e_i),
$$
and hence
$$
\boxed{
\frac{\Delta_{p^a}-\Delta_{p^{a-1}}}{\log p}
=\#\{i:e_i\ge a\}.
}
\tag{3}
$$

Successive prime-power dimensions recover every layer of the $p$-primary group. These deficits are increasing and discretely concave in $a$.

The nontrivial inverse question is now:

> Which such profiles can be implemented by a graph whose interactions are unweighted and whose maximum degree is bounded?

There is a clean answer.

## 2. Degree three is universal; degree two is not

### A small example: the cube distinguishes dimension three

Consider
$$
B=J_4-I_4=
\begin{pmatrix}
0&1&1&1\\
1&0&1&1\\
1&1&0&1\\
1&1&1&0
\end{pmatrix}.
$$
Its Smith invariants are
$$
1,1,1,3.
$$
The associated bipartite graph is the ordinary cube graph, with its two color classes forming the bipartition.

Therefore
$$
\boxed{
S_d=4\log d-\log\gcd(d,3).
}
\tag{4}
$$

The same graph architecture has maximal entanglement across that bipartition at dimensions $2,5,7,\ldots$, but loses one qutrit’s worth of entanglement at dimension $3$. At dimension $9$, it still loses only $\log3$, not $\log9$.

Nothing exotic has been added to quantum mechanics. This is interference in ordinary complex graph states.

### Why degree two cannot do this

Suppose $B$ has entries in $\{0,\pm1\}$, and every row and column contains at most two nonzero entries.

Its bipartite support graph consists of paths and cycles. For an invertible square matrix, each connected component must have equally many row and column vertices.

A path component has a unique perfect matching, so its determinant is $\pm1$. A cycle component has two perfect matchings, so its determinant is $0$ or $\pm2$. In the nonsingular case, the cycle has Smith invariants
$$
1,\ldots,1,2.
$$

It follows that
$$
\boxed{
T\cong(\mathbb Z/2\mathbb Z)^t
\quad\text{for every such degree-two architecture.}
}
\tag{5}
$$

There are no odd-prime defects, and not even a cyclic $\mathbb Z/4\mathbb Z$ defect.

### A constructive universality theorem

The following statement follows from the construction below.

> **Degree-three realization theorem.**  
> Every nontrivial finite abelian group $T$ can be realized by an invertible $\{0,1\}$-matrix $B$ having at most three ones in each row and column, with
> $$
> \operatorname{coker}B\cong T,
> \qquad
> N=O(\log|T|).
> $$
> Consequently, a simple unweighted bipartite graph of maximum degree three realizes the entropy profile
> $$
> S_d=N\log d-\log|T[d]|
> $$
> simultaneously for every $d\ge2$.

The contrast is exact:
$$
\boxed{
\text{degree two: only elementary $2$-torsion;}
\qquad
\text{degree three: arbitrary finite abelian torsion.}
}
$$

This is a much more concrete result than the original proposed “entanglement deficit budget.”

### Construction: compile an integer into a sparse presentation

It suffices to realize $T=\mathbb Z/M\mathbb Z$, since block sums handle direct sums.

Write
$$
M=(1b_1b_2\cdots b_\ell)_2.
$$
Introduce generators
$$
x_0,\ldots,x_\ell,\quad
y_0,\ldots,y_\ell,\quad
z_1,\ldots,z_\ell,\quad
w_1,\ldots,w_\ell,
$$
with relations
$$
y_0=x_0,
$$
and, for $1\le j\le\ell$,
$$
x_j=x_{j-1},\qquad
z_j=y_{j-1},\qquad
w_j=y_{j-1}+z_j,\qquad
y_j=w_j+b_jx_j.
$$
Finally impose
$$
y_\ell=0.
$$

Eliminating the auxiliary generators gives
$$
x_j=x_0,\qquad
y_j=(1b_1\cdots b_j)_2\,x_0,
$$
so the final relation is exactly
$$
Mx_0=0.
$$

The presentation matrix is square of size $4\ell+2$, has entries in $\{0,\pm1\}$, and every row and column has at most three nonzero entries. All eliminations use unit coefficients, so its Smith form is
$$
\operatorname{diag}(1,\ldots,1,M).
$$

The remaining negative signs can also be removed without increasing the maximum degree.

To replace a $-1$ entry at $(i,j)$, set that entry to zero, calling the resulting matrix $B_0$, and enlarge to
$$
\widetilde B=
\begin{pmatrix}
B_0&e_i\\
e_j^{\mathsf T}&1
\end{pmatrix}.
$$
Integral row and column operations give
$$
\widetilde B\sim
\operatorname{diag}(B_0-e_ie_j^{\mathsf T},1).
$$
Thus the old cokernel is preserved, with one additional unit Smith invariant.

Graphically, this replaces a negative edge by a three-edge path of positive edges. The new vertices have degree two, and the old degrees do not increase.

Applying this to every negative entry produces the desired unweighted degree-three graph. The size remains $O(\log M)$. I also checked the construction with exact Smith normal forms for examples including $M=101,257,1009$; the elimination argument above is the proof.

### The determinant method proves that the size is optimal

For an unweighted degree-three $N\times N$ matrix,
$$
|\det B|\le3^{N/2}
$$
by Hadamard’s inequality. Since
$$
|\det B|=|T|,
$$
every realization satisfies
$$
\boxed{
N\ge\frac{2\log|T|}{\log3}.
}
\tag{6}
$$

Together with the construction:
$$
\boxed{
\text{minimum size of a degree-three realization of $T$}
=\Theta(\log|T|).
}
\tag{7}
$$

This supplies both an inverse theorem and a matching-order resource lower bound.

One consequence is particularly useful conceptually: **bounded interaction degree does not impose a size-independent cutoff beyond which all prime dimensions have exactly maximal entanglement.** Any chosen prime $p$ can be exceptional in an architecture of size $O(\log p)$. What bounded degree controls is the *fractional size* of the deficit, not the largest exceptional prime.

## 3. What makes this more than an arithmetic curiosity?

There are genuine applications, but also a limit to what has been established.

The construction replaces a potentially enormous integer coupling $M$ by a logarithmic-size network of unit couplings. It can therefore be viewed as **compiling dimension dependence into interaction topology**.

For a cyclic target,
$$
T=\mathbb Z/M\mathbb Z,
$$
the resulting state is maximally entangled across the designated cut whenever $\gcd(d,M)=1$, with an exactly prescribed loss otherwise. More general groups prescribe both the number of affected entangled degrees of freedom and their prime-power behavior.

This gives explicit benchmarks for dimension-independent graph-state implementations and an inverse-design problem with a solved asymptotic resource cost.

However, it does **not** establish a quantum speedup, a protected quantum memory, or a high-distance code. It controls one bipartition. The much harder extension is to control the compatible torsion data of many cuts or of the relative lattices governing logical operators.

That distinction matters because torsion already has an operational role in quantum coding: Vuillot, Ciani, and Terhal’s homological rotor codes encode finite-dimensional logical systems through integral homology torsion.  Also, local-dimension-invariant stabilizer-code research already studies determinant-based bounds on when code distance survives changing the local dimension, including a recent sparse-code treatment. 

Accordingly, I would treat **degree-three universality, the degree-two obstruction, and optimal logarithmic size** as precise claims to compare against the literature—not claim that “torsion controls quantum information” is a new discovery.

## 4. The stronger fixed-dimension result: arithmetic certificates against approximate compression

The second direction concerns a single ordinary quantum state, not a family of different local dimensions.

Let
$$
|\psi_A\rangle
=
\frac1{\sqrt Z}\sum_{i,j}A_{ij}|i\rangle|j\rangle,
\qquad
A\in\mathbb Z^{m\times n},
\qquad
Z=\|A\|_F^2.
$$
Assume its rational rank $r$ has been independently certified.

Suppose a positive integer $Q$ divides every $r\times r$ minor of $A$. Define
$$
\boxed{
\varepsilon
=
\log\frac Zr-\frac{2}{r}\log Q.
}
\tag{8}
$$

The arithmetic certificate yields a quantitative restriction on the entire Schmidt spectrum.

### The spectral inequality

Let $\lambda_1,\ldots,\lambda_r$ be the nonzero Schmidt probabilities. Cauchy–Binet gives
$$
Z^r\prod_{i=1}^r\lambda_i
=
\sum_{\substack{|I|=|J|=r}}\det(A_{I,J})^2
\ge Q^2.
$$
Consequently,
$$
\boxed{
D_{\mathrm{KL}}(u_r\Vert\lambda)\le\varepsilon,
}
\tag{9}
$$
where $u_r$ is uniform on $r$ points.

This is closely related to the established $G$-concurrence, which is the normalized geometric mean of the Schmidt probabilities. The new proposed mechanism is to lower-bound that geometric mean through arithmetic divisibility rather than calculate the spectrum. 

One immediate consequence is
$$
\boxed{
\max_{\Phi\text{ maximally entangled of rank }r}
|\langle\Phi|\psi_A\rangle|^2
\ge e^{-\varepsilon}.
}
\tag{10}
$$

Indeed, the maximum on the left is
$$
\frac1r\left(\sum_i\sqrt{\lambda_i}\right)^2,
$$
and arithmetic–geometric mean bounds it below by
$$
r\left(\prod_i\lambda_i\right)^{1/r}.
$$

But the more useful conclusion is an approximation lower bound.

### Exact rank is fragile; approximate rank is not

Order the Schmidt probabilities decreasingly and set
$$
t_k=\lambda_1+\cdots+\lambda_k,\qquad
\alpha=\frac kr.
$$
The best squared fidelity with any normalized state of Schmidt rank at most $k$ is exactly $t_k$.

Coarse-graining (9) into the largest $k$ probabilities and the remainder gives
$$
\boxed{
d_{\mathrm{bin}}(\alpha\Vert t_k)\le\varepsilon,
}
\tag{11}
$$
where
$$
d_{\mathrm{bin}}(a\Vert t)
=
a\log\frac at+(1-a)\log\frac{1-a}{1-t}.
$$

For $t\ge\alpha$, this is increasing in $t$. Therefore (11) provides a sharp, one-variable upper bound on the achievable fidelity of every low-Schmidt-rank approximation.

For example, if
$$
\varepsilon\le0.1,
$$
then a state having squared fidelity at least $0.99$ with $|\psi_A\rangle$ must have Schmidt rank at least approximately
$$
\boxed{0.9195\,r.}
\tag{12}
$$

Thus, when $r$ is exponential in the number of qubits, the arithmetic certificate can rule out **constant-error approximation with substantially smaller Schmidt rank**.

A matrix product state has Schmidt rank at most its bond dimension across the corresponding cut. Hence this becomes a lower bound on approximate matrix-product-state bond dimension, or on the product of bond dimensions crossing a specified tensor-network cut. The role of Schmidt rank in such simulation methods is foundational. 

It is not a lower bound against every classical simulation algorithm: highly entangled stabilizer states are an immediate reason not to make that stronger claim.

### The same certificate works for noisy mixed states

Let $\rho$ be an experimentally prepared state, and suppose one can certify its fidelity with the target:
$$
\langle\psi_A|\rho|\psi_A\rangle\ge F_0.
$$

A mixed state has Schmidt number at most $k$ when it admits a convex decomposition into pure states of Schmidt rank at most $k$. This is the standard mixed-state extension introduced by Terhal and Horodecki. 

Every such mixed state satisfies
$$
\langle\psi_A|\rho|\psi_A\rangle\le t_k.
$$
Therefore, whenever $k/r<F_0$,
$$
\boxed{
d_{\mathrm{bin}}\!\left(\frac kr\middle\Vert F_0\right)>\varepsilon
\quad\Longrightarrow\quad
\operatorname{SN}(\rho)>k.
}
\tag{13}
$$

This is an **arithmetic route to a high-dimensional entanglement witness**.

The ideal target has exact integer amplitudes, but the measured state need not. Noise enters through the certified fidelity $F_0$, not through an assumption that experimental amplitudes remain integral.

That is an important improvement over a bare modular-rank statement.

## 5. The surprising link: modular tensor-network compression can certify complex non-compressibility

Where could the divisor $Q$ come from without calculating exponentially many minors?

Here is a concrete formulation that closely matches the original determinant-method philosophy.

Suppose that, for various primes $p$ and powers $p^a$, the amplitude matrix has a factorization
$$
A\equiv U_{p,a}V_{p,a}\pmod{p^a},
\tag{14}
$$
where the inner dimension is $k_{p,a}$.

Such a factorization is exactly what a low-bond-dimension representation across the cut would supply, but now over the ring $\mathbb Z/p^a\mathbb Z$.

Let $s_1,\ldots,s_r$ be the nonzero Smith invariants of $A$. Smith normal form over this ring implies
$$
\#\{i:v_p(s_i)<a\}\le k_{p,a}.
$$
Equivalently,
$$
\#\{i:v_p(s_i)\ge a\}\ge r-k_{p,a}.
$$

Summing the certified layers gives
$$
\boxed{
\log Q\ge
\sum_p\sum_{a}
(r-k_{p,a})\log p,
}
\tag{15}
$$
where the sum runs over the available certified levels and $0\le k_{p,a}\le r$.

Combining (8), (13), and (15) produces the unexpected implication:

> **A state whose exact amplitudes admit sufficiently strong compression modulo prime powers can be certified to resist approximate compression over $\mathbb C$.**

The qualification “sufficiently strong” is essential: the valuation gain must be large relative to the normalization $Z$, and characteristic-zero rank must be independently known.

This is not merely an analogy with Green’s argument. It has the same three separate ingredients:

$$
\begin{array}{c}
\text{independent nonvanishing / rank certificate},\$$2mm]
\text{archimedean size bound from }Z,\$$2mm]
\text{many layers of modular degeneracy}.
\end{array}
$$

The higher congruence layers play the role of the higher-order jets.

### Why this could be accessible for circuit-defined states

For a circuit built from Hadamard gates and integer-entry gates such as permutations and sign changes, suppose there are $h$ Hadamard gates. Its output can be written
$$
|\psi\rangle=2^{-h/2}\sum_z a_z|z\rangle,
\qquad a_z\in\mathbb Z.
$$
Unitarity gives
$$
\sum_z a_z^2=2^h.
$$

Thus the archimedean normalization is known **without expanding the amplitude tensor**:
$$
Z=2^h.
$$

After reshaping the amplitudes across a bipartition, the remaining tasks are to certify rational rank and derive prime-power compression formulas. The normalization side of the determinant comparison is already free.

This suggests a specific target:

> Find an explicit non-stabilizer circuit family whose amplitude matrices have succinct modular factorizations at many $2$-adic levels, while having independently certifiable exponential rational rank.

A successful construction with bounded $\varepsilon$ would yield a robust, quantitative entanglement or tensor-network lower bound without diagonalizing a reduced density matrix.

That is the direction with the greatest potential to go beyond a reformulation of known stabilizer algebra.

## 6. Two checks that prevent misleading conclusions

### Modular simplification alone does not imply substantial entanglement

Take
$$
A=\operatorname{diag}(M,1,\ldots,1).
$$
It loses rank modulo every prime dividing $M$, but its normalized quantum state tends to a product state as $M\to\infty$.

Our theorem correctly detects the problem:
$$
Z=M^2+r-1,
\qquad Q=M,
$$
so $\varepsilon$ becomes large. The archimedean cost overwhelms the divisibility gain.

Likewise, multiplying every amplitude by a common integer cannot improve the conclusion:
$$
A\mapsto cA,\qquad
Z\mapsto c^2Z,\qquad
Q\mapsto c^rQ
$$
leaves $\varepsilon$ unchanged.
