"""Exact rational integration of a proved, non-optimal denominator bound.
Scale is B, with h=B-1 and A=3B-2. No numerical optimization is used.
"""
from fractions import Fraction as Q
import json
from pathlib import Path

def fl(x): return x.numerator//x.denominator

def tau_integral(t):
    # Integral over shared-pole coordinate 0<x<1.
    n=fl(1/t)
    cuts={Q(0),Q(1)}
    for odd in range(1,fl(8/t)+3,2):
        z=odd*t/4
        for x in (z,z-1):
            if 0<x<1: cuts.add(x)
    cuts=sorted(cuts); ans=Q(0)
    for lo,hi in zip(cuts,cuts[1:]):
        x=(lo+hi)/2
        qlo=fl(4*x/t)+1; qhi=fl(4*(x+1)/t)
        cnt=[(qhi-r)//4-(qlo-1-r)//4 for r in (1,3)]
        tau=max(cnt)-n
        assert tau in (0,1), (t,x,cnt,n)
        ans+=(hi-lo)*tau
    return ans

def integrate(eps=Q(1,100)):
    cuts={eps,Q(3)}
    for j in range(1,fl(8/eps)+3):
        candidates=[Q(2,j)]
        if j%2: candidates.extend((Q(4,j),Q(8,j)))
        for t in candidates:
            if eps<t<3: cuts.add(t)
    cuts=sorted(cuts); records=[]; total=Q(0)
    for a,b in zip(cuts,cuts[1:]):
        x=(2*a+b)/3; y=(a+2*b)/3
        fx=tau_integral(x); fy=tau_integral(y)
        slope=(fy-fx)/(y-x); intercept=fx-slope*x
        # Independent midpoint verification, useful for implementation checks.
        assert tau_integral((a+b)/2)==slope*(a+b)/2+intercept
        val=slope*(b*b-a*a)/2+intercept*(b-a)
        total+=val
        records.append(dict(lo=str(a),hi=str(b),slope=str(slope),intercept=str(intercept),integral=str(val)))
    C=Q(27)+2*(eps+total) # [0,eps] bounded by tau<=1
    return dict(epsilon=str(eps),number_intervals=len(records),integral=str(total),
                C_B_squared=str(C),C_B_squared_decimal=float(C),
                C_A_squared_decimal=float(C/9),pieces=records)

if __name__=='__main__':
    result=integrate()
    Path(__file__).with_name('prime_sum_certificate.json').write_text(json.dumps(result,indent=2))
    print({k:v for k,v in result.items() if k!='pieces'})
