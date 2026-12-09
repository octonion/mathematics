EXTENSIONS OF YU'S RESTRICTED APPROXIMATION THEOREM
Research note, 3 December 2026

CONTENTS
- yu_extensions_research_note.tex: complete single-file LaTeX source.
- verify_yu_effective_parameters.py: exact rational verification of the
  displayed nu=2, m=3072 effective-separation parameters.
- verify_yu_row_identity.py: 2,916 exact checks of the added numerator
  row identity in a two-coordinate example.
- SHA256SUMS.txt: checksums of the preceding files and this README.

RESULTS
The note derives a numerator-and-denominator Ridout-type bound for pi,
logarithmic extensions over rational and quadratic fields, bounds on
periodic digit runs with growing periods, and a computable separation
restriction on exceptional base-b approximations. The proofs use the
cited interpolation theorems as inputs. They have not been formalized in
Lean, and no exhaustive historical priority claim is made. In particular,
the effective separation theorem does NOT provide an effective bound on
the last exceptional denominator. The number-field formulation requires
compatibility at every embedding; a lemma explains its quadratic scope.

BUILD
A standard LaTeX installation with the packages listed in the preamble
is sufficient. Run the following command twice from this directory:

  pdflatex -interaction=nonstopmode -halt-on-error yu_extensions_research_note.tex

The accompanying PDF was built locally with pdfLaTeX, with shell escape
disabled. All 22 pages were rendered for layout inspection.

VERIFY
The parameter script uses only the Python standard library:

  python verify_yu_effective_parameters.py

The row-identity script also requires SymPy:

  python verify_yu_row_identity.py

Expected outputs:
  PASS: exact rational scalar, dimension, sigma, and error-budget inequalities verified (nu=2, m=3072).
  PASS: 2916 exact Gaussian-rational numerator row identities.

These finite computations supplement the mathematical proofs. They do
not verify the upstream geometry, build the enormous interpolation
matrix in the parameter example, or formally certify the new theorems.

PRIMARY INPUTS
Yin-Kai Yu, The base-b irrationality exponent of pi is one.
https://hexagonmath.org/2612.00356v3
https://github.com/YinkaiYu/pi-base-b-irrationality-exponent/blob/main/paper/main.tex
Inspected source blob: 1ed3df723c251fbe3fe00460ee6e9849a620c43f

OpenAI, The irrationality exponent of pi is 2, 24 September 2026.
https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/interpolation.tex
Inspected source blob: 69dd30eac65dd0817226970299e4100e15e9ec0b

Jingwen Liu, Kai Jiang, and Pingwen Zhang, Irrationality exponents of
logarithms of positive rational numbers, arXiv:2610.10192v3.
https://arxiv.org/html/2610.10192v3
Theorem 2 supplies the moving-centre interpolation input.
