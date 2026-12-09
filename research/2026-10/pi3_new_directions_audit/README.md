# Private-pole and collision refinements: audit package

Working calculations for Q-linear independence of 1, zeta(3), pi^3. **This package does not prove that independence.** See `pi3_new_directions.md` for proofs, scope and remaining gaps.

Requires Python 3.11+, SymPy and mpmath. No network access is used by the scripts.

Reproduce exact local and value checks:

```
python certify_private_poles.py
python audit_private_nonvanishing.py
```

The first script verifies 80 coefficientwise local bounds and three finite primitive-polynomial interval enclosures. The second verifies 117 auxiliary-prime valuations. Assertions remain enabled in ordinary Python execution.

The following are **numerical diagnostics**, not inequality certificates:

```
python biorthogonal_private_poles.py
python dense_private_scan.py
python gauge_scan.py
```

`private_pole_certificates.json` and `private_nonvanishing_checks.json` record the exact-check results. Primitive polynomials are included with descending coefficient order. The three interval bounds include the previous common-square comparison at the same A=21,h=18,B=2,rho=2.

`prior/zeta3_pi3_refinement_audit/` contains the subset of the preceding audit code needed to reproduce the comparison and interval arithmetic. No prior claimed full independence proof is an input.

The separated-pole family removes a cubic denominator layer in a specified large-prime band and has a Cauchy nonvanishing certificate in a higher-zero-density regime. The two regimes and finite comparisons must not be conflated. A full arithmetic-versus-real asymptotic comparison for the new family has not been proved.
