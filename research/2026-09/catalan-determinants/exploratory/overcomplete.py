from flexible import *
from pathlib import Path

def overprim(K,N=0,r=1,h=None,zero=False):
    m=K-N+int(zero); h=m if h is None else h
    A,B=matrices(K,N,r,h,zero)
    if h>m:
        den=D(K).exquo(D(N))
        if zero: den*=s.Poly(t,t)
        T=s.zeros(h,h)
        for i in range(m): T[i,i]=1
        for i in range(h-m):
            for (e,),a in den.terms():T[i+m,i+e]=a
        A=T*A*T.T;B=T*B*T.T
        assert B[m:,:]==s.zeros(h-m,h)
        assert B[:,m:]==s.zeros(h,h-m)
        A=A[:m,:m]-A[:m,m:]*A[m:,m:].inv()*A[m:,:m]
        B=B[:m,:m]
    P=s.Poly((-B.inv()*A).charpoly(X).as_expr(),X)
    P*=(-1)**A.rows if not zero else 1
    return P.clear_denoms()[1].primitive()[1]

def overrow(K,N,r,h,zero=False):
    start=time.time();P=overprim(K,N,r,h,zero);cs=list(map(int,P.all_coeffs()))
    digs=max(len(str(abs(c))) for c in cs)
    mp.mp.dps=digs+100
    val=mp.polyval(cs,mp.catalan);assert val>0
    def v2(c):return (abs(c)&-abs(c)).bit_length()-1 if c else None
    out={'K':K,'N':N,'r':r,'h':h,'zero':zero,'degree':P.degree(),'digits_height':digs,'log_value':float(mp.log(val)),'rate':float(mp.log(val)/(K*K)),'v2_lead':v2(cs[0]),'v2_const':v2(cs[-1]),'seconds':round(time.time()-start,3)}
    print(out,flush=True);return out

if __name__=='__main__':
    cases=[(K,0,1,h,False) for K in [5,10,15,20] for h in [K+K//4,3*K//2,2*K,3*K]]
    cases+=[(K,0,1,h,True) for K in [5,10,15,20] for h in [3*K//2,2*K]]
    results=[]
    for K,N,r,h,z in cases:
        results.append(overrow(K,N,r,h,z))
        Path('overcomplete.json').write_text(json.dumps(results,indent=2))
