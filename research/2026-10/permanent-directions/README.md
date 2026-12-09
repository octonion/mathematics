# Directions of monotonicity for permanents

The [radial calculation](radial-flux.md) gives a $9\times9$ doubly stochastic counterexample with endpoint derivative $-16/19683$. The [switch and anchored-coordinate arguments](anchored-switches.md) describe directions on which the permanent or all subpermanent sums do increase. The signed-injection argument uses a shared exceptional row and column. Positivity conditions and prospective extensions remain explicit in the notes.

Run `python3 verify.py` with SymPy. A row-by-row matching count computes the integer permanent and the total of the order-eight permanental minors. A symbolic comparison checks all subpermanent polynomials of the general three-by-three anchored cone for nonnegative coefficients.
