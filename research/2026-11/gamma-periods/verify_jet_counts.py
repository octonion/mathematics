"""Exact finite checks of target dimensions in the auxiliary-section argument."""
from math import comb
import sympy as sp

r = sp.symbols('r')
for degree in range(9):
    for cap in range(1, 5):
        m = min(degree, cap)
        q = 1 + 3*r - 2*r**2
        basis = [sp.Poly(r**(degree-v+j) * q**v, r) for v in range(m+1) for j in range(degree+1)]
        coeffs = sp.Matrix([[f.nth(i) for f in basis] for i in range(2*degree+m+1)])
        assert coeffs.rank() == degree + 2*m + 1
for n,t,dim in [(2,4,4), (3,9,3), (4,15,20), (8,62,7)]:
    assert n*n*comb(n+2,2)-sum(d+2*min(n,d)+1 for d in range(t)) == dim
print('36 rational span ranks and four auxiliary-space counts passed')
