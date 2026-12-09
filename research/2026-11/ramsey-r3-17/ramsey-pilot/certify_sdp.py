"""Convert a solver's PSD matrices to exact LL^T and refine scalar duals.

Final acceptance uses only exact Fractions, integers, and the upstream checker.
The independently regenerated full model checks rows, bounds and contractions.
"""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import pickle
import sys
import time
import numpy as np
import scipy.linalg as la
from full_sdp import ROOT,REPO,build,announce
import exact_model_stdlib as em
import verify


def rational_psd(Z,bits):
    Z=(Z+Z.T)*0.5
    ev=float(la.eigvalsh(Z,subset_by_index=[0,0])[0])
    delta=max(0.,-ev)+max(1e-18,np.max(abs(Z))*2e-14)
    for _ in range(8):
        try:
            factor=la.cholesky(Z+np.eye(len(Z))*delta,lower=True)
            break
        except la.LinAlgError:delta*=10
    else:raise RuntimeError('PSD reconstruction failed')
    ints=np.asarray([[int(round(float(v)*2**bits)) for v in row] for row in factor],dtype=object)
    product=ints@ints.T
    return product.tolist(),ints.tolist(),2**(2*bits),delta


def refine(model,contraction,solver='copt'):
    if solver=='mosek':return refine_mosek(model,contraction)
    import coptpy as cp
    C=cp.COPT; ne=model['E'].shape[0];nl=model['L'].shape[0];nv=model['nv']
    env=cp.Envr();task=env.createModel('exact_psd_scalar_refinement')
    task.setParam('Threads',8);task.setParam('TimeLimit',90)
    task.setParam('FeasTol',1e-9);task.setParam('DualTol',1e-9)
    # Enlarge the fixed witness so absolute LP tolerances are small relative to its gap.
    magnitude=max(abs(float(v)) for v in contraction.values())
    witness_scale=2.**np.floor(np.log2(1e4/max(magnitude,1e-100)))
    y=[task.addVar(lb=-C.INFINITY) for _ in range(ne)]
    z=[task.addVar() for _ in range(nl)]
    p=[task.addVar() for _ in range(nv)]
    E=model['E'].tocsc();L=model['L'].tocsc()
    for j in range(nv):
        expr=cp.LinExpr()
        for k in range(E.indptr[j],E.indptr[j+1]):expr.addTerm(y[int(E.indices[k])],float(E.data[k]))
        for k in range(L.indptr[j],L.indptr[j+1]):expr.addTerm(z[int(L.indices[k])],-float(L.data[k]))
        expr.addTerm(p[j],-1.)
        task.addConstr(expr<=-float(contraction.get(j,Q(0)))*witness_scale)
    task.setObjective(cp.quicksum(float(v)*x for v,x in zip(model['eb'],y) if v)
                      -cp.quicksum(float(v)*x for v,x in zip(model['lb'],z) if v)
                      -cp.quicksum(float(v)*x for v,x in zip(model['ubs'],p) if v),C.MAXIMIZE)
    task.solve()
    if not task.haslpsol:raise RuntimeError(f'LP refinement no solution: {task.status}')
    ye=np.array([v.x for v in y])/model['es']/witness_scale
    yl=np.maximum(np.array([v.x for v in z])/model['ls']/witness_scale,0)
    return ye,yl,dict(status=int(task.status),objective=task.objval/witness_scale,witness_scale=witness_scale)


def refine_mosek(model,contraction):
    import mosek
    import scipy.sparse as sp
    ne=model['E'].shape[0];nl=model['L'].shape[0];nv=model['nv']
    magnitude=max(abs(float(v)) for v in contraction.values())
    scale=2.**np.floor(np.log2(1e4/max(magnitude,1e-100)))
    A=sp.hstack([model['E'].T,-model['L'].T,-sp.eye(nv)],format='csr')
    obj=np.concatenate([model['eb'],-model['lb'],-model['ubs']])
    with mosek.Task() as task:
        task.putintparam(mosek.iparam.num_threads,8)
        task.putintparam(mosek.iparam.optimizer,mosek.optimizertype.dual_simplex)
        task.putdouparam(mosek.dparam.basis_tol_x,1e-9)
        task.putdouparam(mosek.dparam.basis_tol_s,1e-9)
        task.appendvars(len(obj));task.appendcons(nv)
        for j,c in enumerate(obj):
            task.putvarbound(j,mosek.boundkey.fr if j<ne else mosek.boundkey.lo,0.,0.)
            task.putcj(j,float(c))
        for j in range(nv):
            row=A.getrow(j)
            task.putarow(j,row.indices.tolist(),row.data.tolist())
            task.putconbound(j,mosek.boundkey.up,0.,-float(contraction.get(j,Q(0)))*scale)
        task.putobjsense(mosek.objsense.maximize);task.optimize()
        xx=np.array(task.getxx(mosek.soltype.bas))
        info=dict(status=str(task.getsolsta(mosek.soltype.bas)),objective=task.getprimalobj(mosek.soltype.bas)/scale,witness_scale=scale)
    return xx[:ne]/model['es']/scale,np.maximum(xx[ne:ne+nl]/model['ls']/scale,0),info


def exact_gap(model,contraction,ye,yl):
    nv,ubs,eqs,beq,les,ble,_=model['spec']
    a=[contraction.get(j,Q(0)) for j in range(nv)];beta=Q(0)
    for row,b,y in zip(eqs,beq,ye):
        beta+=b*y
        for j,v in row.items():a[j]+=v*y
    for row,b,y in zip(les,ble,yl):
        assert y>=0
        beta-=b*y
        for j,v in row.items():a[j]-=v*y
    return beta-sum((v*ubs[j] for j,v in enumerate(a) if v>0),Q(0))


def write_certificate(path,model,exactblocks,contraction,ye,yl):
    nv,ubs,eqs,beq,les,ble,_=model['spec']
    eq=[(r,b,y) for r,b,y in zip(eqs,beq,ye) if y]
    le=[(r,b,y) for r,b,y in zip(les,ble,yl) if y]
    def rat(q):return f'{q.numerator} {q.denominator}'
    with path.open('w') as f:
        f.write(f'RAMSEY_DUAL_V1\nCERT_R317_le_{model["n"]}_m{model["m"]}\n{nv} {len(eq)} {len(le)} {len(exactblocks)}\nBOUNDS\n')
        for ub in ubs:f.write(f'0 1 {rat(ub)}\n')
        for label,rows in [('EQ_ROWS',eq),('LE_ROWS',le)]:
            f.write(label+'\n')
            for r,b,y in rows:
                f.write(f'{rat(b)} {rat(y)} {len(r)} '+' '.join(f'{j} {rat(v)}' for j,v in sorted(r.items()))+'\n')
        f.write(f'SDP_SUM\n0 1\n{len(contraction)}\n')
        for j,v in sorted(contraction.items()):f.write(f'{j} {rat(v)}\n')
        f.write('BLOCKS\n')
        for b in exactblocks:
            d=b['dimension'];Z=b['Z_int'];LL=b['L_int']
            f.write(f'BLOCK {b["name"]} {d} {b["den"]} {b["bits"]}\n')
            f.write(' '.join(str(Z[i][j]) for i in range(d) for j in range(i,d))+'\n')
            f.write(' '.join(str(LL[i][j]) for i in range(d) for j in range(i+1))+'\n')


def certify(solution,bits=42):
    started=time.perf_counter()
    with solution.open('rb') as f:sol=pickle.load(f)
    model=build(sol['m'],sol['n'],sol['predecessor'],strengthened=sol.get('strengthened',False))
    fam=em.load_flag_bin(str(ROOT/f'r3_17_m{sol["m"]}.bin'))
    em.init_contract_worker(fam,sol['n'],None,model['nv'])
    exactblocks=[];contraction={};maxshift=0.
    for b,Z in zip(model['blocks'],sol['matrices']):
        ints,lower,den,shift=rational_psd(Z,bits)
        maxshift=max(maxshift,shift)
        exactblocks.append(dict(name=b['name'],dimension=b['dimension'],Z_int=ints,L_int=lower,den=den,bits=bits))
        task=(b['kind'],b['index'],Q(0) if b['kind']=='std' else b['c0'],
              [] if b['kind']=='std' else b['weights'],den,ints)
        for j,v in em.contract_one_block(task).items():contraction[j]=contraction.get(j,Q(0))+v
    contraction={j:v for j,v in contraction.items() if v}
    announce(f'Exact PSD reconstruction and contraction complete; maximum diagonal shift {maxshift:g}')
    ye,yl,lp=refine(model,contraction,sol.get('solver','copt'))
    gaps=[];best=None
    for digits in (12,15,18):
        den=10**digits
        eq=[Q(int(round(v*den)),den) for v in ye]
        le=[Q(max(0,int(round(v*den))),den) for v in yl]
        gap=exact_gap(model,contraction,eq,le)
        gaps.append(dict(digits=digits,gap=str(gap),display_gap=float(gap)))
        if best is None or gap>best[0]:best=gap,eq,le
    gap,eq,le=best
    result=dict(solution=solution.name,n=sol['n'],m=sol['m'],predecessor=sol['predecessor'],strengthened=sol.get('strengthened',False),
                bits=bits,maximum_diagonal_shift=maxshift,lp=lp,gaps=gaps,
                certified=gap>0,elapsed_seconds=time.perf_counter()-started)
    if gap>0:
        path=ROOT/(solution.stem+'.dual')
        write_certificate(path,model,exactblocks,contraction,eq,le)
        checked=verify.verify_dual_file(path)
        result['certificate']=path.name;result['checker']=checked
    (ROOT/(solution.stem+'_certification.json')).write_text(json.dumps(result,indent=2)+'\n')
    announce(json.dumps({k:v for k,v in result.items() if k!='gaps'}))
    announce(f'Exact final gap: {float(gap):.12g}; certified={gap>0}')


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('solution',type=Path);ap.add_argument('--bits',type=int,default=42)
    a=ap.parse_args();certify(a.solution,a.bits)
