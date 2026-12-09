# Ramified product support

This draft states its splitting-cover and descent hypotheses. The ramified patching construction remains open.

## Ramified product-support theorem

The geometric theorem is provable. The stronger statement we had been implicitly using—namely that every independently labelled product support automatically produces an integral higher-Hida ordinary summand—is not.

The obstruction is precise: Pappas–Rapoport geometry separates the embeddings, but the rational Hecke monoid at a ramified place generally does not.

### Setup

Let $F_0/\mathbf Q_p$ be finite, let $F/F_0$ be a finite separable extension of degree $e$, and choose a finite Galois extension $K/F_0$ containing the images of all embeddings

$$
\Sigma=\operatorname{Hom}_{F_0}(F,K).
$$

Let

$$
G=\operatorname{Res}_{F/F_0}GSp_4.
$$

Write $\mathscr M^{\mathrm{spl}}$ for the symplectic Pappas–Rapoport splitting model over $\mathcal O_K$. For each $\tau\in\Sigma$, let $\mathscr N_\tau$ be the corresponding split, unramified $GSp_4$ local model.

Pappas–Rapoport construct a scheme $\widetilde{\mathscr M}$ and a diagram

$$
\prod_{\tau\in\Sigma}\mathscr N_\tau
\;\xleftarrow{\ p\ }\;
\widetilde{\mathscr M}
\;\xrightarrow{\ q\ }\;
\mathscr M^{\mathrm{spl}},
\tag{1}
$$

in which both arrows are torsors under the same smooth group scheme. This is the precise meaning of saying that the splitting model is a twisted product of its split factors. They prove the analogous diagram explicitly in the symplectic case.

Let

$$
{}^MW=\{w_0,w_1,w_2,w_3\}
$$

be the four Kostant representatives for $GSp_4$, with

$$
\ell(w_i)=i.
$$

For every $\tau$ and $w\in{}^MW$, let

$$
\Phi_{\tau,w}
$$

denote the one-factor Boxer–Pilloni partial-support functor after passing to the Iwahori-framed local model. Their construction attaches such support conditions to the Bruhat strata and proves perfectness after applying a compatible dynamic Hecke correspondence.

---

# Theorem 1 — geometric ramified product support

For every tuple

$$
\mathbf w=(w_\tau)_{\tau\in\Sigma}
\in({}^MW)^\Sigma,
$$

there is a canonical partial-support functor

$$
\Phi^{\mathrm{PR}}_{\mathbf w}
$$

on the Iwahori-framed Pappas–Rapoport splitting model with the following properties.

### 1. Twisted-product characterization

After pullback to $\widetilde{\mathscr M}$,

$$
q^*\Phi^{\mathrm{PR}}_{\mathbf w}
\simeq
p^*
\left(
\Phi_{\tau_1,w_{\tau_1}}
\circ\cdots\circ
\Phi_{\tau_e,w_{\tau_e}}
\right).
\tag{2}
$$

Here the right side means that the $\tau$-th functor is pulled back from the $\tau$-th factor of

$$
\prod_{\tau}\mathscr N_\tau.
$$

### 2. Commutation

For distinct embeddings $\tau\ne\sigma$, there are canonical exchange isomorphisms

$$
\Phi_{\tau,w}\Phi_{\sigma,w'}
\;\xrightarrow{\sim}\;
\Phi_{\sigma,w'}\Phi_{\tau,w},
\tag{3}
$$

satisfying the usual coherence relations. Thus $\Phi^{\mathrm{PR}}_{\mathbf w}$ is independent of the ordering of $\Sigma$.

### 3. Base change

The construction is compatible with flat extension of the coefficient ring, boundary twists, duality, and all prime-to-$p$ Hecke correspondences.

### 4. Additivity of relative Tor-amplitude

Suppose the one-factor support kernels are perfect and have Tor-amplitudes

$$
[a_\tau,b_\tau].
$$

Then the product support kernel is perfect and has Tor-amplitude

$$
\boxed{
\left[
\sum_{\tau}a_\tau,\;
\sum_{\tau}b_\tau
\right].
}
\tag{4}
$$

This assertion concerns the partial-support functor or kernel. Passing from it to a global ordinary higher-Hida complex additionally requires a compatible rational Hecke correspondence.

---

# Proof

## Step 1: work on a framed splitting cover

Bruhat support conditions are Borel-equivariant rather than equivariant for the full symplectic group. We therefore pull (1) back along the Iwahori or Borel-frame torsors on the factors. Equivalently, one works on the ordinary Igusa-framed version of the splitting model.

This replaces the smooth torsor group in (1) by the product of the corresponding Borel-type frame groups. Each Boxer–Pilloni support pair is invariant under this group, so fpqc descent applies.

The use of a framed cover is essential: without it, the abstract splitting model remembers the Pappas–Rapoport filtrations but not a fixed Bruhat frame.

## Step 2: construct the support condition upstairs

For the $\tau$-th factor, write the Boxer–Pilloni support data schematically as

$$
\mathfrak S_{\tau,w_\tau}
=
(D_{\tau,w_\tau}^{+},D_{\tau,w_\tau}^{-}).
$$

Pull these subsets back to

$$
\mathscr P=\prod_{\tau}\mathscr N_\tau.
$$

Set

$$
D_{\mathbf w}^{+}
=
\bigcup_{\tau}
\operatorname{pr}_{\tau}^{-1}
D_{\tau,w_\tau}^{+},
\qquad
D_{\mathbf w}^{-}
=
\bigcup_{\tau}
\operatorname{pr}_{\tau}^{-1}
D_{\tau,w_\tau}^{-}.
\tag{5}
$$

Equivalently, one can define the associated functor by successive application of the pulled-back one-factor support functors.

Because supports from distinct factors are pulled back through different projections, all relevant squares are Cartesian and Tor-independent. The six-functor base-change maps therefore give

$$
\operatorname{pr}_\tau^*\Phi_{\tau,w}
\operatorname{pr}_\sigma^*\Phi_{\sigma,w'}
\simeq
\operatorname{pr}_\sigma^*\Phi_{\sigma,w'}
\operatorname{pr}_\tau^*\Phi_{\tau,w}.
\tag{6}
$$

The coherence relations are those of the standard Beck–Chevalley exchange transformations. This proves order-independence on $\mathscr P$.

## Step 3: descent through the Pappas–Rapoport torsor

Pull the product support condition from $\mathscr P$ to $\widetilde{\mathscr M}$ through $p$.

Its equivariance under the framed torsor group gives descent data for the other torsor $q$. Effective fpqc descent for quasi-coherent complexes produces a unique descended support functor on $\mathscr M^{\mathrm{spl}}$, which is $\Phi^{\mathrm{PR}}_{\mathbf w}$.

This is the same twisted-exterior-product descent mechanism used by Pappas–Rapoport to express nearby cycles on the ramified splitting model as a convolution of the nearby-cycle complexes on the unramified factors.

Since

$$
q^*:D_{\mathrm{qc}}(\mathscr M^{\mathrm{spl}})
\longrightarrow
D_{\mathrm{qc}}(\widetilde{\mathscr M})
$$

is conservative, the exchange maps and all their coherence identities descend uniquely. This proves (2) and (3).

## Step 4: perfectness and Tor-amplitude

On the product $\mathscr P$, the composite kernel is the derived external product of the one-factor kernels. If $K_\tau$ has Tor-amplitude $[a_\tau,b_\tau]$, then

$$
\mathop{\boxtimes}^{\mathbf L}_{\tau}K_\tau
$$

has amplitude

$$
\left[
\sum_\tau a_\tau,\sum_\tau b_\tau
\right].
$$

Indeed, after resolving each $K_\tau$ by finite locally free complexes in its stated range, their external tensor product occupies precisely the sum of those ranges.

Perfectness and Tor-amplitude are fpqc-local on the base. Since $p$ and $q$ in (1) are smooth faithfully flat torsors, the descended kernel is perfect and retains the same amplitude. This proves (4).

Boxer–Pilloni’s general formalism supplies the corresponding base-change and perfectness statements for ordinary cohomology whenever a strict dynamic compactification exists.

## Step 5: globalization to the ramified ordinary tower

Mok–Tan construct the formal ordinary Igusa tower for Siegel–Hilbert varieties over arbitrary totally real fields, explicitly using the Pappas–Rapoport integral model at ramified places. Hence the local construction above pulls back through the local-model diagram to the ramified ordinary Shimura tower.

Prime-to-$p$ Hecke correspondences do not alter the $p$-adic Pappas–Rapoport filtration and therefore commute with the descended support functors.

This completes the proof. $\square$

---

# The ordinary-dynamics obstruction

The theorem constructs all

$$
4^{|\Sigma|}
$$

geometric product support functors. It does **not** give $4^{|\Sigma|}$ integral ordinary higher-Hida modules.

The reason can be stated exactly.

Boxer–Pilloni’s higher-Hida complex indexed by $w$ uses a Hecke element

$$
t\in T_w^{++}(F_0)
=
wT^{++}(F_0)w^{-1}
$$

whose correspondence is strictly dynamic for the $w$-support condition.

For

$$
G=\operatorname{Res}_{F/F_0}GSp_4,
$$

an element of the rational torus is an element

$$
t\in T(F).
$$

After extension to $K$, it gives coordinates

$$
(\tau(t))_{\tau\in\Sigma}.
$$

Let

$$
\nu_\tau(t)\in X_*(T)_\mathbf R
$$

be the valuation vector of the $\tau$-coordinate. Because the valuation on $K$ is invariant under its Galois group,

$$
\boxed{
\nu_\tau(t)=\nu_\sigma(t)
\quad
\text{for every }\tau,\sigma\in\Sigma.
}
\tag{7}
$$

Thus a rational Hecke element has a **diagonal valuation vector** across all embeddings of the ramified local field.

For $t$ to be strictly dynamic for the tuple $\mathbf w$, one would need

$$
\nu_\tau(t)\in w_\tau C^{++}
\qquad(\tau\in\Sigma),
\tag{8}
$$

where $C^{++}$ is the interior of the dominant chamber.

The interiors of distinct Weyl chambers are disjoint. Combining (7) and (8) gives

$$
\boxed{
w_\tau=w_\sigma
\quad\text{for all }\tau,\sigma.
}
\tag{9}
$$

Conversely, if the tuple is constant, say $w_\tau=w$, choosing a cocharacter in $wC^{++}$ and evaluating it at a uniformizer of $F$ produces the required rational Hecke element.

Therefore:

## Corollary 2 — diagonal ordinary support

The standard rational Hecke monoid supplies a strict dynamic correspondence for $\Phi^{\mathrm{PR}}_{\mathbf w}$ if and only if $\mathbf w$ is constant on each local Galois orbit of embeddings.

For a field extension $F/F_0$, the embeddings form one orbit. Hence only the four diagonal tuples

$$
(w_0,\ldots,w_0),\quad
(w_1,\ldots,w_1),\quad
(w_2,\ldots,w_2),\quad
(w_3,\ldots,w_3)
\tag{10}
$$

are presently standard integral higher-Hida supports at that ramified place.

Labels may still vary between distinct primes $v\mid p$, but not independently among embeddings belonging to one ramified completion.

---

# Consequence for our modularity program

The corrected status is:

$$
\boxed{
\text{All embedding-labelled product supports exist geometrically and their
relative amplitudes add.}
}
$$

But:

$$
\boxed{
\text{Pappas–Rapoport geometry alone does not construct independent
embedding-labelled ordinary projectors.}
}
$$

Reduzzi–Xiao’s partial Hasse invariants confirm that the splitting model really has one labelled filtration and one special-fibre divisor for each $p$-adic embedding, even in the ramified case.  What is missing is a characteristic-zero Hecke or Frobenius correspondence acting in only one ramified embedding direction.

Thus the previously proposed theorem asserting the automatic existence of all $4^{[F:\mathbf Q]}$ ramified higher-Hida/Taylor–Wiles modules was too strong.

The next exact target is now:

## Labelled partial ordinary correspondences

Construct, on the Pappas–Rapoport ordinary tower, correspondences

$$
U_{\tau,\lambda}
$$

whose valuation vector is supported in the single labelled embedding $\tau$, and prove that they:

$$
U_{\tau,\lambda}U_{\sigma,\mu}
=
U_{\sigma,\mu}U_{\tau,\lambda},
$$

lift the special-fibre partial Frobenius maps, preserve the automorphic bundles integrally, and admit strict dynamic compactifications for the $\tau$-labelled Boxer–Pilloni supports.

Such correspondences cannot come from the usual rational torus $T(F)$; they must use the extra filtration geometry of the splitting model.

That is now the decisive missing construction. Without it, the geometric product-support theorem is complete, but the ramified $4^e$-module Taylor–Wiles package—and therefore the full factorwise Sen–Cousin argument at a ramified prime—remains open.
