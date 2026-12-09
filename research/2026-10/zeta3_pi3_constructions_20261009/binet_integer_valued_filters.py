"""Focused shape tests in the odd-square integer-valued Newton basis.

C_d(z) = prod_{j<d}(z+(2j+1)^2)/(4^d (2d)!).
Each integer combination C_d +/- C_{d-1} and C_d +/- 1 has the
maximal uniform node-value divisor after monic integer normalization.
Their primitive determinant still depends on the shape, not this divisor.
"""
import json
from math import factorial
from pathlib import Path
import binet_polynomial_filters as b

def numerator(j):
    return b.roots_poly([(2*k+1)**2 for k in range(j)])

def denominator(j):
    return 4**j*factorial(2*j)

def combination(d,j,sign):
    a=numerator(d)
    c=numerator(j)
    multiple=sign*(denominator(d)//denominator(j))
    for k,v in enumerate(c):
        a[k]+=multiple*v
    return a

if __name__=='__main__':
    N=8
    cases=[('iv_degree1_plus',[9,1]),('iv_degree1_minus',[-7,1])]
    for sign in [-1,1]:
        suffix='minus' if sign<0 else 'plus'
        cases.append(('iv_d4_adjacent_'+suffix,combination(4,3,sign)))
        cases.append(('iv_d4_constant_'+suffix,combination(4,0,sign)))
    rows=[b.evaluate(N,name,S) for name,S in cases]
    (b.BASE_DIR/'binet_integer_valued_results.json').write_text(json.dumps(rows,indent=2))
