"""Independent bit-mask generator verification of exact_superstar.py."""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
from collections import deque
from exact_superstar import solve

def brute(B,L,H,r):
    n=B*L;N=1+B*(L+H);invr=0 if np.isinf(r) else 1/r
    # hub vertex 0; in each branch reservoir nodes followed by stem nodes
    edges=[[] for _ in range(N)]
    for b in range(B):
        base=1+b*(L+H)
        for k in range(L):
            edges[0].append(base+k);edges[base+k].append(base+L)
        for j in range(H-1):edges[base+L+j].append(base+L+j+1)
        edges[base+L+H-1].append(0)
    initial=1<<(1) # a single mutant in first reservoir
    fixed=(1<<N)-1
    st=[initial]; idx={initial:0}; q=deque([initial]);rr=[];cc=[];vv=[];absorbs=[]
    while q:
        mask=q.popleft();i=idx[mask];total=0.;f=0.
        dst={}
        for src in range(N):
            typ=(mask>>src)&1
            rate=(1 if typ else invr)/len(edges[src])
            for tar in edges[src]:
                if typ==((mask>>tar)&1):continue
                new=mask ^(1<<tar)
                dst[new]=dst.get(new,0.)+rate
        for new,v in dst.items():
            total+=v
            if new==fixed:f+=v
            elif new!=0:
                if new not in idx:
                    idx[new]=len(st);st.append(new);q.append(new)
                rr.append(i);cc.append(idx[new]);vv.append(v)
        rr.append(i);cc.append(i);vv.append(-total);absorbs.append(f)
    Q=sp.csr_matrix((vv,(rr,cc)),shape=(len(st),len(st)))
    A=-Q;h=spsolve(A,np.array(absorbs));m1=spsolve(A,h);m2=spsolve(A,2*m1)
    return np.array([h[0],m1[0]/h[0],m2[0]/h[0]-(m1[0]/h[0])**2]),len(st)

if __name__=='__main__':
    for B,L,H in ((2,1,1),(2,2,1),(2,2,2)):
        for r in (2,10,np.inf):
            e=solve(B,L,H,r);b,fulln=brute(B,L,H,r)
            a=np.array([e['p_fix'],e['E[T|fix]'],e['Var[T|fix]']]);err=np.max(abs(a-b))
            print(f'B={B} L={L} H={H} r={r}, lumped={e["states"]}, full={fulln}, maxerr={err:.3g}')
            assert err<1e-8
