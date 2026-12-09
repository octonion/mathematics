"""Regenerate the flag model and verify a newly generated certificate exactly.

Uses no numerical optimizer. Requires Python's standard library and the upstream
C++ flag generator. The predecessor Ramsey bound is an explicit mathematical
premise, not something this script proves.
"""
import argparse
from fractions import Fraction as Q
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT=Path(__file__).resolve().parent
REPO=ROOT.parent/'ramsey-upper-bounds-2026'
sys.path[:0]=[str(REPO),str(REPO/'src')]
import exact_model_stdlib as em
from full_from_scratch_audit import parse_dual_full
import verify


def audit(path,m,n,predecessor,strengthened=False):
    started=time.perf_counter()
    parsed=parse_dual_full(path)
    arithmetic=verify.verify_dual_file(path)
    with tempfile.TemporaryDirectory(prefix='ramsey_verify_',dir=ROOT) as td:
        family=Path(td)/'flags.bin'
        env=dict(os.environ,OMP_NUM_THREADS='8')
        subprocess.run([str(ROOT/'gen_flag_family'),'3','17',str(m),str(family),'0','1'],
                       check=True,capture_output=True,env=env)
        fam=em.load_flag_bin(str(family))
    original_lb=em.e3_lb
    if strengthened:
        from deficiency_bounds import checked_table
        edge_bounds=checked_table()
        em.e3_lb=lambda k,sz:max(original_lb(k,sz),edge_bounds.get((k,sz),0))
    try:spec=em.build_r3t_spec_exact(fam,em.compute_couplings(fam),17,n,r3_up={16:predecessor})
    finally:em.e3_lb=original_lb
    nv,ubs,eqs,beq,les,ble,locs=spec
    assert parsed['n_vars']==nv,'Variable count does not match the regenerated model'
    assert parsed['bounds']==[(Q(0),ub) for ub in ubs],'Bounds do not match the regenerated model'
    assert parsed['f0']==0,'Unexpected constant in PSD contraction'
    for key,rows,rhs in [('eq_rows',eqs,beq),('le_rows',les,ble)]:
        allowed={(tuple(sorted(r.items())),b) for r,b in zip(rows,rhs)}
        for r,b,y in parsed[key]:
            assert (tuple(sorted(r.items())),b) in allowed,('Unrecognized row',key)
    std={b['name']:i for i,b in enumerate(fam['std_blocks'])}
    loc={b['name']:i for i,b in enumerate(fam['loc_blocks'])}
    em.init_contract_worker(fam,n,None,nv)
    contraction={}
    names=set()
    for b in parsed['blocks']:
        name=b['name']
        assert name not in names
        names.add(name)
        if name in std:
            index=std[name];raw=fam['std_blocks'][index]
            task=('std',index,Q(0),[],b['den'],b['Z_int'])
        else:
            prefix,idx,suffix=name.split('_',2)
            assert prefix=='loc'
            lname,c0,weights=locs[int(idx)]
            assert suffix==lname
            index=loc[lname];raw=fam['loc_blocks'][index]
            task=('loc',index,c0,weights,b['den'],b['Z_int'])
        assert len(b['Z_int'])==raw['nf']
        for j,v in em.contract_one_block(task).items():contraction[j]=contraction.get(j,Q(0))+v
    assert {j:v for j,v in contraction.items() if v}==parsed['sdp_sum'],'PSD aggregate does not match regenerated exact contractions'
    result=dict(certificate=path.name,m=m,n=n,predecessor_R3_16_upper=predecessor,strengthened=strengthened,
                exact_model_regenerated=True,rows_bounds_and_contractions_match=True,
                arithmetic=arithmetic,elapsed_seconds=time.perf_counter()-started)
    print(json.dumps(result,indent=2))
    return result


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('certificate',type=Path);ap.add_argument('--m',type=int,required=True)
    ap.add_argument('--n',type=int,required=True);ap.add_argument('--predecessor',type=int,required=True)
    ap.add_argument('--strengthened',action='store_true')
    args=ap.parse_args()
    audit(args.certificate,args.m,args.n,args.predecessor,args.strengthened)
