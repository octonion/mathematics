# Audits for the quarter-lattice zeta(3), pi^3 attempt

The accompanying `zeta3_pi3_refinements.md` contains the definitions, proofs,
limitations, and interpretation. **This package does not prove the linear
independence of 1, zeta(3), pi^3.**

## Requirements

Python 3.11 or later, SymPy, and mpmath. NumPy and SciPy are used only by the
optional exploratory `asymptotic_scan.py`.

## Reproduce the exact audits

From this directory run:

```sh
python run_audits.py
```

The runner performs five scripts in sequence:

1. `quarter_certificate.py`: exact rational prime-sum integration (519 pieces).
2. `local_profile.py`: 84 negative-Smith-profile checks, plus an exploratory
   finite-field scan of compressed leading determinants.
3. `pearson_audit.py`: 325 Pearson, bounded-gap, and evaluation-weight checks.
4. `finite_audit.py`: 160 coefficientwise local bounds, six exact nonvanishing
   valuations, and four exact cross-implementation matrix equalities.
5. `certify_refinements.py`: rational certificates for the two constants and
   four finite primitive-polynomial values.

Generated JSON files preserve exact rationals or integers as strings where
needed. Files named `primitive_*.json` contain the complete primitive integer
polynomials in descending coefficient order. The special-value enclosures
use Euler–Maclaurin with a proved remainder bound, Machin's formula, and
integer outward rounding; their asserted inequalities do not use numerical
special-function evaluations.

## Optional searches and diagnostics

`quarter_exact.py` and `coupled_exact.py` implement exact matrix pencils and
primitive normalization. Running them as scripts performs the small parameter
searches retained in `quarter_scan.json` and `coupled_scan.json`. Their reported
logarithms are high-precision numerical diagnostics, not interval certificates.

`compact_exact.py` implements the rank-one compact-moment alternative.
`asymptotic_scan.py` screens 33 parameter pairs using numerical quadrature; this
is not a proof of global optimality, and its approximations are not used in
the exact 519-piece certificate.

A zero in `aux_compression_scan.json` means the leading Schur-complement
residue vanishes. It does not assert that the original determinant vanishes.
The Pearson argument deals with this issue by allowing a bounded change of
matrix dimension.

## Main certified outcomes

- Arithmetic constant: 5.199042390699626... < 5.2.
- Real upper exponent: -0.864177490840528... < -0.864.
- The exponents have the same A^2 normalization. Their sum is positive, so no
  irrationality contradiction follows.
- At A=21, B=2, h=18, rho=2, primitive values for identity, reversal, and
  alternating-sign couplings lie respectively between powers 10^760 and
  10^761, 10^1045 and 10^1046, and 10^1031 and 10^1032.
- The compact rank-one value at h=8, rho=2 lies between 10^363 and 10^364.

Finite audits supplement the supplied proofs and do not establish an
asymptotic impossibility theorem. The scripts were checked in this research
session; they are not formal Lean certificates.
