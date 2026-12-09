from explore import *
import mpmath as mp, time, json, sys

def matrices(K,N=0,r=1,h=None,zero=False,power=0):
    maxh=K-N+int(zero)
    h=maxh if h is None else h
    den=D(K).exquo(D(N)); W=D(N)**(2*r-1)
    if zero: den*=s.Poly(t,t)
    W*=s.Poly(t**power,t)
    nodes=([0] if zero else [])+list(range(N+1,K+1))
    residues=[W.eval(-j*j)/den.diff().eval(-j*j) for j in nodes]
    vals=[]; num=W
    for k in range(2*h-1):
        Q,_=num.div(den)
        c=sum((a*moment(e[0]) for e,a in Q.terms()),s.S.Zero)
        a=s.S.Zero
        for j,z in zip(nodes,residues):
            v=4*(-1)**j*z*(-j*j)**k
            a+=v;c-=v*tail(j)
        vals.append((c,a))
        num=num*s.Poly(t,t)
    A=s.Matrix(h,h,lambda i,j: vals[i+j][0])
    B=s.Matrix(h,h,lambda i,j: vals[i+j][1])
    return A,B

def prim(K,N=0,r=1,h=None,zero=False,power=0):
    A,B=matrices(K,N,r,h,zero,power)
    P=s.Poly((-B.inv()*A).charpoly(X).as_expr(),X)
    # charpoly of -B^-1 A equals detH / detB
    P=P*((-1)**A.rows if not zero else 1)
    return P.clear_denoms()[1].primitive()[1]

def row(K,N,r,h,zero=False,power=0):
    start=time.time();P=prim(K,N,r,h,zero,power);cs=list(map(int,P.all_coeffs()))
    digs=max(len(str(abs(c))) for c in cs)
    mp.mp.dps=digs+80
    val=mp.polyval(cs,mp.catalan)
    assert val>0, (K,N,r,h,zero,power,val)
    def v2(c):
        return (abs(c)&-abs(c)).bit_length()-1 if c else None
    out={'K':K,'N':N,'r':r,'h':h,'zero':zero,'power':power,'degree':P.degree(),'digits_height':digs,'log_value':float(mp.log(val)),'rate':float(mp.log(val)/(K*K)),'v2_lead':v2(cs[0]),'v2_const':v2(cs[-1]),'seconds':round(time.time()-start,3)}
    print(out,flush=True)
    return out
if __name__=='__main__':
    cases=[(K,0,1,h,z) for K in [10,20,30,40] for z in [False,True] for h in sorted(set([1,K//4,K//3,K//2,3*K//4,K]))]
    cases += [(30,N,r,h,z) for z in [False,True] for N in [1,3,6] for r in [1,2,3] for h in [5,10,15]]
    results=[]
    for K,N,r,h,z in cases:
        results.append(row(K,N,r,h,z))
        with open('flexible.json','w') as f:json.dump(results,f,indent=2)
