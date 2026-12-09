from exact_search import *
import sys
rng=random.Random(16012026)
N=int(sys.argv[1]) if len(sys.argv)>1 else 10000
mode=sys.argv[2] if len(sys.argv)>2 else 'dyadic'
base=list({scalar(Q(i,2**k)) for i in range(-12,13) for k in range(4)})
base.sort()
if mode=='nested':
    B=list(base)
    ordexp=[scalar(-2),scalar(-1),SZ,S1,scalar(2),scalar(Q(1,2))]
    for _ in range(500):
        B.append(nf({e:rng.choice([-2,-1,Q(-1,2),Q(1,2),1,2]) for e in rng.sample(ordexp,rng.randint(1,3))}))
    base=sorted(set(B))
coef=[Q(-3),Q(-2),Q(-1),Q(-1,2),Q(-1,4),Q(1,4),Q(1,2),Q(1),Q(2),Q(3)]
def make():return nf({e:rng.choice(coef) for e in rng.sample(base,rng.randint(1,5))})
start=time.time();equal=0;strict=0
for i in range(N):
    x,y=make(),make()
    bx,by=birthday(x),birthday(y)
    # Check addition theorem independently of product conjecture.
    z=sadd(x,y)
    if birthday(z)>nadd(bx,by):
        print('ADDITION FAILURE',x,y,bx,by,birthday(z),flush=True);break
    z=smul(x,y);actual=birthday(z);bound=nmul(bx,by)
    if actual>bound:
        print('COUNTEREXAMPLE',str(x),str(y),'birthdays',bx,by,'actual',actual,'bound',bound,flush=True)
        print('signs',sign(x),sign(y),sign(z),flush=True)
        break
    equal+=actual==bound;strict+=actual<bound
    if (i+1)%1000==0:print(i+1,'tests',time.time()-start,'s, equal',equal,flush=True)
else:print('SUCCESS',N,mode,'equal',equal,'strict',strict,flush=True)
