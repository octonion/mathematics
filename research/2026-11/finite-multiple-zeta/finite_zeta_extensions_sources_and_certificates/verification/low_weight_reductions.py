from functools import lru_cache
from collections import Counter
import sympy as S
@lru_cache(None)
def comp(n):
 if n==0:return ((),)
 return tuple((i,)+t for i in range(1,n+1) for t in comp(n-i))
@lru_cache(None)
def dual(s):
 acc=0;cuts=set()
 for a in s[:-1]:acc+=a;cuts.add(acc)
 new=sorted(set(range(1,sum(s)))-cuts)+[sum(s)]
 return tuple(b-a for a,b in zip([0]+new,new))
@lru_cache(None)
def stuffle(a,b):
 if not a:return ((b,1),)
 if not b:return ((a,1),)
 d=Counter()
 for s,c in stuffle(a[1:],b):d[(a[0],)+s]+=c
 for s,c in stuffle(a,b[1:]):d[(b[0],)+s]+=c
 for s,c in stuffle(a[1:],b[1:]):d[(a[0]+b[0],)+s]+=c
 return tuple(d.items())
def coarsen(k):
 if not k:return ((),)
 out=[]
 for mask in range(1<<(len(k)-1)):
  ar=[k[0]]
  for j,v in enumerate(k[1:]):
   if mask>>j&1: ar.append(v)
   else:ar[-1]+=v
  out.append(tuple(ar))
 return out
cc={():S.Integer(1)}
for w in range(1,7):
 ks=comp(w);pos={k:j for j,k in enumerate(ks)}; eq=[];rhs=[]
 def add(coefs,b=0):
  row=[0]*len(ks)
  for k,c in coefs:row[pos[k]]+=c
  eq.append(row);rhs.append(b)
 add([((w,),1)])
 for k in ks:
  add([(k,1),(k[::-1],-(-1)**w)])
  add([(v,1) for v in coarsen(k)]+[(v,1) for v in coarsen(dual(k))])
 for a in range(1,w):
  for u in comp(a):
   for v in comp(w-a):
    b=cc.get(u,0)*cc.get(v,0) if w==6 and a==3 else 0
    add(stuffle(u,v),b)
 if w==3:add([((1,2),1)],1)
 if w==5:add([((1,4),1)],1)
 A=S.Matrix(eq);B=S.Matrix(rhs)
 print('weight',w,'vars',len(ks),'rank',A.rank(),'augmented',A.row_join(B).rank())
 sol=S.linsolve((A,B))
 vals=next(iter(sol))
 for k,v in zip(ks,vals): cc[k]=v
 print({k:str(cc[k]) for k in ks if cc[k]!=0})
from fractions import Fraction
from pathlib import Path
import json
out=[]
for w in range(1,7):
 for k in comp(w):out.append({'index':list(k),'weight':w,'coefficient':str(cc[k]),'factor':{1:'0',2:'0',3:'a',4:'0',5:'b',6:'a^2'}[w]})
Path(__file__).with_name('low_weight_coefficients.json').write_text(json.dumps(out,indent=2))
for p in (11,17,23,29):
 @lru_cache(None)
 def zp(k,N):
  if not k:return 1
  return sum(zp(k[:-1],n)*pow(n,-k[-1],p) for n in range(1,N))%p
 a=zp((1,2),p);b=zp((1,4),p)
 for w in range(1,7):
  factor={1:0,2:0,3:a,4:0,5:b,6:a*a}[w]
  for k in comp(w):
   rat=Fraction(str(cc[k]));pred=rat.numerator*pow(rat.denominator,-1,p)*factor%p
   assert pred==zp(k,p),(p,k,pred,zp(k,p))
 print('All63 lowweight coefficients verified at p=',p)
