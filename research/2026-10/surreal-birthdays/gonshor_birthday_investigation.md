# Gonshor's multiplicative birthday conjecture: bounds, partial cases, and the remaining gap

## Status

The full conjecture has **not** been proved or disproved in this investigation. The arguments below establish a stronger unconditional bound, a multiplicative inequality for an unreduced normal-form length, and the conjectured bound when one factor is real. Priority for these consequences has not been established. They should receive independent mathematical review before a claim of a new published result.

The reciprocal estimate discussed separately is not used anywhere here.

## Notation and established ingredients

Write `b(x)` for the canonical birthday/sign-sequence length of a surreal number. Write `⊕` and `⊗` for natural ordinal sum and product. Unless explicitly marked natural, sums of ordinal lengths below are ordinary ordinal sums (concatenations); `·` denotes ordinary ordinal product.

Gonshor's conjecture is

\[
 b(xy)\le b(x)\otimes b(y).
\]

Let

\[
 x=\sum_{i<\lambda}r_i\omega^{a_i},\qquad a_i>a_j\quad(i<j),
\]

be a Conway normal form, with nonzero real coefficients. Its support order type is `λ`.

The established ingredients are:

1. `b(u+v) ≤ b(u) ⊕ b(v)`.
2. For real-coefficient monomials `u=rω^a`, `v=sω^b`,
   `b(uv) ≤ b(u) ⊗ b(v)` (van den Dries–Ehrlich, Proposition 3.6).
3. `λ ≤ b(x)` and `b(r_iω^{a_i}) ≤ b(x)` (their Lemma 4.2).
4. Gonshor's sign-expansion theorem: form reduced exponents `a_i^0` by deleting shared minus signs, together with the additional predecessor-dependent deletion when the preceding coefficient is nondyadic. The sign sequence of `x` is the concatenation of the sign sequences of `r_iω^{a_i^0}`.
5. Carruth's theorem: the largest order type of a linear extension of the componentwise partial order on `A × B`, for well-orders of types `α,β`, is `α ⊗ β`. This maximum is attained. The corresponding maximum for a finite disjoint union of well-orders is their natural sum.

Deleting minus signs from an exponent leaves its plus count unchanged and cannot increase the birthday of a monomial with a fixed real coefficient. This follows directly from the omega-map sign expansion: the deleted minus signs delete blocks, while the coefficient scale remains unchanged.

## 1. An unreduced normal-form length

Define

\[
 N(x)=\sum_{i<\lambda}^{\mathrm{ord}}b(r_i\omega^{a_i}),\qquad N(0)=0.
\]

This is an **ordinary**, not natural, transfinite sum. The sign-expansion theorem gives

\[
 b(x)\le N(x).
\]

Moreover, if `α=b(x)`,

\[
 N(x)\le \alpha\cdot\lambda\le\alpha\otimes\lambda
 \le\alpha^{\otimes2}.
\]

### Theorem 1: multiplicativity of the unreduced length bound

For all surreal numbers `x,y`,

\[
 \boxed{N(xy)\le N(x)\otimes N(y).}
\]

Consequently,

\[
 \boxed{b(xy)\le b(x)^{\otimes2}\otimes b(y)^{\otimes2}.}
\]

More precisely, if the support order types are `λ,μ`, then

\[
 b(xy)\le (b(x)\cdot\lambda)\otimes(b(y)\cdot\mu)
 \le b(x)\otimes b(y)\otimes\lambda\otimes\mu.
\]

### Proof

Write

\[
 x=\sum_{i<\lambda}u_i,\quad u_i=r_i\omega^{a_i},
 \qquad
 y=\sum_{j<\mu}v_j,\quad v_j=s_j\omega^{d_j}.
\]

Put `p_i=b(u_i)`, `q_j=b(v_j)`.

Take a well-order `A` partitioned into consecutive intervals `A_i` of lengths `p_i`, and a well-order `B` partitioned into consecutive intervals `B_j` of lengths `q_j`. Thus `ot(A)=N(x)` and `ot(B)=N(y)`.

Consider the componentwise partial order on `P=A×B`. Each rectangle `P_ij=A_i×B_j` has a linear extension of maximum order type `p_i⊗q_j`.

For an exponent `c` occurring in the sum of the two supports, let

\[
 F_c=\{(i,j):a_i+d_j=c\}.
\]

Each fiber `F_c` is finite: distinct pairs in a fiber have their first and second indices ordered oppositely, so an infinite fiber would give an infinite strictly decreasing sequence in one of the well-orders. Distinct rectangles belonging to the same fiber have no comparisons between them in `P`.

It follows that the union of the rectangles in `F_c` has a linear extension of order type

\[
 M_c=\bigoplus_{(i,j)\in F_c}(p_i\otimes q_j).
\]

To see attainment explicitly, choose a maximum linear extension inside each rectangle, then shuffle the finitely many resulting well-orders to attain their natural sum. There are no cross-rectangle comparisons to violate.

Order the fibers by decreasing exponent `c`, and concatenate the chosen extensions. This is a linear extension of all of `P`: if the coordinates of one point are no larger than the coordinates of another, its exponent sum is no smaller. The exponent sumset is reverse well-ordered, as in Hahn-series multiplication. Carruth's theorem therefore gives

\[
 \sum_c^{\mathrm{ord}}M_c\le N(x)\otimes N(y).
\]

The coefficient at exponent `c` in the product is

\[
 t_c=\sum_{(i,j)\in F_c}r_i s_j.
\]

Using the finite additive birthday bound and the monomial multiplication theorem,

\[
 b(t_c\omega^c)
 \le\bigoplus_{(i,j)\in F_c}b(u_i v_j)
 \le M_c.
\]

A cancelled fiber contributes `b(0)=0`. Taking ordinary sums, with zero contributions retained if convenient, yields

\[
 N(xy)\le\sum_c^{\mathrm{ord}}M_c
 \le N(x)\otimes N(y).
\]

The remaining inequalities follow from the preceding bound on `N(x)` and `N(y)`. This argument works for arbitrary set-sized supports and arbitrary real coefficients. ∎

### Comparison with the published bound

Van den Dries–Ehrlich's Corollary 4.3 states

\[
 b(xy)\le\omega\otimes b(x)^{\otimes2}\otimes b(y)^{\otimes2}.
\]

Theorem 1 removes the additional factor `ω`. The key difference is to charge the finitely many summands in each coefficient individually, rather than first replacing an unbounded finite number of summands by a uniform `ω` factor.

This is not the sharp conjectured inequality. For example, with both input birthdays equal to `ω`, the published general estimate gives `ω^5`, Theorem 1 gives `ω^4`, and Gonshor's conjecture asks for `ω^2`.

## 2. Immediate cases of the sharp conjecture

If

\[
 N(x)=b(x),\qquad N(y)=b(y),
\]

then Theorem 1 proves Gonshor's conjecture for the pair. This criterion applies to arbitrary supports, not just finite ones.

It includes monomials and normal forms whose exponents are all ordinals: there are no minus signs in those exponents to delete. Such ordinal-exponent normal forms necessarily have finite support.

There is also the following useful finite-support consequence.

### Corollary

If `x` and `y` have finite normal forms and their birthdays are additively indecomposable ordinals (powers of `ω`, including `1`), then Gonshor's conjecture holds for the pair.

### Proof

It suffices to show `N(x)=b(x)` when `x` has finite support and `b(x)=α=ω^ρ`. Let the exact reduced block lengths be `p_1,...,p_m`, so their ordinary sum is `α`. Since a finite sum of ordinals below `α` remains below `α`, some `p_i` equals `α`. It must be the last block, since every subsequent nonempty block would increase the total beyond `α`.

The proper normal-form prefix therefore has birthday below `α`. Every full monomial in that prefix has birthday below `α`, by Lemma 4.2 applied to the prefix. Their finite ordinary sum is below `α`. The final full monomial has birthday exactly `α`: it is at least its reduced block length `α` and at most `b(x)=α`. Thus `N(x)=α`. ∎

The finite-support hypothesis is essential to this particular argument; it has not been removed here.

## 3. Coefficientwise birthday monotonicity

### Lemma

Fix a reverse-well-ordered exponent sequence `(a_i)`. Let `(c_i)` and `(d_i)` be two sequences of nonzero real coefficients such that

\[
 b(c_i)\le b(d_i)\qquad\text{for every }i.
\]

Then

\[
 b\!\left(\sum_i c_i\omega^{a_i}\right)
 \le
 b\!\left(\sum_i d_i\omega^{a_i}\right).
\]

This lemma compares birthdays, not numerical values or simplicity prefixes.

### Proof from the sign-expansion formula

For a real coefficient, its birthday is a positive integer if it is dyadic and `ω` otherwise. The length of its sign sequence after deleting the first sign is respectively one less than that integer, or `ω`.

For fixed exponent, coefficient changes between dyadics with nondecreasing birthdays lengthen only the coefficient tail. Changes between nondyadics do not change lengths at all. Coefficient signs are irrelevant to lengths.

The only additional effect occurs when a dyadic coefficient at index `i` is replaced by a nondyadic one and the next exponent extends `a_i` by a minus sign. The newly nondyadic coefficient then causes the next reduced exponent to lose that minus sign.

Let `p=a_i^+`, the number of plus signs in `a_i`. After all shared minus signs have been deleted, the relevant initial part of the next exponent is `+^p -`. The old coefficient tail has length `ω^p k` for some finite `k`, and the old initial part of the next monomial has length

\[
 \omega^p+\omega^{p+1}.
\]

Together these consecutive pieces have ordinary length `ω^{p+1}`. After the replacement, the coefficient tail has length `ω^{p+1}` and the shortened next initial part has length `ω^p`. The new combined length is therefore

\[
 \omega^{p+1}+\omega^p\ge\omega^{p+1}.
\]

All subsequent blocks retain their lengths: deleting a minus does not change the plus counts controlling their scales.

Thus each such local replacement is nondecreasing in length. The pieces affected by different coefficient changes are disjoint: a change uses its own coefficient tail and, possibly, the initial piece of the next monomial, never that next coefficient tail. Consequently the comparison holds for simultaneous changes, including transfinite sequences, by concatenating the local order embeddings. ∎

## 4. The sharp bound when one factor is real

### Theorem 2

For every `r∈ℝ` and `x∈No`,

\[
 \boxed{b(rx)\le b(r)\otimes b(x).}
\]

### Proof

The zero cases are immediate. Let `r≠0` and write

\[
 x=\sum_i c_i\omega^{a_i}.
\]

Let `e_i` be the reduced exponents in the exact sign expansion of `x`, and put

\[
 p_i=b(c_i\omega^{e_i}),\qquad
 \sum_i^{\mathrm{ord}}p_i=b(x).
\]

Set `δ=b(r)≥1`.

The actual coefficients of `rx` are `r c_i`. They can change from nondyadic to dyadic: for example, `3(1/3)=1`. Therefore the reduced exponents cannot simply be assumed unchanged.

Construct a comparison series

\[
 z=\sum_i d_i\omega^{a_i}
\]

by setting `d_i=r c_i`, except that whenever `c_i` is nondyadic and `r c_i` is dyadic, set `d_i=c_i`. Coefficientwise birthday monotonicity gives `b(rx)≤b(z)`.

Every coefficient that was nondyadic in `x` is still nondyadic in `z`. Hence each reduced exponent `f_i` of `z` is obtained from `e_i` by deleting zero or more additional minus signs.

If `d_i=r c_i`, the monomial multiplication theorem gives

\[
 b(d_i\omega^{f_i})
 \le b(d_i\omega^{e_i})
 \le p_i\otimes\delta.
\]

If `d_i=c_i`, the same bound follows from

\[
 b(d_i\omega^{f_i})\le p_i\le p_i\otimes\delta.
\]

Finally, for any ordinal sequence `(p_i)` and ordinal `δ`,

\[
 \sum_i^{\mathrm{ord}}(p_i\otimes\delta)
 \le\left(\sum_i^{\mathrm{ord}}p_i\right)\otimes\delta.
\]

One proof is again Carruth's theorem: partition a chain of length `Σ_i p_i` into consecutive intervals of lengths `p_i`; on each rectangle with the chain `δ`, choose a maximum linear extension and concatenate the rectangles in interval order. This is a linear extension of the entire Cartesian product.

Applying the inequality to the exact blocks of `z` proves

\[
 b(rx)\le b(z)
 \le\sum_i^{\mathrm{ord}}(p_i\otimes\delta)
 \le b(x)\otimes b(r).
\]

∎

## 5. A false local lemma and the actual obstruction

It is tempting to replace the unreduced monomial weights in Theorem 1 by the exact reduced block lengths. The following example shows why a naive term-by-term version fails.

Let

\[
 x=\omega^{-1}+\omega^{-2},\qquad y=\omega-1.
\]

Then

\[
 xy=1-\omega^{-2}.
\]

The exact reduced block lengths of `x` are `(ω,ω)`, and those of `y` are `(ω,1)`. The exact reduced block lengths of the product are `(1,ω·2)`.

The surviving exponent `-2` comes only from the pair `ω^{-2}` and `-1`. Its proposed local budget would be `ω⊗1=ω`, but its actual output block has length `ω·2`. The cancelled exponent `-1` had supplied a shared minus prefix; after cancellation, that prefix must be counted again.

This is **not** a counterexample to Gonshor:

\[
 b(xy)=\omega\cdot2
 \le (\omega\cdot2)\otimes(\omega+1)
 =\omega^2\cdot2+\omega\cdot2.
\]

It is a counterexample to a proposed local charging lemma. A proof using reduced lengths must retain or redistribute contributions associated with cancelled intermediate exponents rather than charge every surviving monomial only to its own surviving coefficient fiber.

### A remaining research direction, not a theorem

For dyadic-coefficient finite normal forms, exploratory computations suggest that one can retain every pair product in exponent order, including duplicate and subsequently cancelled monomials, perform shared-minus reductions against all earlier pair exponents, and bound each such formal block by the product of the corresponding input reduced-block lengths.

Two statements would still need proof to use this route: the relative monomial estimate under prefix reduction, and a comparison between the actual product birthday and this formal uncombined expansion. No general proof of those statements has been obtained here. The nondyadic predecessor rule must also be incorporated; finite dyadic tests do not address it.

## 6. Computation and limitations

The accompanying Python code uses exact dyadic rational arithmetic, recursively finite Hahn normal forms, and Cantor-normal-form ordinal arithmetic below epsilon_0. It implements Gonshor's sign-expansion rules for these finitely represented examples.

Completed checks, with logs included:

- 10,000 random pairs with dyadic exponents: 47 equalities and 9,953 strict inequalities in Gonshor's proposed bound.
- 10,000 random pairs with recursively nested finite normal-form exponents: 74 equalities and 9,926 strict inequalities.
- 10,000 additional checks of coefficientwise birthday monotonicity and real-scalar multiplication, allowing nondyadic rational coefficients at the outermost level.
- Unit tests covering dyadic birthdays, ordinal polynomials, and selected transfinite monomials.

No counterexample appeared. These are **not** exhaustive checks or formal verification. The general-purpose sign routine assumes dyadic coefficients at every recursive level and finitely many sign runs. The separate real-coefficient routine computes outer birthdays only and still assumes its exponents are handled by the dyadic sign routine. Infinite normal forms, arbitrary transfinite sign patterns, and arbitrary nested real coefficients are not covered by the computation.

The mathematical proofs above do not rely on the computation.

## References

1. Harry Gonshor, *An Introduction to the Theory of Surreal Numbers*, London Mathematical Society Lecture Note Series 110, Cambridge University Press, 1986. The multiplication conjecture is identified by Ehrlich as appearing on p. 96.
2. Lou van den Dries and Philip Ehrlich, *Fields of surreal numbers and exponentiation*, Fundamenta Mathematicae 167 (2001), 173–188. Proposition 3.6, Lemma 4.2, Corollary 4.3 and its following remark.
   https://www.impan.pl/shop/en/publication/transaction/download/product/89226
3. Salma Kuhlmann and Mickaël Matusinski, *The exponential-logarithmic equivalence classes of surreal numbers*, arXiv:1203.4538. Definition 2.8 and Theorem 2.9 restate the sign-expansion rules used here.
   https://arxiv.org/html/1203.4538v1
4. P. W. Carruth, *Arithmetic of ordinals with applications to the theory of ordered Abelian groups*, Bulletin of the American Mathematical Society 48 (1942), 262–271.
5. Paolo Lipparini, *An infinite natural product*, arXiv:1703.06908, Section 3.3, for the precise maximum-linear-extension formulation of Carruth's theorem.
   https://arxiv.org/html/1703.06908
6. Philip Ehrlich's August 13, 2024 answer to *Birthday of combinatorial game product*, MathOverflow, identifies the conjecture, the published monomial case, and the general bound. No later resolution was located in the searches used for this investigation; that is not an exhaustive priority check.
   https://mathoverflow.net/questions/476824/birthday-of-combinatorial-game-product
