"""Full finite-n Ramsey SDP, with COPT/MOSEK discovery and exact-model checks.

We maximize beta - sum(ub_j*p_j), subject to
  Aeq.T*y - Ale.T*z + sum_b <Z_b,F_bj> <= p_j,
  z,p >= 0, Z_b PSD, sum_b trace(Z_b) <= 1.
Positive objective is an infeasibility witness, subject to exact verification.
PSD and row scaling are powers of two; exported witnesses undo the scaling.
"""
import argparse
from fractions import Fraction as Q
import json
from math import comb
import os
from pathlib import Path
import pickle
import sys
import time

os.environ.setdefault('OPENBLAS_NUM_THREADS', '8')
os.environ.setdefault('OMP_NUM_THREADS', '8')
import numpy as np
import scipy.sparse as sp

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent / 'ramsey-upper-bounds-2026'
sys.path[:0] = [str(REPO), str(REPO/'src'), '/opt/copt80/lib/python/314',
               '/opt/mosek/12.0/tools/platform/linux64x86/python/3']
import exact_model_stdlib as em


def announce(text):
    print(f'[{time.strftime("%H:%M:%S")}] {text}', flush=True)


def row_matrix(rows, rhs, nv):
    scales = np.array([2.0**np.ceil(np.log2(max([1., abs(float(b))] + [abs(float(v)) for v in r.values()])))
                       for r, b in zip(rows, rhs)])
    ii, jj, vv = [], [], []
    for i, row in enumerate(rows):
        for j, v in row.items():
            ii.append(i); jj.append(j); vv.append(float(v)/scales[i])
    return sp.coo_matrix((vv,(ii,jj)),shape=(len(rows),nv)).tocsr(), np.array(list(map(float,rhs)))/scales, scales


def build(m, n, predecessor, rebuild=False,strengthened=False):
    suffix='_deficiency' if strengthened else ''
    cache = ROOT/f'model_m{m}_n{n}_r16_{predecessor}{suffix}.pkl'
    if cache.exists() and not rebuild:
        announce(f'Loading {cache.name}')
        with cache.open('rb') as f: return pickle.load(f)
    started = time.perf_counter()
    announce(f'Loading order-{m} exact flag tables')
    fam = em.load_flag_bin(str(ROOT/f'r3_17_m{m}.bin'))
    nm = len(fam['gq'][m])
    announce('Building exact counting rows')
    coup = em.compute_couplings(fam)
    original_lb=em.e3_lb
    if strengthened:
        from deficiency_bounds import checked_table
        edge_bounds=checked_table()
        em.e3_lb=lambda k,sz:max(original_lb(k,sz),edge_bounds.get((k,sz),0))
    try:spec = em.build_r3t_spec_exact(fam,coup,17,n,r3_up={16:predecessor})
    finally:em.e3_lb=original_lb
    nv, ubs, eqs, beq, les, ble, locs = spec
    E, eb, es = row_matrix(eqs,beq,nv)
    L, lb, ls = row_matrix(les,ble,nv)
    contain = {m:sp.eye(nm,format='csr')}
    for q in range(1,m):
        ii,jj,vv=[],[],[]
        for j,row in enumerate(fam['nz_rows'][q]):
            for h,c in row: ii.append(j);jj.append(h);vv.append(c)
        contain[q]=sp.coo_matrix((vv,(ii,jj)),shape=(len(fam['gq'][q]),nm)).tocsr()
    blocks=[]

    def assemble(raw, c0, weights, name, kind, index):
        d=raw['nf']
        top=2*raw['ell']-raw['k'] if kind=='std' else min(m,2*raw['ell']+raw['ell_w']-2*raw['k'])
        F=sp.csr_matrix((d*d,nm))
        for q in sorted(set(raw['N_by_q']) | set(raw.get('T_by_q',{}))):
            rr,cc,vals=[],[],[]
            if c0:
                arr=np.asarray(raw['N_by_q'].get(q,[]),dtype=np.int64)
                if arr.size:
                    rr.append(arr[:,1]*d+arr[:,2]);cc.append(arr[:,0]);vals.append(arr[:,3].astype(float)*float(c0))
            if weights is not None:
                arr=np.asarray(raw['T_by_q'].get(q,[]),dtype=np.int64)
                if arr.size:
                    w=np.array(list(map(float,weights)))[arr[:,1]]
                    mask=w!=0
                    rr.append(arr[mask,2]*d+arr[mask,3]);cc.append(arr[mask,0]);vals.append(arr[mask,4]*w[mask])
            if rr:
                mat=sp.coo_matrix((np.concatenate(vals),(np.concatenate(rr),np.concatenate(cc))),
                                  shape=(d*d,len(fam['gq'][q]))).tocsr()
                sc=float(Q(comb(n,q),comb(m,q)*comb(n,top)))
                F=F+(mat@contain[q])*sc
        F.eliminate_zeros()
        if not F.nnz: return
        diag=np.asarray(abs(F[np.arange(d)*(d+1)]).max(axis=1).toarray()).ravel()
        powers=np.zeros(d)
        mask=diag>0
        powers[mask]=np.floor(-0.5*np.log2(diag[mask]))
        scales=np.exp2(powers)
        coo=F.tocoo()
        coo.data*=scales[coo.row//d]*scales[coo.row%d]
        F=coo.tocsc()
        blocks.append(dict(name=name,kind=kind,index=index,dimension=d,F=F,scales=scales,
                           c0=c0,weights=weights))
    for i,b in enumerate(fam['std_blocks']):
        assemble(b,Q(1),None,b['name'],'std',i)
    loc_index={b['name']:i for i,b in enumerate(fam['loc_blocks'])}
    for i,(name,c0,weights) in enumerate(locs):
        assemble(fam['loc_blocks'][loc_index[name]],c0,weights,f'loc_{i}_{name}','loc',loc_index[name])
    model=dict(m=m,n=n,predecessor=predecessor,strengthened=strengthened,nm=nm,nv=nv,spec=spec,E=E,eb=eb,es=es,
               L=L,lb=lb,ls=ls,ubs=np.array(list(map(float,ubs))),blocks=blocks)
    # Compare the independently assembled sparse matrices with upstream exact contractions.
    em.init_contract_worker(fam,n,None,nv)
    rng=np.random.default_rng(7317)
    worst=0.
    for b in blocks:
        d=b['dimension']; v=rng.integers(-2,3,d,dtype=np.int64)
        Z=np.outer(v,v).tolist()
        task=(b['kind'],b['index'],Q(0) if b['kind']=='std' else b['c0'],
              [] if b['kind']=='std' else b['weights'],1,Z)
        exact=em.contract_one_block(task)
        flat=np.outer(v/b['scales'],v/b['scales'])
        flat*=2-np.eye(d)
        approx=np.asarray(b['F'].T@flat.ravel()).ravel()
        expected=np.array([float(exact.get(j,Q(0))) for j in range(nm)])
        err=float(np.max(abs(approx-expected))/(1+np.max(abs(expected))))
        worst=max(worst,err)
        assert err<1e-10,(b['name'],err)
    model['assembly_check_max_relative_error']=worst
    model['build_seconds']=time.perf_counter()-started
    with cache.open('wb') as f: pickle.dump(model,f,pickle.HIGHEST_PROTOCOL)
    announce(f'Built {nv} variables, {E.shape[0]} equalities, {L.shape[0]} inequalities, {len(blocks)} PSD blocks; assembly error {worst:.3g}')
    return model


def solve(model, solver, seconds, threads, gpu=0, objective_scale=1., normalization='trace',sdp_method=-1):
    started=time.perf_counter()
    nv=model['nv']; ne=model['E'].shape[0]; nl=model['L'].shape[0]
    A=sp.hstack([model['E'].T,-model['L'].T,-sp.eye(nv)],format='csr')
    obj=np.concatenate([model['eb'],-model['lb'],-model['ubs']])*objective_scale
    beta=np.concatenate([model['eb'],-model['lb'],np.zeros(nv)])
    if normalization=='beta':obj[:ne+nl]=0
    blocks=model['blocks']
    status='unknown'; matrices=[]; values=None; objective=None;termination=None
    if solver=='mosek':
        import mosek
        with mosek.Task() as task:
            task.set_Stream(mosek.streamtype.log,lambda t:print(t,end='',flush=True))
            task.putintparam(mosek.iparam.num_threads,threads)
            task.putdouparam(mosek.dparam.optimizer_max_time,seconds)
            task.putdouparam(mosek.dparam.intpnt_co_tol_pfeas,1e-11)
            task.putdouparam(mosek.dparam.intpnt_co_tol_dfeas,1e-11)
            task.putdouparam(mosek.dparam.intpnt_co_tol_rel_gap,1e-11)
            task.appendvars(ne+nl+nv);task.appendcons(nv+1)
            task.appendbarvars([b['dimension'] for b in blocks])
            for j in range(ne+nl+nv):
                task.putvarbound(j,mosek.boundkey.fr if j<ne else mosek.boundkey.lo,0.,0.)
                if obj[j]: task.putcj(j,float(obj[j]))
            for j in range(nv):
                row=A.getrow(j)
                task.putarow(j,row.indices.tolist(),row.data.tolist())
                task.putconbound(j,mosek.boundkey.up,0.,0.)
            if normalization=='beta':
                nz=np.flatnonzero(beta)
                task.putarow(nv,nz.tolist(),beta[nz].tolist())
                task.putconbound(nv,mosek.boundkey.fx,1.,1.)
                task.putcfix(objective_scale)
            else:task.putconbound(nv,mosek.boundkey.up,0.,1.)
            for bi,b in enumerate(blocks):
                d=b['dimension'];F=b['F']
                for j in range(model['nm']):
                    st,en=F.indptr[j:j+2]
                    if st==en:continue
                    ix=F.indices[st:en]
                    sym=task.appendsparsesymmat(d,(ix%d).tolist(),(ix//d).tolist(),F.data[st:en].tolist())
                    task.putbaraij(j,bi,[sym],[1.])
                sym=task.appendsparsesymmat(d,list(range(d)),list(range(d)),[1.]*d)
                if normalization=='beta':task.putbarcj(bi,[sym],[-1e-10*objective_scale])
                else:task.putbaraij(nv,bi,[sym],[1.])
            task.putobjsense(mosek.objsense.maximize)
            announce(f'MOSEK assembled in {time.perf_counter()-started:.1f}s; optimizing')
            termination=str(task.optimize())
            status=str(task.getsolsta(mosek.soltype.itr))
            if task.solutiondef(mosek.soltype.itr):
                values=np.array(task.getxx(mosek.soltype.itr))
                objective=task.getprimalobj(mosek.soltype.itr)/objective_scale
                for bi,b in enumerate(blocks):
                    d=b['dimension']; packed=task.getbarxj(mosek.soltype.itr,bi)
                    Z=np.zeros((d,d));p=0
                    for j in range(d):
                        for i in range(j,d):Z[i,j]=Z[j,i]=packed[p];p+=1
                    matrices.append(Z)
    else:
        import coptpy as cp
        C=cp.COPT
        env=cp.Envr(); task=env.createModel('ramsey_exact_dual_search')
        task.setParam('Threads',threads);task.setParam('TimeLimit',seconds)
        task.setParam('GPUMode',gpu)
        task.setParam('SDPMethod',sdp_method)
        task.setParam('BarPrimalTol',1e-10);task.setParam('BarDualTol',1e-10);task.setParam('BarGapTol',1e-10)
        variables=[task.addVar(lb=-C.INFINITY if j<ne else 0.,obj=float(obj[j])) for j in range(ne+nl+nv)]
        expressions=[cp.PsdExpr() for _ in range(nv)]
        for j in range(nv):
            row=A.getrow(j)
            for k,val in zip(row.indices,row.data):expressions[j].addTerm(variables[int(k)],float(val))
        trace=cp.PsdExpr();psds=[]
        for b in blocks:
            d=b['dimension'];F=b['F'];Z=task.addPsdVars(d);psds.append(Z)
            trace.addTerm(Z,task.addEyeMat(d))
            for j in range(model['nm']):
                st,en=F.indptr[j:j+2]
                if st==en:continue
                ix=F.indices[st:en]
                mat=task.addSparseMat(d,(ix%d).tolist(),(ix//d).tolist(),F.data[st:en].tolist())
                expressions[j].addTerm(Z,mat)
        for j,expr in enumerate(expressions):
            task.addConstr((expr if j<model['nm'] else expr.getLinExpr())<=0.)
        scalar_obj=cp.quicksum(float(c)*v for c,v in zip(obj,variables) if c)
        if normalization=='beta':
            task.addConstr(cp.quicksum(float(c)*v for c,v in zip(beta,variables) if c)==1.)
            task.setObjective(-scalar_obj-objective_scale+trace*(1e-10*objective_scale),C.MINIMIZE)
        else:
            task.addConstr(trace<=1.)
            task.setObjective(scalar_obj,C.MAXIMIZE)
        announce(f'COPT assembled in {time.perf_counter()-started:.1f}s; optimizing')
        task.solve();status=str(task.status)
        if task.haslpsol:
            values=np.array([v.x for v in variables]);objective=task.objval/objective_scale
            if normalization=='beta':objective=-objective
            matrices=[np.asarray(list(Z.x)).reshape((b['dimension'],b['dimension']),order='F') for Z,b in zip(task.getPsdVars(),blocks)]
    result=dict(solver=solver,m=model['m'],n=model['n'],predecessor=model['predecessor'],strengthened=model.get('strengthened',False),status=status,
                objective=objective,elapsed_seconds=time.perf_counter()-started,gpu=gpu,objective_scale=objective_scale,normalization=normalization,sdp_method=sdp_method,
                termination=termination,seconds_budget=seconds,threads=threads)
    if values is not None:
        result['y_eq']=values[:ne]/model['es']; result['y_le']=values[ne:ne+nl]/model['ls']
        result['matrices']=[Z*b['scales'][:,None]*b['scales'][None,:] for Z,b in zip(matrices,blocks)]
        a=np.asarray(A@values).ravel()+values[ne+nl:]
        for b,Z in zip(blocks,matrices):
            d=b['dimension'];flat=Z*(2-np.eye(d))
            a[:model['nm']]+=b['F'].T@flat.ravel()
        beta=np.dot(model['eb'],values[:ne])-np.dot(model['lb'],values[ne:ne+nl])
        result['recomputed_float_gap']=float(beta-np.dot(model['ubs'],np.maximum(a,0)))
        result['min_psd_eigenvalue']=min(float(np.linalg.eigvalsh(Z)[0]) for Z in matrices)
    return result


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--m',type=int,required=True);ap.add_argument('--n',type=int,required=True)
    ap.add_argument('--predecessor',type=int,required=True);ap.add_argument('--solver',choices=['copt','mosek'])
    ap.add_argument('--seconds',type=float,default=300);ap.add_argument('--threads',type=int,default=8)
    ap.add_argument('--gpu',type=int,default=0);ap.add_argument('--rebuild',action='store_true')
    ap.add_argument('--objective-scale',type=float,default=1.)
    ap.add_argument('--normalization',choices=['trace','beta'],default='trace')
    ap.add_argument('--sdp-method',type=int,default=-1)
    ap.add_argument('--strengthened',action='store_true')
    args=ap.parse_args();model=build(args.m,args.n,args.predecessor,args.rebuild,args.strengthened)
    if args.solver:
        result=solve(model,args.solver,args.seconds,args.threads,args.gpu,args.objective_scale,args.normalization,args.sdp_method)
        stem=f'{args.solver}_m{args.m}_n{args.n}_r16_{args.predecessor}_gpu{args.gpu}'
        if args.normalization!='trace':stem+='_'+args.normalization
        if args.sdp_method!=-1:stem+=f'_method{args.sdp_method}'
        if args.strengthened:stem+='_deficiency'
        with (ROOT/(stem+'.pkl')).open('wb') as f:pickle.dump(result,f,pickle.HIGHEST_PROTOCOL)
        summary={k:v for k,v in result.items() if k not in ('y_eq','y_le','matrices')}
        (ROOT/(stem+'.json')).write_text(json.dumps(summary,indent=2)+'\n')
        announce(json.dumps(summary))
