"""Integer-arithmetic enclosures for the finite primitive-polynomial tests.

For s>1 the Euler--Maclaurin expansion through B_{2m-2} has remainder
bounded by |B_{2m}| (s)_{2m-1} / ((2m)! N^{s+2m-1}).
Every finite term is rounded down after multiplication by 10^digits;
one integer unit per term is added to the upper endpoint. No floating
point zeta value is used by these certificates.
"""
from math import factorial
from fractions import Fraction
import sympy as sp
import time,json,sys
from pathlib import Path
sys.set_int_max_str_digits(0)

def ceildiv(a,b):return -((-a)//b)

def zeta_interval(s,digits=3000,N=4000,m=1000):
 scale=10**digits
 lower=0;terms=0
 def push(p,q):
  nonlocal lower,terms
  lower+=p*scale//q;terms+=1
 for k in range(1,N):push(1,k**s)
 push(1,(s-1)*N**(s-1));push(1,2*N**s)
 # The integer s lets us cancel the factorial ratio before arithmetic.
 for j in range(1,m):
  bj=sp.bernoulli(2*j)
  f=Fraction(1,factorial(s-1))
  for k in range(1,s-1):f*=2*j+k
  # (s)_{2j-1}/(2j)! = (2j+1)...(2j+s-2)/(s-1)!
  p=int(bj.p)*f.numerator
  q=int(bj.q)*f.denominator*N**(s+2*j-1)
  push(p,q)
 bj=sp.bernoulli(2*m)
 f=Fraction(1,factorial(s-1))
 for k in range(1,s-1):f*=2*m+k
 err=ceildiv(abs(int(bj.p))*f.numerator*scale,int(bj.q)*f.denominator*N**(s+2*m-1))
 return (lower-err,lower+terms+err),scale,err

def polyval_interval(coeffs,interval,scale):
 lo=hi=int(coeffs[0])*scale
 xlo,xhi=interval
 for a in coeffs[1:]:
  v=[lo*xlo,lo*xhi,hi*xlo,hi*xhi]
  lo=min(v)//scale+int(a)*scale
  hi=ceildiv(max(v),scale)+int(a)*scale
 return lo,hi

def certify_case(coeffs,interval,scale):
 lo,hi=polyval_interval(coeffs,interval,scale)
 sign=1
 if hi<0:lo,hi,sign=-hi,-lo,-1
 assert lo>scale, 'This case does not certify abs(P(xi))>1 at the given precision.'
 # A coarse, transparent rational enclosure: 10^e < abs(P(xi)) < 10^(e+1).
 e=len(str(lo//scale))-1
 assert lo>scale*10**e and hi<scale*10**(e+1)
 return {'lower_power_of_10':e,'upper_power_of_10':e+1,'absolute_value_greater_than_1':True,'sign':sign}

if __name__=='__main__':
 from paired import baseline,primitive_polynomial
 from tail_exact import tail_matrices
 t=time.time()
 i3,S,e3=zeta_interval(3);i5,_,e5=zeta_interval(5)
 xi=(i3[0]+i5[0],i3[1]+i5[1])
 print('zeta intervals ready',time.time()-t,'error units',e3,e5,flush=True)
 cases=[]
 for name,args in [('aligned_b6',(40,3,6)),('aligned_b4',(40,3,4)),('lai_tail',(4,))]:
  A,C=tail_matrices(args[0],1) if name=='lai_tail' else baseline(*args,1)
  coeffs=primitive_polynomial(A,C)
  out=certify_case(coeffs,xi,S)
  out.update({'family':name,'parameters':args,'degree':len(coeffs)-1})
  cases.append(out);print(out,flush=True)
 with open(Path(__file__).with_name('finite_value_certificates.json'),'w') as f:
  json.dump({'digits':3000,'EM_N':4000,'EM_m':1000,'cases':cases},f,indent=2)
 print('total time',time.time()-t)
