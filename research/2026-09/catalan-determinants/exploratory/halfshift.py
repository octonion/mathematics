from explore import *
import mpmath as mp,json,time

def prim_half(K,N,r):
    den=D(K)
    W=s.Poly(s.prod(4*t+(2*j-1)**2 for j in range(1,N+1)),t,domain=s.QQ)**r
    nodes=range(1,K+1)
    residues=[W.eval(-j*j)/den.diff().eval(-j*j) for j in nodes]
    vals=[];num=W
    for k in range(2*K-1):
        Q,_=num.div(den)
        c=sum((v*moment(e[0]) for e,v in Q.terms()),s.S.Zero);a=0
        for j,z in zip(nodes,residues):
            v=4*(-1)**j*z*(-j*j)**k;a+=v;c-=v*tail(j)
        vals.append((c,a));num*=s.Poly(t,t)
    A=s.Matrix(K,K,lambda i,j: vals[i+j][0]);B=s.Matrix(K,K,lambda i,j: vals[i+j][1])
    sign=1
    for j,z in zip(nodes,residues): sign*=s.sign((-1)**j*z)
    P=s.Poly((-B.inv()*A).charpoly(X).as_expr()*sign,X)
    return P.clear_denoms()[1].primitive()[1]

if __name__=='__main__':
    results=[]
    for K in [10,20,30]:
        for N in sorted(set([1,K//10,K//4,K//2])):
            for r in [1,2,3]:
                ts=time.time();P=prim_half(K,N,r);cs=list(map(int,P.all_coeffs()))
                digits=max(len(str(abs(c))) for c in cs);mp.mp.dps=digits+100
                val=mp.polyval(cs,mp.catalan);assert val>0
                row={'K':K,'N':N,'r':r,'log_value':float(mp.log(val)),'rate':float(mp.log(val)/K**2),'seconds':round(time.time()-ts,2)}
                print(row,flush=True);results.append(row)
    json.dump(results,open('halfshift.json','w'),indent=2)
