# Odd harmonic endpoints and a weight-five pole cancellation

November research note in the notation of the [Bachmann extension manuscript](bachmann_extensions_sources_and_certificates/). The algebraic construction isolates the weight-five endpoint while retaining a rank-one summand. The determinant, denominator and size estimates needed for individual nonvanishing or nonrationality at weight five remain open.

## 1. The harmonic identity works at every odd weight

For a fixed odd integer $k\ge3$, put
$$
z_{p,k}=\frac{B_{p-k}}k\bmod p.
$$
Then, for sufficiently large primes,
$$
\boxed{
H_{\lfloor p/6\rfloor}^{(k)}
\equiv-\beta_k z_{p,k}\pmod p,
\qquad
\beta_k=\frac{6^k-2^k-3^k-1}{2}.
}
$$

Thus:

| $k$ | $\beta_k$ | Harmonic congruence |
|---:|---:|---|
| $3$ | $90$ | $H_{\lfloor p/6\rfloor}^{(3)}\equiv-30B_{p-3}$ |
| $5$ | $3750$ | $H_{\lfloor p/6\rfloor}^{(5)}\equiv-750B_{p-5}$ |
| $7$ | $138810$ | $H_{\lfloor p/6\rfloor}^{(7)}\equiv-19830B_{p-7}$ |

All congruences are modulo $p$.

The proof is the same Bernoulli-polynomial calculation as at weight three. Set $d=p-k$, which is even. The power-sum formula and reflection give
$$
H_{\lfloor p/6\rfloor}^{(k)}
\equiv
\frac{B_d(1/6)-B_d}{d}\pmod p.
$$
The multiplication formula gives
$$
2B_d(1/6)
=(2^{1-d}-1)(3^{1-d}-1)B_d.
$$
Since
$$
1-d\equiv k\pmod{p-1},
\qquad d\equiv-k\pmod p,
$$
the stated formula follows.

So **the Bernoulli endpoint identity is not the obstacle**. We can encode $Z_{\mathcal A}(5)$, $Z_{\mathcal A}(7)$, and every other fixed odd weight through corresponding harmonic sums.

## 2. What is special about the cubic construction

Recall
$$
E_{a,r}(t)
=(t+a)^{-r}+(-1)^r(t-a)^{-r},
$$
$$
O_{a,r}(t)
=(t+a)^{-r}-(-1)^r(t-a)^{-r}.
$$

Bachmann uses only $r=1,2$. The products are odd rational functions with poles of order at most four. Parity eliminates the total coefficients of even-order poles, and decay eliminates the total simple-pole coefficient. **The cubic coefficient is the only one left.**

If we increase the pole orders to reach weight five, both cubic and fifth-order contributions can survive.

For example,
$$
E_{a,2}(t)O_{a,3}(t)
$$
has total cubic coefficient
$$
\frac1{2a^2}
$$
and total fifth-order coefficient $2$. Its endpoint contribution is therefore
$$
\boxed{
\frac1{2a^2}H_h^{(3)}+2H_h^{(5)}.
}
$$
At $h=\lfloor p/6\rfloor$, this becomes
$$
-\frac{45}{a^2}z_{p,3}-7500z_{p,5}\pmod p.
$$

Supposing $Z_{\mathcal A}(5)=c\in\mathbb Q$ does not remove the first term. Knowing that $Z_{\mathcal A}(3)$ is nonrational does not allow us to discard it.

That is why simply increasing the pole orders does not prove the next case.

## 3. Differentiation isolates higher weights—but weakens the rank estimate

There is an exact way to remove the unwanted lower weights.

If $R(t)$ is one of the original products, its only potentially nonzero total pole coefficient is cubic. Consequently,
$$
R''(t)
$$
has only one potentially nonzero total pole coefficient: the fifth-order one.

More generally, for odd $k\ge3$,
$$
R^{(k-3)}(t)
$$
isolates weight $k$. The surviving coefficient is multiplied by
$$
(3)_{k-3}=\frac{(k-1)!}{2}.
$$

Unfortunately, the determinant pays for this isolation. At weight five,
$$
(E_iO_j)''
=
E_i''O_j+2E_i'O_j'+E_iO_j'',
$$
so a single summation node contributes a matrix of rank at most **three**, instead of one.

For general odd $k$, the corresponding bound is $k-2$. With the same $2m\times2m$ matrix, the largest full triangular rank-gain integral becomes
$$
\frac{24}{k-2}.
$$
At weight five this is only $8$, before any endpoint restrictions are imposed.

Meanwhile, the available denominator estimate grows with the pole orders. The estimates we have used therefore cease to give a contradiction.

This is a failure of the present bounds, **not an impossibility theorem**: sharper cancellation or a stronger ordinary-size estimate might change the comparison.

## 4. A more promising partial extension: isolate weight five while retaining rank-one nodes

I also found a construction that cancels the cubic contribution **without** the differentiation-induced rank loss.

This is an algebraic advance toward weight five, but it is not yet a proof of nonvanishing or nonrationality.

Let $C_j(R)$ denote the sum of the coefficients of all order-$j$ poles in the partial fractions of $R$. Write $E_2,E_3,O_2,O_3$ for the $m$-component vectors indexed by $a=1,\ldots,m$.

Define symmetric rational matrices
$$
P_{ab}=C_3(E_{a,2}O_{b,3}),
\qquad
Q_{ab}=C_3(E_{a,3}O_{b,2}).
$$
Their entries are explicit. For $a\ne b$,
$$
P_{ab}
=
2\left(\frac1{(a-b)^2}+\frac1{(a+b)^2}\right),
$$
$$
Q_{ab}
=
2\left(\frac1{(a-b)^2}-\frac1{(a+b)^2}\right),
$$
while
$$
P_{aa}=\frac1{2a^2},
\qquad
Q_{aa}=-\frac1{2a^2}.
$$

Now set
$$
\boxed{
U=E_2-PE_3,\qquad V=O_2+QO_3.
}
$$

The relevant coefficient blocks satisfy
$$
C_3(E_2,O_2)=C_3(E_3,O_3)=0.
$$
Consequently, the cubic coefficient matrix of the products $U_iV_j$ vanishes:
$$
\boxed{C_3(U,V)=PQ-PQ=0.}
$$

The fifth-order coefficient matrix is
$$
\boxed{
C_5(U,V)=2(Q-P)
=
\left(-\frac8{(a+b)^2}\right)_{a,b=1}^{m}.
}
$$

This matrix is nonsingular. Indeed,
$$
\frac1{(a+b)^2}
=
\int_0^1t^{a+b-1}(-\log t)\,dt,
$$
so $\bigl((a+b)^{-2}\bigr)$ is positive definite.

The products $U_iV_j$ have poles of order at most six. Oddness eliminates the even orders, decay eliminates the simple-pole total, and the construction eliminates the cubic total. **Only the fifth-order harmonic endpoint remains.**

Moreover, at a summation node $n$, the contribution is still the outer product
$$
U(n)V(n)^{\mathsf T},
$$
which has rank at most one.

Thus we have achieved two useful properties simultaneously:

- Exact isolation of $Z_{\mathcal A}(5)$.
- Rank-one contributions from individual summation nodes.
