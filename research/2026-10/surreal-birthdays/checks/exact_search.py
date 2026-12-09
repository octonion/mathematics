from __future__ import annotations
from fractions import Fraction as Q
from functools import total_ordering, lru_cache
from itertools import product, combinations
import random, json, time

# CNF ordinals below epsilon_0. O.terms is ((exponent, positive integer), ...).
@total_ordering
class O:
    __slots__=('terms','_hash')
    def __init__(self,terms=()):
        self.terms=tuple(terms); self._hash=hash(self.terms)
    def __hash__(self): return self._hash
    def __eq__(self,x): return isinstance(x,O) and self.terms==x.terms
    def __lt__(self,x): return self.terms<x.terms
    def __bool__(self): return bool(self.terms)
    def __repr__(self):
        if not self: return '0'
        def term(e,n):
            if not e: return str(n)
            p='w' if e==ONE else 'w^('+str(e)+')'
            return p if n==1 else p+'*'+str(n)
        return '+'.join(term(e,n) for e,n in self.terms)
ZERO=O(); ONE=O(((ZERO,1),))
def finite(n):
    assert n>=0
    return O(((ZERO,n),)) if n else ZERO
@lru_cache(None)
def opow(e): return O(((e,1),))
W=opow(ONE)
@lru_cache(None)
def add(a,b):
    if not a:return b
    if not b:return a
    eb,nb=b.terms[0]
    out=[]
    for ea,na in a.terms:
        if ea>eb: out.append((ea,na))
        elif ea==eb:
            out.append((ea,na+nb));return O(tuple(out)+b.terms[1:])
        else:break
    return O(tuple(out)+b.terms)
@lru_cache(None)
def nadd(a,b):
    d=dict(a.terms)
    for e,n in b.terms:d[e]=d.get(e,0)+n
    return O(sorted(d.items(),reverse=True))
@lru_cache(None)
def mul(a,b):
    if not a or not b:return ZERO
    ea,na=a.terms[0]; out=ZERO
    for eb,nb in b.terms:
        if eb:
            term=O(((add(ea,eb),nb),))
        else:
            term=O(((ea,na*nb),)+a.terms[1:])
        out=add(out,term)
    return out
@lru_cache(None)
def nmul(a,b):
    d={}
    for ea,na in a.terms:
        for eb,nb in b.terms:
            e=nadd(ea,eb);d[e]=d.get(e,0)+na*nb
    return O(sorted(d.items(),reverse=True))
@lru_cache(None)
def tail(a,b):
    '''Order type [a,b) for a <= b, so a + tail(a,b) = b.'''
    assert a<=b,(a,b)
    if a==b:return ZERO
    if not a:return b
    i=0
    while i<len(a.terms) and i<len(b.terms) and a.terms[i]==b.terms[i]:i+=1
    if i==len(a.terms): return O(b.terms[i:])
    ae,an=a.terms[i];be,bn=b.terms[i]
    if ae<be:return O(b.terms[i:])
    assert ae==be and an<bn,(a,b)
    return O(((be,bn-an),)+b.terms[i+1:])

@total_ordering
class S:
    '''Finite Hahn normal form with dyadic coefficients and recursively similar exponents.'''
    __slots__=('terms','_hash')
    def __init__(self,terms=()):
        self.terms=tuple(terms);self._hash=hash(self.terms)
    def __hash__(self):return self._hash
    def __eq__(self,x):return isinstance(x,S) and self.terms==x.terms
    def __bool__(self):return bool(self.terms)
    def __lt__(self,x):
        i=j=0
        while i<len(self.terms) and j<len(x.terms):
            e,c=self.terms[i];f,d=x.terms[j]
            if e==f:
                if c!=d:return c<d
                i+=1;j+=1
            elif e>f:return c<0
            else:return d>0
        if i<len(self.terms):return self.terms[i][1]<0
        if j<len(x.terms):return x.terms[j][1]>0
        return False
    def __repr__(self):
        if not self:return '0'
        return ' + '.join(str(c) if not e else str(c)+'*w^('+str(e)+')' for e,c in self.terms)
SZ=S()
def scalar(q):
    q=Q(q);return S(((SZ,q),)) if q else SZ
S1=scalar(1)
@lru_cache(None)
def sneg(x):return S((e,-c) for e,c in x.terms)
@lru_cache(None)
def sadd(x,y):
    d=dict(x.terms)
    for e,c in y.terms:
        d[e]=d.get(e,0)+c
        if d[e]==0:del d[e]
    return S(sorted(d.items(),reverse=True))
@lru_cache(None)
def smul(x,y):
    d={}
    for e,c in x.terms:
        for f,v in y.terms:
            a=sadd(e,f);d[a]=d.get(a,0)+c*v
            if d[a]==0:del d[a]
    return S(sorted(d.items(),reverse=True))
def nf(d):return S(sorted(((e,Q(c)) for e,c in d.items() if c),reverse=True))
def mon(e,c=1):return nf({e:c})

# Sign sequences: finitely many alternating sign runs of ordinal lengths.
def canon_runs(runs):
    out=[]
    for s,n in runs:
        if not n:continue
        if out and out[-1][0]==s:out[-1]=(s,add(out[-1][1],n))
        else:out.append((s,n))
    return tuple(out)
@lru_cache(None)
def qsign(q):
    q=Q(q)
    if q<0:return tuple((-s,n) for s,n in qsign(-q))
    if not q:return ()
    floor=q.numerator//q.denominator
    if q.denominator==1:return ((1,finite(floor)),)
    assert q.denominator & (q.denominator-1)==0
    signs=[(1,finite(floor+1)),(-1,ONE)]
    val=Q(floor)+Q(1,2);step=Q(1,4)
    while val!=q:
        if val<q:signs.append((1,ONE));val+=step
        else:signs.append((-1,ONE));val-=step
        step/=2
    return canon_runs(signs)
@lru_cache(None)
def slen(runs):
    z=ZERO
    for _,n in runs:z=add(z,n)
    return z
@lru_cache(None)
def pluscount(runs):
    z=ZERO
    for s,n in runs:
        if s==1:z=add(z,n)
    return z
@lru_cache(None)
def commonprefix(a,b):
    z=ZERO
    for (s,n),(t,m) in zip(a,b):
        if s!=t:return z
        z=add(z,min(n,m))
        if n!=m:return z
    return z
@lru_cache(None)
def reduce_minus(runs,k):
    out=[];p=ZERO
    for s,n in runs:
        end=add(p,n)
        if s==1 or k<=p:out.append((s,n))
        elif k<end:
            within=tail(p,k)
            out.append((s,tail(within,n)))
        p=end
    return canon_runs(out)
@lru_cache(None)
def omega_sign(runs):
    out=[(1,ONE)];p=ZERO
    for s,n in runs:
        if s==1:
            p=add(p,n);out.append((1,opow(p)))
        else:out.append((-1,mul(opow(add(p,ONE)),n)))
    return canon_runs(out)
@lru_cache(None)
def term_sign(runs,c):
    assert c
    out=list(omega_sign(runs));scale=opow(pluscount(runs))
    coeff=list(qsign(abs(c)))
    # Delete the initial +, not the first run.
    assert coeff[0][0]==1
    coeff[0]=(1,tail(ONE,coeff[0][1]))
    for s,n in coeff:out.append((s,mul(scale,n)))
    out=canon_runs(out)
    if c<0:out=tuple((-s,n) for s,n in out)
    return out
@lru_cache(None)
def sign(x):
    # Dyadic coefficients only: no non-dyadic predecessor deletion.
    exps=[];out=[]
    for e,c in x.terms:
        er=sign(e);k=max((commonprefix(er,prev) for prev in exps),default=ZERO)
        reduced=reduce_minus(er,k)
        out.extend(term_sign(reduced,c));exps.append(er)
    return canon_runs(out)
@lru_cache(None)
def birthday(x):return slen(sign(x))

def tests():
    # ordinal arithmetic identities
    vals=[ZERO,ONE,finite(3),W,add(W,ONE),mul(W,finite(2)),opow(W)]
    for a in vals:
        for b in vals:
            assert nadd(a,b)==nadd(b,a)
            assert nmul(a,b)==nmul(b,a)
            if a<=b:assert add(a,tail(a,b))==b,(a,b,tail(a,b))
    for a in range(-20,21):
        for k in range(5):
            q=Q(a,2**k);b=birthday(scalar(q))
            expected=abs(q.numerator) if q.denominator==1 else abs(q).__floor__()+q.denominator.bit_length()
            assert b==finite(expected),(q,sign(scalar(q)),b,expected)
    assert birthday(mon(scalar(1)))==W
    assert birthday(mon(scalar(-1)))==W
    assert birthday(mon(scalar(Q(1,2))))==opow(finite(2))
    assert birthday(mon(scalar(-2)))==mul(W,finite(2))
    assert birthday(nf({scalar(-1):1,scalar(-2):1}))==mul(W,finite(2))
    assert birthday(nf({scalar(1):1,SZ:-1}))==add(W,ONE)
    assert birthday(nf({SZ:1,scalar(-1):-1}))==W
    assert birthday(nf({mon(S1):1}))==opow(W)
    # For ordinal surreal polynomial in omega with integer exponents, birthday=value
    for coefs in product(range(3),repeat=4):
        x=nf({scalar(k):coefs[k] for k in range(4)})
        o=O((finite(k),coefs[k]) for k in reversed(range(4)) if coefs[k])
        assert birthday(x)==o,(x,birthday(x),o)
    print('Unit tests passed')

if __name__=='__main__':
    tests()
