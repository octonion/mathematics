"""Exact intermediate experiment: positive alternating-Lerch Gram determinants.

Uses the independent barycentric construction with u_(2j)=2j+1/2,
u_(2j+1)=2j+1 and the positive csch measure.  Coordinates z=4t.
The returned primitive variable is h=28*zeta(3)/pi**3.
"""
from fractions import Fraction as F
from math import comb
import importlib.util
from pathlib import Path
import json
import sys

_spec = importlib.util.spec_from_file_location(
    "base", str(Path(__file__).with_name("odd_hankel_probe.py")))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)


def bernoulli(n):
    out = [F(1)]
    for m in range(1, n + 1):
        out.append(-sum((F(comb(m + 1, k)) * out[k]
                         for k in range(m)), F(0)) / (m + 1))
    return out


def horner(coeffs, x):
    value = F(0)
    for c in reversed(coeffs):
        value = value * x + c
    return value


def make_moments(N, coeffs=(1,), start=0):
    coeffs = [F(c) for c in coeffs]
    while len(coeffs) > 1 and coeffs[-1] == 0:
        coeffs.pop()
    assert any(coeffs)
    degree = len(coeffs) - 1
    pairs = N + degree + 1
    vv = [v for j in range(start, start + pairs) for v in (4*j+1, 4*j+2)]
    xx = [-v*v for v in vv]
    ss = []
    for i, x in enumerate(xx):
        den = F(1)
        for j, y in enumerate(xx):
            if i != j:
                den *= x - y
        ss.append(F(x*x) * horner(coeffs, x)**2 / den)
    max_moment = max(0, 2*N-3)
    bb = bernoulli(2*max_moment+2)
    mm = [F(2*k+3, 2) * (2**(2*k+2)-1) * abs(bb[2*k+2]) * 4**k
          for k in range(max_moment+1)]
    # The alternating measure has moments in (1/4)Z; after z=4t,
    # all positive-order polynomial moments are integers.
    assert all((4*m).denominator == 1 for m in mm)
    assert all(m.denominator == 1 for m in mm[1:])
    cc = []
    for i, v in enumerate(vv):
        shift = (v-1)//2 if i % 2 == 0 else (v-2)//2
        assert shift % 2 == 0
        a = F(1,2) if i % 2 == 0 else F(1)
        tail = sum((F((-1)**k) / (a+k)**3 for k in range(shift)), F(0))
        cc.append(tail/16 + F(1, 4*v**3))
    result = []
    for power in range(2*N-1):
        rational_even = F(0)
        rational_odd = F(0)
        for i, (v,x,s,c) in enumerate(zip(vv,xx,ss,cc)):
            quotient = sum((F(x**(power-1-e))*mm[e]
                            for e in range(power)), F(0))
            term = s*(quotient/F(v*v) - c*x**power)
            if i % 2 == 0:
                rational_even -= term
            else:
                rational_odd -= term
        # rho=Y/X=28/(3h).  Multiplication by 3h produces a
        # rational matrix affine in h, with positive value at h0.
        result.append([28*rational_odd, 3*rational_even])
    return result


def run(N, coeffs=(1,), start=0, prec=350):
    ms = make_moments(N, coeffs, start)
    previous = base.moments
    base.moments = lambda *args, **kwargs: ms
    try:
        row, ints = base.run(start, len(coeffs)-1, N, prec, True)
        row.update({"family":"alternating_positive", "S":[str(F(c)) for c in coeffs]})
        print(json.dumps({"detail":row}), flush=True)
        return row, ints
    finally:
        base.moments = previous


if __name__ == "__main__":
    if len(sys.argv) > 1:
        run(int(sys.argv[1]), tuple(F(x) for x in sys.argv[2:]) or (1,))
    else:
        for N in (2,4,8,12):
            run(N)
