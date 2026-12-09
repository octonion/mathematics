# Arithmetic factorial moments — audited working draft

**Author:** Christopher D. Long  
**Date:** 8 October 2026

## Manuscript

`fc_arithmetic_audit_joint_fc3.tex` is the editable source for the 18-page PDF
`fc_arithmetic_audit_joint_fc3.pdf`.

Title: **Arithmetic obstructions to vanishing factorial moments: Truncated
exponentials, weighted initial forms, and a first joint FC(3) obstruction.**

The seven-section main text contains proofs, including the coordinate-functorial
truncated exponential, the weighted socle criterion, the all-dimensional quadratic
lowest-form formula, cubic applications, the actual-face transfer, and all
homogeneous ternary quadratics. Appendix A preserves but suspends the smooth-square
investigation. Appendix B records the audit and its limits.

The draft is not a proof of general FC(3). It is not externally refereed or
proof-assistant verified. Novelty of the precise extensions has not been
established. The original merged context is not overwritten and its referenced
analytic manuscripts are not used as unverified premises.

## Files

- `fc_arithmetic_audit_joint_fc3.tex`: self-contained LaTeX source, including references.
- `fc_arithmetic_audit_joint_fc3.pdf`: compiled manuscript.
- `AUDIT.md`: result-by-result disposition, corrections, remaining targets, and provenance.
- `checks/audit_checks.py`: exact regression suite using Python and SymPy.
- `checks/audit_results.json`: complete counts; 1,896 assertions passed.
- `checks/environment.json`: interpreter and package versions used for the checks.
- `MANIFEST.sha256`: checksums of the delivered files except the manifest itself.

## Compile

From this directory, with a standard TeX distribution including `latexmk`:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error fc_arithmetic_audit_joint_fc3.tex
```

Alternatively, run `pdflatex` twice. No external bibliography database, custom
font file, shell escape, or network retrieval is required.

## Reproduce exact checks

Use Python 3.10 or later with SymPy installed:

```sh
python checks/audit_checks.py --output checks/audit_results.json
```

The fixed seed is `20261008`. These are regression assertions, not a formal proof.
In particular, the tests do not certify the suspended all-orders modular/fibre-period
correspondence. The moment and coefficient computations use exact integers,
rationals, or finite-field arithmetic, not floating-point tolerance tests.

## Where to continue

Read Section 7 first. Equation (17) is a forced derivative-insertion congruence
for a hypothetical counterexample with rank-two quadratic lowest form and a
null direction transverse to `x+y+z`. It is obtained from an exact face identity,
not from unjustified coefficient differentiation. The next issue is whether the
full moment equations can contradict that forced nonzero insertion when higher
layers do not share the null direction.

The homogeneous quadratic test is complete in Theorem 6.7. Several degenerate
homogeneous cubic families remain. General compact/puncture observability and
trace-descent gaps from the earlier analytic program are not closed here.
