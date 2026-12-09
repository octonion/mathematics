# Audit memorandum: arithmetic factorial moments

**Date:** 8 October 2026  
**Manuscript:** `fc_arithmetic_audit_joint_fc3.tex`  
**Scope:** reconstruction and checking of the supplied arithmetic arguments;
self-contained development of a first actual-face joint obstruction; preservation
of the suspended FC(2) smooth-square record.

## 1. Meaning of the status labels

**Proof supplied** means the draft contains a complete mathematical argument,
possibly using an explicitly cited standard theorem. It does not mean the result
has been independently refereed, formally verified, or established as novel.

**Known conclusion** means an earlier source already contains that FC exclusion.
An alternate presentation here does not create a new novelty claim.

**Outline only** means a proof obligation remains and the assertion is not used in
any theorem. Exact finite tests are regression evidence, not universal proofs.

## 2. Arithmetic package disposition

| Draft item | Disposition | Important qualification |
|---|---|---|
| Lemma 2.1, factorial-ratio integrality and truncation | Proof supplied | Direct Legendre floor inequalities; no division by zero modulo a prime. |
| Lemma 2.2, algebraic specialization | Proof supplied; prior principle known | A bounded finite-parameter constructible family is required. An arbitrary transcendental coefficient tuple is not preserved. |
| Propositions 2.4–2.5, nonzero constant and monomial times unit | Proof supplied; known FC conclusions | Earlier van den Essen–Wright–Zhao results are credited. |
| Lemma 2.6 and equation (1), ordinary prime-power corner | Proof supplied | Total-degree version only. The naive weighted prime-power extension is false. |
| Theorem 3.1, at least m−1 active linear coefficients | Proof supplied | Arbitrary higher layers; infinitely many nonzero moments, not a bound on moment gaps. |
| Theorem 4.1, truncated exponential | Proof supplied | Differential equation, monomial-product construction, boundary term, uniqueness, and nonlinear functoriality are checked. |
| Theorem 4.3, weighted socle criterion | Proof supplied | Prime-level divided-factorial criterion, strict higher-weight tail, and a finite coordinate jet. |
| Corollary 4.4, invertible exponent matrix | Proof supplied | The corner multiplicity vector can lie in the closed cube [0,1]^m. Positive weights and matrix invertibility still matter. |
| Theorem 5.1, quadratic determinant formula | Proof supplied in every dimension and rank | The nonzero determinant case gives nonvanishing with arbitrary higher total-degree tails. |
| Theorem 5.4, smooth/nodal cubic lowest forms | Proof supplied | Uses finite-field point counting, Hasse's bound, good torsion reduction, and Chebotarev. |
| Weighted normal forms and rank-two isolated critical points | Proof supplied | ADE forms are examples, not the full scope. Other terms must be strictly higher in the stated weight. |
| Proposition 5.7, binary quadratic/cubic/quartic certificates | Proof supplied | These are certificates needed by transfer, rather than an invocation of unrestricted analytic FC(2). |

The general weighted theorem has a carefully limited complex-coefficient
specialization statement: every algebraic member of the chosen constructible
chart must have the requisite modular certificates. A finite coordinate jet
alone cannot preserve an arbitrary infinite pattern of nonvanishing at primes.
The applications in the draft verify the requisite arithmetic nonvanishing
uniformly over their algebraic chart members.

## 3. First joint lowest-form/leading-form result

Lemma 6.1 proves the exact identity

\[
(\sum_i v_i)M_n(f)=\sum_i v_iM_n(f|_{x_i=0})
+n\mathcal L_m((\partial_vf)f^{n-1}).
\]

This keeps the original coordinate faces and product-exponential density. It does
not invoke arbitrary coordinate invariance of the factorial functional.

Theorem 6.2 transfers a binary socle certificate for `h(U,V)` into three
variables if the common null direction is transverse to `x+y+z`. Functoriality
on each actual face gives powers of the face determinants. Frobenius combines
these into a nonzero power of the sum of the null-vector coordinates.

Corollary 6.3 applies this to rank-two quadratic lowest forms when **every
homogeneous layer** is killed by that same constant derivation. Arbitrary higher
layers are allowed inside the resulting two-linear-form subalgebra; arbitrary
unrelated tails are not. Corollary 6.4 handles squarefree concurrent-line cubic
lowest forms under the same transversality and all-layer compatibility.

These are new results in this working record. Their novelty relative to all
published literature has not been established.

## 4. The homogeneous quadratic test is complete

Theorem 6.7 proves infinitely many nonzero factorial moments for every nonzero
homogeneous ternary quadratic, over the complex numbers.

- Rank three uses the determinant formula.
- Rank one uses the known powers-of-linear-forms argument.
- Rank two with transverse null direction uses actual-face transfer.
- Rank two with null direction tangent to `x+y+z` reduces to a quadratic in one
  barycentric linear form, or to `(x+y+z)` times a linear form.

For the nontrivial tangent case, Lemma 6.5 supplies an elementary triangle
Cauchy-transform proof. The divided-difference formula and its logarithmic
singularities are written explicitly, including opposite endpoint values,
repeated knots, and the zero repeated-knot case. The proof does not rely on the
old quadratic triangle-period manuscript or any EIT claim.

Corollary 6.8 gives the homogeneous radial lifts `(x+y+z)^(D−2) Q` by an exact
factorial identity. General nonhomogeneous rank-two quadratic germs are not
thereby settled.

## 5. A concrete remaining joint obstruction

Without the all-layer common-null condition, equation (17) gives a necessary
nonzero congruence for the derivative insertion

\[
\mathcal L_3((\partial_vf)f^{p-2})/(p-2)!.
\]

Its explicit value is determined by the rank-two quadratic lowest form and the
sum of the null-vector coordinates. This is a genuine consequence of the
hypothetical scalar moment equations and the face formula. It is not an
independently inserted observation assumed to vanish.

When the derivative is identically zero, the congruence is contradictory and
proves Corollary 6.3. In general, no argument yet forces it to be zero. Merely
counting the lowest degree of the derivative does not remove all terms from the
three-variable Frobenius box.

The homogeneous cubic test also remains incomplete: arbitrary complex-coordinate
cuspidal, tangent conic–line, repeated-line, and tangent-null concurrent-line
families are not all treated here.

## 6. Corrections to the prior discussion

1. **No descent to polynomial roots.** A counterexample gives counterexamples by
   taking powers. A counterexample `g^r` only forces moments of `g` at multiples
   of `r` to vanish. Thus non-proper-powers cannot be assumed without another
   theorem.
2. **The exact powered test is redundant in a specified sense.**
   `c_n(f^r) = ((rn)!/n!) c_(rn)(f)`. A nonzero reduction of the left side cannot
   provide a new obstruction absent from the full divided-moment sequence on the
   right. Different valuation normalizations are not addressed by this statement.
3. **Weighted prime-power isolation is false.** For `p=5`, `q=25`, weights
   `(10,1,1)`, and `f=xyz+x^2`, the `x^48` factorial has valuation 10 while the
   purported corner has valuation 12. The prime-level truncated-exponential
   theorem is a different, valid mechanism.
4. **The quadratic determinant formula no longer rests on numerics or a
   divide-by-p invariant argument.** Functoriality and diagonalization prove it
   for all dimensions and ranks.
5. **Ordinary primes require no separate CM argument here.** Completely split
   primes in a field containing full 3-torsion have nonzero Frobenius trace modulo
   3. The Hasse bound and Chebotarev give the needed unbounded primes.
6. **Coordinate transport has limited scope.** The socle and truncated
   exponential transform functorially. The factorial functional, original
   coordinate faces, and simplex are not arbitrarily coordinate invariant.
7. **Complex specialization is conditional on a genuine constructible chart.**
   The modular certificate must be proved for its algebraic members; it is not
   an automatic consequence of a finite coordinate jet alone.
8. **No top-form corner theorem is asserted.** Complementary reciprocal-factorial
   weights are units. This defeats the naive reversal of the corner method, not
   every possible arithmetic approach to leading forms.

## 7. Smooth-square investigation: preserved and suspended

Appendix A retains proofs of the parity and degree arguments, pole cancellation,
the first odd-transverse-order condition, and the formal beta-integral expansion
of the corner fibre period. It also retains the left-factorial example without
using any universal Kurepa nondivisibility assertion.

The proposed all-orders modular/asymptotic correspondence is **outline only in
this draft**. Its prefactor is `alpha^p`, not `alpha`. Its implication concerns
only primitive characters, not full oddness of the ramified period. The invisible
integral-power component and the exact formal counterexample to full oddness are
preserved. No main-text result uses the correspondence, an uncontrolled formal
exchange, or a nonlinear-fibre extension of polynomial-line EIT.

Further jet calculations and attempts to prove general smooth-square rigidity
are suspended. This does not erase their results or claim the arithmetic
smooth-square problem has been solved.

## 8. Literature audit

The full relevant section of van den Essen–Wright–Zhao, *On the Image Conjecture*
(arXiv:1008.3962), was checked. In particular, Remark 4.5 already records the
algebraic-coefficient principle, and Propositions 4.7, 4.8, 4.11, 4.14, and 4.16
cover several formerly suggested special cases. Those conclusions are credited.

Edo–van den Essen, *The Strong Factorial Conjecture* (arXiv:1304.3956), was
checked for scope. Rocks's 2017 article and Liu–Sun's 2020 article were included
from their publisher records/abstracts; their full proofs were not audited and
are not used as premises. Milne's author-hosted texts were checked for the
Chebotarev, torsion, trace, and finite-field inputs. The bibliography contains
explicit references.

This was a selective search. It does not establish priority for the new
formulations, their consequences, or the homogeneous ternary quadratic proof.

## 9. Exact regression checks and PDF validation

`checks/audit_results.json` records **1,896 passing assertions**. The counts
include exact integer factorial sums, finite-field truncated exponentials,
nonlinear substitutions (including indices at least the characteristic),
quadratic determinant identities, singular cubic corner tests, direct cubic and
quartic finite-field point counts, actual-face transfers, triangle
B-spline moments, repeated-knot moments, and the weighted prime-power
countercheck. A deterministic random seed makes the finite sample reproducible.

These are not 1,896 independent proofs, exhaustive searches, or formal
certificates of every theorem. The universal arguments are in the manuscript.
The all-orders smooth-square correspondence is not certified by this suite.

The source compiled successfully with `latexmk`/pdfLaTeX to 18 US-letter pages,
with no undefined-reference, overfull-box, or underfull-box warnings in the final
log. All pages were rendered and visually inspected. No extracted text block
extends outside its page. PDF metadata names the title and author. Build outputs
and render images are not included in the delivery archive.

## 10. Provenance

Original input: `fc3_context_merged_2026-10-08.md`.

- Bytes: 64008
- SHA-256: `ffae46d705badd51066055e05408674fcee8582299f83d7c294989a85c278bf3`
- The original file is unchanged and is not a rewritten version of this draft.
- The arithmetic discussion through 8 October 2026 is also a source.
- The merged context's references to older analytic manuscripts are not treated
  as independently audited theorem inputs.

The delivery manifest hashes the manuscript, PDF, memorandum, readme, and check
files. No repository write, pull request, or persistent-library upload was
requested or performed in preparing this local delivery.
