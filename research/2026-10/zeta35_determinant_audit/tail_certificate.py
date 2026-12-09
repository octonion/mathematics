"""Exact rational integration of the local-minor bound for the zeta(3),zeta(5) tail pairing.
No numerical quadrature is used in certificate(). Low primes are handled by the
proved coarse bound -15*n*floor(log_p(8*n)); the tail cutoff is epsilon*n.
"""
from fractions import Fraction as Q
from collections import defaultdict
from math import floor
import json,time
from pathlib import Path
A=Q(6); B=Q(2); C=Q(3); S=5; R=3

def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,s):return (a[0]*s,a[1]*s)
def val(a,x):return a[0]*x+a[1]

def cost_lines(mid):
 ma=floor(A/mid);mb=floor(B/mid)
 pa=(-Q(ma),A);pb=(Q(mb+1),-B)
 end=(Q(1),Q(0)) if mid<A else (Q(0),A)
 pts=[(Q(0),Q(0)),pa,pb,end]
 pts=[a if val(a,mid)<val(end,mid) else end for a in pts]
 pts=sorted(set(pts),key=lambda a:val(a,mid))
 slopeweights=defaultdict(lambda:(Q(0),Q(0)))
 for lo,hi in zip(pts,pts[1:]):
  w=sub(hi,lo)
  if val(w,mid)==0:continue
  y=(val(lo,mid)+val(hi,mid))/2
  l=floor((A-y)/mid)
  s=2*int(y>val(pa,mid))+R*int(y>val(pb,mid))
  near=B+y<mid
  sp=near and l==0
  for m in range(1,2*l+3):
   slope=2*m+s-S-2+(S-1)*int(m>2*l)*int(near)+int(sp)*(int(m==1)-int(m==2))
   slopeweights[slope]=add(slopeweights[slope],w)
 return sorted(slopeweights.items())

def integrate_piece(lo,hi,slopes):
 mid=(lo+hi)/2;need=(Q(0),C);cost=(Q(0),Q(0))
 for slope,w in slopes:
  use=w if val(w,mid)<=val(need,mid) else need
  cost=add(cost,mul(use,slope));need=sub(need,use)
  if val(need,mid)==0:break
 assert val(need,mid)==0
 mc=floor(C/mid)
 normal=(-Q(mc*(mc+1)),2*mc*C)
 v=sub(cost,normal)
 return v[0]*(hi*hi-lo*lo)/2+v[1]*(hi-lo),v

def certificate(eps=Q(1,100)):
 pts={eps,A+B}
 for a in [A,B,A+B,C]:
  for m in range(1,floor(a/eps)+1):
   x=a/m
   if eps<x<A+B:pts.add(x)
 pts=sorted(pts)
 integral=Q(0);pieces=[]
 for lo,hi in zip(pts,pts[1:]):
  slopes=cost_lines((lo+hi)/2)
  cuts={lo,hi};cum=(Q(0),Q(0))
  for sl,w in slopes:
   cum=add(cum,w)
   if cum[0]:
    x=(C-cum[1])/cum[0]
    if lo<x<hi:cuts.add(x)
  cuts=sorted(cuts)
  for l,h in zip(cuts,cuts[1:]):
   it,v=integrate_piece(l,h,slopes);integral+=it
   pieces.append([str(l),str(h),str(v[0]),str(v[1])])
 bound=15*eps-integral
 return bound,pieces

if __name__=='__main__':
 t=time.time();bound,pieces=certificate()
 print('pieces',len(pieces),'time',time.time()-t)
 print('bound < 54.159:', bound < Q(54159,1000))
 assert bound < Q(54159,1000)
 print('decimal',float(bound))
 with open(Path(__file__).with_name('tail_arithmetic_certificate.json'),'w') as f:
  json.dump({'epsilon':'1/100','coarse_small_prime_cost':'3/20','bound':str(bound),'bound_decimal':float(bound),'pieces_lo_hi_slope_intercept':pieces},f,indent=2)
