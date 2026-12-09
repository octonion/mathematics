#!/usr/bin/env python3
"""Exact finite checks for padic_lw_exact_radius.tex (standard library only).

These computations verify identities and examples; they do not prove
p-adic Lindemann-Weierstrass or extrapolate denominator asymptotics.
"""
from fractions import Fraction
from math import factorial, gcd, lcm, log, prod


def bareiss(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    old_pivot, sign = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot_row = next((j for j in range(k + 1, n) if a[j][k]), None)
            if pivot_row is None:
                return 0
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                assert numerator % old_pivot == 0
                a[i][j] = numerator // old_pivot
            a[i][k] = 0
        old_pivot = pivot
    return sign * a[-1][-1]


def translated_moments(alpha, count):
    values = [1]
    for n in range(1, count):
        values.append(n * values[-1] + alpha**n)
    return values


def mixture(alpha, coefficients, count):
    rows = [translated_moments(a, count) for a in alpha]
    return [sum(c * row[n] for c, row in zip(coefficients, rows))
            for n in range(count)]


def universal_content_divisor(n, s):
    return prod(factorial(j // s)**2 for j in range(n))


def prime_factors(a):
    a = abs(a)
    factors = []
    q = 2
    while q * q <= a:
        if a % q == 0:
            factors.append(q)
            while a % q == 0:
                a //= q
        q += 1
    if a > 1:
        factors.append(a)
    return factors


def check_denominators(a, n):
    partial, common = Fraction(0), 1
    for k in range(n + 1):
        partial -= Fraction(a**k, factorial(k))
        common = lcm(common, partial.denominator)
    expected = factorial(n)
    for q in prime_factors(a):
        while expected % q == 0:
            expected //= q
    assert common == expected


def main():
    moments = mixture([0, 3], [1, 1], 5)
    assert moments == [2, 5, 19, 84, 417]
    assert bareiss([[moments[i+j] for j in range(3)] for i in range(3)]) == 410
    for a in [-4, -1, 1, 3, 6, 10]:
        check_denominators(a, 40)
    # Exact recurrence/direct-sum agreement and certified divisor checks.
    for alpha, coefficients in [([0, 3], [1, 1]), ([-2, 1, 4], [2, -3, 5])]:
        moments = mixture(alpha, coefficients, 23)
        for n, value in enumerate(moments):
            direct = sum(c * sum(a**k * (factorial(n)//factorial(k))
                                 for k in range(n+1))
                         for a, c in zip(alpha, coefficients))
            assert value == direct
        for n in range(1, 12):
            h = bareiss([[moments[i+j] for j in range(n)] for i in range(n)])
            assert h % universal_content_divisor(n, len(alpha)) == 0
    print("Exact recurrence, example, divisor, and denominator checks passed.")
    print("N\tlog_denominator\tlog_abs_normalized_determinant")
    for n in [3, 8, 16, 32, 40]:
        moments = mixture([0, 3], [1, 1], 2*n-1)
        h = bareiss([[moments[i+j] for j in range(n)] for i in range(n)])
        delta = Fraction(h, prod(factorial(j)**2 for j in range(n)))
        logden = log(delta.denominator)
        print(f"{n}\t{logden:.3f}\t{log(abs(delta.numerator))-logden:.3f}")


if __name__ == "__main__":
    main()
