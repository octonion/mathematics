"""Controlled comparison with true Stieltjes Padé for the same Lerch moments."""
from wilson_paired_probe import (F, D, moments, constants, approximant_from_polys,
                                 paired_metrics)
from functools import lru_cache
import argparse
import json


def bareiss_solve(matrix, rhs):
    n = len(rhs)
    mat = [list(row) + [b] for row, b in zip(matrix, rhs)]
    previous = 1
    for k in range(n - 1):
        pivot = mat[k][k]
        assert pivot != 0
        for i in range(k + 1, n):
            for j in range(k + 1, n + 1):
                numerator = pivot * mat[i][j] - mat[i][k] * mat[k][j]
                assert numerator % previous == 0
                mat[i][j] = numerator // previous
            mat[i][k] = 0
        previous = pivot
    answer = [F(0)] * n
    for i in range(n - 1, -1, -1):
        answer[i] = (mat[i][n] - sum((mat[i][j] * answer[j]
                                    for j in range(i + 1, n)), F(0))) / mat[i][i]
    return tuple(answer)


@lru_cache(None)
def stieltjes_pade(degree):
    mu = moments(2 * degree)
    mm = [int(4 * a) for a in mu]
    vv = bareiss_solve([[mm[i+j] for j in range(degree)] for i in range(degree)],
                      [-mm[i+degree] for i in range(degree)]) + (F(1),)
    den = tuple(reversed(vv))
    num = tuple(sum((den[j] * mu[k-j] for j in range(k + 1)), F(0))
                for k in range(degree))
    for k in range(degree, 2 * degree):
        assert sum((den[j] * mu[k-j] for j in range(min(k, degree) + 1)), F(0)) == 0
    return num, den


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ns", default="1,2,4,8,12,16")
    parser.add_argument("--precision", type=int, default=600)
    parser.add_argument("--exact", action="store_true")
    args = parser.parse_args()
    x, y = constants(args.precision)
    for n in map(int, args.ns.split(",")):
        num, den = stieltjes_pade(n)
        a = approximant_from_polys(n, F(1), num, den)
        b = approximant_from_polys(n, F(1, 2), num, den)
        data = paired_metrics(n, a, b, x, y, args.exact)
        data.update({"degree": n, "kind": "true_stieltjes_pade"})
        print(json.dumps(data, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
