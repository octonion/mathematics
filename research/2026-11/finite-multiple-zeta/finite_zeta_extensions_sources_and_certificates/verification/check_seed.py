from functools import lru_cache
from collections import Counter
from math import comb
P=17
@lru_cache(None)
def comp(n):
    if n == 0: return ((),)
    return tuple((i,)+tail for i in range(1,n+1) for tail in comp(n-i))
def indices(w):
    return tuple(x for s in range(w+1) for x in sorted(comp(s)))
@lru_cache(None)
def dual(s):
    if not s: return ()
    w=sum(s); stops=set(); acc=0
    for a in s[:-1]:
        acc+=a; stops.add(acc)
    new=sorted(set(range(1,w))-stops)+[w]
    prev=0; result=[]
    for b in new: result.append(b-prev); prev=b
    return tuple(result)
@lru_cache(None)
def stuffle(a,b):
    if not a: return ((b,1),)
    if not b: return ((a,1),)
    out=Counter()
    for s,c in stuffle(a[1:],b): out[(a[0],)+s]+=c
    for s,c in stuffle(a,b[1:]): out[(b[0],)+s]+=c
    for s,c in stuffle(a[1:],b[1:]): out[(a[0]+b[0],)+s]+=c
    return tuple(out.items())
@lru_cache(None)
def zeta_bound(s,N):
    # strictly increasing positive indices with largest strictly below N
    if not s: return 1
    return sum(zeta_bound(s[:-1],n)*pow(n,-s[-1],P) for n in range(1,N))%P
@lru_cache(None)
def Lambda(s,l):
    if not s: return 0
    gamma=dual(s)
    return (-1)**(l+sum(s)-1)*zeta_bound(gamma[:-1],l+1)*pow(l+1,-gamma[-1],P)%P

def Kentry(i,u,j,v):
    return sum(comb(l,i)*comb(i,i+j-l)*sum(c*Lambda(s,l) for s,c in stuffle(u,v)) for l in range(max(i,j),i+j+1))%P

def detmod(mat,p):
    a=[row[:] for row in mat]; n=len(a); det=1; swaps=0; pivots=[]
    for j in range(n):
        k=next((k for k in range(j,n) if a[k][j]%p),None)
        if k is None: return 0,pivots,swaps
        if k!=j: a[j],a[k]=a[k],a[j]; det=-det; swaps+=1
        pivot=a[j][j]%p; pivots.append(pivot); det=det*pivot%p
        inv=pow(pivot,-1,p)
        for k in range(j+1,n):
            mult=a[k][j]*inv%p
            for l in range(j,n): a[k][l]=(a[k][l]-mult*a[j][l])%p
    return det,pivots,swaps

rows=[(i,u) for i in range(8) for u in indices(3)]
cols=[(j,v) for j in range(4) for v in indices(4)]
K=[[Kentry(i,u,j,v) for j,v in cols] for i,u in rows]
res=detmod(K,P)
print('I3',indices(3))
print('I4',indices(4))
print('det mod17, pivots, swaps',res)
assert res[0] == 6
# Cross-check Lambda entries with brute-force tuple enumeration.
from itertools import combinations
checks=0
for w in range(1,8):
  for s in comp(w):
    ds=dual(s)
    assert dual(ds)==s
    for l in range(11):
      direct=0
      for ns in combinations(range(1,l+1),len(ds)-1):
        full=ns+(l+1,)
        term=1
        for n,g in zip(full,ds):term=term*pow(n,-g,P)%P
        direct+=term
      direct=direct*(-1)**(l+w-1)%P
      assert direct==Lambda(s,l),(s,l,direct,Lambda(s,l))
      checks+=1
print('Independent direct Lambda checks:',checks)
# Cross-check binomial coefficient identity over F17 for relevant i,j.
for i in range(8):
 for j in range(4):
  for X in range(17):
   a=comb(X,i)*comb(X,j)%P
   b=sum(comb(l,i)*comb(i,i+j-l)*comb(X,l) for l in range(max(i,j),i+j+1))%P
   assert a==b
print('Binomial product identity checked for all seed indices and X mod17.')
