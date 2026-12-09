from explore import *
import mpmath as mp, json,time

def polys(K):
    old=s.Poly(0,t);cur=s.Poly(1,t);out=[]
    for n in range(K):
        out.append(cur)
        old,cur=cur,s.Poly((t-s.Rational(8*n*n+8*n+3,4))*cur.as_expr()-n**4*old.as_expr(),t)
    return out

def prim(A,B,ps,indices):
    K=A.rows;h=len(indices)
    T=s.Matrix(K,h,lambda i,j:ps[indices[j]].nth(i))
    a=T.T*A*T;b=T.T*B*T
    P=s.Poly((-b.inv()*a).charpoly(X).as_expr()*(-1)**h,X)
    return P.clear_denoms()[1].primitive()[1]

if __name__=='__main__':
    out=[]
    for K in [20,30]:
        A,B=matrix(K);ps=polys(K)
        for h in [1,5,10,K//2,3*K//4]:
            if h>K:continue
            choices=[list(range(m,m+h)) for m in sorted(set([0,(K-h)//2,K-h]))]
            choices += [sorted(set(int(i*(K-1)/max(1,h-1)) for i in range(h)))]
            for inds in choices:
                st=time.time();P=prim(A,B,ps,inds);cs=list(map(int,P.all_coeffs()));digits=max(len(str(abs(c))) for c in cs)
                mp.mp.dps=digits+80;val=mp.polyval(cs,mp.catalan);assert val>0
                row={'K':K,'degrees':inds,'log_value':float(mp.log(val)),'rate_K2':float(mp.log(val)/K**2),'seconds':round(time.time()-st,2)}
                print(row,flush=True);out.append(row)
    json.dump(out,open('subspaces.json','w'),indent=2)
