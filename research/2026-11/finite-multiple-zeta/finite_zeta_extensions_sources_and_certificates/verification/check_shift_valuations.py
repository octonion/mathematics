from functools import lru_cache
from fractions import Fraction as Q
from math import comb
from collections import Counter
@lru_cache(None)
def comp(n):
 if n==0:return ((),)
 return tuple((i,)+t for i in range(1,n+1) for t in comp(n-i))
def indices(w):return tuple(s for k in range(w+1) for s in sorted(comp(k)))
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
@lru_cache(None)
def zetaQ(s,N):
 if not s:return Q(1)
 return sum((zetaQ(s[:-1],n)/n**s[-1] for n in range(1,N)),Q(0))
def vp(a,p):
 if not a:return 999
 n,d=a.numerator,a.denominator;v=0
 while n%p==0:n//=p;v+=1
 while d%p==0:d//=p;v-=1
 return v

def test(p,m):
 @lru_cache(None)
 def c(s):
  f=zetaQ(s,p)
  return f.numerator*pow(f.denominator,-1,p)%p
 @lru_cache(None)
 def ci(s):
  if not s:return 1
  return -sum(c(s[:i])*ci(s[i:]) for i in range(1,len(s)+1))%p
 @lru_cache(None)
 def Lt(k,l):
  if not k:return Q(0)
  gam=dual(k); n=l+1
  return (-1)**(l+sum(k)-1)*sum((Q(ci(gam[:i]))*zetaQ(gam[i:-1],n)/n**gam[-1] for i in range(len(gam))),Q(0))
 @lru_cache(None)
 def Luv(u,v,l):return sum((n*Lt(k,l) for k,n in stuffle(u,v)),Q(0))
 count=0;worst=999;eq=0
 for i in range(2*m):
  for j in range(m):
   for u in indices(3):
    r=u.count(1)*(i+m>=p)+i//p+max((i+m)//p-1,0)
    for v in indices(4):
     t=v.count(1)*(j+2*m>=p)+j//p
     f=sum((comb(l,i)*comb(i,i+j-l)*Luv(u,v,l) for l in range(max(i,j),i+j+1)),Q(0))
     got=vp(f,p); gap=got+r+t
     assert gap>=0,(p,m,i,u,j,v,got,r,t,f)
     count+=1;worst=min(worst,gap);eq+=gap==0
 print('p,m=',p,m,'entries=',count,'all bounds passed; worst slack=',worst,'sharp entries=',eq)
test(5,4)
test(7,4)
test(11,7)
