EXACT CERTIFICATES FOR SIX-DIMENSIONAL SUPERGRAVITY
Working research package, 26 November 2026

Start with sugra_research_note.pdf (10 pages).

This package contains exact arithmetic and explicit conditional arguments,
not a certificate of ultraviolet completeness. The PDF and module docstrings
state the physical assumptions. No novelty or priority claim is made.

RESULTS
1. Pure E8^2 at T=26: the integer functional L=6*b0-5*b1-5*b2 is
   nonnegative on every generator in the assumed catalog, but L.b0=-2.
   This contradicts gravitational effectivity. The idea is an application
   of the existing lattice Zariski/nef framework (arXiv:2607.26197).
2. For disjoint E8/E7/E6/F4 factors with no charged hypers, the full-cone
   and black-string hypotheses imply
       T <= 9+8*n8+4*n7+2*n6+nF,
       H0 >= 12+16*n8+17*n7+20*n6+23*nF.
   At T>1 they also imply total positive gauge level on any populated
   H-string is at most 2. Level-zero factors are not counted.
3. For the specified repeated eleven-coordinate embedding, an integral
   future-null H-type charge with nonnegative levels exists iff ell>=134.
   All gauge levels can be zero. At ell=134 the temporal coordinates are
   exactly 89,90,91, each with an explicit primitive witness.
4. The global-anomaly audit records a printed arithmetic inconsistency,
   an even-lattice quadratic-refinement descent obstruction, and an
   explicit unbounded even-lattice family of bulk anomaly data. The
   Monnier-Moore string-defect premise is explicitly retained.

EXACT CHECKS (Python 3.10 or later, no third-party dependencies)
  python sugra_lattice_audit.py
  python exceptional_cone_certificates.py --self-check
  python exceptional_cone_certificates.py --e8 2 --tensors 26
  python sharp_h_string_threshold.py
  python check_refinement_and_even_family.py
  python certificate_lp_demo.py

The *_results.json files record successful executions in this session.
The old lattice audit performs 592 exact checks; the sharp H-charge
checker performs 47. The other programs verify the documented constants,
family identities and certificate values with fractions and integers.
The infinite statements rely on the included analytic proofs, not on
extrapolation from sampled inputs.

PORTABLE OPTIMIZATION MODEL
  e8_squared_t26_certificate.lp

This continuous LP has only integer input coefficients. Its exact optimum
is a1=a2=5/6, objective=-1/3. The variable 'unit' is fixed to 1 so that the
objective offset is explicit and portable. Load the file into your LP
solver. The exact certificate can be checked without any solver.

Optional local numerical demonstration (requires SciPy):
  python certificate_lp_demo.py --solve

This was run with scipy.optimize.linprog(method='highs'), followed by
rational reconstruction and an exact primal/dual identity. Gurobi, CPLEX,
COPT and MOSEK were not invoked, and the user's Ryzen 5950X was not accessed.
The LP data must not be mistaken for the much larger full-cone completion
problem. A missing generator pattern invalidates an exclusion certificate.

PDF REGENERATION
  python build_research_note.py
Requires reportlab and matplotlib. Equations are drawn with vector glyphs.

SCOPE AND OUTSTANDING WORK
- The H-threshold is specific to the displayed lattice embedding.
- Numerical E/H charge feasibility is not BPS population.
- The cone bounds require the classified generator catalog, worldsheet
  flavor constraints and either gravitational effectivity or black-string
  inclusion, as stated for each result.
- Nonconvex norm minimization needs global certification.
- The mixed exceptional inequalities were not located explicitly in the
  primary sources searched, but priority review is incomplete.
- Full primary text of arXiv:2610.10711 was not retrievable; its detailed
  contents were not used, and it remains in the publication overlap review.
- The proposed next contribution is a complete generator-pattern model
  with independently verified rational exclusion certificates, especially
  for spectra with G2-SU2 pairs requiring ungauged completion charges.

See SOURCES.txt for primary research and solver documentation.
SHA256SUMS.txt records file hashes (excluding itself).
