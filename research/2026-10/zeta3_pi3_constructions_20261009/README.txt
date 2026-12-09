TWO CONSTRUCTIONS FOR zeta(3)/pi^3 -- 9 OCTOBER 2026

Status
------
This checkpoint does not prove irrationality. It contains explicit positive
constructions, proved arithmetic restrictions, exact coefficient data, and
rational certificates showing that the selected primitive forms are too large.
Finite experiments are not an asymptotic impossibility theorem.

Start with research_note.tex. It includes wilson_theory_fragment.tex and gives
the derivations, proofs, normalization rules, experiment tables and references.
The two sources may be compiled together with a standard LaTeX installation.
The source is the report deliverable; no precompiled PDF is included.

Main results
------------
1. For primitive integer filters of degree d on the Binet odd-square nodes,
   the uniform fixed divisor divides 4^d (2d)!, and the bound is attained.
   The central-factorial polynomials give the exact integer-valued basis.
2. The alternating Lerch positive measure has every moment in (1/4)Z, with
   odd numerator. A squared-polynomial construction has a common coefficient
   for X=3*zeta(3)/4 and Y=pi^3/4 before denominator clearing.
3. Christoffel--Darboux and a positive kernel prove nonvanishing. The full
   integer lattice for the tested coupling is S=ell*S0+P0*T.
4. Endpoint zeros impose an exact divisibility cost. A factorial lower bound,
   together with a ratio estimate, gives an obstruction that survives arbitrary
   final common-content cancellation. For degree d=n, primitive linear forms
   tending to zero require |ell_n|*n^4/(n!)^2 to tend to infinity.
5. Nine selected primitive values are certified positive and greater than one
   using exact rational intervals. No floating-point decision enters this gate.

Requirements
------------
Python 3.11 or newer, standard library only. No network access is needed.
The scripts read and write their data beside themselves where applicable.
All coefficients and gcds use integers or fractions.Fraction. Decimal logarithm
displays are diagnostics; only exact_rational_enclosure.py certifies inequalities.

Quick reproduction
------------------
From the extracted directory:

  python3 exact_rational_enclosure.py

This reconstructs the constant intervals and regenerates
exact_enclosure_certificate.json from the four recorded input files.

  python3 wilson_coupled_probe.py --ns 4 --alpha 2 --exact

This prints one genuinely coupled construction and its exact coefficients.

  python3 wilson_paired_probe.py --ns 4,8 --p 0 --alpha 2

This prints the independently paired comparison construction.

  python3 wilson_collect_results.py

This regenerates the complete curated Wilson comparison (26 cases).

  python3 binet_polynomial_filters.py 4 8
  python3 binet_integer_valued_filters.py

These regenerate the Binet filter experiments. To regenerate a baseline:

  python3 -c 'import binet_polynomial_filters as b; b.evaluate(8,"baseline",[1])'

The baseline N=12 uses the same call with 12 in place of 8.
Recomputed per-case Binet files contain elapsed-time metadata, so their file
hashes may change while their exact polynomial-coefficient hashes remain equal.
The certificate records both kinds of hashes for clarity.

  python3 alternating_positive_gram.py 4

This reproduces the transferred positive Gram comparison.

Files
-----
research_note.tex                Main mathematical report.
wilson_theory_fragment.tex        Detailed Lerch, lattice and lower-bound proofs.
odd_hankel_probe.py               Shared exact determinant and normalization code.
binet_polynomial_filters.py       Polynomial filters with expanded node sets.
binet_integer_valued_filters.py   Integer-valued central-factorial combinations.
alternating_positive_gram.py      Binet-style Gram transfer to the Lerch measure.
wilson_paired_probe.py            Direct Wilson-class paired approximants.
wilson_stieltjes_probe.py         True moment-orthogonal Pade comparison.
wilson_coupled_probe.py           Common-coefficient squared construction.
wilson_collect_results.py         Curated Wilson result regenerator.
wilson_results.json              26 cases; includes exact coupled coefficients.
binet_filter_*.json              Exact primitive Binet polynomials and diagnostics.
binet_*_results.json             Summary tables for Binet filter experiments.
exact_rational_enclosure.py       Exact rational interval certification program.
exact_enclosure_certificate.json Recorded bounds, methods and coefficient hashes.

Primary literature inputs are linked in the LaTeX bibliography. The new
specializations and arithmetic claims are proved in the note. The external
source PDFs are not redistributed in this archive.
