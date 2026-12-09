"""Shared-q positive square construction using two adjacent Wilson polynomials.

Let a=n+1, b=n+1/2. Choose S with a S(-a^2)=b S(-b^2).
The two exact linear forms have a common coefficient q before clearing
denominators, and their error eliminant has a fixed sign.
"""
from wilson_paired_probe import (F, D, wilson_polynomial, moments, polyval,
                                 constants, to_decimal, logabs, paired_metrics)
from math import lcm, gcd
from functools import reduce
import argparse
import json


def primitive_polynomial(coeffs):
    den = lcm(*(c.denominator for c in coeffs))
    ints = [int(c * den) for c in coeffs]
    content = reduce(gcd, ints)
    ints = [c // content for c in ints]
    if ints[-1] < 0:
        ints = [-c for c in ints]
    return tuple(ints)


def coupled_polynomial(n, degree, alpha):
    assert degree >= 1
    a, b = F(n + 1), F(2*n + 1, 2)
    vd = wilson_polynomial(degree, alpha)
    vl = wilson_polynomial(degree - 1, alpha)
    dd = a * polyval(vd, -a*a) - b * polyval(vd, -b*b)
    dl = a * polyval(vl, -a*a) - b * polyval(vl, -b*b)
    ss = [dl * c - dd * (vl[j] if j < degree else 0)
          for j, c in enumerate(vd)]
    ss = primitive_polynomial(ss)
    assert a * polyval(ss, -a*a) == b * polyval(ss, -b*b)
    assert polyval(ss, -a*a) != 0
    return ss


def squared(coeffs):
    answer = [0] * (2 * len(coeffs) - 1)
    for i, a in enumerate(coeffs):
        for j, b in enumerate(coeffs):
            answer[i+j] += a*b
    return tuple(answer)


def polynomial_quotient(coeffs, x):
    """Ascending quotient of (P(t)-P(x))/(t-x)."""
    out = [F(0)] * (len(coeffs) - 1)
    value = F(coeffs[-1])
    for j in range(len(out)-1, -1, -1):
        out[j] = value
        value = coeffs[j] + x * value
    assert value == polyval(coeffs, x)
    return tuple(out)


def exact_forms(n, s):
    v = squared(s)
    mu = moments(len(v) - 2)
    a, b = F(n + 1), F(2*n + 1, 2)
    sa = polyval(s, -a*a)
    sb = polyval(s, -b*b)
    q = a*a*sa*sa
    assert q == b*b*sb*sb and q > 0
    rational_numerators = []
    for initial, shift, val in [(F(1), a, sa), (F(1,2), b, sb)]:
        quot = polynomial_quotient(v, -shift*shift)
        integral = sum((c*m for c,m in zip(quot, mu)), F(0))
        partial = sum((F((-1)**k)/(initial+k)**3 for k in range(n)), F(0))
        rational_numerators.append(q*partial + (-1)**n*(val*val/(2*shift)-integral))
    aa, bb = rational_numerators
    common_den = lcm(q.denominator, aa.denominator, bb.denominator)
    ints = [int(v*common_den) for v in [q,aa,bb]]
    content = reduce(gcd, ints)
    primitive = tuple(v//content for v in ints)
    return q, aa, bb, primitive


def probe(n, degree, alpha, x, y, exact=False):
    ss = coupled_polynomial(n, degree, alpha)
    q, aa, bb, primitive = exact_forms(n, ss)
    q0, a0, b0 = primitive
    a = n + 1
    odd = 2*n + 1
    c = 4*n + 3
    ell = polyval(ss, -F(a*a)) / (odd*c)
    assert ell.denominator == 1
    ell = int(ell)
    assert q == a*a*odd*odd*c*c*ell*ell
    form_den = lcm(q.denominator, aa.denominator, bb.denominator)
    form_content = reduce(gcd, [int(z*form_den) for z in (q,aa,bb)])
    ell_cancel = gcd(form_content, ell*ell)
    rx, ry = aa/q, bb/q
    result = paired_metrics(n, rx, ry, x, y, exact)
    result.update({"kind": "coupled_square_wilson", "degree": degree,
                   "alpha": str(alpha),
                   "log_primitive_S_height/n": logabs(D(max(map(abs,ss))))/n,
                   "log_original_q/n": logabs(to_decimal(q))/n,
                   "log_integer_q/n": logabs(D(q0))/n,
                   "log_integer_error_x/n": logabs(D(q0)*x-D(a0))/n,
                   "log_integer_error_y/n": logabs(D(q0)*y-D(b0))/n,
                   "ell_digits": len(str(abs(ell))),
                   "log_abs_ell/n": logabs(D(ell))/n,
                   "log_form_den/n": logabs(D(form_den))/n,
                   "log_form_content/n": logabs(D(form_content))/n,
                   "log_cancelled_ell_square/n": logabs(D(ell_cancel))/n,
                   "log_uncancelled_ell_square/n": logabs(D(ell*ell//ell_cancel))/n,
                   "S_in_Z_4t": all(c % 4**j == 0 for j,c in enumerate(ss)),
                   "expected_primitive_sign": (-1)**n,
                   "q_is_integer": q.denominator == 1})
    assert result["primitive_sign"] == (-1)**n
    assert result["error_x_sign"] == (-1)**n
    assert result["error_y_sign"] == (-1)**n
    if exact:
        result.update({"S": [str(c) for c in ss], "q": str(q), "A": str(aa),
                       "B": str(bb), "ell": str(ell), "form_den": str(form_den),
                       "form_content": str(form_content),
                       "ell_square_content_gcd": str(ell_cancel),
                       "primitive_triple": list(map(str,primitive))})
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--ns", default="1,2,4,8,12")
    parser.add_argument("--r", default="1")
    parser.add_argument("--alpha", default="2")
    parser.add_argument("--precision", type=int, default=700)
    parser.add_argument("--exact", action="store_true")
    args=parser.parse_args()
    x,y=constants(args.precision)
    for n in map(int,args.ns.split(",")):
        d=n*F(args.r)
        if d.denominator != 1: continue
        print(json.dumps(probe(n,int(d),F(args.alpha),x,y,args.exact),sort_keys=True),flush=True)


if __name__ == "__main__":
    main()
