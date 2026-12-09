"""Exact disk-kernel determinant and nested-domain comparisons."""
from itertools import combinations
from sympy import I, Matrix, Rational, conjugate, prod, simplify

points = [Rational(a,5)+I*Rational(b,5) for a,b in [(-2,1),(-1,2),(0,1),(1,1),(2,2)]]
count = 0
for n in (2,3,4):
    for nodes in combinations(points,n):
        kernel = Matrix([[1/(1-x*conjugate(y)) for y in nodes] for x in nodes])
        vandermonde = prod(x-y for x,y in combinations(nodes,2))
        denominator = prod(1-x*conjugate(y) for x in nodes for y in nodes)
        assert simplify(kernel.det()*denominator-vandermonde*conjugate(vandermonde))==0
        count += 1
for x,y in combinations(points,2):
    def green_factor(radius):
        # exp(2*g) in the disk of radius R.
        ratio=(radius**2-x*conjugate(y))/(radius*(x-y))
        return simplify(ratio*conjugate(ratio))
    assert green_factor(2)>green_factor(1)>1
print(f"{count} disk-kernel determinants and 10 strict domain comparisons passed.")
