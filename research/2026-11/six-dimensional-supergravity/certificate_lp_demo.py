#!/usr/bin/env python3
"""Portable LP demonstration with an independent exact certificate check.

The adjacent e8_squared_t26_certificate.lp is a standard continuous LP
with integer input coefficients, intended for import into Gurobi, CPLEX,
COPT or another LP reader. This module verifies the candidate and a dual
lower bound using fractions. With --solve it additionally runs SciPy's
HiGHS interface and rationally reconstructs its candidate. SciPy is not
needed for the default exact check. No installed commercial solver is
assumed or invoked.

The LP searches for a functional nonnegative on the complete classified
generator catalog of the pure E8^2 spectrum. Its negative pairing with b0
is an exclusion only under gravitational effectivity and that catalog.
It is not a local-anomaly inconsistency or an unconditional QG theorem.
"""
from fractions import Fraction as F
import argparse
import json


def exact_check(a1=F(5, 6), a2=F(5, 6)):
    if not (F(5, 6) <= a1 <= 1 and F(5, 6) <= a2 <= 1):
        raise ArithmeticError("Candidate violates a required generator row")
    objective = -17 + 10*a1 + 10*a2
    # Identity valid for every feasible a1,a2:
    # objective = -1/3 + (5/6)*(12*a1-10) + (5/6)*(12*a2-10).
    lower_bound = F(-1, 3)
    decomposition = lower_bound + F(5, 6)*(12*a1-10) + F(5, 6)*(12*a2-10)
    if objective != decomposition or objective != lower_bound:
        raise ArithmeticError("Exact optimality identity failed")
    scale = 6
    coefficients = [int(scale*a1), int(scale*a2)]
    if coefficients != [5, 5] or scale*objective != -2:
        raise ArithmeticError("Integer exclusion certificate failed")
    return {
        "a1": str(a1), "a2": str(a2), "unit": "1",
        "exact_optimum": str(objective),
        "dual_lower_bound": str(lower_bound),
        "dual_multipliers_on_gauge_rows": ["5/6", "5/6"],
        "integer_certificate": "L=6*b0-5*b1-5*b2",
        "L_dot_b0": -2,
        "generator_pairings": {
            "each_E8_gauge": 0, "each_E_string_at_least": 1,
            "each_M_string": 0, "each_H_type_null_at_least": 2,
            "each_type_II_null": 0,
        },
        "scope": "Conditional exclusion under complete generator catalog and gravitational effectivity",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solve", action="store_true", help="Also run SciPy/HiGHS")
    args = parser.parse_args()
    result = {"exact_certificate": exact_check()}
    if args.solve:
        import scipy
        from scipy.optimize import linprog
        numerical = linprog(
            [10, 10, -17],
            A_ub=[[-12, 0, 10], [0, -12, 10], [1, 0, -1], [0, 1, -1]],
            b_ub=[0, 0, 0, 0],
            bounds=[(0, None), (0, None), (1, 1)],
            method="highs",
        )
        if not numerical.success:
            raise RuntimeError(f"HiGHS did not return an optimum: {numerical.message}")
        a1, a2 = [F(float(value)).limit_denominator(1000) for value in numerical.x[:2]]
        verified = exact_check(a1, a2)
        result["numerical_demonstration"] = {
            "solver": "HiGHS through scipy.optimize.linprog",
            "scipy_version": scipy.__version__,
            "status": int(numerical.status), "message": numerical.message,
            "objective": float(numerical.fun),
            "candidate": [float(x) for x in numerical.x],
            "rational_candidate_verified": verified["a1"] == "5/6" and verified["a2"] == "5/6",
            "commercial_solver_benchmark": False,
        }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
