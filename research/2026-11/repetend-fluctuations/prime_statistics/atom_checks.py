from pathlib import Path
import pandas as pd,numpy as np,json
R=Path(__file__).resolve().parent
x=pd.read_csv(R/'prime_counts.csv');p=x.p.to_numpy();t=x.t.to_numpy();m=x['index'].to_numpy();C=x[[f'n{d}' for d in range(10)]].to_numpy();e=10*C-t[:,None];Z=e/(10*np.sqrt(t[:,None]));z=Z[:,0];norm=np.linalg.norm(Z,axis=1)
fam=(m==1)|((m==2)&np.isin(p%40,[3,27]));rows=[]
for b in list(range(10))+['10m-100m']:
 base=x.band.to_numpy()==b if isinstance(b,int) else p>10000000
 for grp in ['all','index>=3','index2_other','known_zero','outside_known_zero']:
  sel=base.copy()
  if grp=='index>=3':sel&=(m>=3)
  elif grp=='index2_other':sel&=(m==2)&~fam
  elif grp=='known_zero':sel&=fam
  elif grp=='outside_known_zero':sel&=~fam
  s={'band':b,'group':grp,'n':int(sel.sum()),'bounded_error_count':int((abs(e[sel,0])<=10).sum()),'bounded_error_fraction':float(np.mean(abs(e[sel,0])<=10))}
  for eps in [.02,.01,.005,.003,.001,.0003]:
   s[f'z0_abs_lt_{eps}']=float(np.mean(abs(z[sel])<eps));s[f'vector_norm_lt_{eps}']=float(np.mean(norm[sel]<eps))
  rows.append(s)
pd.DataFrame(rows).to_csv(R/'shrinking_neighborhoods.csv',index=False)
by_m=[]
for mm in sorted(set(m[p>10000000])):
 sel=(p>10000000)&(m==mm)
 by_m.append({'index':int(mm),'n':int(sel.sum()),'bounded_zero_error_count':int((abs(e[sel,0])<=10).sum()),'zero_abs_lt001_count':int((abs(z[sel])<.001).sum()),'vector_norm_lt001_count':int((norm[sel]<.001).sum())})
pd.DataFrame(by_m).to_csv(R/'high_window_atom_by_index.csv',index=False)
print(pd.DataFrame(rows).query("group=='index>=3'").to_string(index=False))
print('High window bounded outside family:')
cols=['p','t','index','band','n0']
print(x[(p>10000000)&~fam&(abs(e[:,0])<=10)][cols].to_string(index=False))
print('High window vector norm .001 outside primitive root:')
print(x[(p>10000000)&(m>1)&(norm<.001)][cols].to_string(index=False))
