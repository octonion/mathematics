R(3,17) computational experiment — 2026-11-30

RESULTS
See ramsey-r317-results.json for outcomes, exact gaps, solver statuses and timings.
The two 108 certificates were discovered by fresh full SDP solves. COPT additionally
used an LP over its computed eigenvector directions; both used scalar LP refinement.
Neither selected certificate reuses the published PSD matrices.

VERIFICATION
The .dual files contain integer PSD matrices, exact dyadic factors and rational
Farkas multipliers. verify_generated.py uses the Python standard library, regenerates
the graph/flag family, checks every selected row and bound against the exact model,
recomputes all PSD contractions, and invokes the upstream exact arithmetic checker.
This audits the computational certificate; published mathematical input bounds and
the validity of the underlying flag identities remain mathematical premises.
Four negative controls alter an aggregate, a row, a variable bound and a PSD matrix.

REPRODUCTION
Extract this archive keeping the two directories as siblings. To verify the saved
proofs without a solver, compile the generator and run, from ramsey-pilot/:
  g++ -O3 -std=c++17 -fopenmp ../ramsey-upper-bounds-2026/src/gen_flag_family.cpp -o gen_flag_family
  python3 verify_generated.py mosek_m8_n108_r16_98_gpu0_beta.dual --m 8 --n 108 --predecessor 98
  python3 verify_generated.py copt_m8_n108_r16_98_gpu0_beta_eigen.dual --m 8 --n 108 --predecessor 98

For fresh searches run bash reproduce.sh. This assumes the workstation's COPT and
MOSEK installations and licenses, NumPy and SciPy. A fresh numerical solve need not
return an identical witness. Cached models and generated flag binaries are omitted
from this archive; reproduction creates roughly a gigabyte of intermediate data.
The 107 solves use R(3,16)<=97. The beta normalization fixes the dual constant to one
and applies a small PSD trace penalty to make the numerical margin easier to resolve.
Certification removes that numerical penalty and evaluates the original exact model.
Trace-normalized and unsuccessful scaling experiments are retained in the logs.

ADDITIONAL STRENGTHENING
deficiency_bounds.py generates rational proofs of 243 improved edge-count bounds
relative to the sparse table/fallback in the upstream model. These are model input
improvements, not claims of new published records. checked_table() validates each
recursive proof. An order-eight SDP using them was also tested; see its *_deficiency*
logs and certification JSON. The final checker accepts --strengthened only after
validating these proofs. The separate backelin_screen scratch experiment was not
used in either 108 certificate or the primary 107 search.

SOURCES
https://github.com/brian-egra/ramsey-upper-bounds-2026
Pinned commit: fe0bf16760a377128a11cc3dca80ce2e9abc2d4c
https://www.combinatorics.org/ds1
https://arxiv.org/html/1410.1843v1
https://arxiv.org/abs/1210.5826

No new exact value of R(3,17) is asserted. A certificate for 107, if found, would prove
an upper bound of 107, not equality with 107.
