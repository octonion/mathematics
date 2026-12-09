## Lemma: the principal splitting is canonical

Any two flat lifts $\eta_b,\eta_b'$ of the same principal boundary differ by a global flat compact section:
$$
\eta_b-\eta_b'\in\mathbb H^{\pi_1(S)}.
$$
By the global invariant-cycle theorem this invariant subspace comes from the first homology of the resolved total surface. That surface is rational, so
$$
H_1(X,\mathbf Q)=0.
$$
Therefore
$$
\eta_b=\eta_b'.
\tag{14}
$$

So the splitting (13) is canonical.

# 4. Canonical averaged-simplex projector

Let
$$
e:\mathbb H\longrightarrow\mathbb H
$$
be any algebraic compact projector, including one of the projectors furnished by (19).

Define
$$
\widetilde e_b:
\mathbb R_b\longrightarrow\mathbb R_b
$$
by
$$
\boxed{
\widetilde e_b(x+c\eta_b)=e(x).
}
\tag{15}
$$

Then:

$$
\widetilde e_b|_{\mathbb H}=e,
\qquad
\widetilde e_b(\eta_b)=0,
\tag{16}
$$
and
$$
\widetilde e_b^2=\widetilde e_b.
\tag{17}
$$

It is horizontal because $e$ and $\eta_b$ are horizontal. It acts trivially on the boundary quotient:
$$
\partial\widetilde e_b=0.
\tag{18}
$$

Its complementary projector is
$$
\widetilde e_b^\perp(x+c\eta_b)
=
(1-e)x+c\eta_b.
\tag{19}
$$
Thus
$$
\widetilde e_b+\widetilde e_b^\perp=1,
\qquad
\widetilde e_b\widetilde e_b^\perp=0.
\tag{20}
$$

At the algebraic $1$-motive level, the principal relation makes the structural map on the rank-one boundary lattice zero:
$$
\mathcal M_b
\simeq
[\,\mathbf Qb\xrightarrow{0}J\,]
\quad
\text{modulo the actual puncture relation}.
\tag{21}
$$
The pair
$$
(0,e)
\tag{22}
$$
is therefore an algebraic projector of $\mathcal M_b$, and (15) is its Betti realization.

We have proved:

## Canonical averaged-simplex lift theorem

After averaging the simplex boundary and quotienting by the actual puncture lattice, every algebraic compact projector $e$ has a unique lift acting trivially on the boundary generator:
$$
\boxed{
e
\rightsquigarrow
\widetilde e_b=(0,e)
\quad\text{on the averaged actual simplex }1\text{-motive}.
}
\tag{23}
$$

The construction uses only:

- the three actual face lines;
- their complete trace divisors;
- the coordinate-ratio principal relation; and
- the actual punctures at infinity.

It introduces no auxiliary moving divisors. This is precisely the boundary discipline demanded by the audit.

# 5. Effect on the actual simplex class

The lifted projector sends the averaged simplex to
$$
\boxed{
\widetilde e_b(\tau_0)
=
e(\tau_0-\eta_b)\in\mathbb H.
}
\tag{24}
$$
Thus its $e$-part is a genuinely compact class with zero face boundary.

Its monodromy variation is
$$
g\widetilde e_b(\tau_0)-\widetilde e_b(\tau_0)
=
e(g\tau_0-\tau_0).
\tag{25}
$$

Therefore
$$
\widetilde e_b(\tau_0)
\text{ is single-valued}
\quad\Longleftrightarrow\quad
e(g\tau_0-\tau_0)=0
\quad\forall g.
\tag{26}
$$

If (26) holds, the compact class is monodromy invariant. Since the total resolved surface is rational, the invariant-cycle argument gives
$$
\widetilde e_b(\tau_0)=0.
\tag{27}
$$
This recovers the existing face-descent theorem.

But factorial silence,
$$
e^\vee(\mathscr D\alpha)=0,
\tag{28}
$$
does not imply (26). The audit explicitly identifies (26) as the load-bearing hypothesis and notes that it can fail in a silent compact block.

# 6. Exact conclusion

The result divides into two parts.

### Proved

The algebraic projector from (19) **does lift canonically** to the boundary-averaged actual simplex $1$-motive, modulo the actual puncture lattice. It preserves the fixed-face system in the strong sense that its compact-factor lift acts by zero on the boundary generator, while its complement fixes the same actual principal boundary. No new divisors or boundary fields are introduced.

### False without an additional hypothesis

The projector need not lift to the **entire** face lattice
$$
L_B,
$$
and need not preserve every individual marked face divisor. The exact obstruction is
$$
e\circ u_B=u_B\circ f
\tag{29}
$$
for some boundary projector $f$. Condition (19), or equivalently factorial annihilation, does not imply this.

Nor does the canonical averaged lift force the projected simplex class to vanish. The remaining condition is exactly
$$
\boxed{
e(g\tau_0-\tau_0)=0
\qquad(g\in\pi_1(S)).
}
\tag{30}
$$

So the lifting problem itself is now resolved at the level actually available from the fixed-face principal relation. The remaining FC(3) obstruction is not existence of the lift; it is proving that the compact normal function (24) has zero variation—or classifying its nonzero variation as a genuine trace factor.
