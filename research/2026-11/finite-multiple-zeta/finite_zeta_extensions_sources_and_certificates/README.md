# Finite zeta extensions and the fixed-prime repair

Research working note prepared for Christopher D. Long, 27 November 2026.

## Contents

- finite_zeta_extensions_and_padic_repair.pdf: the complete mathematical note.
- source/: complete LaTeX source, including all proof sections and references.
- verification/: exact verification programs, the integer denominator certificate,
  the full low-weight coefficient table, and recorded finite-check results.

The starting point is the supplied ten-page Matsusaka manuscript and the
additional screenshot. No novelty or priority claim is made for the three
consequences already stated in that screenshot.

## Results proved in the note

Use the increasing-index convention and set

    x = zeta_A(1,2) = 3 Z_A(3),
    y = zeta_A(1,4) = 5 Z_A(5).

Reversing the two indices only changes signs and does not change the
conclusions below.

1. At least one of x,y is not a diagonal rational element of A.
2. For every rational a,b, (x-a)^64 + (y-b)^64 is nonzero.
3. For every invertible rational matrix [[a,b],[c,d]],
   (a*x+b*y)^16 + (c*x+d*y)^16 is nonzero.
4. For every fixed rational pair, the set of primes where its reductions
   differ from (x_p,y_p) has upper Chebyshev density at least
   (14/1653) * (16 log(16/3) + 8 log(8/3) - 175477/5376),
   which is 0.0168495119725959... > 1/60.
   This is an upper-density assertion, not a claim that the density exists.
5. If that disagreement set has a Chebyshev density, it is at least
   0.0170125850348088... . For disagreement with the zero pair, the
   improved unshifted estimates give the larger certified lower bound
   24860621/390021914 = 0.063741600427... when the density exists.
6. General homogeneous forms with sufficiently small projective-root
   prime density give polynomial exclusions. In particular:
   homogenized cyclotomic forms with phi(M) >= 60 after every invertible
   rational affine substitution; a degree-59 form from the cyclic
   degree-59 subfield of Q(zeta_709), also after every such affine
   substitution; and homogenized cyclotomic forms with phi(M) >= 16
   after every invertible rational linear substitution (without translations).
7. The original nonvanishing-in-every-weight-interval corollary is
   strengthened to a positive upper-density assertion with an explicit
   Fibonacci denominator.

The rational-endpoint and every-gap arguments are distinct. No translated
16th-power result, individual irrationality, transcendence, or algebraic
independence is claimed.

## Fixed-prime repair: exact scope

The note proves:

- the normalized congruence
  L_p(k,omega_p^(1-k)) = B_(p-k)/k mod p for odd k >= 3 and p > k+1;
- the exact gauge-covariant divided-Frobenius identity;
- the bounded-degree scalar-source transport identity;
- the exact lifted-kernel / Smith-module denominator formula;
- the compatible saturated-contact flag bound;
- the sufficient global product-formula contradiction criterion.

It also reproduces an explicit coefficient counterexample to the discarded
scalar Frobenius transfer. These are valid replacements for local steps.
They do not establish the earlier twenty-two-value theorem. Uniform bounds
on the actual scalar source, specialized nonvanishing, and a favorable
height-versus-decay estimate remain necessary parts of any completed repair.

## Reproduce the checks

From the archive root:

    python3 verification/check_shift.py
    python3 verification/check_shift_valuations.py
    python3 verification/check_endpoint_constants.py
    python3 verification/verify_constants.py
    python3 verification/verify_scalar_gauge.py
    python3 verification/verify_certificates.py verification/certificates_q64.json

These commands use the Python standard library. The shifted-moment script
also runs the seed checker through a relative path.

The canonical certificate checker verifies monotonicity within each period
and a sufficient family of boundary constraints. To check every bin pair
directly, add the full-check option:

    python3 verification/verify_certificates.py verification/certificates_q64.json --full

The independent implementation uses NumPy only for arrays of small integers:

    python3 verification/verify_lp_certificate_independent.py verification/certificates_q64.json

The exact low-weight relation derivation uses SymPy:

    python3 verification/low_weight_reductions.py

The optional generation programs use SciPy to find covers. The validity
of the proof depends only on the supplied integer exponents and their
exact feasibility checks, not on a solver's numerical optimality claim.

## Checks completed in this research session

- Seed determinant: 6 modulo 17; 64 nonzero pivots.
- Direct seed-functional enumeration: 1,397 checks.
- Full endpoint moment identity: 6,096 checks at p=11,17,23.
- Endpoint denominator bounds: 20,736 matrix entries, with nonzero endpoint
  lifts, at (p,m)=(5,4),(7,4),(11,7).
- Low-weight reductions: full-rank exact rational systems through weight
  six, followed by all 63 index checks at p=11,17,23,29.
- Unshifted denominator certificate: 20,594,432 sufficient integer cover
  constraints in one implementation; every bin pair checked by the separate
  implementation; exact rational envelope integration in both.
- All displayed strict analytic/arithmetic comparisons: rational logarithm
  intervals, rather than floating-point comparisons.
- The false scalar Frobenius transfer and the corrected gauge identity:
  exact coefficients through degree 50 at (p,s,ell)=(5,3,17).

The full note gives mathematical proofs for the infinite families and
asymptotics. Finite checks do not replace those proofs. This is a research
working note and an exact computer-assisted certificate, not an externally
refereed article or a proof-assistant formalization.

## Compile the note

With a normal LaTeX installation:

    cd source
    pdflatex main.tex
    pdflatex main.tex

The required packages are standard: geometry, lmodern, microtype, amsmath,
amssymb, amsthm, mathtools, booktabs, longtable, array, enumitem, xcolor,
hyperref, and fancyhdr.
