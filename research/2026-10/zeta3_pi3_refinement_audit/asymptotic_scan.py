from pathlib import Path
"""Exploratory, non-certified real/arithmetic variational estimates.
Arithmetic derives from residue-minor lower bounds in the accompanying note.
No numerical quadrature is used as a proof certificate.
"""
import math
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.integrate import quad
from functools import lru_cache

def real_bound(beta,lam):
    def gp(y):return 6*math.atan(beta/y)-2*math.atan((1+beta)/y)
    def FF(a,y):return a*math.log(a*a+y*y)-2*a+2*y*math.atan(a/y)
    def GG(y):return 3*FF(beta,y)-FF(1+beta,y)-2+4*beta*(1-math.log(2*beta))+4*beta*math.log(4)
    y=brentq(lambda y:y*(2*math.pi-gp(y))-lam,1e-10,100)
    c2=2*math.pi-gp(y)
    # Need positive supporting slope for a globally supporting tangent.
    if gp(y)<0:y=brentq(gp,1e-10,100)
    c2=2*math.pi-gp(y)
    c1=GG(y)-y*gp(y)
    return lam*c1+lam*lam*math.log(math.pi/(2*c2)),y

def arithmetic_integrand(x,beta,lam):
    aa=1/x;fl=math.floor(aa);fa=aa-fl;fr=(2*beta/x)%1
    top=min(1,aa)
    zs={0.,top}
    for z in (fa,.25,.75,.25-fr/2,.75-fr/2,1.25-fr/2):
        if 0<z<top:zs.add(z)
    zs=sorted(zs);sup={}
    for lo,hi in zip(zs,zs[1:]):
        z=(lo+hi)/2
        ell=math.floor(aa-z+1e-12)
        ss=2*(int(z>fa)+int((.5-2*z)%1<fr))
        eta=int(z<.25)
        ep=int(eta and ell==0 and math.floor(2*beta/x)==0 and not ((.5-2*z)%1<fr))
        last=0
        for m in range(1,2*ell+3):
            val=m*m+(ss-4)*m+2*eta*max(0,m-2*ell)+ep*int(m==1)
            inc=val-last;last=val
            sup[inc]=sup.get(inc,0)+x*(hi-lo)
    remaining=lam;val=0.
    for inc,q in sorted(sup.items()):
        take=min(remaining,q);val+=inc*take;remaining-=take
        if remaining<1e-10:break
    if remaining>1e-8:raise ArithmeticError('Insufficient rank')
    z=lam/x;f=z%1
    fact=lam*lam/x-lam+x*f*(1-f)
    return val-fact

def cost(beta,lam,eps=.02):
    breaks={eps,4.}
    for a in (1,2*beta,lam):
        for k in range(1,int(a/eps)+1):
            z=a/k
            if eps<z<4:breaks.add(z)
    breaks=sorted(breaks)
    # Five-point Gauss rule on each rational-floor interval: only a screen.
    nodes,weights=np.polynomial.legendre.leggauss(5)
    val=0
    for l,r in zip(breaks,breaks[1:]):
        val+=(r-l)/2*sum(w*arithmetic_integrand((r+l)/2+(r-l)/2*t,beta,lam) for t,w in zip(nodes,weights))
    return 3*lam*eps-val+4*beta*lam*math.log(2)

if __name__=='__main__':
    import json,time
    cases=[]
    for beta in [.025,.05,.075,.1,.125,.15,.2,.25,.3,.35,.4]:
        for ratio in (1.,.8,.6):
            lam=(1-2*beta)*ratio
            c=cost(beta,lam);u,y=real_bound(beta,lam)
            d=dict(beta=beta,lam=lam,arithmetic_upper=c,real_upper=u,combined=c+u,tangent_y=y)
            cases.append(d);print(json.dumps(d),flush=True)
    json.dump(cases,open(Path(__file__).with_name('asymptotic_screen.json'),'w'),indent=2)
