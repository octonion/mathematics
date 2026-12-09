"""Independent checks and descriptive statistics for repetend_primes.cpp output."""
from pathlib import Path
import json, math
import numpy as np
import pandas as pd
from scipy import stats
ROOT=Path(__file__).resolve().parent
x=pd.read_csv(ROOT/'prime_counts.csv')
# Exact checks, no floating-point count arithmetic.
C=x[[f'n{d}' for d in range(10)]].to_numpy(dtype=np.int64)
B=x[[f'b{d}' for d in range(100)]].to_numpy(dtype=np.int64).reshape((-1,10,10))
t=x.t.to_numpy();p=x.p.to_numpy()
assert np.all(C.sum(1)==t)
assert np.all(B.sum((1,2))==t)
assert np.all(B.sum(1)==C) and np.all(B.sum(2)==C)
assert np.all(C[x.fold==1]==C[x.fold==1,::-1])
assert np.all(B[x.fold==1]==B[x.fold==1,::-1,::-1])
# Independent plain long division; full periods, no subgroup/complement shortcut.
selected=list(np.flatnonzero(p<=1000))
rng=np.random.default_rng(20261120)
selected+=rng.choice(np.flatnonzero((p>1000)&(p<10000000)),size=32,replace=False).tolist()
for i in selected:
    n=int(p[i]);r=1;digits=[]
    while True:
        d,r=divmod(10*r,n);digits.append(d)
        if r==1:break
    assert len(digits)==t[i]
    a=np.bincount(digits,minlength=10)
    b=np.bincount([10*d+digits[(j+1)%len(digits)] for j,d in enumerate(digits)],minlength=100).reshape(10,10)
    assert np.array_equal(a,C[i]) and np.array_equal(b,B[i])
checks={'all_rows':len(x),'independent_long_division_rows':len(selected),'max_independently_checked_p':int(p[selected].max()),'exact_count_and_flow_checks':'passed','even_period_complement_checks':'passed'}
print(checks,flush=True)
Z=(10*C-t[:,None])/(10*np.sqrt(t[:,None]));z=Z[:,0]
x['pmod40']=p%40;x['pmod4']=p%4
norm=np.linalg.norm(Z,axis=1)

def scalar(a):
    a=np.asarray(a,dtype=float);n=len(a)
    if n==0:return {}
    mu=float(a.mean());sd=float(a.std());q=np.quantile(a,[.01,.05,.25,.5,.75,.95,.99])
    ans={'n':n,'mean':mu,'sd':sd,'q01':float(q[0]),'q05':float(q[1]),'q25':float(q[2]),'median':float(q[3]),'q75':float(q[4]),'q95':float(q[5]),'q99':float(q[6]),'negative_fraction':float(np.mean(a<0)),'near_zero_002':float(np.mean(abs(a)<.02)),'near_zero_005':float(np.mean(abs(a)<.05))}
    if sd>1e-10 and n>=20:
        ans.update(skew=float(stats.skew(a)),excess_kurtosis=float(stats.kurtosis(a)),fitted_gaussian_ks_distance=float(stats.kstest((a-mu)/sd,'norm').statistic),dagostino_normality_p=float(stats.normaltest(a).pvalue))
    return ans
summ=[]
for band in list(range(10))+['all<=500k','sample>500k']:
    mask=(x.band==band).to_numpy() if isinstance(band,int) else (p<=500000 if band=='all<=500k' else p>500000)
    for m in ['all',1,2,3,4,5,6,'non1']:
        sel=mask.copy()
        if m=='non1':sel&=(x['index']!=1).to_numpy()
        elif m!='all':sel&=(x['index']==m).to_numpy()
        if sel.sum()==0:continue
        s=scalar(z[sel]);s.update(band=band,index=m,vector_norm_median=float(np.median(norm[sel])),vector_norm_near005=float(np.mean(norm[sel]<.05)))
        summ.append(s)
pd.DataFrame(summ).to_csv(ROOT/'summary_by_band_index.csv',index=False)
res=[]
for band in list(range(10))+['all<=500k','sample>500k']:
    mask=(x.band==band).to_numpy() if isinstance(band,int) else (p<=500000 if band=='all<=500k' else p>500000)
    for r in [1,3,9,13,27,31,37,39]:
        sel=mask&(x['index']==2).to_numpy()&(p%40==r)
        if sel.sum()==0:continue
        s=scalar(z[sel]);s.update(band=band,pmod40=r,vector_norm_median=float(np.median(norm[sel])),vector_norm_near005=float(np.mean(norm[sel]<.05)))
        res.append(s)
pd.DataFrame(res).to_csv(ROOT/'summary_index2_residue.csv',index=False)
# Rational exact error numerators; atom candidates should be assessed as scale grows.
err=10*C-t[:,None]
atoms=[]
for band in range(10):
    a=(x.band==band).to_numpy()
    for m in ['all',1,2,'non1']:
        a2=a.copy()
        if m=='non1':a2&=(x['index']!=1).to_numpy()
        elif m!='all':a2&=(x['index']==m).to_numpy()
        if not a2.any():continue
        atoms.append({'band':band,'index':m,'n':int(a2.sum()),'zero_digit_abs_error_lt1':float((abs(err[a2,0])<10).mean()),'all_digit_abs_error_lt1':float((abs(err[a2]).max(axis=1)<10).mean()),'zero_digit_abs_z_lt001':float((abs(z[a2])<.01).mean()),'vector_norm_lt001':float((norm[a2]<.01).mean())})
pd.DataFrame(atoms).to_csv(ROOT/'atom_diagnostics.csv',index=False)
# Raw chi_p(q) and discriminant-adjusted sign chi_p(q*) = (p/q).
leg=[]
for band in list(range(10))+['all<=500k','sample>500k']:
    base=(x.band==band).to_numpy() if isinstance(band,int) else (p<=500000 if band=='all<=500k' else p>500000)
    for mod4 in ['all',1,3]:
        mask=base&(x['index']==2).to_numpy()
        if mod4!='all':mask&=(p%4==mod4)
        for q in [3,7,11,13,17,19,23]:
            sel=mask&(p!=q);pp=p[sel]
            v=np.array([1 if pow(int(n%q),(q-1)//2,q)==1 else -1 for n in pp],dtype=float)
            if not len(v):continue
            leg.append({'band':band,'index':2,'pmod4':mod4,'q':q,'n':len(v),'mean_chi_qstar':float(v.mean()),'standard_error':float(v.std()/np.sqrt(len(v))),'candidate_prediction':-1/(q*(q-1)-1)})
pd.DataFrame(leg).to_csv(ROOT/'index2_legendre_bias.csv',index=False)
# Joint covariance matrices; local digit sum/flow/complement reduce support.
vec=[]
for band in ['all<=500k','sample>500k']:
    base=p<=500000 if band=='all<=500k' else p>500000
    for m in [2,3,4,6]:
        for mod4 in ['all',1,3]:
            mask=base&(x['index']==m).to_numpy()
            if mod4!='all':mask&=(p%4==mod4)
            zz=Z[mask]
            if len(zz)<20:continue
            cov=np.cov(zz,rowvar=False,bias=True)
            vec.append({'band':band,'index':m,'pmod4':mod4,'n':len(zz),'mean':zz.mean(0).tolist(),'cov_eigenvalues':np.linalg.eigvalsh(cov).tolist(),'covariance':cov.tolist()})
# Pair counts: count 00, covariance flow exact tested above.
pair=[]
zb=(100*B.reshape((-1,100))-t[:,None])/(100*np.sqrt(t[:,None]))
for band in range(10):
    base=(x.band==band).to_numpy()
    for m in ['all',1,2,'non1']:
        sel=base.copy()
        if m=='non1':sel&=(x['index']!=1).to_numpy()
        elif m!='all':sel&=(x['index']==m).to_numpy()
        for block in [0,1,11,42,99]:
            a=scalar(zb[sel,block]);a.update(band=band,index=m,block=f'{block:02d}');pair.append(a)
pd.DataFrame(pair).to_csv(ROOT/'pair_summary.csv',index=False)
# Population index proportions and sample selection receipt.
bandmeta=[]
populations=[9590,8392,23554,36960,70435,199580,316066,606028,1730527,2760321]
limits=[(2,100000),(100000,200000),(200000,500000),(500000,1000000),(1000000,2000000),(2000000,5000000),(5000000,10000000),(10000000,20000000),(20000000,50000000),(50000000,100000000)]
for b in range(10):
    s=x[x.band==b];counts=s['index'].value_counts()
    bandmeta.append({'band':b,'lo_exclusive':limits[b][0],'hi_inclusive':limits[b][1],'eligible_prime_population':populations[b],'sample_size':len(s),'method':'census' if b<3 else 'uniform_without_replacement','index_counts':{str(int(k)):int(v) for k,v in counts.items()}})

# The four index-2 parity classes; modulo 8 fixes chi(-1),chi(2).
rank2=[]
for band in ['all<=500k','sample>500k']:
    base=p<=500000 if band=='all<=500k' else p>500000
    for mod8 in [1,3,5,7]:
        sel=base&(x['index']==2).to_numpy()&(p%8==mod8)
        zz=Z[sel]
        cov=np.cov(zz,rowvar=False,bias=True)
        rank2.append({'band':band,'pmod8':mod8,'n':len(zz),'mean':zz.mean(0).tolist(),'cov_eigenvalues':np.linalg.eigvalsh(cov).tolist()})
# Kummer-predicted mod40 weights conditional on index 2.
weight_comparisons=[]
residue_weights={1:4/57,3:10/57,9:5/57,13:5/57,27:10/57,31:8/57,37:5/57,39:10/57}
for b in range(10):
    sel=(x.band==b).to_numpy()&(x['index']==2).to_numpy()
    for r,w in residue_weights.items():
        weight_comparisons.append({'band':b,'pmod40':r,'n_index2':int(sel.sum()),'count':int((sel&(p%40==r)).sum()),'observed':float(np.mean(p[sel]%40==r)),'prediction':w})
pd.DataFrame(weight_comparisons).to_csv(ROOT/'index2_residue_weights.csv',index=False)
# Known zero-coordinate families: primitive root or index2 residue3,27.
known_zero_family=(x['index']==1).to_numpy()|((x['index']==2).to_numpy()&np.isin(p%40,[3,27]))
known_atom=[]
for b in range(10):
    sel=(x.band==b).to_numpy()
    known_atom.append({'band':b,'n':int(sel.sum()),'known_zero_family_count':int((sel&known_zero_family).sum()),'known_zero_family_fraction':float(np.mean(known_zero_family[sel])),'abs_z0_lt0005':float(np.mean(abs(z[sel])<.005)),'abs_z0_lt001':float(np.mean(abs(z[sel])<.01)),'abs_z0_lt002':float(np.mean(abs(z[sel])<.02)),'extra_abs_z0_lt0005':float(np.mean((abs(z[sel])<.005)&~known_zero_family[sel]))})
pd.DataFrame(known_atom).to_csv(ROOT/'known_atom_diagnostics.csv',index=False)

report={'index2_rank_by_mod8':rank2,'known_atom':known_atom,'index2_residue_weight_comparisons':weight_comparisons,'checks':checks,'bands':bandmeta,'summaries':summ,'index2_by_residue':res,'index2_legendre_bias':leg,'joint_covariances':vec,'atom_diagnostics':atoms}
(ROOT/'statistics.json').write_text(json.dumps(report,indent=2))
print(pd.DataFrame(summ).query("index in [1,2,3,4,'non1']")[["band","index","n","mean","sd","skew","excess_kurtosis","near_zero_002"]].to_string(index=False),flush=True)
print('\nIndex 2 pmod40:\n',pd.DataFrame(res).query("band == 'sample>500k'")[["pmod40","n","mean","sd","skew","excess_kurtosis","vector_norm_median"]].to_string(index=False),flush=True)
print('\nLegendre biases:\n',pd.DataFrame(leg).query("band == 'sample>500k' and pmod4 == 'all'").to_string(index=False),flush=True)
