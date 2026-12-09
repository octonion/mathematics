"""Exact symmetry-lumped continuous-time birth-death Moran superstar solver.
Scaled-clock convention: mutant rate=1, resident rate=1/r.
Directed edges: hub -> each reservoir; reservoir -> stem_1;
stem_j -> stem_(j+1); stem_H -> hub.
"""
from collections import deque
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve

def setup(B,L,H,r):
    assert B>=1 and L>=1 and H>=1 and r>=1
    invr = 0.0 if np.isinf(r) else 1.0/r
    K=(L+1)*(1<<H); n=B*L
    def ci(k,mask):return k*(1<<H)+mask
    initial=[0]*K
    initial[ci(0,0)]=B-1
    initial[ci(1,0)]+=1
    start=(0,tuple(initial))
    dead=(0,tuple([B if i==ci(0,0) else 0 for i in range(K)]))
    fixed=(1,tuple([B if i==ci(L,(1<<H)-1) else 0 for i in range(K)]))
    def transitions(state):
        root,hist=state
        d={}
        def add(new,rate):
            if rate>0: d[new]=d.get(new,0.)+rate
        def move(fromcat,tocat,rate):
            if rate<=0 or fromcat==tocat:return
            w=list(hist);w[fromcat]-=1;w[tocat]+=1
            add((root,tuple(w)),rate)
        for cat,cnt in enumerate(hist):
            if not cnt:continue
            k=cat//(1<<H); mask=cat % (1<<H)
            # hub -> a reservoir, distinguished by current branch population
            if root and k<L:move(cat,ci(k+1,mask),cnt*(L-k)/n)
            if not root and k>0:move(cat,ci(k-1,mask),cnt*k*invr/n)
            # reservoir -> first stem
            if not (mask&1) and k>0:move(cat,ci(k,mask|1),cnt*k)
            if (mask&1) and k<L:move(cat,ci(k,mask&~1),cnt*(L-k)*invr)
            # stem propagation
            for j in range(H-1):
                up=(mask>>j)&1; dn=(mask>>(j+1))&1
                if up !=dn:
                    rate=cnt*(1 if up else invr)
                    move(cat,ci(k,mask ^(1<<(j+1))),rate)
            # final stem -> hub
            upstream=(mask>>(H-1))&1
            if upstream != root:
                add((upstream,hist),cnt*(1 if upstream else invr))
        return d
    states=[start]; index={start:0}; q=deque([start]); rows=[];cols=[];vals=[];fix=[];ext=[]
    while q:
        st=q.popleft();i=index[st]
        out=transitions(st); total=0;ratefix=0;rateext=0
        for new,v in out.items():
            total+=v
            if new==dead:rateext+=v
            elif new==fixed:ratefix+=v
            else:
                if new not in index:
                    index[new]=len(states);states.append(new);q.append(new)
                rows.append(i);cols.append(index[new]);vals.append(v)
        rows.append(i);cols.append(i);vals.append(-total)
        fix.append(ratefix);ext.append(rateext)
    Q=sp.csr_matrix((vals,(rows,cols)), shape=(len(states),len(states)))
    return Q,np.array(fix),np.array(ext),len(states)

def solve(B,L,H,r):
    Q,fix,ext,n=setup(B,L,H,r)
    A=-Q
    h=spsolve(A,fix)
    m1=spsolve(A,h)
    m2=spsolve(A,2*m1)
    return {'B':B,'L':L,'H':H,'r':r,'states':n,'p_fix':h[0], 'E[T|fix]':m1[0]/h[0], 'Var[T|fix]':m2[0]/h[0]-(m1[0]/h[0])**2}

if __name__=='__main__':
    for B,L,H in [(2,1,1),(2,2,1),(2,2,2)]:
        for r in [2,10,np.inf]:
            print(solve(B,L,H,r))
