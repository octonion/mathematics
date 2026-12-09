# Determinant calculations for 1, zeta(3), zeta(5)

**Status: this is not a proof of linear independence.**

The enclosed note proves rational period isolation, auxiliary-prime nonvanishing,
and a local-minor bound for a higher-derivative tail pairing. The associated exact
rational prime-sum calculation bounds its arithmetic cost by 54.159 n^2 + o(n^2).
The inherited real estimate is exp(-31.6 n^2), so these estimates do not contradict
rationality of zeta(5) + c zeta(3).

The finite primitive-polynomial tests are also negative as tests of smallness:
at the specified finite scales, their absolute values at zeta(5) + zeta(3)
are greater than one. This is NOT an asymptotic impossibility theorem.

## Sources

- Aabir Fauzan, *zeta(5) is irrational*, supplied 17 September 2026 PDF,
  especially Sections 2-6 and Appendix C.3.
- Li Lai, *The linear independence of 1, zeta(3), and zeta(4)*,
  arXiv:2610.06838v1, especially Sections 2-6.

The zeta(3), zeta(5) tail pairing and calculations here are extensions worked out
in this conversation; they are not theorems stated in those source papers.

## Requirements

Python 3, SymPy, and mpmath. No internet connection is used by the scripts.
The principal verification programs do not require NumPy, SciPy, or Numba.

## Reproduce

Run these commands in this directory:

```sh
python tail_exact.py
python audit_local_bounds.py
python tail_certificate.py
python certify_values.py
```

- `tail_exact.py` constructs exact rational matrix pencils. It checks sample
  coefficientwise valuations at primes between 6n and 8n and exact valuations
  -12n at auxiliary primes 19 and 37 for several rational X.
- `audit_local_bounds.py` compares the local estimate with exact Gauss valuations
  of the determinant polynomials in 47 small cases; all supplied checks pass.
- `tail_certificate.py` integrates the continuous allocation bound exactly with
  rational arithmetic on 1,202 intervals. Primes below n/100 are bounded by the
  separately proved coarse estimate. Its output is a rigorous finite computation
  *given the local-minor lemma and the prime-number-theorem passage in the note*.
- `certify_values.py` uses integer outward rounding and the Euler--Maclaurin
  remainder bound, not floating-point zeta values, to enclose the three finite
  primitive-polynomial values. It writes `finite_value_certificates.json`.
- `paired.py` provides the rational moments, aligned matrix pencils and primitive
  normalization. Its standalone main block also contains exploratory paired-row
  examples; those examples are not used in the proved estimates.

The JSON files are supplied outputs, and the scripts regenerate them. Numerical
experiments and checks are distinguished from the arguments required for the
unbounded-dimension statements. No independent peer review or formal verification
is claimed.
