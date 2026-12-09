"""Finite-field audits of the Pearson bounded-gap nonvanishing lemma.
These exact checks supplement the proof in zeta3_pi3_refinements.md.
"""
from math import factorial, prod
from pathlib import Path
import json
import sympy as sp


def det_mod(a,p):
    a=[list(row) for row in a]; n=len(a); det=1
    for k in range(n):
        pivot=next((i for i in range(k,n) if a[i][k]%p),None)
        if pivot is None:return 0
        if pivot!=k:a[k],a[pivot]=a[pivot],a[k];det=-det
        v=a[k][k]%p;det=det*v%p;iv=pow(v,-1,p)
        for i in range(k+1,n):
            z=a[i][k]*iv%p
            if z:
                for j in range(k+1,n):a[i][j]=(a[i][j]-z*a[k][j])%p
        # Entries below the pivot are no longer needed.
    return det%p


def weights(p,B):
    if p%4==3:r=(p+1)//4;alpha=2*r-1
    else:r=(p+3)//4;alpha=2*r-3
    ff=[1]*p
    for j in range(1,p):ff[j]=ff[j-1]*j%p
    w=[]
    for z in range(r):
        a=ff[alpha-z]*ff[z+B]%p
        b=ff[alpha-z-B]*ff[r+z]%p
        w.append((a*pow(b,-1,p))**2%p)
    return r,alpha,w


def hankel_dets(w,p,dmax):
    r=len(w);mu=[sum(w[z]*pow(z,k,p) for z in range(r))%p for k in range(2*dmax-1)]
    return [1]+[det_mod([[mu[i+j] for j in range(d)] for i in range(d)],p) for d in range(1,dmax+1)]


def check_one(p,B):
    r,alpha,w=weights(p,B);d0=r-2*B
    phi=lambda x:(alpha-B-x)**2*(x+B+1)**2*(x+1)*(r-1-x)%p
    psi=lambda x:(alpha+1-x)**2*(r+x)**2*x*(r-x)%p
    assert all(w[z]*phi(z)%p==w[z+1]*psi(z+1)%p for z in range(r-1))
    assert psi(0)==0 and phi(r-1)==0
    hs=hankel_dets(w,p,min(r,d0+5))
    normals=[i for i,h in enumerate(hs) if h]
    assert normals[1]<=5
    bound=r-B if p%4==3 else r-B-2
    for a,b in zip(normals,normals[1:]):
        if a<bound:assert b-a<=6,(p,B,a,b)
    ds=[d for d in range(max(0,d0-5),d0+1) if hs[d]]
    assert ds,(p,B,d0)
    d=max(ds)
    # Independently verify weights equal squared evaluation residues,
    # up to the harmless common factor 4^(4B).
    A=2*r-1
    for z in range(r):
        j=r+z
        q=prod((-j-(k+1)*pow(4,-1,p))%p for k in range(0,4*B,2))%p
        den=prod((-j+k)%p for k in range(r))%p
        assert (q*pow(den,-1,p))**2%p==w[z],(p,B,z)
    return dict(p=p,r=r,B=B,d0=d0,selected_d=d,selected_h=r+d,det_mod_p=hs[d],expected_vp=-3*r-d,target_singular=hs[d0]==0)


if __name__=='__main__':
    x=sp.symbols('x');a,b,r=sp.symbols('a b r',integer=True)
    phi=(a-b-x)**2*(x+b+1)**2*(x+1)*(r-1-x)
    psi=(a+1-x)**2*(r+x)**2*x*(r-x)
    assert sp.expand(phi-psi).coeff(x,5)==2*r-4*b-6
    rows=[]
    for p in list(sp.primerange(23,260)):
        rr=(p+1)//4 if p%4==3 else (p+3)//4
        for B in range(1,(rr-1)//4+1):
            if p%4==1 and B<3:continue
            if rr-2*B<1:continue
            rows.append(check_one(p,B))
    out=Path(__file__).with_name('pearson_audit.json')
    json.dump({'checks':len(rows),'all_passed':True,'cases':rows},open(out,'w'),indent=2)
    print('Passed',len(rows),'exact Pearson/normal-index/evaluation-weight checks.')
    print('Singular target cases:',[z for z in rows if z['target_singular']])
