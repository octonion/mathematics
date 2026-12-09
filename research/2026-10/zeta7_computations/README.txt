ZETA(7) DETERMINANT RESEARCH CHECKPOINT - 9 OCTOBER 2026

STATUS
No proof of irrationality of zeta(7) is claimed. The accompanying PDF
proves structural lemmas, documents exact finite tests, and identifies
the remaining arithmetic gap. The all-prime normalization needed for
irrationality has not been established.

WHAT IS INCLUDED
free_h.py: exact positive-functional determinant engine, arbitrary size,
  rational Schur complement, primitive normalization, Arb evaluation.
independent_engine.py: independently implemented exact partial fractions
  and determinants, including local Gauss valuations.
broader_free_h.py and its JSONL: the 490-case scan used in the note.
scan_free_h.py and its JSONL: preliminary scan including dimensions 3P.
verify_free_h.py: direct determinant/Schur comparison and quadrature checks.
derivative_scan.py and JSONL: fifth-derivative isolation and 160-case scan.
fractional_pairing.py: complementary third-, quarter-, and sixth-pole tests.
inner_general.py, outer_general.py: exact integrations of extended budget
  formulas. These formula computations are NOT a complete all-prime
  denominator theorem for zeta(7).
alternative_proofs.txt: periodic denominator theorem, fifth-derivative
  prime nonvanishing theorem, and complete derivations.
analytic_proofs.txt: analytic comparison and free-dimension proofs.
verify_selected.py: independent engine comparison, exact specialization
  counterexample, and exact arithmetic-budget identity.

RUNNING
Use Python 3 and install the versions in requirements.txt in an isolated
environment. Then, in this directory, run:

  python verify_selected.py
  python verify_free_h.py
  python free_h.py 7 24 4 8 10
  python derivative_scan.py 18 1 17 3 0
  python fractional_pairing.py

To repeat the complete variable-dimension scan, run broader_free_h.py.
It overwrites broader_free_h_results.jsonl in this directory with the
new results. Its timing fields depend on the machine; the exact data
and certified intervals should agree.

All polynomial formation and normalization are exact. The real values
are evaluated with Arb interval arithmetic, with zero exclusion. Small
numerical failures do not prove an asymptotic impossibility result.

PROVENANCE
The scripts in this archive were written for this research attempt;
two engines were developed independently and compared coefficient by
coefficient. The primary sources motivating the constructions are
listed in the PDF bibliography. No third-party source repository or
downloaded preprint is redistributed in this archive.
