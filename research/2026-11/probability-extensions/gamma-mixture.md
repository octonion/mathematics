# Finite mixtures of a sign-regular gamma quotient

November 2026 research draft.

The [Karp–Vishnyakova–Zhang result](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/kvz-gamma-quotient/PROOF.md) proves that, for noninteger $\delta>0$,

$$
K_\delta(x,y)
=
\frac{\Gamma(x+y+\delta)}{\Gamma(x+y)}
$$

has nonzero minors of every order on increasing positive grids.

This has a direct consequence for our recovery geometry.

### Finite-atomic identification

Let $\nu$ be a measure supported on at most $q$ unknown positive points. Define

$$
H_\delta(x)=
\int K_\delta(x,y)\,\nu(dy).
$$

Then

$$
\boxed{
\text{Values of $H_\delta$ at any $2q$ distinct positive points
uniquely determine $\nu$.}
}
\tag{11}
$$

**Proof.** Subtract two candidate $q$-atomic measures. Their difference has $r\le2q$ support points. Choose $r$ of the observed $x$-values. The resulting $r\times r$ matrix is invertible by strict sign regularity, so every signed coefficient must vanish.

This is more than a formal transform analogy: there is a concrete observation model.

Let

$$
T\mid Y=y\sim\operatorname{Gamma}(y,1),
\qquad Y\sim\nu,
$$

and independently add $G_x\sim\operatorname{Gamma}(x,1)$. Gamma additivity yields

$$
\boxed{
\mathbb E(T+G_x)^\delta
=
\int
\frac{\Gamma(x+y+\delta)}{\Gamma(x+y)}
\,\nu(dy).
}
\tag{12}
$$

Therefore, $2q$ appropriately chosen fractional-moment measurements identify an at-most-$q$-component gamma-shape mixture.

There is a useful parameter distinction:

- For **noninteger** $\delta$, the kernel has full rank at every finite order.
- For an integer $\delta=m$, it becomes
  $$
  K_m(x,y)=(x+y)^{\overline m},
  $$
  a polynomial kernel of rank $m+1$.

The integer case therefore loses information for sufficiently rich mixing classes. It does not imply failure for every fixed $q$; sufficiently many ordinary moments can still identify a small atomic mixture.

This belongs naturally in our [partial-population recovery framework](https://github.com/long-mathematics/partial-population-inference/blob/main/README.md). The next issue would be **stable recovery with noisy data**, especially when support points approach one another or $\delta$ approaches an integer. Exact identifiability alone supplies no conditioning bound or confidence guarantee.
