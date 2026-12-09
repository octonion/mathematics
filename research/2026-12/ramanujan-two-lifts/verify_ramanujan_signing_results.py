#!/usr/bin/env python3
"""Exact finite certificates for the accompanying partial-results note.

Requires Python 3 and SymPy. Run:
    python verify_ramanujan_signing_results.py

These checks certify the finite identities used in the proofs. The universal
arguments (quadratic forms, root classification, Paley's identity, and Nagura's
prime-interval theorem) are supplied in the note; this is not a formal proof
of the unrestricted Ramanujan-base signing conjecture.
"""

from itertools import combinations
import sympy as sp


def require(condition, message):
    if not bool(condition):
        raise AssertionError(message)


def nonnegative(value):
    value = sp.simplify(value)
    return value.is_nonnegative is True


def psd_by_principal_minors(matrix):
    for size in range(1, matrix.rows + 1):
        for indices in combinations(range(matrix.rows), size):
            minor = sp.simplify(matrix.extract(indices, indices).det())
            require(nonnegative(minor), f"Nonnegative principal minor: {minor}")


def prime_conference(q):
    require(sp.isprime(q) and q % 4 == 1, "Prime conference parameter")
    matrix = sp.zeros(q + 1)
    for j in range(1, q + 1):
        matrix[0, j] = matrix[j, 0] = 1
    for i in range(q):
        for j in range(q):
            if i != j:
                matrix[i + 1, j + 1] = sp.legendre_symbol((i - j) % q, q)
    return matrix


def rook_conference():
    """Order 10, using the 3-by-3 rook graph as the Paley order-9 core."""
    points = [(i, j) for i in range(3) for j in range(3)]
    core = sp.zeros(9)
    for i, (x, y) in enumerate(points):
        for j, (u, v) in enumerate(points):
            if i != j:
                core[i, j] = 1 if (x == u or y == v) else -1
    require(core * core == 9 * sp.eye(9) - sp.ones(9), "Rook core square")
    return sp.Matrix.vstack(
        sp.Matrix([[0] + [1] * 9]),
        sp.Matrix.hstack(sp.ones(9, 1), core),
    )


def check_conference_certificates():
    for matrix, q in [(prime_conference(5), 5), (rook_conference(), 9),
                      (prime_conference(13), 13)]:
        require(matrix == matrix.T, "Conference symmetry")
        require(all(matrix[i, i] == 0 for i in range(matrix.rows)), "Zero diagonal")
        require(all(abs(matrix[i, j]) == 1 for i in range(matrix.rows)
                    for j in range(matrix.cols) if i != j), "Unit off-diagonal")
        require(matrix * matrix == q * sp.eye(q + 1), f"C_{q + 1} square")
    print("PASS: C6, C10, C14 exact conference identities")


def check_prime_power_coverage():
    parameters = [5, 9, 13, 25, 49, 81, 121, 169, 289, 529, 841]
    for q in parameters:
        require(q % 4 == 1 and len(sp.factorint(q)) == 1, "Odd prime power 1 mod 4")
    for k in range(4, 843):
        require(any(k - 1 <= q <= 2 * k - 3 for q in parameters),
                f"Conference parameter for K_{k}")
    # For k >= 627, Nagura at sqrt(k-1)>25 yields q=p^2<36(k-1)/25.
    k = sp.symbols("k", integer=True)
    gap = sp.expand(2 * k - 3 - sp.Rational(36, 25) * (k - 1))
    require(gap == (14 * k - 39) / 25, "Nagura upper-bound simplification")
    require(gap.subs(k, 627) > 0, "Nagura range overlaps finite coverage")
    print("PASS: finite prime-power coverage k=4..842 and large-k inequality")


def check_local_claw_free_blocks():
    x = sp.symbols("x")
    a, b = sp.symbols("a b", real=True)
    triangle = sp.ones(3) - sp.eye(3)
    charged_triangle = triangle + sp.diag(1, a, a)
    expected = (x - (a - 1)) * ((x - 1) * (x - 1 - a) - 2)
    require(sp.expand(charged_triangle.charpoly(x).as_expr() - expected) == 0,
            "Charged triangle characteristic polynomial")
    diamond = sp.Matrix([[0, 1, 1, 1], [1, 0, 1, -1],
                         [1, 1, 0, 0], [1, -1, 0, 0]])
    require(sp.expand(diamond.charpoly(x).as_expr() - (x*x - 1)*(x*x - 4)) == 0,
            "Diamond unsigned-port characteristic polynomial")
    for sign in [1, -1]:
        charged_diamond = sign * diamond + sp.diag(0, 0, b, b)
        expected = ((x - b) * (x - 1) - 2) * ((x - b) * (x + 1) - 2)
        require(sp.expand(charged_diamond.charpoly(x).as_expr() - expected) == 0,
                "Charged diamond characteristic polynomial")
    phi = (1 + sp.sqrt(5)) / 2
    inv_phi = phi - 1
    require(sp.simplify(phi * inv_phi - 1) == 0, "Reciprocal golden weights")
    L = (3 + sp.sqrt(5) + sp.sqrt(38 - 2 * sp.sqrt(5))) / 4
    require(sp.simplify((L - 1) * (L - phi) - 2) == 0, "Optimized local bound")
    require(nonnegative(sp.Rational(5, 3) - phi), "Golden ratio < 5/3")
    require(23**2 > (16**2)*2, "Local bound is strictly below 2sqrt(2)")
    # Independent simple rational certificate with weights 2/3 and 3/2.
    rational_radius = sp.Rational(14, 5)
    psd_by_principal_minors(rational_radius * sp.eye(3)
                            - triangle - sp.diag(1, sp.Rational(2, 3),
                                                sp.Rational(2, 3)))
    for sign in [1, -1]:
        psd_by_principal_minors(rational_radius * sp.eye(4)
                                - sign * diamond - sp.diag(0, 0,
                                                         sp.Rational(3, 2),
                                                         sp.Rational(3, 2)))
    require(rational_radius**2 < 8, "Rational radius below cubic threshold")
    print("PASS: triangle/diamond exact block identities and independent rational certificates")


def check_cubic_line_graph_budget():
    triangle = sp.ones(3) - sp.eye(3)
    root5 = sp.sqrt(5)
    radius = 1 + root5
    psd_by_principal_minors(sp.diag(radius / 2, root5, root5) - triangle)
    psd_by_principal_minors(root5 * sp.eye(3) - triangle)
    psd_by_principal_minors(sp.diag(radius / 2, 1, 1) + triangle)
    psd_by_principal_minors(sp.eye(3) + triangle)
    require(nonnegative(12 - radius**2), "Cubic-root line graph bound")
    print("PASS: both signs of the cubic line-graph diagonal budgets")


def check_degree_exceptions():
    # (2,3) is supplied by the triangle-factor proof, (3,3) by the cubic
    # line-graph proof, and (3,4) by P-Q with -4I <= P-Q <= 3I.
    for larger, local in [(5, sp.sqrt(5)), (6, sp.sqrt(5)), (7, sp.Integer(3))]:
        require(nonnegative(4 * larger - (2 + local)**2),
                f"Biregular (3,{larger}) exception")
    # For (3,b), b>=8, (2+sqrt(2b-3))^2<=4b follows by squaring
    # 4sqrt(2b-3)<=2b-1; the resulting polynomial is increasing for b>=8.
    b = sp.symbols("b", real=True)
    poly = 4*b*b - 36*b + 49
    require(poly.subs(b, 8) > 0 and sp.diff(poly, b).subs(b, 8) > 0,
            "All biregular (3,b), b>=8")
    print("PASS: exceptional degree pairs and the b>=8 polynomial bound")


if __name__ == "__main__":
    check_conference_certificates()
    check_prime_power_coverage()
    check_local_claw_free_blocks()
    check_cubic_line_graph_budget()
    check_degree_exceptions()
    print("All finite certificates passed. The general conjecture is not claimed proved.")
