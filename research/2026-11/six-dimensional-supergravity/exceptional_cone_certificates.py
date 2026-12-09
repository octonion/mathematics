#!/usr/bin/env python3
"""Exact conditional BPS-cone certificates for disjoint exceptional gauges.

This file uses only the Python standard library. It does not invoke an
optimizer, claim a new physical theorem, or certify that a passing spectrum
is consistent. It verifies arithmetic for two necessary bounds under the
explicit physical hypotheses below.

SCOPE
-----
G = E8^n8 x E7^n7 x E6^n6 x F4^nF, with no charged hypermultiplets and
mutually disjoint gauge anomaly vectors. Their self-intersections are
-n_i with n_i=12,8,6,5 respectively. Anomaly cancellation gives

    b0^2=9-T,  b0.bi=2-n_i,  bi.bj=-n_i delta_ij.

For T>1, assume the complete primitive BPS-cone generator catalog is the
gauge charges, ungauged E-strings (C^2=-1,b0.C=1), and ungauged M-strings
(C^2=-2,b0.C=0). This is the classified-boundary framework of the sources
below. Primitive null H-strings occur only at T=1; the other exceptional
null-generator case is T=9,b0=0, incompatible with these gauge pairings.
The resulting bounds are trivial for T<=1.

All distinct generators have nonnegative integral intersections. An
E-string has current-algebra central-charge budget 8. For each listed
group, the level-one Sugawara cost exceeds 4 and the level-two cost
exceeds 8. Since costs increase with level, an E-string can couple to at
most one listed gauge factor, at level one. M-strings have only su(2)
flavor available for gauging, so cannot couple to any listed group.

CERTIFICATE A: GRAVITATIONAL EFFECTIVITY (LINEAR)
------------------------------------------------
Assume a positive integer multiple of b0 is carried by a BPS string;
equivalently b0 belongs to the closed real BPS cone K. This is the
strong-cobordism/gravitational-instanton input used in the sources.
Define

    P=b0-sum_i ((n_i-2)/n_i) bi.

Then P.bi=0; P.C>0 for every E-generator, and P.C=0 for M-generators.
Thus P is nonnegative on K, while

    P.b0 = 9-T+sum_i (n_i-2)^2/n_i.

Effectivity of b0 forces this expression to be nonnegative. Multiplying
P by the least common multiple of its coefficient denominators gives an
integer linear infeasibility certificate. For E8^2 at T=26 it is

    L=6b0-5b1-5b2,
    L.bi=0, L.E>=1, L.M=0, but L.b0=-2.

This excludes the candidate under the stated assumptions. It is an
application of lattice Zariski/nef reasoning already developed in 2026,
not a claim that this general method is new. Pure E8 spectra can also
include the null-generator cases directly: E8 cost at level3 exceeds20,
so an H-string's total E8 level is at most2, and the same L is nonnegative.

CERTIFICATE B: BLACK-STRING CONE INCLUSION (STRONGER FAMILY BOUND)
----------------------------------------------------------------
Assume in addition that the timelike part of K* intersect C+ is contained
in K, where C+ is the future Lorentz cone. This is the black-string
attractor inclusion. A short exact cone argument shows that K* contains
no spacelike vector: if q in K* had q^2<0, choose allowed timelike J and
consider x(t)=J+tq. This stays in K*. Just beyond
t=-(q.J)/q^2, x(t) is still timelike but q.x(t)<0, contradicting x(t) in K.

Now q=b0-sum_i bi satisfies q.bi=2, q.E>=0 and q.M=0. Hence q is in K*,
so

    0<=q^2=9-T+8n8+4n7+2n6+nF.

Therefore

    T <= 9+8n8+4n7+2n6+nF,
    H0 >= 12+16n8+17n7+20n6+23nF.

At T>1, where the argument above establishes q in the dual of the full
BPS cone, every populated H-string f in K also satisfies

    0<=q.f=b0.f-sum_i bi.f=2-sum_i bi.f.

Thus its total level for these exceptional factors obeys sum_i bi.f<=2.
The H-string need not be a primitive cone generator. This restricts the
positive current levels seen by that H-string; it does not exclude gauge
factors at level zero (internal factors). It is stronger than the bare
H-string current budget: three F4 factors at level one cost only
3*(26/5)=78/5<16<20, but would give q.f=-1 and hence cannot occur under
the complete BPS-cone hypotheses used here.

For E8^2, both certificates imply T<=25, H0>=44. The T=26 candidate has
H0=15, q^2=-1 and L.b0=-2. The physical inputs are not consequences of
local anomaly cancellation alone; new generator types would have to be
checked against both linear functionals.

PRIMARY SOURCES
---------------
https://arxiv.org/html/2411.19155v3
  Sections2.1-2.4: BPS cone, generators, worldsheet budgets, black strings;
  Section4.4: pure E8^k and the T=26 candidate.
https://arxiv.org/html/2607.05496v1
  Section2.1 Eq(6): complete nongauge generators and null exceptions.
https://arxiv.org/html/2607.26197v1
  Sections2.2-3.3: gravitational effectivity and lattice Zariski methods.

USAGE
-----
python exceptional_cone_certificates.py --e8 2 --tensors 26
python exceptional_cone_certificates.py --e8 1 --e7 2 --f4 1 --tensors 26
python exceptional_cone_certificates.py --self-check
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import json
from math import lcm
from typing import Mapping


@dataclass(frozen=True)
class Group:
    name: str
    dimension: int
    dual_coxeter: int
    negative_self_intersection: int

    def current_cost(self, level: int) -> Fraction:
        if level < 0:
            raise ValueError("Current level must be nonnegative.")
        return Fraction(level * self.dimension, level + self.dual_coxeter)

    @property
    def zariski_coefficient(self) -> Fraction:
        n = self.negative_self_intersection
        return Fraction(n - 2, n)

    @property
    def tensor_norm_allowance(self) -> int:
        return self.negative_self_intersection - 4

    @property
    def tensor_effectivity_allowance(self) -> Fraction:
        n = self.negative_self_intersection
        return Fraction((n - 2) ** 2, n)


GROUPS = {
    "E8": Group("E8", 248, 30, 12),
    "E7": Group("E7", 133, 18, 8),
    "E6": Group("E6", 78, 12, 6),
    "F4": Group("F4", 52, 9, 5),
}


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else str(value)


def verify_local_certificate_constants() -> dict[str, dict[str, str | int]]:
    """Check the exact current and gauge inequalities needed by the proof."""
    result = {}
    for name, group in GROUPS.items():
        n = group.negative_self_intersection
        a = group.zariski_coefficient
        c1, c2 = group.current_cost(1), group.current_cost(2)
        if not (c1 > 4 and c2 > 8):
            raise ArithmeticError(f"E-string exclusivity fails for {name}.")
        if (2 - n) + a * n != 0:
            raise ArithmeticError(f"Zariski orthogonality fails for {name}.")
        if (2 - n) + n != 2:
            raise ArithmeticError(f"Nef gauge pairing fails for {name}.")
        if not (0 < a < 1):
            raise ArithmeticError(f"E-string coefficient bound fails for {name}.")
        result[name] = {
            "n": n,
            "dimension": group.dimension,
            "current_level_1": fraction_text(c1),
            "current_level_2": fraction_text(c2),
            "zariski_coefficient": fraction_text(a),
            "norm_tensor_allowance": group.tensor_norm_allowance,
            "effectivity_tensor_allowance": fraction_text(
                group.tensor_effectivity_allowance
            ),
        }
    return result


def analyze(tensors: int, multiplicities: Mapping[str, int]) -> dict:
    """Return exact certificate values, not a sufficiency/consistency verdict."""
    if tensors < 0:
        raise ValueError("The number of tensor multiplets must be nonnegative.")
    if any(name not in GROUPS for name in multiplicities):
        raise ValueError("Only E8, E7, E6 and F4 are supported.")
    counts = {name: multiplicities.get(name, 0) for name in GROUPS}
    if any(not isinstance(count, int) or count < 0 for count in counts.values()):
        raise ValueError("Gauge multiplicities must be nonnegative integers.")
    verify_local_certificate_constants()

    vectors = sum(GROUPS[name].dimension * count for name, count in counts.items())
    hypers = 273 + vectors - 29 * tensors
    norm_bound = 9 + sum(
        GROUPS[name].tensor_norm_allowance * count for name, count in counts.items()
    )
    effective_rational_bound = Fraction(9) + sum(
        (
            GROUPS[name].tensor_effectivity_allowance * count
            for name, count in counts.items()
        ),
        Fraction(0),
    )
    effectivity_pairing = effective_rational_bound - tensors
    integer_scale = lcm(
        1,
        *(
            GROUPS[name].zariski_coefficient.denominator
            for name, count in counts.items()
            if count
        ),
    )
    integer_gauge_coefficients = {
        name: int(integer_scale * GROUPS[name].zariski_coefficient)
        for name, count in counts.items()
        if count
    }
    integer_pairing = integer_scale * effectivity_pairing
    if integer_pairing.denominator != 1:
        raise ArithmeticError("The scaled certificate was not integral.")
    e_string_minimum = integer_scale - max(
        integer_gauge_coefficients.values(), default=0
    )

    # Independently reconstruct q^2 from the anomaly Gram pairings.
    q_from_gram = 9 - tensors + sum(
        count
        * (
            -2 * (2 - GROUPS[name].negative_self_intersection)
            - GROUPS[name].negative_self_intersection
        )
        for name, count in counts.items()
    )
    q_square = norm_bound - tensors
    if q_square != q_from_gram:
        raise ArithmeticError("The two exact q^2 evaluations disagree.")

    return {
        "scope": "Conditional necessary tests for disjoint gauges with no charged matter",
        "multiplicities": counts,
        "T": tensors,
        "V": vectors,
        "H0_from_local_gravitational_anomaly": hypers,
        "local_gravitational_anomaly_has_nonnegative_H0": hypers >= 0,
        "nef_norm_certificate": {
            "vector": "q = b0 - sum_i bi",
            "q_squared": q_square,
            "tensor_upper_bound": norm_bound,
            "neutral_hyper_lower_bound": 273 + vectors - 29 * norm_bound,
            "violated": q_square < 0,
            "requires": "Complete BPS generator catalog and black-string cone inclusion",
        },
        "gravitational_effectivity_certificate": {
            "vector": "L = scale*b0 - sum_i coefficient[type_i]*bi",
            "scale": integer_scale,
            "coefficient_per_gauge_factor": integer_gauge_coefficients,
            "L_dot_each_gauge_generator": 0,
            "L_dot_each_E_generator_at_least": e_string_minimum,
            "L_dot_each_M_generator": 0,
            "L_dot_b0": integer_pairing.numerator,
            "P_dot_b0": fraction_text(effectivity_pairing),
            "tensor_upper_bound": (
                effective_rational_bound.numerator
                // effective_rational_bound.denominator
            ),
            "violated": effectivity_pairing < 0,
            "requires": "Complete BPS generator catalog and effectiveness of b0",
        },
        "interpretation": (
            "A violated certificate excludes the spectrum under its stated hypotheses. "
            "Passing these necessary tests is not a consistency proof."
        ),
    }


def self_check() -> dict:
    constants = verify_local_certificate_constants()
    target = analyze(26, {"E8": 2})
    endpoint = analyze(25, {"E8": 2})
    mixed = analyze(24, {"E8": 1, "E7": 1, "E6": 1, "F4": 1})
    assert target["H0_from_local_gravitational_anomaly"] == 15
    assert target["nef_norm_certificate"]["q_squared"] == -1
    assert target["gravitational_effectivity_certificate"]["L_dot_b0"] == -2
    assert target["gravitational_effectivity_certificate"]["scale"] == 6
    assert target["gravitational_effectivity_certificate"][
        "coefficient_per_gauge_factor"
    ] == {"E8": 5}
    assert endpoint["H0_from_local_gravitational_anomaly"] == 44
    assert endpoint["nef_norm_certificate"]["q_squared"] == 0
    assert mixed["nef_norm_certificate"]["tensor_upper_bound"] == 24
    assert mixed["nef_norm_certificate"]["neutral_hyper_lower_bound"] == 88
    three_f4_current_cost = 3 * GROUPS["F4"].current_cost(1)
    assert three_f4_current_cost == Fraction(78, 5)
    assert three_f4_current_cost < 16 < 20
    assert 2 - 3 == -1
    return {
        "status": "All exact arithmetic checks passed",
        "group_constants": constants,
        "E8_squared_T26": target,
        "E8_squared_T25": endpoint,
        "mixed_boundary_example": mixed,
        "populated_H_string_corollary": {
            "scope": "T>1 and the complete BPS-cone hypotheses above",
            "total_exceptional_current_level_upper_bound": 2,
            "three_F4_level_one_current_cost": fraction_text(three_f4_current_cost),
            "three_F4_level_one_passes_bare_cL20_budget": True,
            "three_F4_level_one_q_dot_f": -1,
            "interpretation": (
                "Three positive level-one F4 currents are excluded by q in K*, "
                "although they pass the bare H-string current budget. "
                "Level-zero/internal gauge factors are not excluded by this corollary."
            ),
        },
    }


def nonnegative_integer(value: str) -> int:
    result = int(value)
    if result < 0:
        raise argparse.ArgumentTypeError("Value must be nonnegative.")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n", 1)[0])
    parser.add_argument("--tensors", type=nonnegative_integer, default=26)
    for name in GROUPS:
        parser.add_argument(f"--{name.lower()}", type=nonnegative_integer, default=0)
    parser.add_argument("--self-check", action="store_true")
    args = parser.parse_args()
    if args.self_check:
        result = self_check()
    else:
        counts = {name: getattr(args, name.lower()) for name in GROUPS}
        result = analyze(args.tensors, counts)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
