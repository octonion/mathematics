"""Exact auxiliary-prime valuations for the new private-pole family."""
from pathlib import Path
import json,time
import sympy as s
from sympy.polys.matrices import DomainMatrix
from biorthogonal_private_poles import build
from certify_private_poles import vp

if __name__=='__main__':
    start=time.time();out=[]
    for p in [23,31,47,71,79,103,127,151,13,29,37,53,61,101]:
        if p%8==7:
            B=(p+1)//8;rho=2
        elif p%8==5:
            B=(p+3)//8;rho=1
        else:raise ValueError(p)
        for h in sorted(set([1,max(1,B//2),B-1])):
            T=build(h,B,rho)
            cs=[s.Rational(c) for c in DomainMatrix.from_Matrix(-T).to_field().charpoly()]
            for x in [s.Rational(0),s.Rational(1),s.Rational(3,7)]:
                value=cs[0]
                for c in cs[1:]:value=value*x+c
                val=vp(value,p)
                assert val==-2*h,(p,h,B,rho,x,val)
                out.append(dict(p=p,h=h,B=B,A=h+2*B-1,rho=rho,x=str(x),valuation=val))
    Path(__file__).with_name('private_nonvanishing_checks.json').write_text(json.dumps(dict(number=len(out),checks=out,all_assertions_passed=True),indent=2))
    print('Exact valuations verified',len(out),'seconds',time.time()-start,flush=True)
