"""Exact coefficient counterexample and corrected gauge identity."""
from fractions import Fraction as Q

p,s,ell,N=5,3,17,50

def convolution(a,b):
    return [sum((a[k]*b[n-k] for k in range(n+1)),Q(0)) for n in range(N+1)]

def substitute(a):
    return [a[n//ell] if n%ell==0 else Q(0) for n in range(N+1)]

def inverse(a):
    b=[Q(0)]*(N+1); b[0]=1/a[0]
    for n in range(1,N+1):
        b[n]=-sum((a[k]*b[n-k] for k in range(1,n+1)),Q(0))/a[0]
    return b

def valuation(x):
    if not x:return 10**9
    n,d=x.numerator,x.denominator
    v=0
    while n%ell==0:n//=ell;v+=1
    while d%ell==0:d//=ell;v-=1
    return v

J=[Q(0)]+[sum((Q(1,d**s) for d in range(1,n+1)
    if n%d==0 and d%p),Q(0)) for n in range(1,N+1)]
sigma1=lambda n:sum(d for d in range(1,n+1) if n%d==0)
A=[Q(1)]+[Q(6*sigma1(n)-30*(sigma1(n//5) if n%5==0 else 0))
             for n in range(1,N+1)]
eta=Q(2,7)
Jeta=J.copy();Jeta[0]=eta
H=convolution(A,Jeta)
raw=[a-Q(1,ell**s)*b for a,b in zip(J,substitute(J))]
wrong=[a-Q(1,ell**s)*b for a,b in zip(H,substitute(H))]
assert min(map(valuation,raw))>=0
assert valuation(wrong[ell+1])==-s
scaled=ell**s*wrong[ell+1]
assert scaled.numerator*pow(scaled.denominator,-1,ell)%ell==6
ratio=convolution(A,inverse(substitute(A)))
gauged=convolution(ratio,substitute(H))
correct=[H[n]-Q(1,ell**s)*gauged[n]-(1-Q(1,ell**s))*A[n]*eta
         for n in range(N+1)]
assert correct==convolution(A,raw)
assert min(map(valuation,correct))>=0
print("Raw Frobenius residual: integral through degree",N)
print("False scalar residual: valuation -3 at degree18; scaled residue6 mod17")
print("Corrected gauge identity: exact through degree",N)
print("ALL SCALAR GAUGE CHECKS PASSED")
