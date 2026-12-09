#!/usr/bin/env python3
"""Finite-precision sanity checks of the proved odd-prime distribution identity.

These checks supplement, and do not replace, the proof in RESEARCH_NOTE.md.
Uses rational arithmetic; each residual is checked for divisibility by p^8.
"""
from fractions import Fraction as F
import sympy as s

def parity(n): return 1 if n%2==0 else -1

def S(n): return sum((F(parity(k),(2*k+1)**2) for k in range(n)),F(0))

def an(pole,terms):
    pole=F(pole)
    return -sum((F((k+1)*int(s.euler(k)),2**(k+1))/pole**(k+2) for k in range(terms)),F(0))

def vp(q,p):
    if not q:return 10**9
    a,b=abs(q.numerator),q.denominator;v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v

if __name__=='__main__':
    count=0
    for p in [3,5,7,11,13]:
        h=(p-1)//2;delta=parity(h)
        C=sum((parity(a+h)*an(F(-a,p),18) for a in range(-h,h+1) if a),F(0))
        yc=delta*C/4;yx=delta*p*p
        for r in range(-2*p,2*p+1):
            constant=F(0);coeff=F(0)
            for a in range(-h,h+1):
                eps=parity(a+h);q=F(r-a,p)
                if q.denominator==1:
                    rr=q.numerator
                    constant+=eps*(-4*parity(rr)*(yc-S(abs(rr))))
                    coeff+=eps*(-4*parity(rr)*yx)
                else:constant+=eps*an(q,18)
            constant/=p*p;coeff/=p*p
            expected_const=4*parity(r)*S(abs(r))
            expected_coeff=-4*parity(r)
            assert coeff==expected_coeff
            assert vp(constant-expected_const,p)>=8
            count+=1
    print(f'Passed {count} integer-pole distribution checks modulo p^8, p=3,5,7,11,13.')
