"""Optimize nonnegative weights on PSD eigenvector directions, then certify.

This is a restricted LP refinement of a full SDP solution. All resulting
matrices must subsequently pass exact reconstruction and full-model audit.
"""
import argparse
import json
from pathlib import Path
import pickle
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
from full_sdp import build,ROOT,announce


def polish(path,rank_cap=None,relative_cutoff=0.,lp_method=1):
    import coptpy as cp
    with path.open('rb') as f:sol=pickle.load(f)
    model=build(sol['m'],sol['n'],sol['predecessor'],strengthened=sol.get('strengthened',False))
    ne=model['E'].shape[0];nl=model['L'].shape[0];nv=model['nv'];nm=model['nm']
    directions=[];cuts=[]
    for bi,(b,Z) in enumerate(zip(model['blocks'],sol['matrices'])):
        ev,V=la.eigh((Z+Z.T)/2)
        indices=list(range(len(ev)))
        if rank_cap:indices=indices[-rank_cap:]
        indices=[k for k in indices if ev[k]>=relative_cutoff*max(ev[-1],1e-300)]
        for k in indices:
            v=V[:,k]
            scaled=v/b['scales']
            outer=np.outer(scaled,scaled)*(2-np.eye(len(v)))
            cut=np.asarray(b['F'].T@outer.ravel()).ravel()
            magnitude=np.max(abs(cut))
            if magnitude<1e-30:continue
            v=v/np.sqrt(magnitude);cut=cut/magnitude
            directions.append((bi,v));cuts.append(cut)
    B=np.array(cuts).T
    B=sp.vstack([sp.csr_matrix(B),sp.csr_matrix((nv-nm,len(cuts)))],format='csr')
    A=sp.hstack([model['E'].T,-model['L'].T,-sp.eye(nv),B],format='csr')
    objective=np.concatenate([np.zeros(ne+nl),model['ubs'],np.zeros(len(cuts))])
    beta=np.concatenate([model['eb'],-model['lb'],np.zeros(nv+len(cuts))])
    announce(f'Optimizing {len(cuts)} eigenvector directions')
    env=cp.Envr();task=env.createModel('eigenvector_weight_refinement')
    task.setParam('Threads',8);task.setParam('TimeLimit',180)
    task.setParam('FeasTol',1e-9);task.setParam('DualTol',1e-9)
    task.setParam('LpMethod',lp_method)
    if lp_method==2:task.setParam('Crossover',0)
    xs=[task.addVar(lb=-cp.COPT.INFINITY if i<ne else 0,obj=float(c)) for i,c in enumerate(objective)]
    for j in range(nv):
        row=A.getrow(j)
        task.addConstr(cp.quicksum(float(v)*xs[int(k)] for k,v in zip(row.indices,row.data))<=0)
    task.addConstr(cp.quicksum(float(c)*x for c,x in zip(beta,xs) if c)==1)
    task.solve()
    if not task.haslpsol:
        report=dict(solution=path.name,status=int(task.status),lp_method=lp_method,has_solution=False,
                    certified=False,reason='No primal LP solution within refinement budget')
        (ROOT/(path.stem+'_eigen_refinement.json')).write_text(json.dumps(report,indent=2)+'\n')
        announce(str(report));return
    weights=np.maximum(np.array([x.x for x in xs[ne+nl+nv:]]),0)
    matrices=[np.zeros_like(Z) for Z in sol['matrices']]
    for w,(bi,v) in zip(weights,directions):
        if w:matrices[bi]+=w*np.outer(v,v)
    sol['matrices']=matrices
    sol['eigen_lp']=dict(status=int(task.status),objective=task.objval,directions=len(cuts),active=int(np.sum(weights>0)),rank_cap=rank_cap,relative_cutoff=relative_cutoff,lp_method=lp_method)
    sol['source_solution']=path.name
    out=ROOT/(path.stem+'_eigen.pkl')
    with out.open('wb') as f:pickle.dump(sol,f,pickle.HIGHEST_PROTOCOL)
    announce(str(sol['eigen_lp']))
    from certify_sdp import certify
    certify(out)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('solution',type=Path)
    ap.add_argument('--rank-cap',type=int);ap.add_argument('--relative-cutoff',type=float,default=0.)
    ap.add_argument('--lp-method',type=int,default=1)
    args=ap.parse_args();polish(args.solution,args.rank_cap,args.relative_cutoff,args.lp_method)
