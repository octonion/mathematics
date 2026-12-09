# Separate-pole global estimates and nilpotent local extension

Working proofs and exact audits. **No linear-independence theorem is claimed.** Read `period_pairing_resolution.md` for all hypotheses, constants, and limitations.

The current construction has h=B-1 and A=3B-2. Constants use the scale B^2. The arithmetic certificate gives C=31.93066066879229..., the real estimate gives U=-5.926541939001593..., and their combined upper-bound exponent is positive. They must not be mixed with constants from the earlier approximation spaces.

Requires Python, SymPy, and mpmath (mpmath is imported by the retained prior module; the main certificates use rational arithmetic).

Run from this directory:

```
python prime_sum.py
python certify_contour.py
python audit_local_bounds.py
python audit_nilpotent.py
```

`prime_sum.py` uses exact rational integration over 798 intervals, with a proved upper bound for the omitted small-prime interval. The midpoint checks are implementation checks; completeness of the breakpoints is proved in the note.

`audit_local_bounds.py` recomputes 910 coefficientwise checks from exact rational characteristic polynomials. `audit_nilpotent.py` checks the commutator identities and 144 local-series denominator assertions. They are finite checks of the stated arguments, not substitutes for the general proofs.

`prior/` retains the construction code from the supplied previous audit package, without modifying that construction. No network is used.
