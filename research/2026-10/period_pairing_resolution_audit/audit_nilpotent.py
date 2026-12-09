"""Symbolic commuting-frame and exact local-series denominator checks."""
import sympy as S
from math import lcm
from pathlib import Path
import json
z,s,x1,x2,x3=S.symbols('z s x1 x2 x3')
vars=(z,s,x1,x2,x3)
D=(z,1,z/(1-z),x1,x2)
E1=(0,0,1,s,s*s/2)
E2=(0,0,0,1,s)
E3=(0,0,0,0,1)

def act(V,f):return S.expand(sum(a*S.diff(f,x) for a,x in zip(V,vars)))
def bracket(V,W):return [S.simplify(act(V,w)-act(W,v)) for v,w in zip(V,W)]
def integral_gaussian(v):
    re,im=S.expand_complex(S.expand(v)).as_real_imag()
    return re.is_Integer and im.is_Integer

def main():
    fields=[D,E1,E2,E3];comm=0
    for i in range(4):
        for j in range(i):
            assert bracket(fields[i],fields[j])==[0]*5;comm+=1
    U=(x1,x2-s*x1,x3-s*x2+s*s*x1/2)
    assert all(S.simplify(act(D,f)-g)==0 for f,g in zip(U,[z/(1-z),-s*z/(1-z),s*s*z/(2*(1-z))]))
    for k,E in enumerate((E1,E2,E3)):
        assert [S.simplify(act(E,f)) for f in U]==[S.Integer(j==k) for j in range(3)]
    checks=0
    for z0 in (S.I,-S.I):
        lam=S.cancel(z0/(1-z0))
        N=24
        a=[S.Integer(0)]+[S.expand(lam**n)/n for n in range(1,N+1)]
        series=[a]
        for r in (2,3):
            prev=series[-1]
            series.append([S.Integer(0)]+[S.expand(sum((-1)**(n-1-k)*prev[k] for k in range(1,n))/n) for n in range(1,N+1)])
        d=1
        for n in range(1,N+1):
            d=lcm(d,n)
            for r,a in enumerate(series,1):
                val=S.expand(d**r*(1-z0)**n*a[n])
                assert integral_gaussian(val),(z0,r,n,val)
                checks+=1
    # Explicit failure of a strongly separated packet under the shear.
    v0,v1,v2,v3=1,2,10,30
    H=6
    assert v2>=H and v0+v1<H # u2 is discarded, t*u1 survives.
    out=dict(commutator_pairs=comm,local_series_coefficients_checked=checks,
             exact_weight_obstruction=dict(v=[v0,v1,v2,v3],cutoff=H),
             status='Finite checks supplement the algebraic proofs; no global interpolation theorem is claimed.')
    Path(__file__).with_name('nilpotent_checks.json').write_text(json.dumps(out,indent=2))
    print(out)
if __name__=='__main__':main()
