# Exact exploratory checks for Gonshor's birthday conjecture

This package accompanies `gonshor_birthday_investigation.md`. The full conjecture is not claimed proved.

Python 3.10+; standard library only. Run from this directory:

```
python exact_search.py
python run_search.py 10000 dyadic
python run_search.py 10000 nested
python real_coeff_test.py
python obstruction_examples.py
```

`exact_search.py` supplies exact ordinal arithmetic below epsilon_0 and recursively finite Hahn normal forms with dyadic coefficients. `real_coeff_test.py` handles nondyadic rational coefficients only at the outermost level. Neither is a general-purpose implementation of all surreal arithmetic. The code has not been formally verified. Its caches can use substantial memory on large searches.

`formal_test.py` explores two **unproved** hypotheses about uncombined product terms. Its passing output is not a proof. The mathematical note distinguishes the proved bounds from this exploratory direction.

The `logs` folder records the completed checks reported in the note. The research proofs are independent of these tests.
