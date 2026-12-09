#!/usr/bin/env python3
"""Exact arithmetic checks for selected six-dimensional anomaly-lattice data.

Run with Python 3.9 or newer; no third-party packages are required.  The sole
output is a JSON report on stdout.  A failed check raises AssertionError and
causes a nonzero exit status, including when Python is run with -O.

SCOPE: These are algebraic, lattice, gravitational-anomaly, and positive-tension
checks.  They do NOT certify cancellation of every global anomaly, existence of
the required BPS spectrum, full quantum consistency, or a UV completion.  In
particular, the coordinate restriction used in arXiv:2507.20949 requires a
separate audit; the reflection below shows that a coordinate being zero is not
invariant under all integral isometries fixing the gravitational vector.

The F3 and F12 examples are individual lattice presentations; this script does
not enumerate other presentations or implement differential cohomology.  The
large repeated-block example is a candidate satisfying the checks listed here,
not a claimed consistent quantum-gravity theory.

Background sources:
    https://arxiv.org/abs/2507.20949
    https://arxiv.org/abs/1201.1943
    https://arxiv.org/abs/2511.09613

Conventions: x = (x_time, x_spatial...) and x.y = x_time*y_time minus the
Euclidean spatial inner product.  b0 is the gravitational anomaly vector.
"""

from fractions import Fraction
from functools import reduce
import json
from math import gcd, isqrt


CHECKS = []


def require(condition, name):
    """Record an exact check; do not depend on Python's optional assert opcode."""
    if not condition:
        raise AssertionError(name)
    CHECKS.append(name)


def dot(x, y):
    if len(x) != len(y):
        raise ValueError("Lorentzian vectors have different dimensions")
    return x[0] * y[0] - sum(a * b for a, b in zip(x[1:], y[1:]))


def euclidean_dot(x, y):
    if len(x) != len(y):
        raise ValueError("Euclidean vectors have different dimensions")
    return sum(a * b for a, b in zip(x, y))


def primitive_integer_vector(x):
    return reduce(gcd, (abs(a) for a in x), 0) == 1


def u_coordinates(x):
    """Coordinates in u=(1/2,-1/2), v=(1,1), so u.v=1 and x^2=2ab."""
    if len(x) != 2:
        raise ValueError("U coordinates require a two-dimensional vector")
    return (Fraction(x[0] - x[1]), Fraction(x[0] + x[1], 2))


def in_u_lattice(x):
    return all(a.denominator == 1 for a in u_coordinates(x))


def json_exact(value):
    """Render rationals exactly, without conversion to floating point."""
    if isinstance(value, Fraction):
        return value.numerator if value.denominator == 1 else str(value)
    if isinstance(value, dict):
        return {key: json_exact(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_exact(item) for item in value]
    return value


def check_t_one_example(name, b, j, h0, vectors, expected_norm,
                        expected_gravitational_pairing, lattice):
    b0 = (3, 1)
    t = 1
    h_charged = 0
    require(dot(b0, b0) == 9 - t, name + ": b0 norm")
    require(dot(b, b) == expected_norm, name + ": gauge norm")
    require(dot(b0, b) == expected_gravitational_pairing,
            name + ": gravitational-gauge pairing")
    require(dot(j, j) > 0 and j[0] > 0, name + ": future timelike J")
    require(dot(j, b) > 0, name + ": positive gauge tension")
    require(dot(j, b0) > 0, name + ": positive b0 pairing")
    require(h0 + h_charged - vectors + 29 * t == 273,
            name + ": gravitational anomaly")
    require((dot(b, b) - dot(b0, b)) % 2 == 0,
            name + ": characteristic pairing congruence")
    result = {
        "lattice": lattice,
        "T": t,
        "b0": b0,
        "b": b,
        "J": j,
        "b0_squared": dot(b0, b0),
        "b_squared": dot(b, b),
        "b0_dot_b": dot(b0, b),
        "J_squared": dot(j, j),
        "J_dot_b": dot(j, b),
        "J_dot_b0": dot(j, b0),
        "H_neutral": h0,
        "H_charged": h_charged,
        "V": vectors,
    }
    if lattice == "I_(1,1)":
        require(primitive_integer_vector(b0), name + ": primitive b0")
        require(all(a % 2 == 1 for a in b0),
                name + ": b0 characteristic in the odd lattice")
        result["b0_primitive"] = True
        result["b0_characteristic"] = True
    elif lattice == "II_(1,1) = U":
        half_b0 = tuple(Fraction(a, 2) for a in b0)
        require(in_u_lattice(b0) and in_u_lattice(b),
                name + ": anomaly vectors belong to U")
        require(in_u_lattice(half_b0), name + ": b0/2 belongs to U")
        half_coords = u_coordinates(half_b0)
        require(primitive_integer_vector(tuple(int(a) for a in half_coords)),
                name + ": b0/2 primitive in U")
        require(all(a.denominator == 1 and int(a) % 2 == 0
                    for a in u_coordinates(b0)),
                name + ": b0 characteristic in the even lattice")
        require(dot(b, b) == 2 * u_coordinates(b)[0] * u_coordinates(b)[1],
                name + ": U-coordinate norm agreement")
        result.update({
            "U_basis": [["1/2", "-1/2"], [1, 1]],
            "b0_U_coordinates": u_coordinates(b0),
            "b_U_coordinates": u_coordinates(b),
            "b0_half_U_coordinates": half_coords,
            "b0_half_primitive": True,
            "b0_characteristic": True,
        })
    else:
        raise ValueError("Unknown lattice")
    return result


def check_reflection():
    r = (1, 1, 1, 1)
    b0 = (3, 1, 1, 1)
    b = (0, -1, 1, 1)

    def reflect(x):
        coefficient = Fraction(2 * dot(x, r), dot(r, r))
        return tuple(a - coefficient * c for a, c in zip(x, r))

    basis = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    images = [reflect(e) for e in basis]
    require(dot(r, r) == -2, "reflection: root norm")
    require(all(a.denominator == 1 for row in images for a in row),
            "reflection: integral matrix")
    require(all(reflect(reflect(e)) == e for e in basis),
            "reflection: integral inverse by involution")
    require(all(dot(images[i], images[j]) == dot(basis[i], basis[j])
                for i in range(4) for j in range(4)),
            "reflection: preserves Lorentzian form")
    require(reflect(b0) == b0, "reflection: fixes b0")
    image = reflect(b)
    require(image == (-1, -2, 0, 0), "reflection: specified image")
    require(dot(image, image) == dot(b, b), "reflection: gauge norm unchanged")
    require(dot(b0, image) == dot(b0, b), "reflection: b0 pairing unchanged")
    return {
        "root": r,
        "root_squared": dot(r, r),
        "b0": b0,
        "b_before": b,
        "b_after": image,
        "b_squared_before_and_after": dot(b, b),
        "b0_dot_b_before_and_after": dot(b0, b),
        "integral_isometry_fixing_b0": True,
        "changes_time_component_from_zero": True,
    }


def check_repeated_block():
    labels = ["E8", "F4", "G2_1", "SU2_1", "G2_2", "SU2_2"]
    b_rows = [
        [2, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
        [-1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1],
        [0, -1, 0, 1, 0, 0, 0, 0, 0, 1, 0],
        [0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, -1, 0, 1, 0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0],
    ]
    expected = [
        [12, 0, 0, 0, 0, 0],
        [0, 5, 0, 0, 0, 0],
        [0, 0, 3, -1, 0, 0],
        [0, 0, -1, 2, 0, 0],
        [0, 0, 0, 0, 3, -1],
        [0, 0, 0, 0, -1, 2],
    ]
    gram = [[euclidean_dot(a, b) for b in b_rows] for a in b_rows]
    row_sums = [sum(row) for row in b_rows]
    j_spatial = (-1, -1, -1, 0, 0, -1, -1, -1, -1, -2, -2)
    j = (4,) + j_spatial
    b0 = (3,) + (1,) * 11
    gauge_vectors = [(0,) + tuple(row) for row in b_rows]
    tensions = [dot(j, b) for b in gauge_vectors]
    require(gram == expected, "block: exact Euclidean Gram matrix")
    require(row_sums == [10, 3, 1, 0, 1, 0], "block: row sums")
    require([dot(b0, b) for b in gauge_vectors] == [-10, -3, -1, 0, -1, 0],
            "block: gravitational-gauge pairings")
    require(dot(b0, b0) == -2, "block: gravitational vector norm")
    require(primitive_integer_vector(b0) and all(a % 2 == 1 for a in b0),
            "block: primitive characteristic b0")
    require(dot(j, j) == 1, "block: specified J has unit timelike norm")
    require(tensions == [8, 5, 1, 1, 1, 1], "block: all tensions positive")
    require(dot(j, b0) == 23, "block: J.b0")
    require(euclidean_dot(j_spatial, j_spatial) == 15,
            "block: spatial J norm for repetition")
    require(sum(j_spatial) == -11, "block: spatial J sum for repetition")

    vectors_per_block = 248 + 52 + 2 * (14 + 3)
    charged_per_block = 2 * Fraction((1 + 7) * 2, 2)
    rank_per_block = 8 + 4 + 2 * (2 + 1)
    require(vectors_per_block == 334 and charged_per_block == 16
            and rank_per_block == 18, "block: field dimensions and gauge rank")

    # Disjoint spatial supports make different copies exactly orthogonal.
    # Checking one cross-copy pair explicitly verifies the padding convention;
    # the identity then follows for any number of copies by the same formula.
    padded_left = (0,) + tuple(b_rows[0]) + (0,) * 11
    padded_right = (0,) + (0,) * 11 + tuple(b_rows[1])
    require(dot(padded_left, padded_right) == 0,
            "repetition: disjoint supports give orthogonal blocks")

    def family_data(ell):
        t = 11 * ell
        vectors = 334 * ell
        charged = 16 * ell
        neutral = 273 - ell
        j_time = isqrt(15 * ell) + 1
        return {
            "ell": ell,
            "T": t,
            "V": vectors,
            "H_charged": charged,
            "H_neutral": neutral,
            "H_total": charged + neutral,
            "gauge_rank": 18 * ell,
            "Delta": charged - vectors,
            "b0_squared": 9 - t,
            "J_time": j_time,
            "J_squared": j_time * j_time - 15 * ell,
            "J_dot_b0": 3 * j_time + 11 * ell,
            "gauge_tensions_each_copy": tensions,
        }

    for ell in range(1, 274):
        data = family_data(ell)
        require(data["H_total"] - data["V"] + 29 * data["T"] == 273,
                "repetition ell=%d: gravitational anomaly" % ell)
        require(data["H_neutral"] >= 0 and data["J_squared"] > 0
                and data["J_dot_b0"] > 0 and min(tensions) > 0,
                "repetition ell=%d: nonnegative H0 and positive chamber" % ell)

    endpoint = family_data(273)
    require(endpoint["T"] == 3003 and endpoint["V"] == 91182
            and endpoint["H_charged"] == 4368
            and endpoint["H_neutral"] == 0
            and endpoint["gauge_rank"] == 4914,
            "repetition: ell=273 endpoint field counts")
    require(endpoint["J_time"] == 64 and endpoint["J_squared"] == 1
            and endpoint["J_dot_b0"] == 3195,
            "repetition: ell=273 exact unit timelike witness")
    require(family_data(274)["H_neutral"] == -1,
            "repetition: ell=274 violates nonnegative neutral multiplicity")

    return {
        "row_labels": labels,
        "spatial_rows_B": b_rows,
        "B_B_transpose": gram,
        "lorentzian_gauge_Gram": [[-a for a in row] for row in gram],
        "row_sums": row_sums,
        "single_block_J": j,
        "single_block_J_squared": dot(j, j),
        "single_block_J_dot_b0": dot(j, b0),
        "single_block_gauge_tensions": tensions,
        "family_formulas": {
            "T": "11*ell",
            "V": "334*ell",
            "H_charged": "16*ell",
            "H_neutral": "273-ell",
            "gauge_rank": "18*ell",
            "J_time": "isqrt(15*ell)+1",
            "J_spatial": "ell disjoint copies of the single-block spatial J",
            "J_squared": "J_time^2-15*ell > 0",
            "J_dot_b0": "3*J_time+11*ell > 0",
        },
        "positive_integer_ell_checked": [1, 273],
        "ell_273": endpoint,
    }


def main():
    report = {
        "arithmetic": "exact integers and fractions; no floating point",
        "scope": (
            "Lattice, local anomaly-data, gravitational-anomaly, and "
            "positive-tension checks only. Not a certificate of all global "
            "anomalies, BPS completeness, or a UV completion."
        ),
        "sources": [
            "https://arxiv.org/abs/2507.20949",
            "https://arxiv.org/abs/1201.1943",
            "https://arxiv.org/abs/2511.09613",
        ],
        "F3_odd_lattice": check_t_one_example(
            "F3", (-1, -2), (3, 2), 252, 8, -3, -1, "I_(1,1)"),
        "F12_even_lattice": check_t_one_example(
            "F12", (-2, 4), (3, -2), 492, 248, -12, -10, "II_(1,1) = U"),
        "coordinate_reflection": check_reflection(),
        "extremal_repeated_block": check_repeated_block(),
    }
    report["check_count"] = len(CHECKS)
    report["all_checks_passed"] = True
    print(json.dumps(json_exact(report), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
