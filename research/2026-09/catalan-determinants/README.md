# Catalan determinant research checks

This archive contains proved identities, exact rational determinant construction,
and directed-arithmetic certificates. It does not prove Catalan irrationality.

## Files

- `RESEARCH_NOTE.md`: formulas, proofs, certified data, and unresolved target.
- `catalan_determinants.py`: exact matrix construction and primitive normalization;
  rigorous Catalan, polynomial, and logarithm enclosures.
- `gaussian_approximants.py`: integer recurrences, reduced rational approximants,
  and rigorous error certificates.
- `local_functional_checks.py`: finite p-adic checks supplementing the written proof.
- `results/`: exact polynomial coefficients, exact rational approximants, and
  certified intervals. Log interval endpoints are integer millionths.
- `exploratory/`: additional exact-coefficient searches evaluated at high precision.
  These exploratory numeric evaluations are NOT interval certificates. They cover
  changes in matrix dimension, shifted poles, extra reference rows, half-integer
  numerator factors, and selected continuous dual Hahn subspaces.

## Reproduction

Use Python 3.10 or newer with SymPy installed. The certified programs do not use
floating-point arithmetic. From this directory run:

```sh
python catalan_determinants.py --sizes 5 10 15 20 25 30 40 --damped --output results
python gaussian_approximants.py
python local_functional_checks.py
```

The exploratory programs additionally require mpmath. Their saved JSON data are
provided for diagnostics, not as asymptotic evidence establishing a theorem.

The full-basis determinant is invariant up to a rational square under a rational
basis change; primitive normalization therefore cannot be improved by rescaling
or by replacing one full basis with another.
