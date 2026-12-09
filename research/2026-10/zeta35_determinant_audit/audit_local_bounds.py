"""Compare the proved bound with exact coefficientwise valuations at small n.
This checks examples; the unbounded-dimensional assertion is proved in the note.
"""
from math import factorial,isqrt
from pathlib import Path
import json
import sympy as s
from tail_exact import tail_matrices,primitive_polynomial,vp

def lower_bound(n,p):
 h=3*n;inf=10**9;dp=[0]+[inf]*h
 for rho in range(min(p,6*n+1)):
  ell=(6*n-rho)//p
  sig=2*(6*n//p)-2*ell+3*((2*n+rho)//p)-3*(2*n//p)
  eta=int(2*n+rho<p);eps=eta*int(6*n-rho<p)
  cap=min(h,2*ell+2)
  cost=[r*r+(sig-6)*r+4*eta*max(0,r-2*ell)+eps*int(r==1) for r in range(cap+1)]
  new=[inf]*(h+1)
  for have in range(h+1):
   if dp[have]==inf:continue
   for r in range(min(cap,h-have)+1):
    new[have+r]=min(new[have+r],dp[have]+cost[r])
  dp=new
 return dp[h]-2*sum(j//p for j in range(h))

if __name__=='__main__':
 rows=[]
 for n in [1,2,3,4,6,8]:
  A,C=tail_matrices(n,1);co=primitive_polynomial(A,C)
  norm=1
  for i in range(3*n):norm*=factorial(i)**2
  content=s.Rational(C.det(method='domain-ge'),co[0]*norm)
  for p in s.primerange(max(5,isqrt(8*n)+1),8*n+1):
   if p*p<=8*n:continue
   bound=lower_bound(n,p);actual=vp(content,p)
   assert actual>=bound,(n,p,bound,actual)
   rows.append({'n':n,'p':int(p),'lower_bound':bound,'exact_Gauss_valuation':actual})
 print('All',len(rows),'local coefficientwise checks passed.')
 Path(__file__).with_name('local_bounds_audit.json').write_text(json.dumps(rows,indent=2))
