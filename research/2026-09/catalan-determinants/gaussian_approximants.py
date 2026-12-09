#!/usr/bin/env python3
"""Exact rational Gaussian approximants to Catalan, with interval certificates.

All rational approximants and all enclosures use exact arithmetic.
Odd pole j gives an upper approximant, even j a lower approximant.
This does not establish irrationality.
"""
from fractions import Fraction
import json
from pathlib import Path
from catalan_determinants import catalan_interval,evaluate_interval,rational_log_interval,ceil_div

def approximant(n: int, j: int) -> Fraction:
    if n < 1 or j < 1:
        raise ValueError('n,j must be positive')
    d0,d1=1,4*j*j+3
    e0,e1=0,1
    for k in range(1,n):
        b=4*j*j+8*k*k+8*k+3
        d0,d1=d1,b*d1-16*k**4*d0
        e0,e1=e1,b*e1-16*k**4*e0
    partial=sum((Fraction((-1)**k,(2*k+1)**2) for k in range(j)),Fraction(0))
    return partial+(-1)**j*Fraction(e1,2*d1)

def enclose_log(l,u,S):
    assert l>0
    low,_=rational_log_interval(l,S)
    _,high=rational_log_interval(u,S)
    unit=10**6
    return [low.numerator*unit//low.denominator,
            ceil_div(high.numerator*unit,high.denominator)]

if __name__=='__main__':
    result=[]
    for n,j in [(40,20),(80,40),(160,80),(40,1),(80,1),(160,1),(40,2),(80,2),(160,2)]:
        a=approximant(n,j)
        L,U,S=catalan_interval(a.denominator.bit_length()+600)
        # (-1)^j (den*C-num)>0, proved by the Gaussian error formula.
        l,u,_=evaluate_interval([(-1)**j*a.denominator,-(-1)**j*a.numerator],L,U,S)
        row={'n':n,'j':j,'numerator':a.numerator,'denominator':a.denominator,
             'denominator_decimal_digits':len(str(a.denominator)),
             'side':'upper' if j%2 else 'lower',
             'log_positive_integer_form_interval_millionths':enclose_log(l,u,S),
             'log_rational_error_interval_millionths':enclose_log(l,u,S*a.denominator),
             'log_interval_denominator':10**6,
             'integer_form_above_one_certified':l>S}
        print({k:v for k,v in row.items() if k not in ['numerator','denominator']},flush=True)
        result.append(row)
    out=Path(__file__).parent/'results'/'gaussian_certificates.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result,indent=2))
