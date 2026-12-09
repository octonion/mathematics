#!/usr/bin/env python3
"""Exact certificates for ramanujan_signing_principle_progress.md.

Requires Python 3 and SymPy. No floating-point eigenvalue calculations are used.
These examples refute particular local selection invariants, not the general
Ramanujan-base signing conjecture.
"""

from itertools import product
import sympy as sp


def require(condition, message):
    if not bool(condition):
        raise AssertionError(message)


def adjacency(n, edges):
    normalized = {tuple(sorted(e)) for e in edges}
    require(len(normalized) == len(edges), "No repeated edge")
    require(all(0 <= a < b < n for a, b in normalized), "Simple edge set")
    matrix = sp.zeros(n)
    for a, b in edges:
        matrix[a, b] = matrix[b, a] = 1
    require(all(sum(matrix.row(i)) == 3 for i in range(n)), "Cubic graph")
    reached = {0}
    while True:
        expanded = reached | {j for i in reached for j in range(n) if matrix[i, j]}
        if expanded == reached:
            break
        reached = expanded
    require(len(reached) == n, "Connected graph")
    return matrix


def check_polynomial(matrix, expected, variable):
    actual = matrix.charpoly(variable).as_expr()
    require(sp.expand(actual - expected) == 0, "Characteristic polynomial")


def check_intervals(polynomial, variable, intervals):
    require(sp.degree(polynomial, variable) == len(intervals), "One interval per root")
    for left, right in intervals:
        require(sp.simplify(right - left).is_positive, "Nonempty root interval")
        endpoint_product = sp.simplify(polynomial.subs(variable, left)
                                       * polynomial.subs(variable, right))
        require(endpoint_product.is_negative, "Strict endpoint sign change")
    for (_, right), (left, _) in zip(intervals, intervals[1:]):
        require(sp.simplify(left - right).is_nonnegative, "Disjoint root intervals")


def check_positive_minors(matrix, expected):
    actual = [sp.factor(matrix[:k, :k].det()) for k in range(1, matrix.rows + 1)]
    require(actual == expected, "Exact leading principal minors")
    require(all(value > 0 for value in actual), "Positive definite by Sylvester")


def check_strict_extension_obstruction():
    edges = [(3, 7), (1, 7), (0, 5), (2, 3), (0, 6),
             (2, 6), (5, 8), (8, 9), (4, 5), (0, 2),
             (7, 9), (4, 9), (1, 4), (3, 6), (1, 8)]
    A = adjacency(10, edges)
    require(A[0, 2] * A[2, 6] * A[6, 0] == 1, "Nonbipartite triangle")
    x = sp.Symbol("x")
    R = 2 * sp.sqrt(2)
    g = x**3 + 2*x**2 - 3*x - 2
    expected_A = x**2 * (x-3) * (x+1) * (x+2) * (x*x-2*x-1) * g
    check_polynomial(A, expected_A, x)
    check_intervals(g, x, [(-R, -sp.Rational(14, 5)), (-1, 0), (1, 2)])
    require(sp.simplify(R - (1 + sp.sqrt(2))).is_positive,
            "Quadratic roots inside Ramanujan interval")

    vertices = list(range(1, 10))
    B = A.extract(vertices, vertices)
    B[vertices.index(3), vertices.index(6)] = -1
    B[vertices.index(6), vertices.index(3)] = -1
    expected_B = x*x*(x-1)*(x**6+x**5-11*x**4-9*x**3+26*x*x+10*x-8)
    check_polynomial(B, expected_B, x)
    P = 8*sp.eye(9) - B*B
    check_positive_minors(P, [5, 30, 139, 695, 3590, 19880, 74816, 35840, 14336])
    M = P.inv()
    BM = B*M
    expected = [(sp.Rational(13, 4), -7),
                (sp.Rational(43, 28), -sp.Rational(5, 7)),
                (sp.Rational(5, 4), 1),
                (sp.Rational(43, 28), -sp.Rational(5, 7))]
    costs = []
    for signs, certificate in zip(product([-1, 1], repeat=2), expected):
        b = sp.zeros(9, 1)
        b[vertices.index(2)] = 1
        b[vertices.index(5)], b[vertices.index(6)] = signs
        X = (b.T*M*b)[0]
        Y = (b.T*BM*b)[0]
        require((X, Y) == certificate, "Exact extension quadratic forms")
        require(X > 1, "Every simultaneous extension is excluded")
        costs.append((X + Y/R, X - Y/R))
    require(sp.simplify(1 - costs[0][0]).is_positive, "Upper endpoint separately feasible")
    require(sp.simplify(1 - costs[2][1]).is_positive, "Lower endpoint separately feasible")

    S = A.copy()
    S[1, 7] = S[7, 1] = -1
    check_positive_minors(8*sp.eye(10) - S*S,
                         [5, 25, 120, 431, 2040, 8136, 16884, 56700, 101696, 121856])
    print("PASS: strict Ramanujan base, strict good partial signing, incompatible endpoints")
    print("PASS: a different full signing of the same base is strictly good")


def check_single_edge_obstruction():
    edges = [(2, 11), (3, 6), (0, 10), (4, 8), (4, 10), (1, 10),
             (4, 5), (1, 6), (6, 9), (3, 5), (0, 11), (1, 7),
             (2, 8), (3, 7), (0, 9), (5, 8), (9, 11), (2, 7)]
    A = adjacency(12, edges)
    require(A[0, 9] * A[9, 11] * A[11, 0] == 1, "Nonbipartite triangle")
    x = sp.Symbol("x")
    f = x**5+x**4-8*x**3-4*x*x+15*x-1
    expected_A = (x-3)*(x-1)*(x+1)**3*(x*x-3)*f
    check_polynomial(A, expected_A, x)
    intervals = [(-sp.Rational(8, 3), -sp.Rational(5, 2)),
                 (-2, -sp.Rational(11, 6)),
                 (0, sp.Rational(1, 10)),
                 (sp.Rational(4, 3), sp.Rational(7, 5)),
                 (2, sp.Rational(13, 6))]
    check_intervals(f, x, intervals)
    require(all(endpoint*endpoint < 8 for interval in intervals for endpoint in interval),
            "All nontrivial quintic roots strictly within Ramanujan interval")
    T = A.copy()
    T[0, 9] = T[9, 0] = -1
    t = sp.Symbol("t")
    q = t**5-17*t**4+98*t**3-238*t*t+225*t-41
    check_polynomial(T, (x*x-1)*q.subs(t, x*x), x)
    require(q.subs(t, 8) == -161 and q.subs(t, 9) == 1660,
            "A root t in (8,9) produces both signed outliers")
    print("PASS: one edge flip of a Ramanujan base creates outliers at both endpoints")


if __name__ == "__main__":
    check_strict_extension_obstruction()
    check_single_edge_obstruction()
    print("All exact local-obstruction certificates passed. No general counterexample is claimed.")
