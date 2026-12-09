from exact_search import *
# Outer coefficients may be arbitrary rational; exponent coefficients must be dyadic.
def qb(q):
 q=Q(q)
 return slen(qsign(q)) if q.denominator & (q.denominator-1)==0 else W
def term_b(runs,c):
 return add(slen(omega_sign(runs)),mul(opow(pluscount(runs)),tail(ONE,qb(c))))
def bc(x):
 prev=[];prevcoef=None;total=ZERO
 for e,c in x.terms:
  er=sign(e);k=max((commonprefix(er,pe) for pe in prev),default=ZERO)
  if prev and qb(prevcoef)==W:
   pe=prev[-1];L=slen(pe)
   # previous exponent followed by minus is a prefix of current exponent
   extension=canon_runs(pe+((-1,ONE),))
   if commonprefix(extension,er)==slen(extension):k=max(k,slen(extension))
  total=add(total,term_b(reduce_minus(er,k),c));prev.append(er);prevcoef=c
 return total
if __name__=='__main__':
 rng=random.Random(87)
 base=sorted({scalar(Q(i,2**k)) for i in range(-16,17) for k in range(4)})
 coefs=[Q(-3),Q(-1,3),Q(1,3),Q(1,2),Q(1),Q(2),Q(3,5)]
 small=[scalar(-2),scalar(-1),SZ,S1,scalar(2),scalar(Q(1,2))]
 for _ in range(200):base.append(nf({e:rng.choice([Q(-2),Q(1,2),Q(1)]) for e in rng.sample(small,rng.randint(1,3))}))
 base=sorted(set(base));cases=0
 for t in range(10000):
  x=nf({e:rng.choice(coefs) for e in rng.sample(base,rng.randint(1,7))})
  y=nf({e:(Q(1,3) if qb(c)!=W and rng.random()<.7 else c) for e,c in x.terms})
  if bc(x)>bc(y):print('COEF MONO FAIL',x,bc(x),y,bc(y),flush=True);break
  r=rng.choice(coefs+[Q(5,8),Q(3,16),Q(3,2)])
  z=nf({e:r*c for e,c in x.terms})
  if bc(z)>nmul(bc(x),qb(r)):print('REAL SCALAR FAIL',r,x,bc(x),bc(z),qb(r));break
 else:print('All 10000 coefficient monotonicity and scalar tests passed')
