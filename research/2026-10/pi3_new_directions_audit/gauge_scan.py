from biorthogonal_private_poles import *
def blocks(h,B):
 A=h+2*B-1;shared=list(range(h));U=list(range(h,h+B));V=list(range(h+B,A+1));ans=[];qs=[]
 for a in [s.Rational(1,4),s.Rational(3,4)]:
  Z=[a+j for j in range(B)]
  F=residue_columns(shared,U,Z);G=residue_columns(shared,V,Z)
  F=F.col_join(s.zeros(A+1-F.rows,h))
  G=G.col_join(s.zeros(A+1-G.rows,h))
  ans.append(F.T*raw_matrix(A,a)*G)
  qs.append([prod((-k-z for z in Z),start=s.Integer(1)) for k in shared])
 return ans,qs
if __name__=='__main__':
 cases=[]
 for h,B in [(6,1),(8,2),(12,2),(18,2),(18,4)]:
  mats,qs=blocks(h,B)
  for g in [-2,-1,0,1,2]:
   ds=[s.diag(*[q**g for q in v]) for v in qs]
   T=(3*ds[0]*mats[0]*ds[0].inv()-ds[1]*mats[1]*ds[1].inv())/2
   ns=primitive(T,s.eye(h));lv,ht,sgn=diagnostic(ns,2)
   rec=dict(h=h,B=B,gauge=g,log_primitive=lv,log_height=ht,sign=sgn)
   print(json.dumps(rec),flush=True);cases.append(rec)
   if h==18 and B==2 and g==1:Path('/mnt/data/pi_bridge_work/primitive_private_common_cauchy.json').write_text(json.dumps(ns))
 Path('/mnt/data/pi_bridge_work/gauge_scan.json').write_text(json.dumps(cases,indent=2))
