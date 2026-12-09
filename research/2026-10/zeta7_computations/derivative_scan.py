import sys, json, math, time
from flint import fmpq, fmpq_mat, arb, ctx

def derivative_trial(K, M, N, d=6, T=0, digits=500):
    assert d*M+2*N <= 2*K+1, (K,M,N,d)
    hs={s:[fmpq(0)] for s in [1,6,7]}
    for s in hs:
        for j in range(1,max(K+T,K+M)+1):
            hs[s].append(hs[s][-1]+fmpq(1,j**s))
    coeffs=[0]*(2*N-1)
    rats=[fmpq(0)]*(2*N-1)
    for j in range(K+1):
        w=math.comb(K,j)**2*math.comb(M+j,j)**d
        g=(d+2)*hs[1][j]-d*hs[1][M+j]-2*hs[1][K-j]
        u=-hs[6][j+T]/6
        v=-hs[7][j+T]+u*g
        for k in range(2*N-1):
            x=(-j)**k
            xp=k*(-j)**(k-1) if k else 0
            coeffs[k]+=w*x
            rats[k]+=w*(v*x+u*xp)
    S=fmpq_mat([[coeffs[i+j] for j in range(N)] for i in range(N)])
    A=fmpq_mat([[rats[i+j] for j in range(N)] for i in range(N)])
    start=time.monotonic()
    cp=(-S.inv()*A).charpoly()
    den=cp.denom()
    pol=cp.numer()
    ctx.dps=digits
    z=arb(7).zeta()
    v=arb(0)
    mv=arb(0)
    for a in reversed(pol.coeffs()):
        v=v*z+arb(a)
    if v.contains(0):
        result={'K':K,'M':M,'N':N,'d':d,'T':T,'error':'insufficient precision','digits':digits}
    else:
        lp=float(abs(v).log().mid())
        ls=float(arb(den).log().mid())
        result={'K':K,'M':M,'N':N,'d':d,'T':T,'lograw_monic':lp-ls,'logscale':ls,'logprimitive':lp,'normalized':lp/(N*N),'seconds':time.monotonic()-start,'digits':digits}
    return result

if __name__=='__main__':
    if len(sys.argv)>1:
        print(json.dumps(derivative_trial(*map(int,sys.argv[1:])),sort_keys=True),flush=True)
    else:
        cases=[]
        for d in [3,4,6]:
            for M in [1,2,3]:
                for K in [6,9,12,15,18]:
                    cap=(2*K+1-d*M)//2
                    if cap<2:continue
                    for N in sorted(set([max(2,cap//2),cap])):
                        for T in sorted(set([0,M])):
                            cases.append((K,M,N,d,T))
        for case in cases:
            print(json.dumps(derivative_trial(*case),sort_keys=True),flush=True)
