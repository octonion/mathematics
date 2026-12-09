"""Exact, standard-library-only verification of FMZV denominator certificates.

This program does not run, import, or trust an optimization solver.  It checks
the supplied integer row/column exponents against every finite pole-order
constraint and recomputes all integrals with fractions.Fraction.
"""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import json, sys

@lru_cache(None)
def compositions(n):
    if n==0:return ((),)
    result=[]
    for first in range(1,n+1):
        result.extend((first,)+tail for tail in compositions(n-first))
    return tuple(result)

ROWS=tuple(s for n in range(4) for s in compositions(n))
COLS=tuple(s for n in range(5) for s in compositions(n))

@lru_cache(None)
def products(left,right):
    if not left:return frozenset((right,))
    if not right:return frozenset((left,))
    terms=set()
    terms.update((left[0],)+w for w in products(left[1:],right))
    terms.update((right[0],)+w for w in products(left,right[1:]))
    terms.update((left[0]+right[0],)+w for w in products(left[1:],right[1:]))
    return frozenset(terms)

def hoffman(index):
    if not index:return ()
    forbidden=set();n=0
    for x in index[:-1]:n+=x;forbidden.add(n)
    cuts=[0]+[x for x in range(1,sum(index)) if x not in forbidden]+[sum(index)]
    return tuple(b-a for a,b in zip(cuts,cuts[1:]))

@lru_cache(None)
def pole_tables(good):
    inter={};end={}
    for ui,u in enumerate(ROWS):
      for vi,v in enumerate(COLS):
        I=[0]*8;E=[-99]*8
        for s in products(u,v):
          gamma=hoffman(s);d=len(gamma)
          if d==0:continue
          for mask in range(1<<d):
            chosen=[j for j in range(d) if mask&(1<<j)]
            gain=0
            if good:
              previous=-1
              for j in chosen:
                if j>previous+1:gain+=1
                previous=j
            pole=sum(gamma[j] for j in chosen)-gain
            target=E if chosen and chosen[-1]==d-1 else I
            for h in range(len(chosen),8):target[h]=max(target[h],pole)
        inter[ui,vi]=I;end[ui,vi]=E
    return inter,end

@lru_cache(None)
def constraint(good,a,b,carry,ui,vi):
    I,E=pole_tables(good);key=(ui,vi)
    terms=[I[key][min(7,a+b)]]
    if carry:terms.append(I[key][min(7,a+b+1)]-1)
    if min(a,b)+carry>=1:terms.append(E[key][min(7,a+b+carry)])
    return max(terms)

def check_vectors(z):
    for side,width in [('row',8),('col',16)]:
        for vector in z[side]:
            assert len(vector)==width
            assert all(type(x) is int and x>=0 for x in vector)

def check_grid(z,L,U):
    check_vectors(z);q=z['q'];nr=z['nr'];nc=z['nc'];good=z['good']
    assert len(z['row'])==nr and len(z['col'])==nc
    mid=(L+U)/2
    assert nr==-((-2*q)//mid) and nc==-((-q)//mid)
    count=0
    # These monotonicity checks make the subsequent boundary checks imply
    # every pairwise cover inequality. --full additionally checks all pairs.
    for vectors in (z['row'],z['col']):
      for k in range(len(vectors)-1):
        if k//q==(k+1)//q:
          assert all(x<=y for x,y in zip(vectors[k],vectors[k+1]))
    for k,r in enumerate(z['row']):
      for ell,c in enumerate(z['col']):
        if '--full' not in sys.argv and not (k%q==0 and ell%q==0) and k%q+ell%q!=q-2:
            continue
        a=k//q;b=ell//q
        carry=int((k%q+1)+(ell%q+1)>=q)
        for ui,rr in enumerate(r):
          for vi,cc in enumerate(c):
            assert rr+cc>=constraint(good,a,b,carry,ui,vi),(good,k,ell,ui,vi,rr,cc)
            count+=1
    rs=list(map(sum,z['row']));cs=list(map(sum,z['col']))
    intercept=Q(2*rs[-1]+cs[-1])
    slope=Q(sum(rs[:-1])+sum(cs[:-1])-(nr-1)*rs[-1]-(nc-1)*cs[-1],q)
    return (intercept,slope),count

def check_piece(z,region):
    check_vectors(z);good=z['good'];r=z['row'];c=z['col']
    if region==0:types=[[(0,0,1),(0,0,1)],[(1,0,0),(1,0,0)],[(1,0,0),(1,0,1)]]
    elif region==1:types=[[(0,0,1)],[(1,0,0)]]
    else:types=[[(0,0,1)]]
    assert len(r)==len(types) and len(c)==len(types[0])
    for k in range(len(r)):
      for ell in range(len(c)):
        a,b,carry=types[k][ell]
        for ui,rr in enumerate(r[k]):
          for vi,cc in enumerate(c[ell]):
            assert rr+cc>=constraint(good,a,b,carry,ui,vi)
    rr=list(map(sum,r));cc=list(map(sum,c))
    if region==0:return Q(rr[0]-rr[1]+3*rr[2]-2*cc[0]+3*cc[1]),Q(rr[1]-2*rr[2]+2*cc[0]-2*cc[1])
    if region==1:return Q(rr[0]+2*rr[1]+cc[0]),Q(-rr[1])
    return Q(3*(rr[0]+cc[0])),Q(-rr[0]-cc[0])

def integrate(lines,L,U):
    cuts={L,U}
    for a,b in lines:
      for c,d in lines:
        if b!=d:
          point=(c-a)/(b-d)
          if L<point<U:cuts.add(point)
    cuts=sorted(cuts);area=Q(0)
    for x,y in zip(cuts,cuts[1:]):
        mid=(x+y)/2
        a,b=min(lines,key=lambda line:line[0]+line[1]*mid)
        area+=a*(y-x)+b*(y*y-x*x)/2
    return area

def log_lower(x,terms=100):
    z=(x-1)/(x+1)
    assert 0<z<1
    return 2*sum((z**(2*j+1)/Q(2*j+1) for j in range(terms)),Q(0))

arguments=[x for x in sys.argv[1:] if x!='--full']
path=Path(arguments[0]) if arguments else Path(__file__).with_name('certificates_q64.json')
data=json.loads(path.read_text());constants={};checks=0
for label,record in data.items():
    good=label=='True';total=83*Q(2,5)
    pieces=sorted(record['low'],key=lambda z:Q(z['L']))
    cursor=Q(2,5)
    for piece in pieces:
        L=Q(piece['L']);U=Q(piece['U']);assert L==cursor;cursor=U
        assert piece['solution']['good']==good
        line,count=check_grid(piece['solution'],L,U);checks+=count
        assert line==tuple(map(Q,piece['line']))
        area=integrate([line,(Q(83),Q(0))],L,U)
        assert area==Q(piece['integral']);total+=area
    assert cursor==1
    for region,piece in enumerate(record['high']):
        L=Q(piece['L']);U=Q(piece['U']);assert L==cursor;cursor=U
        lines={check_piece(z,region) for z in piece['solutions']}
        assert lines=={tuple(map(Q,z)) for z in piece['lines']}
        area=integrate(lines,L,U)
        assert area==Q(piece['integral']);total+=area
    assert cursor==3 and total==Q(record['D'])
    constants[good]=total
    rounded=Q(-((-total*1000000)//1),1000000)
    print(f'D_{"good" if good else "bad"} = {float(total):.12f} <= {rounded}')

analytic_lower=16*log_lower(Q(16,3))+8*log_lower(Q(8,3))
rank=Q(676,7)
if path.name=='certificates_q64.json':
    assert constants[True]<Q(2481973,20000)
    assert constants[False]<Q(69481027,500000)
    assert analytic_lower>Q(2164391,62500)
print('Checked individual integer cover constraints:',checks)
for eps in [Q(1,32),Q(1,16),Q(1,8)]:
    margin=analytic_lower+(1-eps)*rank-(1-eps)*constants[True]-eps*constants[False]
    print('Bad prime density',eps,'certified margin',float(margin),'strictly positive:',margin>0)
print('ALL FEASIBILITY AND EXACT INTEGRAL CHECKS PASSED')
