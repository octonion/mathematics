#!/usr/bin/env python3
"""Exact checks for the translated Laguerre arithmetic research note.

Standard library only. Run with Python 3. These finite checks support the
displayed identities and examples; the general theorems are proved in the note.
No numerical transcendence claim is made.
"""
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, gcd, prod


def bareiss(matrix):
    a = [list(row) for row in matrix]
    n = len(a)
    if not n:
        return 1
    old, sign = 1, 1
    for k in range(n - 1):
        if not a[k][k]:
            r = next((r for r in range(k + 1, n) if a[r][k]), None)
            if r is None:
                return 0
            a[k], a[r] = a[r], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value = a[i][j] * pivot - a[i][k] * a[k][j]
                assert value % old == 0
                a[i][j] = value // old
            a[i][k] = 0
        old = pivot
    return sign * a[-1][-1]


def val(a, p):
    if isinstance(a, Fraction):
        return val(a.numerator, p) - val(a.denominator, p)
    if a == 0:
        return float('inf')
    a, v = abs(a), 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def moments(phases, weights, count):
    rows = []
    for a in phases:
        row = [1]
        for n in range(1, count):
            row.append(n * row[-1] + a**n)
        rows.append(row)
    return [sum(c * row[n] for c, row in zip(weights, rows))
            for n in range(count)]


def hankel(phases, weights, n):
    values = moments(phases, weights, 2 * n - 1)
    return bareiss([[values[i + j] for j in range(n)] for i in range(n)])


def delta(phases, weights, n):
    return Fraction(hankel(phases, weights, n),
                    prod(factorial(j)**2 for j in range(n)))


def tau(a, n):
    if n == 0:
        return Fraction(1)
    return sum((Fraction(comb(n - 1, k - 1) * (-a)**k, factorial(k))
                for k in range(1, n + 1)), Fraction(0))


def translated_block(a, n):
    values = [tau(a, j) for j in range(n)]
    return [[values[i - j] if i >= j else Fraction(0)
             for j in range(n)] for i in range(n)]


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def check_blocks():
    for n in range(1, 9):
        p = [[int(i == 0) if j == 0 else
              (comb(i - 1, j - 1) if i >= j else 0)
              for j in range(n)] for i in range(n)]
        pinv = [[p[i][j] * (-1)**(i - j) if i >= j else 0 for j in range(n)]
                for i in range(n)]
        for a in [-3, 1, 2, 3]:
            t = translated_block(a, n)
            e = [[Fraction((-a)**(i - j), factorial(i - j)) if i >= j else 0
                  for j in range(n)] for i in range(n)]
            assert t == matmul(matmul(p, e), pinv)
            assert matmul(t, translated_block(-a, n)) == [
                [int(i == j) for j in range(n)] for i in range(n)]
            assert matmul(t, translated_block(2, n)) == translated_block(a + 2, n)
    # Independent Gram/Hankel calculation in two bases.
    for n in range(1, 8):
        blocks = [translated_block(a, n) for a in [0, 3]]
        grams = [matmul(t, transpose(t)) for t in blocks]
        gram = [[sum(g[i][j] for g in grams) for j in range(n)] for i in range(n)]
        scale = factorial(n - 1)**2
        integral = [[int(x * scale) for x in row] for row in gram]
        assert all(x * scale == int(x * scale) for row in gram for x in row)
        assert Fraction(bareiss(integral), scale**n) == delta([0, 3], [1, 1], n)


def check_smith_minors():
    # Determinantal divisors give an independent exact Smith-invariant check.
    for n in range(2, 7):
        scale = factorial(n - 1)
        t = translated_block(1, n)
        integral = [[int(scale * x) for x in row] for row in t]
        divisors = [1]
        for k in range(1, n + 1):
            common = 0
            for rows in combinations(range(n), k):
                for cols in combinations(range(n), k):
                    common = gcd(common, bareiss(
                        [[integral[i][j] for j in cols] for i in rows]))
            divisors.append(common)
        for prime in [2, 3, 5]:
            exponents = [val(divisors[j + 1], prime) - val(divisors[j], prime)
                         - val(scale, prime) for j in range(n)]
            predicted = [val(factorial(j), prime) - val(factorial(n - 1 - j), prime)
                         for j in range(n)]
            assert exponents == predicted, (n, prime, exponents, predicted)


def check_good_primes_and_clusters():
    for phases, weights, prime in [
        ([0, 3], [1, 1], 2),
        ([0, 3], [2, 3], 5),
        ([0, 1, 2], [1, 2, 4], 3),
        ([0, 1, 2], [1, 2, 3], 5),
    ]:
        s = len(phases)
        for multiplier in [1, 2]:
            m = prime * multiplier
            h = hankel(phases, weights, s * m)
            expected = 2 * s * sum(val(factorial(k), prime) for k in range(m))
            assert val(h, prime) == expected
    for phases, prime in [([0, 3, 1, 4], 3), ([0, 5, 1, 6], 5)]:
        weights, clusters = [1] * len(phases), 2
        for multiplier in [1, 2]:
            m = prime * multiplier
            h = hankel(phases, weights, clusters * m)
            expected = 2 * clusters * sum(val(factorial(k), prime) for k in range(m))
            assert val(h, prime) == expected


def check_uniform_two_atom_formula():
    for a in [-3, 1, 3, 5]:
        for n in range(1, 33):
            assert val(delta([0, a], [1, 1], n), 2) == n - n * n // 2, (a, n)
    print('N\tv2(Delta_N), phases (0,3), weights (1,1)')
    for n in [1, 2, 3, 4, 8, 12, 16, 20, 32]:
        print(f'{n}\t{val(delta([0, 3], [1, 1], n), 2)}')


def main():
    check_blocks()
    check_smith_minors()
    check_good_primes_and_clusters()
    check_uniform_two_atom_formula()
    print('All exact translation, Smith-minor, good-prime, cluster, and valuation checks passed.')


if __name__ == '__main__':
    main()
