# Arithmetic limit laws for decimal repetends

Research memorandum and reproducible numerical evidence, 19 November 2026.

Start with `output/repetend_fluctuation_report.pdf`. Its editable LaTeX source
is alongside it. The report distinguishes exact arithmetic identities,
published theorems, deductions conditional on GRH, numerical observations,
and the new conjectural assertions.

## Main proposal

For primes p, put t=ord_p(10), m=(p-1)/t, and
Z_d=(N_p(d)-t/10)/sqrt(t). The proposed limit is an arithmetic mixture of
generally non-Gaussian laws. Its full-vector origin atom is conjecturally
Artin's constant A. The proposed scalar atom is 24A/19 for digits 0 and 9,
and A for digits 1 through 8, with no nonzero point atoms.

Index 2 has an explicit biased random Euler-product law, four two-dimensional
support planes, and scalar zero mass 20/57 within that index. Existence of this
component can be deduced under the standard progression-refined GRH hypotheses
from Hussain-Lamzouri and Hu-Kim-Moree-Sha. Complete higher-index laws and the
absence of additional atoms remain conjectural.

## Exact observations

- `prime_statistics/prime_counts.csv`: 70,208 primes, exact counts of all digits
  and all cyclic pairs. See the directory README for sampling design, commands,
  and independent checks. This includes a census through 500,000 and seven
  uniform without-replacement samples of 4,096 primes per window through 1e8.
- `integer_statistics/integers.csv`: all 99,928 nonterminating denominators
  through 100,000, and 5,000 integer samples in each of (100k,500k], (500k,1m],
  (1m,2m], and (5m,10m].
- `integer_statistics/integers_high.csv`: 5,000 integer samples in each of
  (10m,20m], (20m,50m], (50m,100m]. The integer generator uses seed 2026111901
  separately in its low and high modes. It handles factors of 2 and 5 by
  the correct unit coset, retaining the actual periodic tail of 1/n.

Prime observations are verified by exact integer identities, 198 independent
Python full-period checks, and 32 separately coded checks above ten million.
All 19,739 index-2 rows pass the four exact support identities. A further 1,016
direct decimal long-division checks independently verify the integer dataset.

## The arithmetic model

`prime_statistics/euler_model.cpp` simulates the four index-2 classes.
`euler_biased.csv` and `euler_fair.csv` have 50,000 draws per class, with primes
through 10,000; the cutoff-1,000 biased replication is included as well.
These files use equal class sample sizes. Use weights 9:10:18:20, in the order
(epsilon,s)=(+,+),(+,-),(-,+),(-,-), for an aggregate index-2 distribution.

The arithmetic model has **zero fitted parameters**. The fair-sign comparison
retains the same four classes but incorrectly drops the exact-order-induced
prime-sign biases, making it a useful baseline. Gaussian comparisons fit the
observed mean and variance and are descriptive only.

`compare_models.py` reproduces the final figures and tables. It also calculates
the first four moments by deterministic independent Euler factors through
prime cutoff one million, separately checked against cutoff 10,000.

## Selected outputs

- `output/euler_comparison.csv`: observed and model means, spreads, higher
  moments, and descriptive CDF distances.
- `output/euler_analytic_moments.json`: deterministic Euler-product moments.
- `output/all_digit_atom_checks.csv`: shrinking neighborhoods after removal
  of the conjectured atom-producing families, for all ten digits.
- `output/integer_summary.csv`: separate all-integer/coprime/composite results.
- `output/experiment_summary.json`: sampling counts and model settings.
- `output/arithmetic_model_comparison.png` and `.pdf`: four conditional CDFs.
- `output/atoms_and_remainder.png` and `.pdf`: arithmetic atom families and
  the observed remainder compared with a fitted Gaussian.
- `theory/arithmetic_results.txt` and `theory/source_notes_literature.txt`:
  derivation and verified sources, including the precise conditional proof.
- `theory/zero_kernel.py`: symbolic characterwise cancellation classification.

## Reproduction

The report and `prime_statistics/README.md` give full commands. Run the scripts
from this archive's root. Requirements: C++17, optional OpenMP, Python with
NumPy, pandas, SciPy, Matplotlib, and SymPy. A normal LaTeX installation with
standard math packages builds the report. Largest sieve memory is about 400 MB.

No primary-source PDFs have been redistributed. References link to their
author, journal, or arXiv pages. The general integer-denominator law is kept
separate; the prime atom weights are not asserted for uniformly sampled n.

## Interpretation limits

The data cannot prove convergence, rule out arbitrarily rare extra arithmetic
families, or establish higher-index Gauss-phase laws. Each high interval was
sampled separately; pooling them does not create a uniform sample of all primes
below one hundred million. Near-zero counts are not automatically atom counts.
The identified atom families are exact arithmetic conditions, so their weights
can be measured without an arbitrary histogram-bin width.
