from pathlib import Path
"""Compact positive/signed moment construction with rank-one period matrix."""
from quarter_exact import *

def compact_primitive(h,rho=1):
    rho=s.Rational(rho)
    H=[s.Rational(0)]
    for k in range(1,8*h+1): H.append(H[-1]+s.Rational(1,k**3))
    Hchi=[s.Rational(0)]
    for j in range(4*h):Hchi.append(Hchi[-1]+s.Rational((-1)**j,(2*j+1)**3))
    r=[28*H[4*k]+32*rho*Hchi[2*k] for k in range(2*h-1)]
    if h==1:return [1,0]
    v=s.Matrix([r[i-1]-r[i] for i in range(1,h)])
    D=s.Matrix(h-1,h-1,lambda i,j:-r[i+j+2]+2*r[i+j+1]-r[i+j])
    z=(v.T*D.inv()*v)[0]
    return [int(z.q),-int(z.p)]

if __name__=='__main__':
    out=[]
    for rho in (0,1,2,-2):
        for h in (2,4,8,12,16):
            t=time.time();ns=compact_primitive(h,rho);lv,ht,sgn=diagnostic(ns,rho)
            d=dict(h=h,rho=rho,log_primitive=lv,per_h2=lv/h**2,log_height=ht,sign=sgn,seconds=time.time()-t)
            out.append(d);print(json.dumps(d),flush=True)
    json.dump(out,open(Path(__file__).with_name('compact_scan.json'),'w'),indent=2)
