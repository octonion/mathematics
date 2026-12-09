# A sufficient field-exclusion criterion

Proposed extension of [A signed sum of reciprocal Fibonacci squares](https://hexagonmath.org/2612.00644v1). The determinant estimates are imported from that paper.

## Why the proof technique is interesting

The authors adapt an irrationality proof based on Hankel determinants into an algebraic-number-field exclusion argument.

They construct integer polynomials $P_K(t,Y)$ such that, for

$$
\xi(b)=\sum_{m\ge1}\frac{m}{b^m+1+b^{-m}},
$$

the following properties hold:

- $P_K(b,\xi(b))\ne0$ for infinitely many $K$.
- $\deg_Y P_K=O(K)$.
- At the distinguished real embedding,
  $$
  \log|P_K(b,\xi(b))|
  \le -\delta K^3\log b+o(K^3),
  $$
  where $\delta=0.0571491$.
- Uniformly over the closed unit disk, for fixed $Y$,
  $$
  \log^+|P_K(t,Y)|
  =O_Y(K^2\log^3 K).
  $$

Assuming $\xi(b)\in\mathbb Q(b)$, clearing denominators and taking the field norm produces nonzero rational integers whose absolute values tend to zero, a contradiction.

The important feature is the separation between cubic decay at the distinguished embedding and subcubic growth at the other embeddings. This is what makes the argument work even for Salem numbers, whose conjugates can lie on the unit circle.

## An extension beyond Pisot and Salem numbers

There appears to be a useful generalization of their argument that does not require all other conjugates to lie inside the unit disk.

From their determinant construction, one obtains the degree bound

$$
\deg_t P_K\le 2.8178509K^3+o(K^3).
$$

Applying the maximum modulus principle to the reciprocal polynomial then gives, outside the unit disk,

$$
\log^+|P_K(t,Y)|
\le
2.8178509K^3\log|t|+o(K^3).
$$

Consequently, the same norm argument establishes the following sufficient condition.

**Proposed extension.** Let $b>1$ be a real algebraic integer. If

$$
\boxed{
\sum_{\sigma\ne\mathrm{id}}
\log^+|\sigma(b)|
<
0.02028\log b,
}
$$

then

$$
\xi(b)\notin\mathbb Q(b).
$$

This permits additional expanding conjugates, provided their combined growth is sufficiently small relative to the dominant conjugate. Pisot and Salem numbers become special cases of a broader Mahler-measure criterion.

This is a derivation from the paper's estimates, not a theorem stated in the paper. I have not independently audited all the underlying arithmetic determinant estimates or checked the novelty of this extension.
