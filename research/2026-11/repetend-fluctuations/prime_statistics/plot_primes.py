from pathlib import Path
import pandas as pd,numpy as np,matplotlib.pyplot as plt
from scipy.stats import norm
R=Path(__file__).resolve().parent
x=pd.read_csv(R/'prime_counts.csv');x=x[x.p>10000000].copy()
z=(10*x.n0-x.t)/(10*np.sqrt(x.t));m=x['index'];p=x.p
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.titlesize':12,'axes.labelsize':10,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(2,2,figsize=(11,7.6),constrained_layout=True)
known=(m==1)|((m==2)&p.mod(40).isin([3,27]))
subsets=[(~known,'After removing known zero families','#4358a6'),((m==2)&(p%8==1),'Index 2: primes congruent to 1 mod 8','#278579'),((m==2)&(p%8==5),'Index 2: primes congruent to 5 mod 8','#995195'),((m==2)&(p%8==7),'Index 2: primes congruent to 7 mod 8','#b96c22')]
for a,(sel,title,color) in zip(ax.ravel(),subsets):
 vals=z[sel].to_numpy();mu=vals.mean();sd=vals.std();lo,hi=np.quantile(vals,[0,1]);grid=np.linspace(min(lo,mu-4*sd),max(hi,mu+4*sd),500)
 a.hist(vals,bins=45,density=True,color=color,alpha=.76,edgecolor='white',linewidth=.35,label='Observed full repetends')
 a.plot(grid,norm.pdf(grid,mu,sd),color='#333333',lw=1.7,linestyle='--',label='Gaussian with fitted mean / variance')
 a.set_title(title,loc='left',fontweight='bold');a.set_xlabel(r'$Z_0=(N_p(0)-t_p/10)/\sqrt{t_p}$');a.set_ylabel('Density')
 a.text(.97,.96,f'n = {len(vals):,}\nmean {mu:.3f}, sd {sd:.3f}',transform=a.transAxes,ha='right',va='top',bbox={'facecolor':'white','edgecolor':'none','alpha':.8})
 a.grid(axis='y',alpha=.15)
ax[0,0].legend(frameon=False,fontsize=8,loc='upper left')
fig.suptitle('Digit-count fluctuations retain arithmetic structure',fontsize=17,fontweight='bold')
fig.get_layout_engine().set(rect=(0,.05,1,.95))
fig.text(.015,.012,'Data: 4,096 uniformly sampled primes in each of (10m,20m], (20m,50m], (50m,100m]; seed 20261119.\nFull periods counted exactly. Known zero families: index 1, and index 2 with p congruent to 3 mod 8. Conditional panels show the remaining index-2 classes.',fontsize=9,color='#555555')
fig.savefig(R/'prime_fluctuation_diagnostics.png',dpi=190)
