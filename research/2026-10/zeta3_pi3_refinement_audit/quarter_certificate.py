"""Exact integration of the proved quarter-lattice local-minor bounds.
The final arithmetic constant is R + 4*beta*lambda*log(2), with R rational.
"""
from fractions import Fraction as Q
from collections import defaultdict
from math import floor
from pathlib import Path
import json,time

def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def mul(a,c):return a[0]*c,a[1]*c
def val(a,x):return a[0]*x+a[1]

def lines(mid,beta):
    ma=floor(1/mid);mb=floor(2*beta/mid)
    end=(Q(1),Q(0)) if mid<1 else (Q(0),Q(1))
    return [(Q(0),Q(0)),end,(-Q(ma),Q(1)),(Q(1,4),Q(0)),(Q(3,4),Q(0))]+[(Q(2*mb+2*k+1,4),-beta) for k in range(3)]

def cost_lines(mid,beta):
    ls=lines(mid,beta);end=min(mid,Q(1))
    ls=sorted(set(a for a in ls if 0<=val(a,mid)<=end),key=lambda a:val(a,mid))
    out=defaultdict(lambda:(Q(0),Q(0)))
    ma=floor(1/mid);mb=floor(2*beta/mid);fa=1-ma*mid;fb=2*beta-mb*mid
    for lo,hi in zip(ls,ls[1:]):
        w=sub(hi,lo)
        if val(w,mid)==0:continue
        t=(val(lo,mid)+val(hi,mid))/2
        ell=floor((1-t)/mid)
        j0=(mid/2-2*t)%mid
        extra=int(j0<fb)
        ss=2*(int(t>fa)+extra)
        eta=int(4*t<mid)
        ep=int(eta and ell==0 and mb==0 and extra==0)
        last=0
        for m in range(1,2*ell+3):
            f=m*m+(ss-4)*m+2*eta*max(0,m-2*ell)+ep*int(m==1)
            inc=f-last;last=f
            out[inc]=add(out[inc],w)
    return sorted(out.items())

def integrate(lo,hi,slopes,lam):
    mid=(lo+hi)/2;need=(Q(0),lam);cost=(Q(0),Q(0))
    for s,w in slopes:
        use=w if val(w,mid)<=val(need,mid) else need
        cost=add(cost,mul(use,s));need=sub(need,use)
        if val(need,mid)==0:break
    assert val(need,mid)==0
    m=floor(lam/mid);normal=(-Q(m*(m+1)),2*m*lam)
    v=sub(cost,normal)
    return v[0]*(hi*hi-lo*lo)/2+v[1]*(hi-lo),v

def certificate(beta=Q(1,10),lam=Q(4,5),eps=Q(1,100)):
    base={eps,Q(4)}
    for a in (Q(1),2*beta,lam):
        for k in range(1,floor(a/eps)+1):
            t=a/k
            if eps<t<4:base.add(t)
    base=sorted(base);integral=Q(0);pieces=[]
    for L,H in zip(base,base[1:]):
        ls=lines((L+H)/2,beta);cuts={L,H}
        for i,a in enumerate(ls):
            for b in ls[i+1:]:
                d=sub(a,b)
                if d[0]:
                    t=-d[1]/d[0]
                    if L<t<H:cuts.add(t)
        cuts=sorted(cuts)
        for l,h in zip(cuts,cuts[1:]):
            slopes=cost_lines((l+h)/2,beta);subcuts={l,h};cum=(Q(0),Q(0))
            for _,w in slopes:
                cum=add(cum,w)
                if cum[0]:
                    t=(lam-cum[1])/cum[0]
                    if l<t<h:subcuts.add(t)
            subcuts=sorted(subcuts)
            for ll,hh in zip(subcuts,subcuts[1:]):
                it,v=integrate(ll,hh,slopes,lam);integral+=it
                pieces.append([str(ll),str(hh),str(v[0]),str(v[1])])
    return 3*lam*eps-integral,4*beta*lam,pieces

if __name__=='__main__':
    import math
    st=time.time();R,L,p=certificate()
    data={'beta':'1/10','lambda':'4/5','epsilon':'1/100','rational_part':str(R),'log2_coefficient':str(L),'decimal_diagnostic':float(R)+float(L)*math.log(2),'interval_count':len(p),'pieces':p}
    json.dump(data,open(Path(__file__).with_name('quarter_arithmetic_certificate.json'),'w'),indent=2)
    print('R',R,'L',L,'pieces',len(p),'time',time.time()-st)
    print('decimal',data['decimal_diagnostic'])
    print('bound < 5.5 using log2<7/10:',R+L*Q(7,10)<Q(11,2))
