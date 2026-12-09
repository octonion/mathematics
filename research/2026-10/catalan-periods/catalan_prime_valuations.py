#!/usr/bin/env python3
"""Exact rational coefficients and prime valuations of Eskandari's Catalan family.

I_eps(s,m,n) = 4^s integral_Delta f^(n+s)*h^m/g^(2s+2m+eps) dxdy,
with f=x^2*y^2, g=1-x^2-y^2, h=g^2-4*f, eps=0 or 1,
and nonnegative integers s,m,n. Write I_eps=a+b*Catalan.

Only the Python standard library is used. All arithmetic is exact.
The rational coefficients are computed using residue expressions for simple
poles, a boundary-corrected Stokes identity, Eskandari's recurrence for m>=1,
and the Pascal identity. These are structural coefficient choices provided by
the de Rham splitting in Eskandari--Murty--Nemoto.

References:
  Eskandari--Murty--Nemoto, arXiv:2510.20648, Sections 8--9.
  Eskandari, arXiv:2609.26308, Section 3.
"""
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial
import argparse

Q = Fraction

@lru_cache(None)
def first_type(k: int, ell: int) -> Fraction:
    """Boundary-reduced integral in EMN Lemma 8.2.1 (k>ell, 4|(k-ell))."""
    d = k - ell
    assert d > 0 and d % 4 == 0
    total = 0
    for q in range(1, d, 2):
        for t in range(ell + 1):
            D = d - q - 1 + 2 * (ell - t)
            E = q - 1 + 2 * t
            total += ((-1) ** ((q - 1) // 2) * comb(d, q)
                      * comb(ell, t) * factorial(D) * factorial(E)
                      * (2 * E - (k + ell - 2)))
    return Q(-total, d * factorial(k + ell))

@lru_cache(None)
def second_type(k: int) -> Fraction:
    """Polynomial integral in EMN Lemma 8.2.3."""
    return -sum((Q(comb(j, t) * factorial(2*t) * factorial(2*(j-t)),
                    factorial(2*j + 2))
                 for j in range(k) for t in range(j + 1)), Q(0))

@lru_cache(None)
def simple_pole(n: int) -> tuple[Fraction, Fraction]:
    """a+b*G = integral_Delta (x*y)^(2*n)/(1-x^2-y^2) dxdy."""
    b = Q(comb(2*n, n), 16**n)
    a = sum((Q((-1)**(n+j)*comb(2*n, j), 16**n)
             * first_type(4*n-2*j, 2*j) for j in range(n)), Q(0))
    a += b * second_type(2*n)
    return a, b

@lru_cache(None)
def plane_coeff(eps: int, m: int, n: int) -> tuple[Fraction, Fraction]:
    """Coefficients of I_eps(0,m,n)."""
    assert eps in (0,1) and m >= 0 and n >= 0
    if m == 0:
        if eps == 1:
            return simple_pole(n)
        return Q(factorial(2*n)**2, factorial(4*n+2)), Q(0)
    if eps == 0:
        if m == 1:
            # The m=0 limit of Corollary 3.3 IS NOT valid: the Stokes
            # boundary along x+y=1 supplies the factorial term below.
            aa, bb = plane_coeff(0, 0, n)
            cc, dd = plane_coeff(1, 0, n+1)
            boundary = Q(factorial(2*n+1)**2, factorial(4*n+3))
            return aa - boundary + 8*(n+1)*cc, bb + 8*(n+1)*dd
        prev = plane_coeff(0, m-1, n)
        prevprev = plane_coeff(0, m-2, n)
        shifted = plane_coeff(1, m-1, n+1)
        return tuple(((4*m-3)*prev[i] - 2*(m-1)*prevprev[i]
                      + 8*(n+1)*shifted[i])/(2*m-1)
                     for i in range(2))
    prev = plane_coeff(1, m-1, n)
    shifted = plane_coeff(0, m, n)
    return tuple(prev[i] - Q(2*n+1, 2*m)*shifted[i] for i in range(2))

@lru_cache(None)
def coefficients(eps: int, s: int, m: int, n: int) -> tuple[Fraction, Fraction]:
    """Both rational coefficients using the Pascal finite-difference identity."""
    assert eps in (0,1) and min(s,m,n)>=0
    return tuple(sum(((-1)**j * comb(s,j) * plane_coeff(eps,m+j,n)[i]
                      for j in range(s+1)),Q(0)) for i in range(2))

def residue_b(eps: int, s: int, m: int, n: int) -> Fraction:
    """Independent binomial sum for the G coefficient (Theorem A)."""
    assert eps in (0,1) and min(s,m,n)>=0
    total = Q(0)
    for j in range(m+1):
        N = n+s+j
        k = 2*(s+j)+eps-1
        if 0 <= k <= 2*N:
            total += Q((1 if eps else -1)*4**s * comb(m,j)*(-4)**j
                       *comb(2*N,k)*comb(2*N,N),16**N)
    return total

def v_p_fraction(r: Fraction, p: int) -> int | None:
    """Exact p-adic valuation; None for zero."""
    if not r:
        return None
    assert p >= 2
    a,b=abs(r.numerator),r.denominator
    v=0
    while a%p==0:
        a//=p;v+=1
    while b%p==0:
        b//=p;v-=1
    return v

def digit_sum2(n: int) -> int:
    return n.bit_count()

def predicted_v2_b(eps: int, s: int, m: int, n: int) -> int | None:
    """Theorem B: exact v2 of the G coefficient."""
    t=s+m
    if eps==0 and t==0:
        return None
    base = digit_sum2(n)+digit_sum2(t)-(4*n+2*s+2*m)
    return base if eps==1 else base+1+(t & -t).bit_length()-1

def verify(max_s: int=4,max_m: int=5,max_n: int=5):
    for s in range(max_s+1):
        for m in range(max_m+1):
            for n in range(max_n+1):
                for eps in (0,1):
                    a,b = coefficients(eps,s,m,n)
                    assert b==residue_b(eps,s,m,n),(eps,s,m,n,b,residue_b(eps,s,m,n))
                    assert v_p_fraction(b,2)==predicted_v2_b(eps,s,m,n)
                    # Every G coefficient is a dyadic rational.
                    assert b.denominator & (b.denominator-1)==0
    return True

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--eps',type=int,default=1,choices=(0,1))
    parser.add_argument('--s',type=int,default=0)
    parser.add_argument('--m',type=int,default=2)
    parser.add_argument('--n',type=int,default=2)
    parser.add_argument('--primes',type=int,nargs='*',default=[2,3,5,7,11,13])
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    if args.verify:
        verify()
        print('All exact coefficient and valuation tests passed.')
    a,b=coefficients(args.eps,args.s,args.m,args.n)
    print(f'I_{args.eps}({args.s},{args.m},{args.n}) = ({a}) + ({b}) G')
    print('Residue coefficient matches:',b==residue_b(args.eps,args.s,args.m,args.n))
    print('Prime valuations (a,b):')
    for p in args.primes:
        print(f'  p={p}: ({v_p_fraction(a,p)}, {v_p_fraction(b,p)})')
    print('Predicted v_2(b):',predicted_v2_b(args.eps,args.s,args.m,args.n))
