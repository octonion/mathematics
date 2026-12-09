#!/usr/bin/env python3
"""Exact K5 obstruction to squared-characteristic-polynomial interlacing.

Requires Python 3 and SymPy. This checks an obstruction to one proof method,
not a counterexample to Ramanujan signing existence.
"""

from collections import Counter
from itertools import combinations, product

import sympy as sp


t, theta, u = sp.symbols("t theta u")
edges = list(combinations(range(5), 2))


def signed_matrix(signs):
    matrix = sp.zeros(5)
    for (i, j), sign in zip(edges, signs):
        matrix[i, j] = matrix[j, i] = sign
    return matrix


# First enumerate one representative per switching class, with the four
# star edges at vertex 0 positive. Every orbit has 16 signings.
chords = [edge for edge in edges if edge[0] != 0]
histogram = Counter()
for choices in product((-1, 1), repeat=6):
    chord_signs = dict(zip(chords, choices))
    matrix = signed_matrix([chord_signs.get(edge, 1) for edge in edges])
    histogram[tuple((matrix * matrix).charpoly(t).all_coeffs())] += 1

expected_histogram = {
    sp.Poly((t - 16) * (t - 1) ** 4, t): 2,
    sp.Poly((t - 1) ** 3 * (t * t - 17 * t + 64), t): 20,
    sp.Poly((t - 9) * (t - 1) ** 2 * (t * t - 9 * t + 16), t): 30,
    sp.Poly(t * (t - 5) ** 4, t): 12,
}
assert {sp.Poly.from_list(coeffs, t): count
        for coeffs, count in histogram.items()} == expected_histogram

uniform = sum(sp.Rational(count, 64) * polynomial.as_expr()
              for polynomial, count in expected_histogram.items())
uniform = sp.expand(uniform)
assert uniform == t**5 - 20*t**4 + 130*t**3 - 340*t*t + 365*t - 88
assert sp.discriminant(uniform, t) == -1476403200000
assert sp.Poly(uniform, t).count_roots(-sp.oo, sp.oo) == 3
print("PASS: uniform switching-class histogram, polynomial, discriminant, Sturm count")

# Enumerate all signings for the product distribution E[s_e] = theta.
# The weight of a signing with k positive edges is
# ((1+theta)/2)^k ((1-theta)/2)^(10-k).
by_positive_count = {}
for signs in product((-1, 1), repeat=10):
    matrix = signed_matrix(signs)
    coefficients = tuple((matrix * matrix).charpoly(t).all_coeffs())
    by_positive_count.setdefault(coefficients, Counter())[sum(s == 1 for s in signs)] += 1

biased = 0
for coefficients, counts in by_positive_count.items():
    weight = sum(count * (1 + theta)**k * (1 - theta)**(10 - k)
                 for k, count in counts.items()) / 1024
    biased += weight * sp.Poly.from_list(coefficients, t).as_expr()
biased = sp.expand(biased)
expected_biased = (
    t**5 - 20*t**4 + (130 - 60*theta**4)*t**3
    + (-120*theta**6 + 360*theta**4 - 340)*t*t
    + (240*theta**6 - 540*theta**4 + 365)*t
    - 48*theta**10 + 120*theta**6 - 88
)
assert sp.expand(biased - expected_biased) == 0

H = (15047*u**9 + 18462*u**8 + 102*u**7 - 18323*u**6
     - 23223*u**5 - 14874*u**4 - 6814*u**3 - 2154*u*u - 534*u - 89)
expected_discriminant = (-16588800000 * (theta*theta - 1)**9
                         * (theta**4 + 3*theta*theta + 1) * H.subs(u, theta*theta))
assert sp.expand(sp.discriminant(biased, t) - expected_discriminant) == 0

# On 0 <= u <= 1, replace u^9,u^8,u^7 by u^6, and then replace
# the remaining positive 15288*u^6 by 15288*u^5. This proves H(u)<0.
upper = -7935*u**5 - 14874*u**4 - 6814*u**3 - 2154*u*u - 534*u - 89
assert sp.expand(upper - H) == sp.expand(
    15047*(u**6-u**9) + 18462*(u**6-u**8)
    + 102*(u**6-u**7) + 15288*(u**5-u**6))
for endpoint in (-1, 1):
    assert sp.expand(biased.subs(theta, endpoint) - (t-16)*(t-1)**4) == 0
print("PASS: every identical independent bias |theta|<1 has negative discriminant")
print("At theta=+/-1 the squared spectrum includes 16, exceeding R^2=12.")
