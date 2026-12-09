from exact_search import *
import sys
rng=random.Random(17102026)
mode=sys.argv[1] if len(sys.argv)>1 else 'dyadic'
base=sorted({scalar(Q(i,2**k)) for i in range(-8,9) for k in range(4)})
coefs=[Q(-2),Q(-1),Q(-1,2),Q(1,2),Q(1),Q(2)]
if mode=='nested':
    B=list(base);ordexp=[scalar(-2),scalar(-1),SZ,S1,scalar(2),scalar(Q(1,2))]
    for _ in range(200):B.append(nf({e:rng.choice(coefs) for e in rng.sample(ordexp,rng.randint(1,3))}))
    base=sorted(set(B))
@lru_cache(None)
def blocks(x):
    out={};prev=[]
    for e,c in x.terms:
        er=sign(e);k=max((commonprefix(er,p) for p in prev),default=ZERO)
        out[e]=slen(term_sign(reduce_minus(er,k),c));prev.append(er)
    return out
start=time.time()
for t in range(10000):
    x=nf({e:rng.choice(coefs) for e in rng.sample(base,rng.randint(1,5))})
    y=nf({e:rng.choice(coefs) for e in rng.sample(base,rng.randint(1,5))})
    bx,by=blocks(x),blocks(y)
    products=[]
    for a,r in x.terms:
        for b,s in y.terms:products.append((sadd(a,b),r*s,a,b))
    products.sort(reverse=True)
    prev=[];total=ZERO;cap_total=ZERO
    for e,c,a,b in products:
        er=sign(e);k=max((commonprefix(er,p) for p in prev),default=ZERO)
        reduced=reduce_minus(er,k);actual=slen(term_sign(reduced,c));cap=nmul(bx[a],by[b]);prev.append(er)
        total=add(total,actual);cap_total=add(cap_total,cap)
        if actual>cap:
            print('LOCAL FAIL at',t,'x=',x,'y=',y,'a',a,'b',b,'actual',actual,'cap',cap,flush=True)
            print('x blocks',bx,'y blocks',by,flush=True);sys.exit()
    if birthday(smul(x,y))>total:
        print('FORMAL SUM FAIL',x,y,'product',smul(x,y),'birthday',birthday(smul(x,y)),'formal bound',total,flush=True);sys.exit()
    if (t+1)%1000==0:print('Passed',t+1,'time',time.time()-start,flush=True)
print('SUCCESS',mode,flush=True)
