#!/usr/bin/env python3
"""
Standalone Exact-Rational Conic Farkas & PSD Checker (`check_dual.py`).

Pure Python 3 standard library ONLY (`fractions`, `itertools`, `operator`, `re`, `sys`).
Reads the exact-rational RAMSEY_DUAL_V1 format produced by
python3 verify_all.py --export-transcripts <dir>.

Mathematical soundness (zero floating-point arithmetic, mu == 0 strictly):
  1. Every symmetric dual block Z_b = Z_int / D_b (D_b > 0) is certified Z_b >= 0 via either:
     - Exact integer Cholesky + diagonal dominance (bits >= 0): for L_int lower-triangular,
       R = (2^(2*bits)) * Z_int - D_b * (L_int @ L_int^T) satisfies R_ii >= sum_{j!=i} |R_ij|.
     - Exact rational LDL^T fallback (bits == -1): D_k >= 0 and Z_int / D_b = L diag(D) L^T.
  2. With y_le >= 0 and Z_b >= 0, every feasible x in [lb, ub] satisfying A_eq x = b_eq,
     A_le x <= b_le, and F_{b,0} + sum_j x_j F_{b,j} >= 0 obeys a^T x >= rhs, where
         a   = A_eq^T y_eq - A_le^T y_le + sdp_sum,
         rhs = y_eq^T b_eq - y_le^T b_le - f0.
  3. On [lb, ub], a^T x <= U(a) := sum_{a_j > 0} a_j ub_j + sum_{a_j < 0} a_j lb_j.
     Hence Delta := rhs - U(a) > 0 unconditionally proves primal infeasibility.

Usage:
    python3 check_dual.py <ramsey_dual_v1.txt>
"""
from fractions import Fraction
from itertools import islice
from operator import mul
import re
import sys

if not __debug__:  # pragma: no cover
    raise SystemExit("check_dual.py refuses to run under -O / PYTHONOPTIMIZE: its checks are assert statements.")

_RE_INT = re.compile(r"0|-?[1-9][0-9]*")
_RE_NAT = re.compile(r"0|[1-9][0-9]*")


def _parse_int(tok: str) -> int:
    assert _RE_INT.fullmatch(tok) is not None, f"Non-canonical integer token: {tok!r}"
    return int(tok)


def _parse_nat(tok: str) -> int:
    assert _RE_NAT.fullmatch(tok) is not None, f"Non-canonical natural token: {tok!r}"
    return int(tok)


def _check_block_dd(dim: int, D: int, bits: int, z_upper: list, l_lower: list, name: str) -> None:
    shift2 = 2 * bits
    L, pos = [], 0
    for i in range(dim):
        L.append(l_lower[pos : pos + i + 1])
        pos += i + 1
    r_diag, off_abs, up = [0] * dim, [0] * dim, 0
    for i in range(dim):
        Li = L[i]
        r_ii = (z_upper[up] << shift2) - D * sum(map(mul, Li, Li))
        assert r_ii >= 0, f"PSD FAIL in {name}: R[{i}][{i}] = {r_ii} < 0"
        r_diag[i] = r_ii
        up += 1
        for j in range(i + 1, dim):
            r_ij = (z_upper[up] << shift2) - D * sum(map(mul, Li, islice(L[j], i + 1)))
            ar = -r_ij if r_ij < 0 else r_ij
            off_abs[i] += ar
            off_abs[j] += ar
            up += 1
    for i in range(dim):
        assert r_diag[i] >= off_abs[i], f"PSD FAIL in {name}: row {i} ({r_diag[i]} < {off_abs[i]})"


def _check_block_ldlt(dim: int, D_den: int, z_upper: list, D_vec: list, L_strict: list, name: str) -> None:
    for k, dk in enumerate(D_vec):
        assert dk >= 0, f"LDLT FAIL in {name}: D[{k}] = {dk} < 0"
    L = [[Fraction(1) if i == j else Fraction(0) for j in range(dim)] for i in range(dim)]
    pos = 0
    for i in range(1, dim):
        for j in range(i):
            L[i][j] = L_strict[pos]
            pos += 1
    up = 0
    for i in range(dim):
        for j in range(i, dim):
            got = sum(L[i][k] * D_vec[k] * L[j][k] for k in range(i + 1))
            assert got == Fraction(z_upper[up], D_den), f"LDLT MISMATCH in {name} at ({i},{j})"
            up += 1


def verify_dual_file(path: str, *, with_profile: bool = False) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        it = iter(f.read().split())
    nxt = lambda: next(it)

    def read_rat() -> Fraction:
        n, d = _parse_int(nxt()), _parse_nat(nxt())
        assert d > 0, f"Non-positive denominator {d}"
        return Fraction(n, d)

    assert nxt() == "RAMSEY_DUAL_V1"
    thm_id = nxt()
    n_vars, n_eq, n_le, n_blocks = _parse_nat(nxt()), _parse_nat(nxt()), _parse_nat(nxt()), _parse_nat(nxt())

    assert nxt() == "BOUNDS"
    lb, ub = [Fraction(0)] * n_vars, [Fraction(0)] * n_vars
    for j in range(n_vars):
        lb[j], ub[j] = read_rat(), read_rat()
        assert lb[j] <= ub[j], f"Invalid box bound at col {j}"

    a = [Fraction(0)] * n_vars
    rhs = Fraction(0)

    assert nxt() == "EQ_ROWS"
    for _ in range(n_eq):
        b_val, y_val, nnz = read_rat(), read_rat(), _parse_nat(nxt())
        rhs += y_val * b_val
        prev_col = -1
        for _ in range(nnz):
            col, val = _parse_nat(nxt()), read_rat()
            assert prev_col < col < n_vars, f"Non-increasing or out-of-range EQ col {col}"
            prev_col = col
            a[col] += y_val * val

    assert nxt() == "LE_ROWS"
    for r_i in range(n_le):
        b_val, y_val, nnz = read_rat(), read_rat(), _parse_nat(nxt())
        assert y_val >= 0, f"Negative y_le[{r_i}] = {y_val}"
        rhs -= y_val * b_val
        prev_col = -1
        for _ in range(nnz):
            col, val = _parse_nat(nxt()), read_rat()
            assert prev_col < col < n_vars, f"Non-increasing or out-of-range LE col {col}"
            prev_col = col
            a[col] -= y_val * val

    assert nxt() == "SDP_SUM"
    f0 = read_rat()
    rhs -= f0
    sdp_nnz = _parse_nat(nxt())
    prev_col = -1
    for _ in range(sdp_nnz):
        col, val = _parse_nat(nxt()), read_rat()
        assert prev_col < col < n_vars, f"Non-increasing or out-of-range SDP_SUM col {col}"
        prev_col = col
        a[col] += val

    assert nxt() == "BLOCKS"
    for _ in range(n_blocks):
        assert nxt() == "BLOCK"
        bname = nxt()
        dim, D_b, bits = _parse_nat(nxt()), _parse_nat(nxt()), _parse_int(nxt())
        assert dim >= 1 and D_b > 0
        tri_len = dim * (dim + 1) // 2
        z_upper = [_parse_int(nxt()) for _ in range(tri_len)]
        if bits >= 0:
            l_lower = [_parse_int(nxt()) for _ in range(tri_len)]
            _check_block_dd(dim, D_b, bits, z_upper, l_lower, bname)
        else:
            assert bits == -1
            D_vec = [read_rat() for _ in range(dim)]
            L_strict = [read_rat() for _ in range(dim * (dim - 1) // 2)]
            _check_block_ldlt(dim, D_b, z_upper, D_vec, L_strict, bname)
    assert next(it, None) is None, "Unexpected trailing tokens after BLOCKS"

    U_a = sum((aj * ub[j] if aj > 0 else aj * lb[j]) for j, aj in enumerate(a) if aj != 0)
    gap = rhs - U_a
    assert gap > 0, f"FARKAS FAIL on {thm_id}: gap = {gap} <= 0"
    profile = {"a": a, "rhs": rhs, "upper": U_a, "lb": lb, "ub": ub} if with_profile else {}
    return {**profile, "theorem": thm_id, "n_vars": n_vars, "n_eq": n_eq, "n_le": n_le, "n_blocks": n_blocks, "gap": gap}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check_dual.py <ramsey_dual_v1.txt>")
    res = verify_dual_file(sys.argv[1])
    print(
        f"[PASS] {res['theorem']}: {res['n_blocks']} PSD blocks certified (mu = 0), "
        f"{res['n_eq']} eq + {res['n_le']} active le rows, "
        f"exact Farkas gap = {res['gap'].numerator}/{res['gap'].denominator} "
        f"(+{float(res['gap']):.6e}) > 0"
    )
