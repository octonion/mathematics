"""Rational enclosures of the explicit mixed-contour constant."""
from fractions import Fraction as F
import json
from pathlib import Path

def log_integer(x,N=100):
    q=F(x-1,x+1)
    lo=2*sum((q**(2*k+1)/F(2*k+1) for k in range(N)),F(0))
    rem=2*q**(2*N+1)/(F(2*N+1)*(1-q*q))
    return lo,lo+rem

def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):
    v=[x*y for x in a for y in b]
    return min(v),max(v)
def neg(a):return -a[1],-a[0]
def scale(a,x):return mul(a,(F(x),F(x)))
def inv(a):
    assert a[0]>0
    return 1/a[1],1/a[0]

def main():
    L2=log_integer(2);L3=log_integer(3)
    J=add(scale(L2,2),(-F(1),-F(1)))
    U=add(add(scale(L3,F(9,2)),scale(L2,-13)),(-F(3,2),-F(3,2)))
    U=add(U,neg(J));U=add(U,scale(mul(mul(J,J),inv(L2)),F(1,8)))
    assert U[1]<-F(59265,10000)
    assert U[0]>-F(59266,10000)
    prime=json.loads(Path(__file__).with_name('prime_sum_certificate.json').read_text())
    C=F(prime['C_B_squared'])
    assert C<F(319307,10000)
    out=dict(U_interval=[str(x) for x in U],U_decimal=[float(x) for x in U],
       combined_interval=[str(C+x) for x in U],combined_decimal=[float(C+x) for x in U],
       statement='These are bounds for the explicit certificate, not optimal exponents.')
    Path(__file__).with_name('contour_constant_certificate.json').write_text(json.dumps(out,indent=2))
    print('U',out['U_decimal'],'C+U',out['combined_decimal'])
if __name__=='__main__':main()
