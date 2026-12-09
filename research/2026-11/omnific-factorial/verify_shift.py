"""Finite formal coefficient check of (1); no surreal support claim is tested."""
from fractions import Fraction as F
from math import comb
from sympy import bernoulli

def correction(n):
    if n < 1 or n % 2 == 0:
        return F(0)
    return F(bernoulli(n+1)) / (n*(n+1))

for k in range(1,65):
    # [z^k] C(z/(1+z)) - C(z), using the negative binomial expansion
    lhs = sum(correction(j)*(-1)**(k-j)*comb(k-1,j-1) for j in range(1,k+1)) - correction(k)
    rhs = -F((-1)**k,k+1) - F((-1)**(k+1),2*k)
    assert lhs == rhs, k
print('Formal shift checked through degree 64.')
