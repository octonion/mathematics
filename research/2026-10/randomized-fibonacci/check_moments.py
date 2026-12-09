"""Exact finite checks for the October moment recurrences and coupling."""
from fractions import Fraction
from math import comb, factorial


def advance(moments, n):
    a, b, c, d = moments
    return (a + (2*b + d)/(n-1), b + a + (b + c)/(n-1),
            c + 2*b + a, d + a)


def verify(last_n=10):
    # Include X_1 as an unused placeholder so both histories share indices.
    paths = [((1, 1), (1, 1), 0)]
    expected = (Fraction(1),)*4
    for n in range(2, last_n + 1):
        totals = [0]*4
        total_first = 0
        for f, x, exceptions in paths:
            last, prefix = f[-1], f[:-1]
            prefix_sum = sum(prefix)
            for j, value in enumerate((last**2, last*prefix_sum, prefix_sum**2,
                                       sum(t*t for t in prefix))):
                totals[j] += value
            total_first += last
            assert last <= x[-1] <= 2**exceptions * last

        assert tuple(Fraction(v, len(paths)) for v in totals) == expected
        if n >= 3:
            closed_mean = 2*sum(Fraction(comb(n-3, k), factorial(k+1))
                                for k in range(n-2))
            assert closed_mean == Fraction(total_first, len(paths))
        if n == last_n:
            break
        expected = advance(expected, n)
        next_paths = []
        for f, x, exceptions in paths:
            for i in range(n-1):
                # F samples one-based 1,...,n-1. Pair choice 1 with n for X.
                j = n-1 if i == 0 else i
                next_paths.append((f + (f[-1] + f[i],), x + (x[-1] + x[j],),
                                   exceptions + int(i == 0 and n > 2)))
        paths = next_paths
    print(f"Exact moments, mean and coupling through n={n} ({len(paths)} final histories)")


if __name__ == "__main__":
    verify()
