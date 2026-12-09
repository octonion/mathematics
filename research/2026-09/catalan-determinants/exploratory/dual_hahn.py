"""Exact Gaussian approximants from the Catalan continuous dual Hahn measure."""
from fractions import Fraction
from math import gcd
import mpmath as mp
import json, time

def gaussian_approx(n: int, j: int):
    """Return S_j + (-1)^j F_n(j)/4 exactly as a Fraction."""
    if n < 1 or j < 1: raise ValueError('n,j must be positive')
    d0,d1=1,4*j*j+3
    e0,e1=0,1
    for k in range(1,n):
        b=4*j*j+8*k*k+8*k+3
        d0,d1=d1,b*d1-16*k**4*d0
        e0,e1=e1,b*e1-16*k**4*e0
    sj=sum((Fraction((-1)**k,(2*k+1)**2) for k in range(j)),Fraction(0))
    return sj+(-1)**j*Fraction(e1,2*d1)

if __name__=='__main__':
    results=[]
    for n in [10,20,40,80,160]:
        for j in sorted(set([1,n//10,n//4,n//2,n,2*n,4*n])):
            tick=time.time();c=gaussian_approx(n,j)
            digits=len(str(c.denominator));mp.mp.dps=digits+max(150,3*n)
            err=abs(c.denominator*mp.catalan-c.numerator)
            row={'n':n,'j':j,'denominator_digits':digits,'log_integer_form':float(mp.log(err)),'rate_n':float(mp.log(err)/n),'log_rational_error':float(mp.log(err/c.denominator))}
            print(row,flush=True);results.append(row)
    with open('dual_hahn.json','w') as f:json.dump(results,f,indent=2)
