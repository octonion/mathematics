from functools import lru_cache
from fractions import Fraction
import sympy as s
T=s.symbols('t');L=s.symbols('L')
@lru_cache(None)
def H(n,k): return sum((s.Rational(1,j**k) for j in range(1,n+1)),s.Rational(0))
def E(a,r):return (T+a)**(-r)+(-1)**r*(T-a)**(-r)
def O(a,r):return (T+a)**(-r)-(-1)**r*(T-a)**(-r)
@lru_cache(None)
def coefficients(a,r,b,ss):
 R=s.cancel(E(a,r)*O(b,ss));out={}
 for x in sorted(set([a,-a,b,-b])):
  order=(r if abs(x)==a else 0)+(ss if abs(x)==b else 0)
  P=s.cancel((T+x)**order*R)
  for k in range(1,order+1):
   val=s.diff(P,T,order-k).subs(T,-x)/s.factorial(order-k)
   val=s.cancel(val)
   if val:out[x,k]=val
 assert s.cancel(R-sum(c*(T+x)**(-k) for (x,k),c in out.items()))==0
 assert all(out.get((-x,k),0)==(-1)**(k+1)*c for (x,k),c in out.items())
 assert sum(c for (x,k),c in out.items() if k==1)==0
 cubic=sum(c for (x,k),c in out.items() if k==3)
 assert cubic==(2 if a==b and r+ss==3 else 0),(a,r,b,ss,cubic)
 return out
def Dx(x,k,z):
 if x>0:return sum((z+j)**(-k) for j in range(1,x+1))
 return -sum((z-j)**(-k) for j in range(-x))
def TR(a,r,b,ss,m,z):
 return sum(c*(Dx(x,k,z)-H(2*m+x,k)) for (x,k),c in coefficients(a,r,b,ss).items())
checks=0
for m in range(1,4):
 inds=[(a,r) for a in range(1,m+1) for r in (1,2)]
 K=s.Matrix([[TR(a,r,b,ss,m,s.Rational(-1,6)) for b,ss in inds] for a,r in inds])
 C=s.Matrix([[2 if a==b and r+ss==3 else 0 for b,ss in inds] for a,r in inds])
 print('m',m,'detK',s.factor(K.det()),flush=True)
 if m==1:print('m1 shifted determinant',s.factor((K-90*L*C).det()),flush=True)
 for a,r in inds:
  for b,ss in inds:
   assert TR(a,r,b,ss,m,s.Rational(-1,6))==TR(a,r,b,ss,m,s.Rational(-5,6))
   for h in (m,2*m,4*m):
    actual=sum(E(a,r).subs(T,n)*O(b,ss).subs(T,n) for n in range(2*m+1,h+1)) if h>=2*m else -sum(E(a,r).subs(T,n)*O(b,ss).subs(T,n) for n in range(h+1,2*m+1))
    predicted=TR(a,r,b,ss,m,s.Integer(h))+H(h,3)*sum(c for (x,k),c in coefficients(a,r,b,ss).items() if k==3)
    assert actual==predicted,(m,a,r,b,ss,h,actual,predicted)
    checks+=1
print('Exact reflection, cubic-block, and oriented moment checks:',checks)
for p in list(s.primerange(7,300)):
 h=p//6;b=s.bernoulli(p-3)
 bm=int(s.numer(b))*pow(int(s.denom(b)),-1,p)%p
 hm=sum(pow(n,-3,p) for n in range(1,h+1))%p
 assert hm==(-30*bm)%p,(p,hm,bm)
print('Bernoulli cube congruence verified at every prime 7<=p<300')

def modrat(x,p):return int(s.numer(x))*pow(int(s.denom(x)),-1,p)%p

def rankmod(M,p):
 A=[list(row) for row in M];nr=len(A);nc=len(A[0]);row=0
 for col in range(nc):
  pivot=next((i for i in range(row,nr) if A[i][col]%p),None)
  if pivot is None:continue
  A[row],A[pivot]=A[pivot],A[row]
  u=pow(A[row][col],-1,p)
  A[row]=[a*u%p for a in A[row]]
  for i in range(nr):
   if i==row:continue
   c=A[i][col]
   A[i]=[(x-c*y)%p for x,y in zip(A[i],A[row])]
  row+=1
  if row==nr:break
 return row

gramchecks=0
for m in range(1,4):
 inds=[(a,r) for a in range(1,m+1) for r in (1,2)]
 K=[[TR(a,r,b,ss,m,s.Rational(-1,6)) for b,ss in inds] for a,r in inds]
 C=[[2 if a==b and r+ss==3 else 0 for b,ss in inds] for a,r in inds]
 for p in s.primerange(6*m+2,150):
  c=modrat(s.bernoulli(p-3)/3,p)
  h=p//6
  nodes=list(range(2*m+1,h+1)) if h>=2*m else list(range(h+1,2*m+1))
  sign=1 if h>=2*m else -1
  Ev=[[ (pow(n+a,-r,p)+(-1)**r*pow(n-a,-r,p))%p for n in nodes] for a,r in inds]
  Ov=[[ (pow(n+a,-r,p)-(-1)**r*pow(n-a,-r,p))%p for n in nodes] for a,r in inds]
  Gram=[[sign*sum(x*y for x,y in zip(Ev[i],Ov[j]))%p for j in range(2*m)] for i in range(2*m)]
  shifted=[[(modrat(K[i][j],p)-90*c*C[i][j])%p for j in range(2*m)] for i in range(2*m)]
  assert shifted==Gram,(m,p,c,shifted,Gram)
  rank=rankmod(shifted,p)
  assert rank<=abs(h-2*m),(m,p,rank,h)
  gramchecks+=(2*m)**2
  if p==24*m+1:
   assert rank==2*m
   print('Seed q=',p,'m=',m,'c=',c,'shifted Gram rank=',rank)
print('Exact modular shifted-Gram entry checks:',gramchecks)
