from functools import lru_cache
from itertools import product
import json, math, sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

@lru_cache(None)
def comps(n):
    if n == 0: return ((),)
    return tuple((a,)+s for a in range(1,n+1) for s in comps(n-a))

U=tuple(s for w in range(4) for s in comps(w))
V=tuple(s for w in range(5) for s in comps(w))

@lru_cache(None)
def stuffles(u,v):
    if not u: return frozenset((v,))
    if not v: return frozenset((u,))
    out=set()
    for s in stuffles(u[:-1],v): out.add(s+(u[-1],))
    for s in stuffles(u,v[:-1]): out.add(s+(v[-1],))
    for s in stuffles(u[:-1],v[:-1]): out.add(s+(u[-1]+v[-1],))
    return frozenset(out)

def dual(s):
    if not s: return ()
    total=sum(s); b=set(np.cumsum(s[:-1])); prev=0; out=[]
    for x in range(1,total):
        if x not in b: out.append(x-prev);prev=x
    return tuple(out+[total-prev])

def tables(good=True):
    II=np.zeros((8,16,8),dtype=int)
    EE=np.full((8,16,8),-99,dtype=int)
    for iu,u in enumerate(U):
      for iv,v in enumerate(V):
        for s in stuffles(u,v):
          gam=dual(s); d=len(gam)
          if not d: continue
          for mask in range(1<<d):
            J=[a for a in range(d) if mask>>a&1]
            gap=sum(a>0 and not(mask>>(a-1)&1) for a in J) if good else 0
            val=sum(gam[a] for a in J)-gap
            h=len(J)
            T=EE if mask>>(d-1)&1 else II
            for hh in range(h,8): T[iu,iv,hh]=max(T[iu,iv,hh],val)
    return II,EE

@lru_cache(None)
def local_matrix(a,b,c,good):
    II,EE=tables(good)
    z=II[:,:,min(7,a+b)].copy()
    if c: z=np.maximum(z,II[:,:,min(7,a+b+1)]-1)
    if min(a,b)+c>=1: z=np.maximum(z,EE[:,:,min(7,a+b+c)])
    return z

def solve(t,q=8,good=True,keep_rank=True):
    nr=math.ceil(2*q/t-1e-10); nc=math.ceil(q/t-1e-10)
    rr=[];cc=[];dd=[]
    vals=[]
    pairs=[]
    for a in range(math.ceil(nr/q)):
      for b in range(math.ceil(nc/q)):
        rlen=min(q,nr-a*q);clen=min(q,nc-b*q)
        pairs.append((a*q,b*q,0))
        for kr in range(max(0,q-1-clen),min(rlen-1,q-2)+1):
            pairs.append((a*q+kr,b*q+q-2-kr,1))
    for k,l,c in pairs:
        a=k//q;b=l//q
        D=local_matrix(a,b,c,good)
        for iu,iv in zip(*np.where(D>0)):
          row=len(dd);rr.extend((row,row));cc.extend((k*8+iu,nr*8+l*16+iv));vals.extend((-1.,-1.));dd.append(-float(D[iu,iv]))
    for k in range(nr-1):
      if k//q==(k+1)//q:
        for iu in range(8):
          row=len(dd);rr.extend((row,row));cc.extend((k*8+iu,(k+1)*8+iu));vals.extend((1.,-1.));dd.append(0.)
    for l in range(nc-1):
      if l//q==(l+1)//q:
        for iv in range(16):
          row=len(dd);rr.extend((row,row));cc.extend((nr*8+l*16+iv,nr*8+(l+1)*16+iv));vals.extend((1.,-1.));dd.append(0.)
    mat=coo_matrix((vals,(rr,cc)),shape=(len(dd),nr*8+nc*16)).tocsr()
    cost=np.concatenate((np.repeat([t*max(0,min((k+1)/q,2/t)-k/q) for k in range(nr)],8),np.repeat([t*max(0,min((l+1)/q,1/t)-l/q) for l in range(nc)],16)))
    bounds=[(0,None)]*len(cost)
    if good and keep_rank and t>1:
        zero_bins=math.ceil(q*(1-1/t)-1e-10)
        for r in range(min(nr,zero_bins)*8):bounds[r]=(0,0)
    result=linprog(cost,A_ub=mat,b_ub=np.array(dd),bounds=bounds,method='highs')
    if not result.success:raise ValueError(result.message)
    sol=np.rint(result.x).astype(int)
    assert np.max(mat@sol-np.array(dd),initial=0)<=1e-8
    assert np.max(abs(result.x-sol),initial=0)<=1e-6
    return dict(t=t,q=q,good=good,cost=float(cost@sol),nr=nr,nc=nc,row=sol[:nr*8].reshape(nr,8).tolist(),col=sol[nr*8:].reshape(nc,16).tolist())

def solve_piece(t,good=True):
    assert 1<=t<=3
    M1=local_matrix(0,0,1,good)
    I1=local_matrix(1,0,0,good)
    M2=local_matrix(1,0,1,good)
    if t>=2:
        rw=[3-t];cw=[3-t];Ds=[[M1]]
    elif t>=1.5:
        rw=[1,2-t];cw=[1];Ds=[[M1],[I1]]
    else:
        rw=[1,t-1,3-2*t];cw=[2*t-2,3-2*t]
        Ds=[[M1,M1],[I1,I1],[I1,M2]]
    nr=len(rw);nc=len(cw);rr=[];cc=[];dd=[]
    for k in range(nr):
      for l in range(nc):
        D=Ds[k][l]
        for iu,iv in zip(*np.where(D>0)):
          row=len(dd);rr.extend((row,row));cc.extend((k*8+iu,nr*8+l*16+iv));dd.append(-float(D[iu,iv]))
    mat=coo_matrix((-np.ones(len(rr)),(rr,cc)),shape=(len(dd),nr*8+nc*16)).tocsr()
    cost=np.concatenate((np.repeat(rw,8),np.repeat(cw,16)))
    result=linprog(cost,A_ub=mat,b_ub=np.array(dd),bounds=(0,None),method='highs')
    assert result.success,result.message
    sol=np.rint(result.x).astype(int)
    assert np.max(mat@sol-np.array(dd),initial=0)<=1e-8
    assert np.max(abs(result.x-sol),initial=0)<=1e-6
    return dict(t=t,good=good,cost=float(cost@sol),row_weights=rw,col_weights=cw,row=sol[:nr*8].reshape(nr,8).tolist(),col=sol[nr*8:].reshape(nc,16).tolist())

if __name__=='__main__':
    q=int(sys.argv[1]) if len(sys.argv)>1 else 8
    vals=[.5,.6,2/3,.75,.9,1,1.1,1.25,1.5,1.625,1.75,2,2.25,2.5,2.75,3]
    out=[]
    for t in vals:
      for good in (True,False):
        z=solve(t,q,good);out.append(z)
        print(f't={t:.8f} good={good} cost={z["cost"]:.8f}',flush=True)
    Path(__file__).with_name(f'lp_sample_q{q}.json').write_text(json.dumps(out,indent=2))
