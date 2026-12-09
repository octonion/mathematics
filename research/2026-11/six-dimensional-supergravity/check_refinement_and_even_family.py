#!/usr/bin/env python3
"""Exact arithmetic checks for the anomaly-refinement audit and an even E8 family.

This file uses only Python's standard library.  Run it with Python 3.10+:

    python check_refinement_and_even_family.py

The executable checks establish arithmetic identities, lattice membership,
parity, and a failure of a proposed quadratic function to descend to a quotient.
They DO NOT establish the existence of a quantum-gravity completion, a full BPS
cone, or a globally consistent spectrum of string defects.  The statements about
bordism and the Monnier--Moore theorem below are mathematical/physical arguments
to be reviewed; the executable arithmetic does not prove those statements.

PRIMARY SOURCES
==============
[A] Y. Hamada and G. J. Loges, arXiv:2507.20949v1, especially section 3.1,
    equations (3.16) and (3.22):
    https://arxiv.org/html/2507.20949v1
    https://arxiv.org/pdf/2507.20949
[B] S. Monnier and G. W. Moore, arXiv:1808.01334, Proposition 7.1,
    sections 2 and 3.2, and Appendix E:
    https://arxiv.org/pdf/1808.01334
[C] I. Basile and G. Leone, arXiv:2310.20480v2, section 2.1 and its
    discussion of the choice of quadratic refinement:
    https://arxiv.org/html/2310.20480v2
[D] M. Dierigl and M. Tartaglia, arXiv:2504.02934v1, especially Appendix A:
    https://arxiv.org/html/2504.02934v1
[E] V. Kumar, D. R. Morrison, and W. Taylor, arXiv:1008.1062, section 4.2,
    for earlier infinite anomaly-consistent families (so infinitude is NOT a
    new claim of this computation):
    https://arxiv.org/pdf/1008.1062

1. PRINTED EQUATION (3.22)
=========================
The first displayed expression and its printed simplification in [A] are

  A_first = [12 k^2 + k(p^2-2)(10+2t)]/(2p),
  A_last  = k(6k-5-t)/p,                         modulo 1.

Since the numerator of A_first is even, its actual reduction modulo 1 is

  A_first = k(6k-10-2t)/p                    modulo 1.

The omitted term is k*p*(5+t), an integer.  For (p,k,t)=(3,1,0), A_first has
residue 2/3 whereas A_last has residue 1/3.  This is a check of the printed
algebra, not by itself a physical anomaly computation.  A corrected derivation
must also specify its lattice, quadratic refinement, and admissible backgrounds.

2. QUADRATIC-REFINEMENT DESCENT
==============================
For an integral lattice L and integer p>0, consider the candidate function

  q_w([x]) = [x.x + (p^2-2) w.x]/(2p)       modulo 1,  x in L/pL.

Replacing x by x+p*y changes its value by

  x.y + [p*y.y + (p^2-2)*w.y]/2.

This is integral for every x,y if w is characteristic, i.e.
  w.y = y.y (mod 2).
Indeed, if p is even both terms in the square brackets are even; if p is odd
their sum is congruent to y.y+w.y=0 modulo 2.  Thus characteristic w is a
sufficient lattice-invariant condition for descent.  For odd p it is also
necessary for this particular formula: set x=0 and impose descent for every y.

On the even hyperbolic plane U with e^2=f^2=0 and e.f=1, s=e is not
characteristic because s.f=1 whereas f^2=0.  For odd p,

  q_s(p*f)-q_s(0) = (p^2-2)/2 = 1/2       modulo 1,

although p*f and 0 represent the same quotient class.  Hence this proposed
function is not even well-defined on U/pU.  In diagonal real coordinates,
e=(1,1), f=(1/2,-1/2), the familiar b0=2e+2f is (3,1), while the componentwise
choice s=(1,1) is e.  An integral even lattice cannot be replaced by the odd
integer-coordinate lattice in that real diagonalization.

The odd-lattice component formula in [A] uses s=b0-2*e_time, yielding
  s.b = b0.b - 2*b_time.
Its dependence on b_time is therefore additional refinement/background data,
not an invariant consequence of the Gram matrix alone.  This audit does NOT
claim that substituting w=b0 is a complete physical repair.  Gravitational
shifts, differential cocycles, background admissibility, chirality conventions,
and string-defect inflow must be handled as in [B--D].

3. AN EVEN, UNBOUNDED BULK-ANOMALY FAMILY
======================================
For every integer k>=0, let

  L_k = U direct_sum (-E8)^k,        T=8k+1,
  u=(1,1,1,1,0,0,0,0),
  v=(2,1,1,1,2,1,0,0).

The displayed u,v belong to the integer, even-coordinate-sum sublattice of E8.
Their positive Euclidean products are u^2=4, v^2=12, u.v=5.  Let u_i,v_i
denote their copies in the ith negative E8 summand and define

  b0 = 2e + 2(k+1)f + 2 sum_i u_i,
  b_i = v_i,                       i=1,...,k,
  J = e + (6k+1)f - sum_i v_i,
  H = f.

The lattice is even unimodular of signature (1,8k+1): U is even unimodular
of signature (1,1), and each E8 factor is positive definite, even unimodular
before its sign is reversed.  For transparency, the program constructs an E8
root basis, checks that its Gram matrix is integral with even diagonal, has
determinant one, and is positive definite by Sylvester's criterion.  It also
expresses u and v as integral combinations of that basis.

Direct calculation, valid for EVERY k rather than only tested samples, gives

  b0^2 = 8(k+1)-16k = 8-8k = 9-T,
  b_i^2 = -12,
  b0.b_i = -10,
  b_i.b_j = 0                     (i != j),
  J^2 = 2(6k+1)-12k = 2,
  J.b_i = 12,
  J.b0 = 2(k+1)+2(6k+1)+10k = 24k+4,
  H^2=0, b0.H=2, H.b_i=0, J.H=1.

b0 is characteristic: L_k is even and b0 is twice a lattice vector, so
b0.x=0=x^2 modulo 2 for all x in L_k.  Moreover b0/2 is primitive because
its coefficient of e in the displayed integral direct-sum basis is one.
The k gauge coefficients b_i are integral.  For gauge algebra e8^k with no
charged hypermultiplets, the E8 local gauge/mixed anomaly equations are exactly
the products above.  Setting V=248k and H0=244+16k gives

  H0 - V + 29T = 244+16k-248k+29(8k+1) = 273.

J is timelike and has positive gauge kinetic pairings.  Choosing its timelike
cone as future fixes the orientation; all the stated positivity checks then
hold.  H is a null lattice vector with H-string numerical invariants, but no
claim is made that a physical BPS string of charge H exists.

MONNIER--MOORE APPLICABILITY AND LIMITS
=====================================
In [B], Proposition 7.1 supplies a Green--Schwarz anomaly cancellation theorem
under its hypotheses: factorization, a unimodular string-charge lattice, a
characteristic gravitational coefficient a, integral half-gauge-class
(1/2)*mathfrak_b, and vanishing Omega_7^Spin(BG).  Our convention is a=-b0.
For simply connected E8^k, (1/2)*mathfrak_b=-sum_i b_i*c2_i in the standard
normalization, so integrality requires b_i in L_k, not that every b_i be even.

The relevant bordism vanishing for products E8^k can be argued with the
Atiyah--Hirzebruch spectral sequence.  In the required low degrees BE8 has the
Postnikov type K(Z,4).  No cross-factor classes occur below degree 8.  The only
potential total-degree-7 term is H_6(BE8^k;Z/2)=(Z/2)^k in bidegree (6,1).
The spin d2 to bidegree (4,2) is dual to Sq^2 and is nonzero on each degree-4
generator, hence is an isomorphism between these k-dimensional groups.  It
kills the potential term, giving Omega_7^Spin(BE8^k)=0.  This paragraph extends
the single-factor calculation discussed in [B], Appendix E; it is NOT proved
by running this program.

[B] explicitly discusses string defects and assumes the needed inflow
cancellation for their worldsheet theories when applying its full result.
Therefore this family exhibits compatible BULK anomaly and quantization data
with an available Green--Schwarz construction under that framework.  It does
not furnish physical defect theories, a BPS cone, a UV completion, or a
counterexample to finiteness theorems using additional string/cone assumptions.
Likewise it does not prove that every choice of refinement in [A] works.
"""

from __future__ import annotations

from fractions import Fraction as F
import json


def residue(x: F) -> F:
    """Return the unique rational representative in [0,1)."""
    return x % 1


def euclidean(x: tuple[F, ...], y: tuple[F, ...]) -> F:
    assert len(x) == len(y)
    return sum((a * b for a, b in zip(x, y)), F(0))


def lorentz(x: tuple[F, ...], y: tuple[F, ...]) -> F:
    """U plus negative Euclidean E8 blocks, in order (e,f,blocks)."""
    assert len(x) == len(y)
    return x[0] * y[1] + x[1] * y[0] - euclidean(x[2:], y[2:])


def determinant(matrix: list[list[F]]) -> F:
    """Exact Gaussian elimination; no floating-point arithmetic."""
    n = len(matrix)
    assert all(len(row) == n for row in matrix)
    a = [[F(value) for value in row] for row in matrix]
    answer = F(1)
    for col in range(n):
        pivot = next((i for i in range(col, n) if a[i][col]), None)
        if pivot is None:
            return F(0)
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            answer = -answer
        pivot_value = a[col][col]
        answer *= pivot_value
        for i in range(col + 1, n):
            multiplier = a[i][col] / pivot_value
            for j in range(col + 1, n):
                a[i][j] -= multiplier * a[col][j]
            a[i][col] = F(0)
    return answer


def solve(matrix: list[list[F]], rhs: tuple[F, ...]) -> tuple[F, ...]:
    """Solve a nonsingular square system over the rationals."""
    n = len(matrix)
    a = [[F(value) for value in row] + [F(value)]
         for row, value in zip(matrix, rhs)]
    assert len(rhs) == n and all(len(row) == n + 1 for row in a)
    for col in range(n):
        pivot = next(i for i in range(col, n) if a[i][col])
        a[col], a[pivot] = a[pivot], a[col]
        pivot_value = a[col][col]
        a[col] = [value / pivot_value for value in a[col]]
        for i in range(n):
            if i != col:
                multiplier = a[i][col]
                a[i] = [left - multiplier * right
                        for left, right in zip(a[i], a[col])]
    return tuple(row[-1] for row in a)


def integral(x: F) -> bool:
    return F(x).denominator == 1


def in_e8(x: tuple[F, ...]) -> bool:
    """Standard E8 model: integer or half-integer coordinates, even sum."""
    if len(x) != 8:
        return False
    same_integer_parity = (all(integral(t) for t in x) or
                           all(integral(t - F(1, 2)) for t in x))
    return same_integer_parity and sum(x, F(0)) % 2 == 0


E8_BASIS = (
    (F(1, 2), F(-1, 2), F(-1, 2), F(-1, 2),
     F(-1, 2), F(-1, 2), F(-1, 2), F(1, 2)),
    tuple(map(F, (1, 1, 0, 0, 0, 0, 0, 0))),
    tuple(map(F, (-1, 1, 0, 0, 0, 0, 0, 0))),
    tuple(map(F, (0, -1, 1, 0, 0, 0, 0, 0))),
    tuple(map(F, (0, 0, -1, 1, 0, 0, 0, 0))),
    tuple(map(F, (0, 0, 0, -1, 1, 0, 0, 0))),
    tuple(map(F, (0, 0, 0, 0, -1, 1, 0, 0))),
    tuple(map(F, (0, 0, 0, 0, 0, -1, 1, 0))),
)
U_VEC = tuple(map(F, (1, 1, 1, 1, 0, 0, 0, 0)))
V_VEC = tuple(map(F, (2, 1, 1, 1, 2, 1, 0, 0)))


def check_e8_lattice() -> dict:
    gram = [[euclidean(x, y) for y in E8_BASIS] for x in E8_BASIS]
    assert all(in_e8(root) for root in E8_BASIS)
    assert all(integral(entry) for row in gram for entry in row)
    assert all(gram[i][i] % 2 == 0 for i in range(8))
    minors = [determinant([row[:n] for row in gram[:n]]) for n in range(1, 9)]
    assert all(value > 0 for value in minors)
    assert determinant(gram) == 1
    assert in_e8(U_VEC) and in_e8(V_VEC)
    assert all(integral(t) for t in U_VEC + V_VEC)
    assert sum(U_VEC) % 2 == sum(V_VEC) % 2 == 0
    assert euclidean(U_VEC, U_VEC) == 4
    assert euclidean(V_VEC, V_VEC) == 12
    assert euclidean(U_VEC, V_VEC) == 5
    basis_columns = [[E8_BASIS[j][i] for j in range(8)] for i in range(8)]
    coordinates = [solve(basis_columns, vector) for vector in (U_VEC, V_VEC)]
    assert all(integral(entry) for row in coordinates for entry in row)
    return {
        "gram_determinant": 1,
        "positive_leading_principal_minors": list(map(str, minors)),
        "u_squared_v_squared_u_dot_v": [4, 12, 5],
        "u_and_v_root_basis_coordinates": [[int(x) for x in row] for row in coordinates],
    }


def check_printed_equation() -> dict:
    p, k, t = 3, 1, 0
    first = F(12 * k * k + k * (p * p - 2) * (10 + 2 * t), 2 * p)
    actual_reduction = F(k * (6 * k - 10 - 2 * t), p)
    printed_last = F(k * (6 * k - 5 - t), p)
    assert residue(first) == residue(actual_reduction) == F(2, 3)
    assert residue(printed_last) == F(1, 3)
    for p in (2, 3, 5, 7, 11):
        for k in (-2, -1, 0, 1, 2, 3):
            for t in (-3, 0, 4):
                first = F(12 * k * k + k * (p * p - 2) * (10 + 2 * t), 2 * p)
                actual_reduction = F(k * (6 * k - 10 - 2 * t), p)
                assert first - actual_reduction == k * p * (5 + t)
    return {"p_k_t": [3, 1, 0], "first_residue": "2/3", "printed_last_residue": "1/3"}


def q_candidate(x: tuple[F, ...], w: tuple[F, ...], p: int) -> F:
    assert p > 0
    return residue((lorentz(x, x) + (p * p - 2) * lorentz(w, x)) / (2 * p))


def check_descent() -> dict:
    e, f, zero = (F(1), F(0)), (F(0), F(1)), (F(0), F(0))
    b0 = (F(2), F(2))
    assert lorentz(e, f) == 1 and lorentz(f, f) == 0
    failures = []
    for p in (3, 5, 7, 11):
        pf = tuple(p * x for x in f)
        assert q_candidate(zero, e, p) == 0
        assert q_candidate(pf, e, p) == F(1, 2)
        failures.append({"p": p, "q_zero": "0", "q_p_times_f": "1/2"})
    # Sample checks of the general characteristic proof in the module docstring.
    for p in (2, 3, 4, 5, 7):
        for xa, xb, ya, yb in ((0, 0, 0, 1), (1, 2, -3, 4), (-2, 3, 2, -1)):
            x, y = (F(xa), F(xb)), (F(ya), F(yb))
            shifted = tuple(a + p * b for a, b in zip(x, y))
            assert q_candidate(x, b0, p) == q_candidate(shifted, b0, p)
    return {"noncharacteristic_s_equals_e_failures": failures,
            "characteristic_b0_equals_2e_plus_2f_sample_descent": True}


def check_small_lattice_examples() -> dict:
    def odd_dot(x: tuple[int, int], y: tuple[int, int]) -> int:
        return x[0] * y[0] - x[1] * y[1]

    b0, b, j, s = (3, 1), (-1, -2), (3, 2), (1, 1)
    assert (odd_dot(b0, b0), odd_dot(b, b), odd_dot(b0, b)) == (8, -3, -1)
    assert (odd_dot(j, j), odd_dot(j, b), odd_dot(j, b0)) == (5, 1, 7)
    assert odd_dot(s, b) == odd_dot(b0, b) - 2 * b[0] == 1
    # The even U example b=e-6f maps to (-2,4) in real diagonal coordinates.
    b0_even, b_even, j_even = (F(2), F(2)), (F(1), F(-6)), (F(1), F(7))
    assert (lorentz(b0_even, b0_even), lorentz(b_even, b_even), lorentz(b0_even, b_even)) == (8, -12, -10)
    assert lorentz(j_even, j_even) == 14 and lorentz(j_even, b_even) == 1
    return {"odd_F3_numerical_data": {"b_squared": -3, "b0_dot_b": -1, "J_dot_b": 1},
            "even_U_F12_numerical_data": {"b_squared": -12, "b0_dot_b": -10, "J_dot_b": 1}}


def family(k: int) -> tuple[tuple[F, ...], list[tuple[F, ...]], tuple[F, ...], tuple[F, ...]]:
    assert k >= 0
    b0 = (F(2), F(2 * (k + 1))) + tuple(2 * x for _ in range(k) for x in U_VEC)
    j = (F(1), F(6 * k + 1)) + tuple(-x for _ in range(k) for x in V_VEC)
    h = (F(0), F(1)) + (F(0),) * (8 * k)
    bs = []
    for i in range(k):
        vector = [F(0)] * (8 * k + 2)
        vector[2 + 8 * i:2 + 8 * (i + 1)] = V_VEC
        bs.append(tuple(vector))
    return b0, bs, j, h


def check_family(k: int) -> dict:
    b0, bs, j, h = family(k)
    t, v_count, h0 = 8 * k + 1, 248 * k, 244 + 16 * k
    assert lorentz(b0, b0) == 9 - t
    assert lorentz(j, j) == 2
    assert lorentz(j, b0) == 24 * k + 4
    assert lorentz(h, h) == 0 and lorentz(b0, h) == 2 and lorentz(j, h) == 1
    assert h0 - v_count + 29 * t == 273
    assert h0 >= 0
    half_b0 = tuple(x / 2 for x in b0)
    assert half_b0[0] == 1  # Primitive integral U coordinate.
    assert all(integral(x) for x in half_b0[:2])
    assert all(in_e8(half_b0[2 + 8 * i:2 + 8 * (i + 1)]) for i in range(k))
    assert all(in_e8(j[2 + 8 * i:2 + 8 * (i + 1)]) for i in range(k))
    for i, bi in enumerate(bs):
        assert lorentz(bi, bi) == -12
        assert lorentz(b0, bi) == -10
        assert lorentz(j, bi) == 12
        assert lorentz(h, bi) == 0
        for bj in bs[:i]:
            assert lorentz(bi, bj) == 0
    # Characteristic parity on an integral basis implies parity on all of L_k.
    basis = []
    for component in (0, 1):
        vector = [F(0)] * len(b0)
        vector[component] = F(1)
        basis.append(tuple(vector))
    for i in range(k):
        for root in E8_BASIS:
            vector = [F(0)] * len(b0)
            vector[2 + 8 * i:2 + 8 * (i + 1)] = root
            basis.append(tuple(vector))
    for root in basis:
        assert (lorentz(b0, root) - lorentz(root, root)) % 2 == 0
    return {"k": k, "T": t, "H0": h0, "V": v_count,
            "b0_squared": int(lorentz(b0, b0)),
            "J_squared": 2, "J_dot_b0": 24 * k + 4,
            "all_J_dot_bi": 12 if k else "vacuous",
            "H_squared": 0, "b0_dot_H": 2, "all_H_dot_bi": 0}


def main() -> None:
    result = {
        "status": "all exact arithmetic checks passed",
        "scope": "bulk anomaly and lattice arithmetic; no BPS cone or quantum-gravity completion claimed",
        "printed_equation_3_22": check_printed_equation(),
        "quadratic_descent": check_descent(),
        "small_lattice_examples": check_small_lattice_examples(),
        "E8_lattice": check_e8_lattice(),
        "family_samples": [check_family(k) for k in (0, 1, 2, 3, 5, 12, 24, 25)],
        "all_k_statement": "proved by the displayed polynomial identities in the module docstring; samples are supplemental",
        "bordism_and_defects": "AHSS argument and Monnier--Moore applicability are explained in the docstring, not certified by this program",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
