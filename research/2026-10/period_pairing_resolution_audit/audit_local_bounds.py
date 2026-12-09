"""Exact coefficientwise tests for the global denominator theorem.
Uses the previously supplied residue construction. No period evaluations.
"""
from pathlib import Path
import sys, math, json
from fractions import Fraction
import sympy as s
from sympy.polys.matrices import DomainMatrix
ROOT=Path(__file__).parent/'prior'
sys.path.insert(0,str(ROOT))
from biorthogonal_private_poles import build

def vint(n,p):
    n=abs(int(n)); v=0
    if not n:return 10**9
    while n%p==0:n//=p;v+=1
    return v

def vp(x,p):
    x=s.Rational(x);return vint(x.p,p)-vint(x.q,p)

def floor_log(p,n):
    ans=0
    while n>=p:n//=p;ans+=1
    return ans

def dk(k,B):
    z=[s.rf(s.Rational(k)+a,B)/s.factorial(B) for a in (s.Rational(1,4),s.Rational(3,4))]
    # Denominators of these generalized binomials are powers of 2.
    assert all(int(x.q)&(int(x.q)-1)==0 for x in z)
    return math.lcm(*(int(x.p) for x in z))

def exponent(B,p,denpars=1):
    h=B-1;A=h+2*B-1
    extra=h*vint(denpars,p)
    if p==2:return extra+h*max(0,floor_log(2,A)-3)
    if p<=A:
        return extra+3*h*floor_log(p,4*A)+2*sum(vint(dk(k,B),p) for k in range(h))
    j0=(p-p%4)//4
    if j0<h:
        e=3*h
    elif j0<=h+B-1:
        ell=max(0,min(h,j0-B+1))
        e=3*h-2*ell+min(h,2*ell)
    else:
        e=2*min(h,max(0,A-j0))
    return extra+e

def run():
    records=[]
    for B in range(2,11):
        for rho in (-1,0,1,2,s.Rational(2,3)):
            h=B-1;A=3*B-2
            T=build(h,B,rho)
            coeff=DomainMatrix.from_Matrix(-T).to_field().charpoly()
            coeff=[s.Rational(int(x.numerator),int(x.denominator)) for x in coeff]
            denpars=math.lcm(int(((1+s.Rational(rho))/2).q),int(((1-s.Rational(rho))/2).q))
            for p in s.primerange(2,4*A+12):
                bound=-exponent(B,p,denpars)
                observed=min(vp(x,p) for x in coeff)
                assert observed>=bound,(B,rho,p,observed,bound)
                records.append(dict(B=B,h=h,rho=str(rho),p=int(p),observed=int(observed),lower_bound=int(bound)))
    Path(__file__).with_name('local_bound_checks.json').write_text(json.dumps(records,indent=2))
    print('passed',len(records),'exact coefficientwise checks')

if __name__=='__main__':run()
