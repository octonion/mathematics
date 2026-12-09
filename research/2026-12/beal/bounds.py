"""Emit i j k B floor(B**(1/j)) floor(B**(1/k)) for the nonempty boxes of section 2."""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import ceil, lcm
from sympy import integer_nthroot, primerange

labels = sorted([4, *map(int, primerange(3, 90))])
excluded = {(3, 4, 4), (3, 4, 5), (3, 4, 7), (3, 5, 5), (4, 4, 5)}
rows = boxes = pairs = largest = 0
for i, j, k in combinations_with_replacement(labels, 3):
    if i == k or (i, j) == (3, 3) or (i, j, k) in excluded:
        continue
    rows += 1
    d = 1 - Fraction(9, 7) * sum(Fraction(1, p) for p in (i, j, k))
    if 20 * d < Fraction(88, 25):
        ell = lcm(i, j, k)
        a, b = 9 * ell // j, 9 * ell // k
        degree = 7 * ell - 9 * sum(ell // p for p in (i, j, k))
        numerator = 3300 ** (7 * ell) * k**a * j**b
        bound = int(integer_nthroot(numerator // (j + k) ** (a + b), degree)[0])
    else:
        bound = 10 ** ceil(Fraction(88, 25) / d)
    largest = max(bound, largest)
    n, m = (int(integer_nthroot(bound, p)[0]) for p in (j, k))
    count = (n-1)*(m-1) if j != k else (n-1)*(n-2)//2
    if count:
        print(i, j, k, bound, n, m)
        boxes += 1
        pairs += count
assert (rows, boxes, pairs, largest) == (2548, 117, 1464290732, 87720072441037562369330182)
