# October determinant calculations for Euler’s constant and odd zeta values

The [Laguerre calculation](euler-prime-scales.md) isolates Euler’s constant in the matrix diagonal and proves an exact prime-scale valuation. The [Dirichlet calculations](dirichlet-determinants.md) isolate L-values in finite moment matrices. The [corrected tail](corrected-zeta-seven-tail.md) accounts for the initial terms in the fifth derivative of Lai’s hypergeometric kernel. The [mixed approximation](mixed-cancellation.md) imposes global linear equations to cancel lower odd zeta values. These are partial approximation and arithmetic results. The sources leave the targeted irrationality assertions open.

Run `python3 check_determinants.py` with SymPy to verify the prime-scale determinant valuations, fifth-derivative correction and reflection symmetry of the mixed kernel. The [original zeta-seven computation package](../zeta7_computations/) has further checks.
