#!/usr/bin/env python3
"""Exact regression checks for the two complementary cubic congruences.

No third-party packages are required.  This computes F**n as an ordinary
polynomial over F_p or F_(p^2), applies the product-factorial functional, and
compares the result with the proposed formula.  It does not calculate the
left side through Wilson complements or the forced-corner identity.

Run: python3 cubic_extension_checks.py
The JSON output is a reproducible report, not a proof of the identities.
"""

import json
from math import comb, factorial
from random import Random


class Field:
    """Represent a+b*t by a+p*b, with t*t=d in quadratic fields."""

    def __init__(self, p, degree):
        self.p = p
        self.degree = degree
        self.order = p ** degree
        self.d = next((d for d in range(2, p)
                       if pow(d, (p - 1) // 2, p) == p - 1), None)
        assert degree in (1, 2)

    def scalar(self, n):
        return n % self.p

    def add(self, x, y):
        if self.degree == 1:
            return (x + y) % self.p
        return ((x % self.p + y % self.p) % self.p
                + self.p * ((x // self.p + y // self.p) % self.p))

    def neg(self, x):
        if self.degree == 1:
            return -x % self.p
        return (-x % self.p) + self.p * (- (x // self.p) % self.p)

    def sub(self, x, y):
        return self.add(x, self.neg(y))

    def mul(self, x, y):
        if self.degree == 1:
            return x * y % self.p
        a, b = x % self.p, x // self.p
        c, e = y % self.p, y // self.p
        return ((a * c + self.d * b * e) % self.p
                + self.p * ((a * e + b * c) % self.p))

    def power(self, x, n):
        result = 1
        while n:
            if n & 1:
                result = self.mul(result, x)
            x = self.mul(x, x)
            n >>= 1
        return result

    def inverse(self, x):
        assert x != 0
        return self.power(x, self.order - 2)

    def det(self, rows):
        (a, b, c), (d, e, f), (g, h, i) = rows
        first = self.mul(a, self.sub(self.mul(e, i), self.mul(f, h)))
        second = self.mul(b, self.sub(self.mul(d, i), self.mul(f, g)))
        third = self.mul(c, self.sub(self.mul(d, h), self.mul(e, g)))
        return self.add(self.sub(first, second), third)


def polynomial_add(left, right, field, subtract=False):
    out = dict(left)
    for exponent, value in right.items():
        if subtract:
            value = field.neg(value)
        value = field.add(out.get(exponent, 0), value)
        if value:
            out[exponent] = value
        else:
            out.pop(exponent, None)
    return out


def polynomial_mul(left, right, field):
    out = {}
    for a, x in left.items():
        for b, y in right.items():
            exponent = (a[0] + b[0], a[1] + b[1], a[2] + b[2])
            value = field.add(out.get(exponent, 0), field.mul(x, y))
            if value:
                out[exponent] = value
            else:
                out.pop(exponent, None)
    return out


def linear_form(row):
    exponents = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    return {e: c for e, c in zip(exponents, row) if c}


def moment_mod(form, n, field):
    power = {(0, 0, 0): 1}
    for _ in range(n):
        power = polynomial_mul(power, form, field)
    facts = [factorial(j) % field.p for j in range(3 * n + 1)]
    value = 0
    for (a, b, c), coefficient in power.items():
        weight = facts[a] * facts[b] * facts[c] % field.p
        value = field.add(value, field.mul(coefficient, weight))
    return value


def matrix_for_case(field, rng, zero_gamma):
    while True:
        matrix = [[rng.randrange(field.order) for _ in range(3)]
                  for _ in range(3)]
        if zero_gamma:
            alpha = rng.randrange(field.order)
            matrix[1] = [field.sub(1, field.mul(alpha, x))
                         for x in matrix[0]]
        delta = field.det(matrix)
        if not delta:
            continue
        gamma = field.mul(field.det([matrix[0], matrix[1], [1, 1, 1]]),
                          field.inverse(delta))
        if (gamma == 0) != zero_gamma:
            continue
        # In quadratic fields, every nonzero-prediction case exercises a
        # determinant factor that cannot be replaced by 1 via Fermat.
        if (field.degree == 2 and not zero_gamma
                and field.power(delta, field.p - 1) == 1):
            continue
        return matrix, delta, gamma


def run():
    seed = 20261009
    rng = Random(seed)
    cases = []
    for model, primes in (("cusp", (7, 13, 19)),
                          ("tangent_conic_line", (5, 13, 17))):
        for p in primes:
            r = (p - 1) // (6 if model == "cusp" else 4)
            n = (5 if model == "cusp" else 3) * r
            for degree in (1, 2):
                field = Field(p, degree)
                for case_index in range(4):
                    zero_gamma = case_index == 3
                    matrix, delta, gamma = matrix_for_case(field, rng, zero_gamma)
                    U, V, W = [linear_form(row) for row in matrix]
                    U2 = polynomial_mul(U, U, field)
                    V2 = polynomial_mul(V, V, field)
                    if model == "cusp":
                        form = polynomial_add(polynomial_mul(U2, U, field),
                                              polynomial_mul(V2, W, field),
                                              field, subtract=True)
                        integer_factor = -comb(5 * r, 2 * r)
                    else:
                        form = polynomial_add(polynomial_mul(U2, W, field),
                                              polynomial_mul(U, V2, field),
                                              field)
                        integer_factor = (-1) ** (3 + 3 * r) * comb(3 * r, r)
                    predicted = field.mul(
                        field.mul(field.power(delta, p - 1),
                                  field.power(gamma, 3 * r)),
                        field.mul(field.scalar(integer_factor),
                                  field.inverse(field.scalar(factorial(3 * r)))))
                    computed = moment_mod(form, n, field)
                    if computed != predicted or (predicted == 0) != zero_gamma:
                        raise AssertionError((model, p, degree, matrix,
                                              computed, predicted, zero_gamma))
                    cases.append({
                        "model": model, "characteristic": p,
                        "field_degree": degree, "field_order": field.order,
                        "quadratic_nonresidue": field.d if degree == 2 else None,
                        "r": r, "moment_index": n,
                        "matrix_rows": matrix, "delta": delta, "gamma": gamma,
                        "delta_power_p_minus_1": field.power(delta, p - 1),
                        "computed_moment": computed, "predicted_moment": predicted,
                        "zero_gamma": zero_gamma,
                    })
    report = {
        "seed": seed,
        "method": "ordinary polynomial power, followed by factorial evaluation",
        "congruence_comparisons": len(cases),
        "prime_field_comparisons": sum(c["field_degree"] == 1 for c in cases),
        "quadratic_field_comparisons": sum(c["field_degree"] == 2 for c in cases),
        "nonzero_predictions": sum(not c["zero_gamma"] for c in cases),
        "zero_gamma_zero_predictions": sum(c["zero_gamma"] for c in cases),
        "nontrivial_determinant_factors": sum(
            c["delta_power_p_minus_1"] != 1 for c in cases),
        "cases": cases,
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    run()
