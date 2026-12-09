# Proposed half-orbit Gamma-period criterion

November 2026 research draft. This argument assumes the CM coefficient theorem in [the preceding note](coefficient-fields.md) and its application after restriction of scalars. The accompanying finite check addresses only the fractional-part identities.

Let

$$
E=\mathbb Q(\zeta_N),
$$

and suppose $E$ contains an imaginary quadratic field $K$. Write

$$
G=(\mathbb Z/N\mathbb Z)^\times,\qquad
H=\operatorname{Gal}(E/K).
$$

Then $H$ has index two in $G$.

For integers $m_a$, $1\le a<N$, and $k\in\mathbb Q$, define

$$
P_u=
\prod_{a=1}^{N-1}
\Gamma\!\left(\left\{\frac{ua}{N}\right\}\right)^{m_a}.
$$

### Stronger criterion

The coefficient theorem gives

$$
\boxed{
\left[
\frac{P_u}{\pi^k}\in\overline{\mathbb Q}
\text{ for every }u\in H
\right]
\iff
\left[
\sum_{a=1}^{N-1}
m_a\left\{\frac{ua}{N}\right\}=k
\text{ for every }u\in G
\right].
}
$$

Consequently, algebraicity on the $H$-orbit forces algebraicity on the full $G$-orbit.

It also forces

$$
\sum_a m_a=2k,
$$

by adding the equations indexed by $u$ and $-u$.

### Why this follows

Kahn–Otsubo construct Gamma motives $Y_a$ with

$$
\operatorname{Per}(Y_a,\sigma_u)
=
\Gamma\!\left(\left\{\frac{ua}{N}\right\}\right)^N
\pmod{\overline{\mathbb Q}^{\times}},
$$

and Hodge coordinate

$$
\tau(Y_a)(\sigma_u)
=
N\left\{-\frac{ua}{N}\right\}.
$$

These are their Gamma-period formula and Hodge-type calculation. 

Choose a positive integer $D$ clearing the denominator of $k$, and form

$$
M=
\left(
\bigotimes_E Y_a^{\otimes Dm_a}
\right)(DNk),
$$

using duals for negative exponents.

Restrict coefficients from $E$ to $K$. After splitting over $\overline{\mathbb Q}$, the comparison matrix has the eigenperiods indexed by $H$. The hypothesis makes all these entries algebraic, so the resulting $K$-de Rham–Betti object is a direct sum of units.

The coefficient theorem from Section 1 then makes its Mumford–Tate action trivial. Since the Mumford–Tate group is defined over $\mathbb Q$, every $G$-conjugate of the corresponding character is also trivial. Thus all its Hodge coordinates vanish:

$$
\sum_a m_a\left\{-\frac{ua}{N}\right\}=k
\qquad(u\in G).
$$

Replacing $u$ by $-u$ gives the displayed criterion.

The converse is the usual Hodge-to-period implication, equivalently the Koblitz–Ogus sufficiency criterion.
