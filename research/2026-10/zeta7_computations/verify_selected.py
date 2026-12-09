from fractions import Fraction as F
from flint import fmpq
from free_h import compute
from independent_engine import detpoly,primitive,poly_modp,vpq
from outer_general import integrate_outer

cases=[(5,8,1,6,7),(7,8,1,4,7),(7,12,1,6,8),
       (7,12,1,6,13),(7,16,2,6,10),(7,24,4,8,10)]
for s,K,N,r,h in cases:
    result,p1=compute(s,K,N,r,h)
    p2=primitive(detpoly(s,K,N,r,h))
    if p2.leading_coefficient()<0:p2=-p2
    assert p1==p2,(s,K,N,r,h)
    print('independent exact agreement',s,K,N,r,h,result['logabs'])

delta=detpoly(7,12,1,6,11)
valuation,coeffs=poly_modp(delta,11)
assert valuation==-4
assert coeffs==[3,7,10,0,8,10,8,0,2]
assert vpq(delta(fmpq(2)),11)==-3
assert vpq(delta(fmpq(20167,20000)),11)==-3
assert vpq(delta(fmpq(126,125)),11)==-2
print('rational specialization acquires extra divisibility: verified')

a=F(3,40)
I5=integrate_outer(5,6,a);I7=integrate_outer(7,6,a)
assert I5==F(129101,96000)
assert I7==F(27071,16000)
assert I7-I5+2*(1-a)/3==F(3701,3840)
print('defined arithmetic budget difference:',F(3701,3840))
print('These checks do not establish irrationality or a global zeta(7) denominator theorem.')
