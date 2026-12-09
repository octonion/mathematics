from functools import lru_cache
from math import comb
from fractions import Fraction
import runpy
base=runpy.run_path(str(__import__('pathlib').Path(__file__).with_name('check_seed.py')))
comp=base['comp']; dual=base['dual']; stuffle=base['stuffle']; indices=base['indices']

def verify(p):
 @lru_cache(None)
 def zeta(s,N):
  if not s:return 1
  return sum(zeta(s[:-1],n)*pow(n,-s[-1],p) for n in range(1,N))%p
 @lru_cache(None)
 def ci(s):
  if not s:return 1
  return -sum(zeta(s[:i],p)*ci(s[i:]) for i in range(1,len(s)+1))%p
 def delta(s,n):
  return zeta(s[:-1],n)*pow(n,-s[-1],p)%p
 @lru_cache(None)
 def Lt(k,l):
  if not k:return 0
  gam=dual(k)
  ans=sum(ci(gam[:i])*delta(gam[i:],l+1) for i in range(len(gam)))
  return ans*(-1)**(l+sum(k)-1)%p
 def Lraw(k,l):
  return sum(zeta(k[:i],p)*Lt(k[i:],l) for i in range(len(k)))%p
 checks=0
 for w in range(1,8):
  for k in comp(w):
   for l in range(p-1):
    direct=sum(comb(n-1,l)*zeta(k,n) for n in range(1,p+1))%p
    got=Lraw(k,l)
    assert direct==got,(p,k,l,direct,got)
    checks+=1
 print('Prime',p,': translated moment identity checks',checks,'x',zeta((1,2),p),'y',zeta((1,4),p))
verify(11)
verify(17)
verify(23)
