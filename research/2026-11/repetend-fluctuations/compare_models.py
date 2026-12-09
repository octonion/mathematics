"""Reproducible comparisons, analytic Euler-product moments, and figures.

All arithmetic model parameters are derived before comparison; none is fitted
to the observed counts. Gaussian parameters are fitted for a descriptive foil.
"""
from pathlib import Path
import itertools, json, math
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'output';OUT.mkdir(exist_ok=True)
p=pd.read_csv(ROOT/'prime_statistics/prime_counts.csv')
C=p[[f'n{d}' for d in range(10)]].to_numpy(dtype=np.int64)
t=p.t.to_numpy();prime=p.p.to_numpy();idx=p['index'].to_numpy()
Z=(10*C-t[:,None])/(10*np.sqrt(t[:,None]))
eps=np.where(prime%4==1,1,-1);sgn=np.where(np.isin(prime%8,[1,7]),1,-1)
high=prime>10_000_000
models={n:pd.read_csv(ROOT/f'prime_statistics/euler_{n}.csv') for n in ['biased','fair','biased_cutoff1000']}

def primes_to(n):
    a=np.ones(n+1,bool);a[:2]=False
    for q in range(2,math.isqrt(n)+1):
        if a[q]:a[q*q::q]=False
    return np.flatnonzero(a)

def coefficients(e,s,d):
    rr=np.array([1,3,7,9]);f=lambda r:(np.sin(2*np.pi*r*(d+1)/10)-np.sin(2*np.pi*r*d/10)) if e==1 else (np.cos(2*np.pi*r*d/10)-np.cos(2*np.pi*r*(d+1)/10))
    c=f(rr).astype(float)
    for a in range(1,5):c+=(s/2)**a*f((2**a*rr)%10)/(1-1/16)
    c+=s/(5-s)*f(5)
    c/=np.pi*np.sqrt(2)
    theta=np.array([1,-1j,1j,-1],complex)
    co=np.array([np.sum(c*np.conj(theta**j))/4 for j in range(4)])
    co[np.abs(co)<1e-13]=0
    return co

def moment_predictions(e,s,d,bound=1000000):
    q=primes_to(bound);q=q[(q!=2)&(q!=5)]
    bias=-np.where((e==-1)&(q%4==3),-1.,1.)/(q.astype(float)*(q-1)-1)
    prob=(1+bias)/2
    th=np.array([0,1,1j,-1j,-1],complex)[q%5]
    co=coefficients(e,s,d);nz=np.flatnonzero(co)
    mu=[1.]
    for k in range(1,5):
        total=0j
        for tup in itertools.product(nz,repeat=k):
            plus=np.ones(len(q),complex);minus=plus.copy()
            factor=1+0j
            for j in tup:
                plus/=(1-th**j/q);minus/=(1+th**j/q);factor*=co[j]
            total+=factor*np.prod(prob*plus+(1-prob)*minus)
        mu.append(float(total.real))
    mean=mu[1];var=mu[2]-mean**2
    if var<1e-14:return dict(mean=mean,sd=0.,skew=None,excess_kurtosis=None)
    return dict(mean=mean,sd=math.sqrt(var),skew=(mu[3]-3*mean*mu[2]+2*mean**3)/var**1.5,excess_kurtosis=(mu[4]-4*mean*mu[3]+6*mean**2*mu[2]-3*mean**4)/var**2-3)

rows=[];analytic={};curves=[]
for e,s in [(1,1),(1,-1),(-1,1),(-1,-1)]:
    # The last stratum has exactly vanishing leading Z0; compare Z1 instead.
    digit=1 if (e,s)==(-1,-1) else 0
    mask=high&(idx==2)&(eps==e)&(sgn==s)
    z=Z[mask,digit]
    pred=moment_predictions(e,s,digit)
    small=moment_predictions(e,s,digit,10000)
    analytic[str((e,s))]={'digit':digit,'prime_cutoff':1000000,'moments':pred,'cutoff10000':small}
    row=dict(epsilon=e,s=s,pmod8={ (1,1):1,(1,-1):5,(-1,1):7,(-1,-1):3}[(e,s)],digit=digit,n=len(z),observed_mean=z.mean(),observed_sd=z.std(),observed_skew=stats.skew(z),observed_excess_kurtosis=stats.kurtosis(z),gaussian_ks=stats.kstest((z-z.mean())/z.std(),'norm').statistic)
    for k,v in pred.items():row['predicted_'+k]=v
    for name,m in models.items():
        sample=m.loc[(m.epsilon==e)&(m.s==s),f'Z{digit}'].to_numpy()
        row[name+'_ks']=stats.ks_2samp(z,sample).statistic
    rows.append(row);curves.append((e,s,digit,z))
pd.DataFrame(rows).to_csv(OUT/'euler_comparison.csv',index=False)
(OUT/'euler_analytic_moments.json').write_text(json.dumps(analytic,indent=2))
print(pd.DataFrame(rows).round(6).to_string(index=False),flush=True)

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','figure.facecolor':'white','axes.labelcolor':'#263342','text.color':'#263342','axes.edgecolor':'#8b97a5'})
fig,axes=plt.subplots(2,2,figsize=(11,7.7),layout='constrained')
for ax,(e,s,d,z) in zip(axes.flat,curves):
    m=models['biased'];b=m.loc[(m.epsilon==e)&(m.s==s),f'Z{d}'].to_numpy()
    m=models['fair'];f=m.loc[(m.epsilon==e)&(m.s==s),f'Z{d}'].to_numpy()
    lo,hi=np.quantile(np.r_[z,b],[.001,.999]);xs=np.linspace(lo-.03,hi+.03,500)
    ax.plot(np.sort(z),np.arange(1,len(z)+1)/len(z),color='#1c3455',lw=2,label='Prime observations')
    ax.plot(xs,np.searchsorted(np.sort(b),xs,side='right')/len(b),color='#007d79',lw=2,label='Arithmetic model')
    ax.plot(xs,np.searchsorted(np.sort(f),xs,side='right')/len(f),color='#b88531',lw=1.5,ls='--',label='Fair-sign model')
    ax.plot(xs,stats.norm.cdf(xs,z.mean(),z.std()),color='#bc4b51',lw=1.2,ls=':',label='Fitted Gaussian')
    mod={(1,1):1,(1,-1):5,(-1,1):7,(-1,-1):3}[(e,s)]
    ax.set(title=f'Index 2, p = {mod} (mod 8); digit {d} (n={len(z)})',xlabel=rf'$Z_{d}$',ylabel='Cumulative probability',xlim=(lo-.03,hi+.03),ylim=(-.02,1.02))
    ax.grid(axis='y',alpha=.15)
axes[0,0].legend(frameon=False,fontsize=8,loc='lower right')
fig.suptitle('Arithmetic model versus prime observations\nPrimes sampled between 10 million and 100 million; no fitted arithmetic parameters',fontsize=13)
fig.savefig(OUT/'arithmetic_model_comparison.png',dpi=180)
fig.savefig(OUT/'arithmetic_model_comparison.pdf')
plt.close(fig)

known=(idx==1)|((idx==2)&np.isin(prime%40,[3,27]))
atom=[]
for d in range(10):
    expected=(idx==1)|((d in [0,9])&(idx==2)&np.isin(prime%40,[3,27]))
    rem=high&~expected
    atom.append(dict(digit=d,known_family_count=int(np.sum(high&expected)),high_count=int(high.sum()),near_0001_outside=float(np.mean(abs(Z[rem,d])<.001)),near_0003_outside=float(np.mean(abs(Z[rem,d])<.003)),near_001_outside=float(np.mean(abs(Z[rem,d])<.01))))
pd.DataFrame(atom).to_csv(OUT/'all_digit_atom_checks.csv',index=False)

# Arithmetic weights are assessed per window, never treating the stratified
# sample as uniform over the whole interval of prime denominators.
A=.3739558136192022880547280543464164
fig,axes=plt.subplots(1,2,figsize=(11,4),layout='constrained')
ax=axes[0];counts=[]
for band in range(3,10):
    m=p.band.to_numpy()==band;n=m.sum();y=known[m].mean();counts.append((band,y,math.sqrt(y*(1-y)/n)))
ax.errorbar(np.arange(7),[r[1] for r in counts],yerr=[1.96*r[2] for r in counts],fmt='o',color='#1c3455',capsize=3,label='Exact-family fraction; approximate 95% sampling interval')
ax.axhline(24*A/19,color='#007d79',ls='--',label=r'$24A/19=0.472365\ldots$')
ax.set_xticks(np.arange(7),['.5–1','1–2','2–5','5–10','10–20','20–50','50–100'],rotation=25)
ax.set(xlabel='Prime window (millions)',ylabel='Fraction',title='Families contributing the scalar zero atom',ylim=(.45,.51));ax.legend(fontsize=7,frameon=False)
ax=axes[1];rem=Z[high&~known,0];bins=np.linspace(-.75,1.5,66)
ax.hist(rem,bins=bins,density=True,color='#b7c7db',edgecolor='white',label='Observed, known zero families removed')
xs=np.linspace(-.75,1.5,400);ax.plot(xs,stats.norm.pdf(xs,rem.mean(),rem.std()),color='#bc4b51',lw=2,label='Gaussian fitted by mean and variance')
ax.set(xlabel=r'$Z_0$',ylabel='Density',title='Observed remainder differs from a Gaussian');ax.legend(fontsize=7,frameon=False)
fig.savefig(OUT/'atoms_and_remainder.png',dpi=180);fig.savefig(OUT/'atoms_and_remainder.pdf');plt.close(fig)

# Validate integer-denominator reduction against direct decimal long division.
low=pd.read_csv(ROOT/'integer_statistics/integers.csv')
chosen=pd.concat([low[low.n<=1000],low[(low.n>1000)&(low.n<=100000)].sample(37,random_state=1901),low[(low.n>100000)&(low.n<1000000)].sample(8,random_state=1902)])
for row in chosen.itertuples(index=False):
    seen={};digits=[];r=1
    while r and r not in seen:
        seen[r]=len(digits);d,r=divmod(10*r,row.n);digits.append(d)
    assert r
    cycle=digits[seen[r]:]
    assert len(cycle)==row.t
    assert np.array_equal(np.bincount(cycle,minlength=10),[getattr(row,f'N{d}') for d in range(10)])
(OUT/'integer_verification.txt').write_text(f'{len(chosen)} independent direct long-division checks passed. Prefix and cycle were found without denominator factorization.\n')

files=[ROOT/'integer_statistics/integers.csv',ROOT/'integer_statistics/integers_high.csv']
xx=pd.concat([pd.read_csv(f) for f in files if f.exists()],ignore_index=True)
zz=(10*xx[[f'N{d}' for d in range(10)]].to_numpy()-xx.t.to_numpy()[:,None])/(10*np.sqrt(xx.t.to_numpy()[:,None]))
ints=[]
for b in sorted(xx.bin.unique()):
    for typ in ['all','coprime','composite_coprime']:
        m=xx.bin.to_numpy()==b
        if typ!='all':m&=xx.n.to_numpy()==xx.q.to_numpy()
        if typ=='composite_coprime':m&=xx.prime.to_numpy()==0
        a=zz[m,0]
        ints.append(dict(band=int(b),family=typ,n=len(a),mean=a.mean(),sd=a.std(),skew=stats.skew(a),excess_kurtosis=stats.kurtosis(a),vector_rms=np.sqrt(np.mean(zz[m]**2)),abs_z0_lt001=np.mean(abs(a)<.01)))
pd.DataFrame(ints).to_csv(OUT/'integer_summary.csv',index=False)
print('integer rows:',len(xx),'independent checks:',len(chosen),flush=True)

# Preserve exact numerical provenance and stated sampling design.
summary=dict(prime_rows=len(p),prime_census=int(np.sum(prime<=500000)),prime_holdouts=int(np.sum(prime>500000)),highest_windows_rows=int(high.sum()),highest_index2=int(np.sum(high&(idx==2))),known_scalar_atom_fraction=float(np.mean(known[high])),predicted_scalar_atom=24*A/19,integer_rows=len(xx),integer_checks=len(chosen),euler_samples_per_class=50000,euler_prime_cutoff=10000,analytic_prime_cutoff=1000000,model_parameters_fitted=0)
(OUT/'experiment_summary.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2),flush=True)
