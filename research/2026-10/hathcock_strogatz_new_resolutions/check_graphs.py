import numpy as np
import networkx as nx
from scipy.sparse import lil_matrix, csc_matrix
from scipy.sparse.linalg import splu
from scipy.special import zeta

def conditional_graph(G,r=2):
    G=nx.convert_node_labels_to_integers(G); n=len(G); full=(1<<n)-1
    A=lil_matrix((full-1,full-1),dtype=float); exitN=np.zeros(full-1)
    for S in range(1,full):
        m=S.bit_count(); F=n+(r-1)*m
        row=S-1
        for u in range(n):
            typ=(S>>u)&1; rate=(r if typ else 1)/(F*G.degree(u))
            for v in G.neighbors(u):
                if ((S>>v)&1)==typ: continue
                new=S^(1<<v); A[row,row]+=rate
                if new==full: exitN[row]+=rate
                elif new>0: A[row,new-1]-=rate
    solver=splu(csc_matrix(A))
    h=solver.solve(exitN); idx=np.array([(1<<v)-1 for v in range(n)])
    P=h[idx].mean(); u=h; m=[]
    for k in range(1,4):
        u=k*solver.solve(u); m.append(u[idx].mean()/P)
    mu=m[0]; v=m[1]-mu*mu; c3=m[2]-3*mu*m[1]+2*mu**3
    return P,mu,c3/v**1.5,(c3-3*v+mu)/(v-mu)**1.5

for n in range(3,10):
    a=conditional_graph(nx.complete_graph(n)); b=conditional_graph(nx.star_graph(n-1))
    print('STAR',n,'complete',a,'star',b,flush=True)
for n in [5,6]:
    base=conditional_graph(nx.complete_graph(n))
    found=[]
    for G in nx.graph_atlas_g():
        if len(G)!=n or not nx.is_connected(G):continue
        val=conditional_graph(G)
        if val[0]>base[0]+1e-8 and val[2]<base[2]-1e-8:
            found.append((val,nx.to_graph6_bytes(G,header=False).decode().strip(),list(G.edges())))
    print('COUNTEREXAMPLES',n,len(found),found[:3],flush=True)
