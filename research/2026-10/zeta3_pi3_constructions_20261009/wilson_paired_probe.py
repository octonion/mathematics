"""Exact paired remainder Padé-type tests for Phi(-1,3,a), a=1,1/2.

The Wilson generating polynomial is taken from Prévost 2606.15132.
The numerator is computed by exact formal-series truncation, independently
of the paper's inconsistent printed associated-polynomial formulas.

Every approximant and primitive eliminant is exact (fractions.Fraction).
Decimal values of the errors are diagnostics, not interval certificates.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm
from decimal import Decimal as D, getcontext
from functools import lru_cache
import argparse
import json


def bernoulli_numbers(n):
    a = []
    out = []
    for m in range(n + 1):
        a.append(F(1, m + 1))
        for j in range(m, 0, -1):
            a[j - 1] = j * (a[j - 1] - a[j])
        out.append(a[0])
    return out


@lru_cache(None)
def moments(n):
    b = bernoulli_numbers(2 * n + 2)
    out = [F((-1) ** k * (2 * k + 3) * (2 ** (2 * k + 2) - 1), 2)
           * b[2 * k + 2] for k in range(n + 1)]
    assert all(v > 0 and v.denominator == 4 and v.numerator % 2 for v in out)
    return tuple(out)


@lru_cache(None)
def wilson_polynomial(degree, alpha):
    """Ascending coefficients of 3F2(-d,1-i sqrt(t),1+i sqrt(t);a+1,2;1)."""
    out = [F(0)] * (degree + 1)
    product = [1]
    poch = F(1)
    for k in range(degree + 1):
        if k:
            product = [k * k * product[0]] + [product[j - 1] + k * k * product[j]
                       for j in range(1, k)] + [product[-1]]
            poch *= alpha + k
        scale = F((-1) ** k * comb(degree, k), factorial(k + 1)) / poch
        for j, coeff in enumerate(product):
            out[j] += scale * coeff
    assert len(out) == degree + 1 and out[-1] != 0
    return tuple(out)


def polyval(coeffs, x):
    result = F(0)
    for coeff in reversed(coeffs):
        result = result * x + coeff
    return result


@lru_cache(None)
def pade_type(degree, p, alpha):
    v = wilson_polynomial(degree, alpha)
    den = tuple(reversed(v))
    mu = moments(degree + p)
    num = tuple(sum((den[j] * mu[k-j] for j in range(min(degree, k) + 1)), F(0))
                for k in range(degree + p + 1))
    return num, den


def approximant_from_polys(n, a, num, den):
    aa = a + n
    y = -1 / (aa * aa)
    rational_g = polyval(num, y) / polyval(den, y)
    tail = F(1, 2) / aa ** 3 + rational_g / aa ** 4
    partial = sum((F((-1) ** k) / (a + k) ** 3 for k in range(n)), F(0))
    return partial + (-1) ** n * tail


def approximant(n, a, degree, p, alpha):
    return approximant_from_polys(n, a, *pade_type(degree, p, alpha))


def to_decimal(x):
    if isinstance(x, F):
        return D(x.numerator) / D(x.denominator)
    return D(x)


def constants(precision):
    getcontext().prec = precision
    eps = D(10) ** (-precision + 15)
    def atani(n):
        x = D(1) / n
        xx = x * x
        term = x
        answer = x
        k = 0
        while abs(term) > eps:
            k += 1
            term *= -xx
            answer += term / (2 * k + 1)
        return answer
    pi = 16 * atani(5) - 4 * atani(239)
    zeta = D(0)
    k = 0
    while True:
        k += 1
        term = D(1) / (D(k) ** 3 * comb(2*k, k))
        zeta += term if k % 2 else -term
        if term < eps:
            break
    zeta *= D(5) / 2
    return 3 * zeta / 4, pi ** 3 / 4


def logabs(x):
    return float(abs(x).ln()) if x else None


def paired_metrics(n, a, b, x, y, exact=False):
    common = lcm(a.denominator, b.denominator)
    aa = int(a * common)
    bb = int(b * common)
    cancel = gcd(aa, bb)
    primitive_a = aa // cancel
    primitive_b = bb // cancel
    err_x = x - to_decimal(a)
    err_y = y - to_decimal(b)
    common_err_x = D(common) * err_x
    common_err_y = D(common) * err_y
    tau = x / y
    primitive_value = D(primitive_b) * tau - D(primitive_a)
    data = {
        "n": n,
        "log_den_x/n": logabs(D(a.denominator)) / n,
        "log_den_y/n": logabs(D(b.denominator)) / n,
        "log_common_den/n": logabs(D(common)) / n,
        "log_common_content/n": logabs(D(cancel)) / n,
        "log_raw_error_x/n": logabs(err_x) / n,
        "log_raw_error_y/n": logabs(err_y) / n,
        "log_common_error_x/n": logabs(common_err_x) / n,
        "log_common_error_y/n": logabs(common_err_y) / n,
        "log_primitive_value/n": logabs(primitive_value) / n,
        "log_primitive_height/n": logabs(D(max(abs(primitive_a), abs(primitive_b)))) / n,
        "primitive_sign": 1 if primitive_value > 0 else -1,
        "primitive_degree": 1 if primitive_b else 0,
        "error_x_sign": 1 if err_x > 0 else -1,
        "error_y_sign": 1 if err_y > 0 else -1,
    }
    if exact:
        data.update({"approx_x": str(a), "approx_y": str(b),
                     "common_den": str(common), "primitive_a": str(primitive_a),
                     "primitive_b": str(primitive_b)})
    return data


def probe(n, degree, p, alpha, x, y, exact=False):
    a = approximant(n, F(1), degree, p, alpha)
    b = approximant(n, F(1, 2), degree, p, alpha)
    data = paired_metrics(n, a, b, x, y, exact)
    data.update({"degree": degree, "p": p, "alpha": str(alpha)})
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ns", default="1,2,4,8,12,16,24,32")
    parser.add_argument("--r", default="1")
    parser.add_argument("--p", type=int, default=1)
    parser.add_argument("--alpha", default=None)
    parser.add_argument("--precision", type=int, default=500)
    parser.add_argument("--exact", action="store_true")
    args = parser.parse_args()
    alpha = F(args.alpha) if args.alpha is not None else F(args.p + 4)
    r = F(args.r)
    x, y = constants(args.precision)
    for n in map(int, args.ns.split(",")):
        degree = n * r
        if degree.denominator != 1:
            continue
        result = probe(n, int(degree), args.p, alpha, x, y, args.exact)
        print(json.dumps(result, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
