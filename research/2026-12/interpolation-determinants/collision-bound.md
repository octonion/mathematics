# Multiplicities in the collision estimate for an interpolation determinant

## 2. The interpolation-determinant technique deserves a close look—and admits a small improvement

Family 017’s argument about the irrationality exponent of $\pi$ uses rows grouped by a common transverse index. Rows in one group test the same vector of analytic functions. When expanded in Taylor coefficients, repeated Taylor degrees within that group produce identical coefficient rows and hence a zero determinant term. This forces a quadratic saving in the group size.

The portable mechanism can be stated independently of the specialized interpolation theorem.

### An explicit determinant lemma

Suppose the rows of an $M\times M$ matrix are

$$
r_i=\sum_{d\ge0}b_{i,d}c_{a_i,d},
$$

where $c_{a,d}\in\mathbb C^M$, and assume

$$
|(c_{a,d})_j|\le D,
\qquad
|b_{i,d}|\le B_iq^d,
\qquad 0<q<1.
$$

Let

$$
n_a=\#\{i:a_i=a\}.
$$

Then

$$
\boxed{
|\det(r_1,\ldots,r_M)|
\le
M^{M/2}D^M
\left(\prod_{i=1}^M B_i\right)
\prod_a
\frac{n_a!\,q^{\binom{n_a}{2}}}
{\prod_{j=1}^{n_a}(1-q^j)}.
}
$$

The proof is short. The expansion converges absolutely. Terms containing a repeated pair $(a,d)$ vanish. Hadamard bounds each remaining coefficient determinant by $M^{M/2}D^M$. Finally,

$$
\sum_{\substack{d_1,\ldots,d_n\ge0\\
d_1,\ldots,d_n\ \mathrm{distinct}}}
q^{d_1+\cdots+d_n}
=
\frac{n!\,q^{\binom n2}}
{\prod_{j=1}^{n}(1-q^j)}.
$$

Multiplying this identity over the row types proves the estimate.

The decisive factor is

$$
q^{\sum_a\binom{n_a}{2}}.
$$

If there are at most $A$ occupied row types, then

$$
\sum_a n_a^2\ge \frac{M^2}{A}.
$$

Thus a small number of analytic row types can generate a substantial determinant saving.

### A concrete strengthening of the source estimate

The source’s [collision estimate](https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/determinant.tex) uses half the geometric decay to enforce distinct degrees and sums the remaining half freely. The exact summation above retains the full decay, with explicit factorial overhead.

In its $q=1/2$ setting, this improves the isolated quadratic coefficient from

$$
\frac{\log 2}{4}
\quad\text{to}\quad
\frac{\log 2}{2},
$$

after adjusting the lower-order error. The additional logarithmic cost is $O(M\log M)$; with its fixed parameters, $M$ grows polynomially in the degree parameter $H$, so this cost is $o(MH)$.

This is an elementary sharpening of an intermediate inequality. Its effect on optimized final parameters would require a separate calculation.

### Where it could enter our effective E-function work

I checked the current repository rather than relying only on our earlier discussion. The [selected exponential optimization](https://github.com/long-mathematics/effective-e-function-measures/blob/main/notes/selected-exponential-optimization.md) already improves the coefficient count by retaining derivative-order information. Its final linear-form argument uses a fixed $3\times3$ determinant and $2\times2$ cofactors.

That matters: **a growing quadratic collision gain would have to appear in an auxiliary matrix upstream of that final determinant.** It cannot be obtained by treating the fixed final minor as though its dimension grew with the auxiliary degree.

The promising investigation would be:

1. Construct a growing interpolation or auxiliary matrix after accounting for exact differential relations.
2. Identify a genuinely small family of repeated analytic row types.
3. Prove nonvanishing of a suitable minor effectively.
4. Compare the explicit collision gain with the full coefficient and denominator cost.
5. Optimize the weighted index set.

The main attraction is that this separates three logically different tasks:

$$
\text{rank/nonvanishing},\qquad
\text{arithmetic height},\qquad
\text{analytic smallness}.
$$

That separation fits our canonical-module and slope–fiber framework well.

There is also a specific effectivity constraint. The source’s interpolation theorem is adapted to logarithmic curves, and its final approximation threshold is expressly ineffective. We would need an explicit rank certificate or explicit interpolation threshold appropriate to our differential system.

### Relevance to the $p$-adic Laguerre problem

This is a useful determinant-design principle for that program too, but it leaves the arithmetic obstruction intact.

The next question would be whether the translated Laguerre blocks admit a row decomposition with sufficiently few types and sufficiently strong decay. Any resulting gain must then be compared with the actual denominator valuations.

The complex argument’s exact row translation uses exponential periods. We would need a different exact identity in the $p$-adic setting. A stronger archimedean determinant estimate by itself does not supply the restricted specialization theorem or exact-radius rigidity we have been seeking.
