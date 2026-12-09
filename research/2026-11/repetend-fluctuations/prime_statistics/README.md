# Full decimal repetend statistics across prime denominators

## Experiment

For each sampled prime `p != 2,5`, the computation obtains the exact period
`t = ord_p(10)`, multiplicative index `m=(p-1)/t`, and exact counts of all ten
one-digit words and all 100 two-digit words in the full cyclic period of `1/p`.
The CSV contains integers, not rounded frequencies.

- Census: all 41,536 eligible primes at most 500,000.
- Holdouts: 4,096 uniformly selected primes without replacement in each of
  `(500000,1000000]`, `(1000000,2000000]`, `(2000000,5000000]`,
  `(5000000,10000000]`, `(10000000,20000000]`, `(20000000,50000000]`,
  `(50000000,100000000]`.
- Total: 70,208 primes.
- Selection RNG: `std::mt19937_64`, seed `20261119`.
- Each interval is sampled separately; the pooled holdouts are **not** a uniform
  sample of all primes up to 100 million. The scale-specific summaries avoid
  that interpretation.

The main variable is `Z_d = (N_p(d)-t/10)/sqrt(t)`. Integer numerators
`10*N_p(d)-t` are formed before floating-point normalization.

## Reproduction

Run from the directory containing this `prime_statistics` directory:

```sh
g++ -O3 -fopenmp -std=c++17 prime_statistics/repetend_primes.cpp -o prime_statistics/repetend_primes
./prime_statistics/repetend_primes
python3 prime_statistics/analyze_primes.py
python3 prime_statistics/atom_checks.py
python3 prime_statistics/check_rank2.py
python3 prime_statistics/plot_primes.py

g++ -O3 -fopenmp -std=c++17 prime_statistics/independent_high_check.cpp -o prime_statistics/independent_high_check
./prime_statistics/independent_high_check
```

Python packages: NumPy, pandas, SciPy, Matplotlib. The prime sieve uses roughly
400 MB for its smallest-prime-factor array. The C++ calculation uses four
threads. This run took 103.5 seconds for order calculation, period counts, and
CSV writing, excluding sieve/selection preparation.

The main implementation uses exact interval counts when 10 is a primitive root,
and nine's-complement symmetry to halve work for even periods. The independent
check programs omit both shortcuts. Python verified all eligible primes below
1,000 plus 32 independently selected larger primes; a separate C++ program
checks 32 additional selected primes above ten million by direct full-orbit
long division, using floor(100*r/p) for pair counts.

Every row also passes integer count sums, pair-flow conservation, and the
even-period complement identities. These checks detect implementation errors;
they do not establish any asymptotic claim.

## Principal findings

The three highest holdouts contain 12,288 primes. Among them 4,616 have index 1,
and 3,471 have index 2. The known scalar-zero families (index 1, or index 2 with
p congruent to 3 or 27 modulo 40) contain 5,821 primes, a fraction 0.473714.

For index 2 in those holdouts:

| p modulo 8 | n | Mean Z0 | SD Z0 | Excess kurtosis |
|---|---:|---:|---:|---:|
| 1 | 548 | 0.207560 | 0.073357 | -0.863654 |
| 3 | 1205 | -0.000051 | 0.000033 | -0.362696 |
| 5 | 640 | 0.046552 | 0.106676 | -1.123915 |
| 7 | 1078 | 0.515466 | 0.336358 | -0.978343 |

The mod-8 class 3 has bounded unnormalized zero-digit error; its normalized
coordinate tends to zero. Its **full digit-count vector does not tend to zero**.
All four exact index-2 character-sum support identities pass on all 19,739 sampled
index-2 primes. Within each fixed index-2 mod-8 class, covariance matrices show two nonvanishing
principal directions; the remaining directions are exact relations or shrink
as the prime grows.

For index at least 3 in the highest holdouts (4,201 primes), the fractions with
`abs(Z0)<0.01,0.003,0.001,0.0003` are respectively
`0.035944,0.011902,0.004285,0.000476`. This is consistent with a continuous
component near zero and gives no positive evidence for another zero atom.
Only 11 of those 4,201 primes have `abs(N0-t/10)<=1`. No non-primitive-root prime
in the highest holdouts has full-vector Euclidean norm below 0.01.

For all seven holdouts pooled, the index-2 adjusted quadratic sign `(p/3)` has
mean -0.200882 with sampling standard error 0.010845. This supports the proposed
Kummer conditioning bias -1/5 and contradicts a model using fair independent
quadratic signs without the multiplicative-order restriction. Other small-prime
signs and all per-scale results are saved below.

Removing both known scalar-zero families leaves 6,467 primes in the highest
holdouts. Their Z0 has mean 0.151350, SD 0.296015, skewness 0.802708, excess
kurtosis 1.426524, and fitted-Gaussian KS distance 0.085341. Thus the observed
non-Gaussian shape persists after removing all currently identified zero atoms.

The statistics distinguish arithmetic structure from a single Gaussian model.
They do not prove existence of a limit, identify all atoms, or establish tail
bounds. Fitted Gaussian KS distances are descriptive; any normality-test p
values in the machine-readable output are diagnostic and are not mathematical
proofs or corrected for model selection/multiple comparisons.

## Files

- `repetend_primes.cpp`: exact generator and deterministic sampling.
- `prime_counts.csv`: all exact one- and two-digit counts.
- `analyze_primes.py`: arithmetic checks, summaries, covariance and local signs.
- `statistics.json`: consolidated machine-readable statistics.
- `summary_by_band_index.csv`: per-scale scalar statistics by index.
- `summary_index2_residue.csv`: index-2 statistics by residue modulo 40.
- `index2_residue_weights.csv`: empirical and candidate conditional weights.
- `index2_legendre_bias.csv`: adjusted quadratic signs at small primes.
- `atom_diagnostics.csv`, `known_atom_diagnostics.csv`: atom-related summaries.
- `atom_checks.py`, `shrinking_neighborhoods.csv`, `high_window_atom_by_index.csv`:
  progressively smaller neighborhoods and high-index checks.
- `pair_summary.csv`: selected two-digit block statistics.
- `independent_high_check.cpp`: separate full-orbit verification.
- `plot_primes.py`, `prime_fluctuation_diagnostics.png`: reproducible figure.
