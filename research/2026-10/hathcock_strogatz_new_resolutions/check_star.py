import numpy as np
import sympy as sp
from scipy.sparse import lil_matrix,csc_matrix
from scipy.sparse.linalg import splu
from scipy.special import zeta

def star_system(n,r,exact=False):
    states=[(k,h) for k in range(n+1) for h in [0,1] if (k,h) not in [(0,0),(n,1)]]
    idx={s:i for i,s in enumerate(states)}; z=len(states)
    A=sp.zeros(z) if exact else lil_matrix((z,z)); b=sp.zeros(z,1) if exact else np.zeros(z)
    r=sp.Rational(r) if exact else float(r)
    for (k,h),i in idx.items():
        F=n+1+(r-1)*(k+h)
        events=([((k-1,0),k/(n*F)),((k,1),r*k/F)] if h==0 else [((k+1,1),r*(n-k)/(n*F)),((k,0),(n-k)/F)])
        for dest,rate in events:
            if rate==0:continue
            A[i,i]+=rate
            if dest==(n,1):b[i]+=rate
            elif dest in idx:A[i,idx[dest]]-=rate
    return A,b,idx

def moments(n,r,exact=False):
    A,b,idx=star_system(n,r,exact)
    solve=(lambda b:A.inv()*b) if exact else splu(csc_matrix(A)).solve
    h=solve(b)
    avg=lambda u:(n*u[idx[(1,0)]]+u[idx[(0,1)]])/(n+1)
    P=avg(h); u=h; m=[]
    for k in range(1,4):
        u=k*solve(u);m.append(avg(u)/P)
    mu=m[0];v=m[1]-mu**2;c3=m[2]-3*mu*m[1]+2*mu**3
    if exact:return list(map(sp.factor,[P,mu,v,c3,c3**2/v**3,(c3-3*v+mu)**2/(v-mu)**3]))
    return P,mu,v,c3/v**1.5

if __name__ == '__main__':
    print('EXACT STAR N5 r2',moments(4,2,True),flush=True)
    r=2.;pred=2*zeta(3)/zeta(2)**1.5*(1+r**6)/(1+r**4)**1.5
    for n in [50,200,1000,4000]:
        vals=moments(n,r)
        print('star',n,vals,'skew target',pred,'var ratio', vals[2]/n**4/(zeta(2)*(1+r**4)/(r*r-1)**2),flush=True)
    
