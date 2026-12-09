"""Exact image and kernel counts for the cube graph-state example."""
from itertools import product
from math import gcd
for d in range(2, 13):
    # The bipartite cube has biadjacency J-I.
    images = {tuple((sum(x) - y) % d for y in x) for x in product(range(d), repeat=4)}
    assert len(images) * gcd(3, d) == d ** 4
print("Exact cube Schmidt ranks agree in all 11 cyclic dimensions")
