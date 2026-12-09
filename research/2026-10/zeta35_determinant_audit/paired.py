import sympy as s
from fractions import Fraction as F
from functools import lru_cache
import mpmath as mp
import time

def pmul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c

def prodlin(vals):
 p=[1]
 for a in vals:p=pmul(p,[a,1])
 return p

def peval(p,x):
 a=0
 for y in p[::-1]:a=a*x+y
 return a

@lru_cache(None)
def bern(n):return F(s.bernoulli(n))

@lru_cache(None)
def moment(m,e):
 # mu_m(t^e)
 return (-1)**e*bern(2*e+2)*F(__import__('math').factorial(2*e+2*m+1),__import__('math').factorial(2*e+2)*__import__('math').factorial(2*m))

def rational_moments(K,N,b,m,maxk):
 H=K-N
 tail=prodlin([j*j for j in range(N+1,K+1)])
 dn=prodlin([j*j for j in range(1,N+1)])
 num=[1]
 for _ in range(b-1):num=pmul(num,dn)
 # divide num by tail
 rem=num[:]; quo=[0]*max(0,len(num)-H)
 while len(rem)>H:
  a=rem[-1];i=len(rem)-H-1;quo[i]=a
  for j in range(H+1):rem[i+j]-=a*tail[j]
  rem.pop()
 rem+= [0]*(H-len(rem))
 vals=[[] for _ in range(2)]
 hc=F(0);res=[]
 for j in range(1,K+1):
  hc+=F(1,j**(2*m+1))
  if j<=N:continue
  den=1
  for k in range(N+1,K+1):
   if j!=k:den*=k*k-j*j
  coeff=F(peval(num,-j*j),den)
  res.append((j,coeff*j**(2*m),coeff*(-j**(2*m)*hc-F(1,2*m)+F(1,2*j))))
 for k in range(maxk+1):
  pol=sum(a*moment(m,e) for e,a in enumerate(quo))
  vals[0].append(pol+sum(v*(-j*j)**k for j,c,v in res))
  vals[1].append(sum(c*(-j*j)**k for j,c,v in res))
  a=rem[-1]
  rem=[0]+rem
  for j in range(H+1):rem[j]-=a*tail[j]
  rem.pop()
  quo=[a]+quo
 return vals

def paired_matrices(K,N=0,b=1,c=1,sign='all'):
 H=K-N
 signs=[1 if sign=='all' else (-1)**j for j in range(N+1,K+1)]
 sx=prodlin([-j*ss for j,ss in zip(range(N+1,K+1),signs)])
 P=[];Q=[]
 for i in range(H):
  u=[0]*i+sx
  q=[(-1)**j*u[2*j] for j in range((len(u)+1)//2)]
  p=[(-1)**j*u[2*j+1] for j in range(len(u)//2)]
  P.append(p+[0]*(H-len(p)));Q.append(q+[0]*(H-len(q)))
 P=s.Matrix(P);Q=s.Matrix(Q)
 a5,c5=rational_moments(K,N,b,2,2*H-2)
 a3,c3=rational_moments(K,N,b,1,2*H-2)
 M=lambda a:s.Matrix(H,H,lambda i,j:a[i+j])
 CM=P*M(c5)*P.T
 assert CM==Q*M(c3)*Q.T
 AM=P*M(a5)*P.T+c*Q*M(a3)*Q.T
 return AM,CM

def baseline(K,N,b,c):
 H=K-N
 a5,c5=rational_moments(K,N,b,2,2*H-2)
 a3,c3=rational_moments(K,N,b,1,2*H-1)
 A=s.Matrix(H,H,lambda i,j:a5[i+j]-c*a3[i+j+1])
 C=s.Matrix(H,H,lambda i,j:c5[i+j])
 assert C==s.Matrix(H,H,lambda i,j:-c3[i+j+1])
 return A,C

def primitive_polynomial(A,C):
 # Determinant of A+XC has the same primitive normalization as characteristic polynomial -C^{-1}A.
 from sympy.polys.matrices import DomainMatrix
 dC=DomainMatrix.from_Matrix(C).to_field()
 dA=DomainMatrix.from_Matrix(A).convert_to(dC.domain)
 D=-dC.inv().matmul(dA)
 coeffs=D.charpoly()
 coeffs=[s.Rational(c.numerator,c.denominator) for c in coeffs]
 d=s.ilcm(*[c.q for c in coeffs]);nums=[int(c*d) for c in coeffs]
 g=s.igcd(*nums);return [i//g for i in nums]

def eval_poly(nums,c):
 K=len(nums)-1
 mp.mp.dps=max(100,8*K*K)
 xi=mp.zeta(5)+c*mp.zeta(3)
 val=mp.polyval(nums,xi)
 return float(mp.log(abs(val))),float(mp.log(max(abs(a) for a in nums)))

if __name__=='__main__':
 for typ in ['base','all','alt']:
  for K in [4,6,8,10,12,16,20]:
   t=time.time()
   A,C=baseline(K,0,1,1) if typ=='base' else paired_matrices(K,0,1,1,typ)
   ns=primitive_polynomial(A,C);v,ht=eval_poly(ns,1)
   print(typ,K,'logvalue',v,'scaled',v/K**2,'height',ht,'time',time.time()-t,flush=True)
