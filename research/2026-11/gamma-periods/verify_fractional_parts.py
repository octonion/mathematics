"""Verify the paired Galois weight identity. This does not test period algebraicity."""
from fractions import Fraction
from math import gcd
count = 0
for n in range(3, 46):
    weights = [(a*a + 2*a) % 7 - 3 for a in range(1, n)]
    def hodge_sum(u):
        return sum(m*Fraction((u*a) % n, n) for a,m in enumerate(weights,1))
    for u in range(1,n):
        if gcd(u,n) == 1:
            assert hodge_sum(u) + hodge_sum(-u) == sum(weights)
            count += 1
print(f"Verified {count} paired Galois weight identities")
