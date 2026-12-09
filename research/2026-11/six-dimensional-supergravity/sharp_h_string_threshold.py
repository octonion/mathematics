#!/usr/bin/env python3
"""Exact audit of the H-charge threshold for the specified repeated 11D block.

This checks a theorem about an explicit odd unimodular lattice embedding, not
about every embedding of the same spectrum and not about existence of BPS
states. The theorem is:

For ell >= 1, let b0=(3;1^(11 ell)) and let the gauge vectors have zero
temporal component and disjoint spatial copies of B below. An integral
future-null vector f with b0.f=2 and f.bi>=0 for every gauge vector exists
if and only if ell>=134. In the positive direction it can be chosen primitive
and with every level f.bi=0, so every one-string current-algebra budget passes.

Proof data checked below:
  a=(B B^T)^(-1) B 1, z=1-B^T a, Bz=0, ||z||^2=1/15.
  If By=-k<=0, s=sum y, then ||y||^2>=15(s+a.k)^2.
  For k=0 the integer minimum at fixed s is
      g(s)=15s^2+2*(s mod 2).
  Indeed the real minimizer is (s/2)q2, with eight half-integral
  coordinates when s is odd. The nearest integer kernel vectors attain
  the extra squared distance 2. For k!=0 and s>=1, a.k>=1/5 makes the
  real lower bound exceed g(s). Thus, for every integer y with By<=0,
      ||y||^2>=17s,  ||y||^2>=43s-26.
  Negative s make these affine bounds trivial.

For f=(t;y_1,...,y_ell), t>=1, sum s_j=3t-2 and sum||y_j||^2=t^2.
The first affine bound rules out 1<=t<=50. Cauchy-Schwarz gives
15(3t-2)^2<=ell*t^2. For ell<=133 this rules out t>=90, since the
difference at ell133 is 2t(t-90)+60>0. For 51<=t<=89 the second affine
bound would require p(t)=t^2-129t+3544>=0, but p is convex and its endpoint
values are -434 and -16. This proves nonexistence for ell<=133.

For ell134 take t90 and 134 copies of q2, with 5r, 2r, r added to three
copies, where r has entries +1,-1 in positions 8,9. The spatial sum is268
and squared norm134*60+(25+4+1)*2=8100. Pad with zero copies for ell>134.

A sharper endpoint statement: at ell134 the ONLY possible time components
are t89,t90,t91, and every one has a primitive zero-level witness. All
adjacent secants of g give affine cuts valid for every integer By<=0.
The next two are norm_squared>=77s-94 and >=103s-172. Along with the
first two and the universal projection bound, they exclude every t except
89,90,91; the exact quadratic endpoint certificates are checked below.
For t89 use 131 q2 blocks and three q1 blocks, then add 2r and r to two
q2 blocks. For t91 use 131 q2 blocks and three (q2+q1) blocks, and the
same corrections. The extra norm in each case is 10.

For any ell<135 the projection gives an intrinsic finite time bound:
  (135-ell)t^2-180t+60<=0,
  t <= floor((90+sqrt(60ell))/(135-ell)).
This is not a chosen coordinate cutoff.

With prescribed nonnegative level vectors k_j, put G=B B^T,
rho=sum_j a.k_j, kappa=sum_j k_j^T G^(-1) k_j, c=2-rho,
D=135-ell. Orthogonal projection sharpens the necessary condition to
  D*t^2-90*c*t+15*c^2+ell*kappa<=0.
If ell<135, necessarily rho<2, total sum of levels<=9, and
  (45*c-sqrt(ell*(15*c^2-D*kappa)))/D <= t
  <= (45*c+sqrt(ell*(15*c^2-D*kappa)))/D.
An imaginary discriminant certifies infeasibility. Every quantity before
taking the square root is rational and can be checked with exact arithmetic.

Physical use: H-string existence and nonnegative gauge levels are explicit
additional hypotheses, e.g. arXiv:2411.19155 and arXiv:2607.05496. The
lattice-charge construction is NOT evidence that the corresponding state
is BPS or that the complete tensor cone is consistent.
"""

from fractions import Fraction as F
from functools import reduce
from math import gcd
import json


B = [
    [2, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
    [-1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1],
    [0, -1, 0, 1, 0, 0, 0, 0, 0, 1, 0],
    [0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0],
    [0, 0, -1, 0, 1, 0, 0, 0, 0, 0, 1],
    [0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0],
]
A = [F(5, 6), F(3, 5), F(2, 5), F(1, 5), F(2, 5), F(1, 5)]
Q2 = [-2, -1, -1, -1, -1, -1, -1, 5, 5, 0, 0]
Q1 = [-1, 0, -1, 0, -1, 0, -1, 2, 3, 0, 0]
R = [0, 0, 0, 0, 0, 0, 0, 1, -1, 0, 0]
CHECKS = []


def dot(x, y):
    if len(x) != len(y):
        raise ValueError("Dimension mismatch")
    return sum(a*b for a, b in zip(x, y))


def require(condition, message):
    if not condition:
        raise AssertionError(message)
    CHECKS.append(message)


def matvec(m, x):
    return [dot(row, x) for row in m]


def kernel_minimizer(s):
    m, odd = divmod(s, 2)
    return [m*a + odd*b for a, b in zip(Q2, Q1)]


def witness(ell, t=90):
    if ell < 134:
        raise ValueError("Construction requires ell>=134")
    blocks = [Q2[:] for _ in range(134)] + [[0]*11 for _ in range(ell-134)]
    if t == 89:
        blocks[131:134] = [Q1[:] for _ in range(3)]
        multipliers = [2, 1]
    elif t == 90:
        multipliers = [5, 2, 1]
    elif t == 91:
        blocks[131:134] = [[a+b for a, b in zip(Q2, Q1)] for _ in range(3)]
        multipliers = [2, 1]
    else:
        raise ValueError("The explicit witness supports t89,t90,t91")
    for index, multiplier in enumerate(multipliers):
        blocks[index] = [a+multiplier*b for a, b in zip(blocks[index], R)]
    spatial = [x for block in blocks for x in block]
    levels = [-x for block in blocks for x in matvec(B, block)]
    require(sum(spatial) == 3*t-2, f"ell{ell}, t{t}: b0.f=2")
    require(dot(spatial, spatial) == t*t, f"ell{ell}, t{t}: f null")
    require(all(k == 0 for k in levels), f"ell{ell}, t{t}: every gauge level zero")
    require(reduce(gcd, [t] + [abs(x) for x in spatial]) == 1,
            f"ell{ell}, t{t}: primitive f")
    return {"ell": ell, "T": 11*ell, "time_component": t,
            "spatial_sum": sum(spatial), "spatial_squared_norm": dot(spatial, spatial),
            "b0_dot_f": 3*t-sum(spatial), "gauge_levels_all_zero": True,
            "primitive": True}


def main():
    z = [1-sum(A[i]*B[i][j] for i in range(6)) for j in range(11)]
    gram = [[dot(x, y) for y in B] for x in B]
    require(matvec(gram, A) == [sum(row) for row in B], "A solves Gram system")
    require(matvec(B, z) == [0]*6, "B z=0")
    require(dot(z, z) == F(1, 15), "z norm1/15")
    require([30*x for x in z] == Q2, "q2=30z")
    require(matvec(B, Q1) == [0]*6 and sum(Q1) == 1 and dot(Q1, Q1) == 17,
            "q1 attains odd minimum")
    require(matvec(B, R) == [0]*6 and sum(R) == 0 and dot(R, R) == 2,
            "r is zero-sum kernel root")
    require(dot(Q2, R) == 0, "q2 perpendicular to r")
    require(sum(x % 2 != 0 for x in Q2) == 8,
            "real minimizer has eight half-integer coordinates at odd s")
    # The formula is symbolic; these evaluations check the implementation.
    for s in [-7, -2, -1, 0, 1, 2, 3, 8]:
        y = kernel_minimizer(s)
        require(matvec(B, y) == [0]*6 and sum(y) == s,
                f"s{s}: minimizer is in the required fiber")
        require(dot(y, y) == 15*s*s+2*(s % 2), f"s{s}: exact minimum formula")
    # Convex quadratics attain their maximum on a compact interval at endpoints.
    require(1**2-51*1+34 == -16 and 50**2-51*50+34 == -16,
            "first exclusion interval endpoints")
    require(15*(3*90-2)**2-133*90**2 == 60,
            "projection bound excludes t90")
    require(51**2-129*51+3544 == -434 and 89**2-129*89+3544 == -16,
            "middle exclusion interval endpoints")
    require(51**2-129*51+3570 == -408 and 88**2-129*88+3570 == -38,
            "ell134: second affine cut excludes t51 through t88")
    require(92**2-231*92+12750 == -38 and 139**2-231*139+12750 == -38,
            "ell134: third affine cut excludes t92 through t139")
    require(140**2-309*140+23254 == -406 and 179**2-309*179+23254 == -16,
            "ell134: fourth affine cut excludes t140 through t179")
    require(180**2-180*180+60 == 60,
            "ell134: projection excludes t180 and larger")
    cases = [witness(134, t) for t in [89, 90, 91]] + [witness(273)]
    print(json.dumps({
        "theorem": "The specified repeated embedding admits an integral future-null H-type charge with nonnegative gauge levels iff ell>=134.",
        "status": "Exact algebraic certificate; BPS-state existence and full quantum consistency are not certified.",
        "checks_passed": len(CHECKS),
        "q2": Q2, "q1": Q1, "r": R,
        "kernel_minimum": "15*s^2+2*(s mod 2)",
        "affine_integer_cuts": ["norm_squared>=17*s", "norm_squared>=43*s-26",
                                "norm_squared>=77*s-94", "norm_squared>=103*s-172"],
        "nonexistence_for_ell_at_most": 133,
        "possible_time_components_at_ell134": [89, 90, 91],
        "witnesses": cases,
        "sources": ["https://arxiv.org/abs/2507.20949", "https://arxiv.org/abs/2411.19155", "https://arxiv.org/abs/2607.05496"],
    }, indent=2))


if __name__ == "__main__":
    main()
