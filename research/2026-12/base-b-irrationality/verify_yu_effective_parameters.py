#!/usr/bin/env python3
"""Exact rational verification of one effective-separation parameter choice.

This script verifies the scalar, dimension, and geometric sigma inequalities
for nu=2 and m=3072. It does not build the enormous interpolation matrix and
does not certify an effective bound on the final exceptional exponent.
Only Python's standard library is required.
"""
from fractions import Fraction as Q

def require(condition, label):
    if not condition:
        raise AssertionError(label)

def main():
    nu = Q(2)
    lam = (3 * nu + 1) / (4 * (nu + 1))
    d = (2 * lam - 1) / (2 * lam**2)
    theta = 1 - d
    A = 1 - lam * d
    C = (A / theta + 1 / A) / 2
    B = (A + min(1 / C, C * theta)) / 2
    g0 = (nu - 1) * d / 4
    eta = g0 / (2 * (nu + 1) * A)
    t = A * (1 - eta)
    g = g0 / 2
    eps0 = min(g / 2, Q(1, 2))

    expected = {
        "lambda": (lam, Q(7, 12)),
        "d": (d, Q(12, 49)),
        "theta": (theta, Q(37, 49)),
        "A": (A, Q(6, 7)),
        "C": (C, Q(511, 444)),
        "B": (B, Q(63, 73)),
        "eta": (eta, Q(1, 84)),
        "g": (g, Q(3, 98)),
        "eps0": (eps0, Q(3, 196)),
    }
    for name, (actual, wanted) in expected.items():
        require(actual == wanted, f"explicit value of {name}")

    require(Q(1, 2) < lam < nu / (nu + 1), "lambda interval")
    require(0 < d < 1, "d interval")
    require(A**2 < theta < A < B < min(1 / C, C * theta), "parameter wedge")
    require(C > 1 and C * theta < 1, "C conditions")
    require(0 < eta < 1, "eta interval")
    require(nu * (t - theta) - (1 - t) == g > 0, "exact positive gap")

    F = 393
    m = 3072
    sigma = Q(1, 16384)
    require(F > max(2 / theta, 3 * nu / eps0), "F margin")

    C_power = C**m
    K = C_power.numerator // C_power.denominator
    w0 = B**(-m)
    v0 = 2 * K * theta**m * w0
    L = eta**2 * (B / A)**m / (2 * (m + 1))

    require(K >= 1, "positive K")
    require(K * theta**m < 1, "first volume condition")
    require(K * (w0 / v0) * theta**m == Q(1, 2), "second volume condition")
    require(L > 16, "collision margin")
    require(2 * (m + 1) * K * A**m < eta / 2, "arithmetic label margin")
    require((4 * F * m + 2) / v0 + 100 * K / w0 < eps0 / 3,
            "fixed error budget")
    require((1 + 3 * sigma)**(m + 1) * K * (w0 / v0) * theta**m < 1,
            "first sigma inequality")
    require((1 + 3 * sigma)**m * K * theta**m < 1,
            "second sigma inequality")
    require((1 + sigma) * theta < 1, "third sigma inequality")

    minimum = 3 * (3 + nu + 202 * K) / eps0
    W_min = minimum.numerator // minimum.denominator + 1
    require(W_min > minimum, "minimum weight")
    E_bound = (nu / F + (4 * F * m + 2) / v0
               + 100 * K / w0 + (3 + nu + 202 * K) / W_min)
    require(E_bound < eps0, "total rational error budget")

    print("PASS: exact rational scalar, dimension, sigma, and error-budget "
          "inequalities verified (nu=2, m=3072).")

if __name__ == "__main__":
    main()

