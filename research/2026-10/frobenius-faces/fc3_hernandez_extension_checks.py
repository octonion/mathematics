"""Exact rational checks for the Frobenius-discriminant / finite-window FC(3) example.

Requires sympy. All Groebner computations are over QQ; no floating point.
"""
from itertools import product
from math import factorial
from functools import lru_cache
import sympy as sp


def moment_polynomial(support, coeffs, n):
    """L_3((sum c_j x^alpha_j)^n) as an exact polynomial."""
    @lru_cache(None)
    def compositions(total, length):
        if length == 1:
            return ((total,),)
        return tuple((k,) + tail
                     for k in range(total + 1)
                     for tail in compositions(total - k, length - 1))

    ans = sp.Integer(0)
    for ks in compositions(n, len(support)):
        multinomial = factorial(n)
        for k in ks:
            multinomial //= factorial(k)  # successive exact integer divisions
        exponent = [sum(ks[j]*support[j][i] for j in range(len(support)))
                    for i in range(3)]
        factor = multinomial
        for e in exponent:
            factor *= factorial(e)
        ans += factor * sp.prod(c**k for c, k in zip(coeffs, ks))
    return sp.expand(ans)


def check_frobenius_discriminant():
    a, b, c = sp.symbols('a b c')
    for p in [3, 5, 7, 11, 13]:
        m = (p-1)//2
        theta = sum(
            sp.Integer(factorial(p-1)//(factorial(p-1-2*j)*factorial(j)**2))
            * a**(p-1-2*j) * (b*c)**j
            for j in range(m+1)
        )
        diff = sp.Poly(sp.expand(theta-(a*a-4*b*c)**m), a, b, c)
        assert all(int(k) % p == 0 for k in diff.coeffs())
    print('Frobenius-discriminant congruence verified for p=3,5,7,11,13')


def check_moment_windows():
    a,b,c,d=sp.symbols('a b c d')
    support3=[(1,1,1),(2,2,0),(0,0,2)]
    ms3=[moment_polynomial(support3,[a,b,c],n) for n in range(1,4)]
    G3=sp.groebner(ms3,a,b,c,order='grevlex',domain=sp.QQ)
    assert G3.is_zero_dimensional
    delta = a*a-4*b*c
    assert G3.reduce(delta)[1] != 0
    assert G3.reduce(delta**2)[1] == 0
    print('Three-term support: exact QQ Groebner basis zero-dimensional (N=3)')
    support4=support3+[(5,0,0)]
    ms4=[moment_polynomial(support4,[a,b,c,d],n) for n in range(1,5)]
    G4=sp.groebner(ms4,a,b,c,d,order='grevlex',domain=sp.QQ)
    assert G4.is_zero_dimensional
    assert G4.reduce(delta**3)[1] != 0
    assert G4.reduce(delta**4)[1] == 0
    print('Four-term support with x^5 perturbation: exact QQ Groebner basis zero-dimensional (N=4)')
    print('Discriminant ideal powers: Delta^2 in I3; Delta^4 in I4; Delta^3 not in I4')
    print('Groebner basis size:',len(G4.polys))
    print('Moment degrees:',[sp.total_degree(m) for m in ms4])

if __name__ == '__main__':
    check_frobenius_discriminant()
    check_moment_windows()
