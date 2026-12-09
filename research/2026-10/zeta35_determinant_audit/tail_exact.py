from paired import *
from math import comb

def tail_matrices(n,c=1):
 A=6*n;B=2*n;h=3*n
 hs=[[F(0)]*(A+B+1) for _ in range(6)]
 for r in [1,2,3,4,5]:
  for k in range(1,A+B+1):hs[r][k]=hs[r][k-1]+F(1,k**r)
 aa=[F(0)]*(2*h-1);cc=[0]*(2*h-1)
 for k in range(A+1):
  ck=comb(A,k)**2*comb(B+k,k)**3
  gg=5*hs[1][k]-3*hs[1][B+k]-2*hs[1][A-k]
  u=-F(c,2)*hs[2][B+k]-F(1,4)*hs[4][B+k]
  v=u*gg-c*hs[3][B+k]-hs[5][B+k]
  pw=1;old=0
  for l in range(2*h-1):
   cc[l]+=ck*pw;aa[l]+=ck*(u*l*old+v*pw)
   old=pw;pw*=-k
 return s.Matrix(h,h,lambda i,j:aa[i+j]),s.Matrix(h,h,lambda i,j:cc[i+j])

def vp_int(a,p):
 a=abs(int(a));v=0
 if a==0:return float('inf')
 while a%p==0:v+=1;a//=p
 return v

def vp(a,p):
 a=s.Rational(a)
 return vp_int(a.p,p)-vp_int(a.q,p)

if __name__=='__main__':
 for n in [1,2,3,4,6,8]:
  t=time.time();A,C=tail_matrices(n,1)
  ns=primitive_polynomial(A,C)
  dc=C.det(method='domain-ge');cont=s.Rational(dc,ns[0]);norm=1
  for i in range(3*n):norm*=__import__('math').factorial(i)**2
  print('n',n,'c1', 'v(q):', [(p,vp(cont,p)-vp(norm,p)) for p in list(s.primerange(6*n,8*n+1))],flush=True)
  if n<=4:
   v,ht=eval_poly(ns,1);print('logprim',v,'scaled',v/n**2,flush=True)
  for q in s.primerange(3,6*n+1):
   if q%9==1 and n==2*(q-1)//9:
    # Evaluate at rational X=0,1,2 and verify predicted -12n (b nonzero)
    print('aux',q,'vals',[vp((A+X*C).det(method='domain-ge'),q)-vp(norm,q) for X in [0,1,2]],flush=True)
  print('time',time.time()-t,flush=True)
