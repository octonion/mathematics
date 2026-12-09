# Hathcock–Strogatz resolution package

Read `resolutions_and_remaining_cases.md` first. It distinguishes proved results,
restricted regimes, counterexamples, and questions not resolved by this package.
No claim of a complete resolution of all future research directions is made.

The Python scripts require Python 3, NumPy, SciPy, SymPy, and mpmath. The optional `check_graphs.py` also uses NetworkX. Run them from this
directory; for reproducible single-threaded numerical checks, for example:

```bash
OPENBLAS_NUM_THREADS=1 python check_complete.py
OPENBLAS_NUM_THREADS=1 python check_two_fitness.py
OPENBLAS_NUM_THREADS=1 python check_crossovers.py
OPENBLAS_NUM_THREADS=1 python check_star.py
python exact_counterexample.py
python check_star_amplifier_symbolic.py
```

Saved `*_results.txt` files record the computations carried out in this session.
The exact five-vertex counterexample uses discrete Moran update counts. The
partial-fixation script reports both discrete and Poissonized cumulants because
these differ at leading order in its high-fitness crossover.

`check_minimum.py` is exploratory only. Its output is not a certified statement
about uniqueness or the asymptotic location of the minimum.
