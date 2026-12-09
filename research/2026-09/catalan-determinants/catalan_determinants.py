#!/usr/bin/env python3
"""Exact Catalan moment determinants and rational interval certificates.

Requires Python 3.10+ and SymPy. No floating-point arithmetic is used by the
certifier. This is NOT a proof of the irrationality of Catalan's constant.

Run: python catalan_determinants.py --sizes 5 10 15 20 25 30 40 --output results
The output records primitive polynomial coefficients and rigorous intervals
for their logarithmic values at Catalan's constant.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
from functools import lru_cache
import json
from pathlib import Path
import sys
import sympy as s

X, t = s.symbols('X t')
if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)

@lru_cache(None)
def D(k: int) -> s.Poly:
    if k < 0:
        raise ValueError('k must be nonnegative')
    return s.Poly(s.prod(t+j*j for j in range(1,k+1)), t, domain=s.QQ)

@lru_cache(None)
def moment(e: int):
    if e < 0:
        raise ValueError('e must be nonnegative')
    return s.Rational((2*e+1)*(-1)**e*s.euler(2*e), 2**(2*e+1))

@lru_cache(None)
def partial_catalan(j: int):
    return sum((s.Rational((-1)**k, (2*k+1)**2) for k in range(j)), s.S.Zero)

def pencil(K: int, N: int = 0, r: int = 1):
    """Return exact A,B for nu_X(D_N^(2r) t^(i+j)/D_K), h=K-N."""
    if not (K > N >= 0 and r >= 1):
        raise ValueError('require K>N>=0 and r>=1')
    h = K-N
    den = D(K).exquo(D(N))
    W = D(N)**(2*r-1)
    nodes = list(range(N+1,K+1))
    residues = [W.eval(-j*j)/den.diff().eval(-j*j) for j in nodes]
    values = []
    numerator = W
    for k in range(2*h-1):
        quotient, _ = numerator.div(den)
        const = sum((v*moment(e[0]) for e,v in quotient.terms()), s.S.Zero)
        coeff = s.S.Zero
        for j,z in zip(nodes,residues):
            v = 4*(-1)**j*z*(-j*j)**k
            coeff += v
            const -= v*partial_catalan(j)
        values.append((const,coeff))
        numerator *= s.Poly(t,t)
    A = s.Matrix(h,h,lambda i,j: values[i+j][0])
    B = s.Matrix(h,h,lambda i,j: values[i+j][1])
    return A,B

def primitive_polynomial(K: int, N: int = 0, r: int = 1) -> s.Poly:
    """The primitive integer polynomial with the sign positive at Catalan."""
    A,B = pencil(K,N,r)
    # det(A+XB) / det B is the monic characteristic polynomial of -B^-1 A.
    # B is negative definite, so sign(det B)=(-1)^h.
    monic = s.Poly((-B.inv()*A).charpoly(X).as_expr(),X)
    signed = monic*((-1)**(K-N))
    return signed.clear_denoms()[1].primitive()[1]

def ceil_div(a: int, b: int) -> int:
    return -((-a)//b)

def catalan_interval(bits: int):
    """Return L,U,S with L/S <= Catalan <= U/S, width <= 2^-bits.

    Euler's transformation gives C=sum_{n>=0} b_n A_n / 2^(n+1), where
    b_n=4^n(n!)^2/(2n+1)!, A_n=sum_{k=0}^n 1/(2k+1).
    The factors b_n A_n are in (0,1], so the tail after T terms is <=2^-T.
    All updates and products below are rounded outwards with integers.
    """
    if bits < 32:
        raise ValueError('at least 32 bits required')
    precision, terms = bits+100, bits+20
    S = 1 << precision
    blo = bhi = alo = ahi = S
    lo = hi = 0
    for n in range(terms):
        dlo = blo*alo//S
        dhi = ceil_div(bhi*ahi,S)
        lo += dlo//(1 << (n+1))
        hi += ceil_div(dhi,1 << (n+1))
        factor, den = 2*(n+1), 2*n+3
        blo = blo*factor//den
        bhi = ceil_div(bhi*factor,den)
        alo += S//den
        ahi += ceil_div(S,den)
    hi += 1 << (precision-terms)
    assert (hi-lo)*(1 << bits) <= S
    return lo,hi,S

def evaluate_interval(coefficients: list[int], L: int, U: int, S: int):
    """Fixed-point outward interval Horner evaluation, including cancellation."""
    low = high = 0
    for c in coefficients:
        products = (low*L,low*U,high*L,high*U)
        low = min(products)//S+c*S
        high = ceil_div(max(products),S)+c*S
    return low,high,S

@lru_cache(None)
def log_unit_interval(r: F):
    """Exact atanh-series bounds for log(r), 1<=r<=2."""
    if not F(1) <= r <= F(2):
        raise ValueError('r outside [1,2]')
    z = (r-1)/(r+1)
    square = z*z
    term = z
    total = F(0)
    M = 64
    for k in range(M):
        total += 2*term/(2*k+1)
        term *= square
    remainder = 2*term/((2*M+1)*(1-square))
    return total,total+remainder

def rational_log_interval(numerator: int, denominator: int):
    """Exact bounds for log(numerator/denominator), both integers positive."""
    if numerator <= 0 or denominator <= 0:
        raise ValueError('logarithm requires positive arguments')
    k = numerator.bit_length()-denominator.bit_length()
    if k >= 0:
        a,b = numerator,denominator << k
    else:
        a,b = numerator << (-k),denominator
    if a < b:
        k -= 1
        a *= 2
    assert b <= a < 2*b
    Q = 1 << 160
    rl = F(a*Q//b,Q)
    ru = F(ceil_div(a*Q,b),Q)
    l,_ = log_unit_interval(rl)
    _,u = log_unit_interval(ru)
    l2,u2 = log_unit_interval(F(2))
    if k >= 0:
        return l+k*l2,u+k*u2
    return l+k*u2,u+k*l2

def v2(n: int) -> int:
    n = abs(n)
    if not n:
        raise ValueError('valuation of zero')
    return (n & -n).bit_length()-1

def certify(K: int, N: int, r: int, directory: Path):
    P = primitive_polynomial(K,N,r)
    cs = [int(c) for c in P.all_coeffs()]
    height = max(abs(c) for c in cs)
    bits = height.bit_length()+300
    L,U,S = catalan_interval(bits)
    pl,pu,_ = evaluate_interval(cs,L,U,S)
    assert pl > 0
    ll,_ = rational_log_interval(pl,S)
    _,uu = rational_log_interval(pu,S)
    unit = 10**6
    lower = (ll.numerator*unit)//ll.denominator
    upper = ceil_div(uu.numerator*unit,uu.denominator)
    polynomial_file = f'P_K{K}_N{N}_r{r}.json'
    (directory/polynomial_file).write_text(json.dumps({'coefficient_order':'descending','coefficients':cs},indent=2))
    row = {'K':K,'N':N,'r':r,'degree':P.degree(),
           'log_value_interval_millionths':[lower,upper],
           'log_interval_denominator':unit,
           'value_below_one_certified':pu < S,
           'value_above_one_certified':pl > S,
           'v2_leading_coefficient':v2(cs[0]),
           'v2_constant_coefficient':v2(cs[-1]),
           'height_decimal_digits':len(str(height)),
           'polynomial_file':polynomial_file}
    return row

def self_test():
    assert primitive_polynomial(1).as_expr() == 1-X
    assert s.expand(primitive_polynomial(2).as_expr()-(12*X-11)*(18*X-19)) == 0
    for K in range(1,6):
        _,B=pencil(K)
        assert B.det() == (-4)**K
    previous=s.Poly(0,t)
    current=s.Poly(1,t)
    ps=[]
    def mu(P):
        return sum((v*moment(e[0]) for e,v in P.terms()),s.S.Zero)
    for n in range(9):
        assert mu(current*current) == s.factorial(n)**4/2
        for old in ps:
            assert mu(current*old) == 0
        ps.append(current)
        nxt=s.Poly((t-s.Rational(8*n*n+8*n+3,4))*current.as_expr()-n**4*previous.as_expr(),t)
        previous,current=current,nxt
    for bits in [64,128,256]:
        l,u,S=catalan_interval(bits)
        # Compare with a deliberately elementary, independent alternating bound.
        low=sum((F((-1)**k,(2*k+1)**2) for k in range(1000)),F(0))
        high=low+F(1,2001**2)
        assert F(l,S)>low and F(u,S)<high

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sizes',nargs='+',type=int,default=[5,10,15,20,25,30,40])
    parser.add_argument('--output',type=Path,default=Path('results'))
    parser.add_argument('--damped',action='store_true',help='also certify (30,2,r), r=1,2,3, and (40,3,3)')
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    self_test()
    cases=[(K,0,1) for K in args.sizes]
    if args.damped:cases += [(30,2,r) for r in [1,2,3]] + [(40,3,3)]
    rows=[]
    for K,N,r in cases:
        row=certify(K,N,r,args.output);rows.append(row)
        print(json.dumps(row),flush=True)
        (args.output/'certificates.json').write_text(json.dumps(rows,indent=2))
