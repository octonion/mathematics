#!/usr/bin/env python3
"""Exact finite checks of the added numerator row identity.

These computations supplement the binomial proof. They do not verify the
interpolation theorem, the asymptotic argument, or a Lean formalization.
"""
from itertools import product
from functools import lru_cache
import sympy as sp

t = sp.Symbol('t')
G = (t - t*t/2, t - t*t/2 + t**3/3)
p = (5, 7)
q = (2, 3)
D = 144  # clears G_0^a G_1^b for 0 <= a,b <= 2

@lru_cache(None)
def coefficients(h, a, b):
    poly = sp.Poly(sp.expand((1+t)**h * G[0]**a * G[1]**b), t)
    return tuple(poly.nth(s) for s in range(9))

checks = 0
for alpha in product(range(3), repeat=2):
    for beta in product(*(range(a+1) for a in alpha)):
        for j in range(3):
            for h in range(3):
                direct_poly = sp.Poly(sp.expand(
                    D * sp.prod(sp.binomial(alpha[i], beta[i]) for i in range(2))
                    * (1+t)**h
                    * sp.prod((2*sp.I*j*p[i]+q[i]*G[i])**(alpha[i]-beta[i])
                              for i in range(2))), t)
                for s in range(9):
                    rhs = 0
                    for a in product(*(range(beta[i], alpha[i]+1) for i in range(2))):
                        d = (alpha[0]-a[0], alpha[1]-a[1])
                        vector_entry = (D
                            * sp.prod(sp.binomial(alpha[i], a[i])*q[i]**d[i]
                                      for i in range(2))
                            * coefficients(h, *d)[s])
                        assert vector_entry.is_Integer
                        row_scalar = (sp.prod(sp.binomial(a[i], beta[i])
                                              * p[i]**(a[i]-beta[i])
                                              for i in range(2))
                                      * (2*sp.I*j)**sum(a[i]-beta[i] for i in range(2)))
                        rhs += row_scalar*vector_entry
                    assert sp.expand(direct_poly.nth(s)-rhs) == 0
                    checks += 1
print(f'PASS: {checks} exact Gaussian-rational numerator row identities.')
