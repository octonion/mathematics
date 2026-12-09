from pathlib import Path
"""Exact checks of the large-prime two-layer Smith profile."""
from coupled_exact import *

def vp(z,p):
    z=F(z)
    if not z:return 10**9
    def vi(x):
        x=abs(x);v=0
        while x%p==0:v+=1;x//=p
        return v
    return vi(z.numerator)-vi(z.denominator)

def negative_smith(M,p):
    a=[[F(x) for x in row] for row in M.tolist()]
    vals=[];N=len(a)
    for k in range(N):
        z,i,j=min((vp(a[i][j],p),i,j) for i in range(k,N) for j in range(k,N))
        if z>=0:break
        vals.append(z)
        a[k],a[i]=a[i],a[k]
        for row in a:row[k],row[j]=row[j],row[k]
        pivot=a[k][k]
        for i in range(k+1,N):
            r=a[i][k]/pivot
            for j in range(k+1,N):a[i][j]-=r*a[k][j]
    return vals

def detmod(M,p):
    a=[[int(x)%p for x in row] for row in M];n=len(a);d=1
    for k in range(n):
        i=next((i for i in range(k,n) if a[i][k]),None)
        if i is None:return 0
        if i!=k:a[i],a[k]=a[k],a[i];d=-d
        v=a[k][k];d=d*v%p;iv=pow(v,-1,p)
        for i in range(k+1,n):
            r=a[i][k]*iv%p
            for j in range(k+1,n):a[i][j]=(a[i][j]-r*a[k][j])%p
    return d%p

if __name__=='__main__':
    out=[]
    for A in (2,3,4,6,8,12,16):
        for p in s.primerange(max(5,2*A+1),4*A):
            a=p%4;r=max(0,A-(p-a)//4)
            for kind in ('identity','reverse','alternating'):
                O=coupling(A,kind)
                M=s.Rational(3,2)*raw_matrix(A,s.Rational(1,4))-s.Rational(1,2)*O.T*raw_matrix(A,s.Rational(3,4))*O
                actual=negative_smith(M,p);expected=[-3]*r+[-1]*r
                assert actual==expected,(A,p,kind,actual,expected)
                out.append(dict(A=A,p=int(p),kind=kind,negative_smith=actual))
    json.dump(out,open(Path(__file__).with_name('local_profile_audit.json'),'w'),indent=2)
    print('ALL PASS',len(out))
    tests=[]
    for p in s.primerange(7,301):
        if p%4!=3:continue
        r=(p+1)//4;A=2*r-1
        for B in range(0,(r-1)//2+1):
            d=r-2*B
            w=[]
            for j in range(r,A+1):
                Q=prod((4*j+2*k+1)%p for k in range(2*B))%p
                D=prod((i-j)%p for i in range(r))%p
                w.append(Q*Q*pow(D,-2,p)%p)
            moments=[sum(wt*pow(-j,k,p) for j,wt in zip(range(r,A+1),w))%p for k in range(2*d-1)]
            det=detmod([[moments[i+j] for j in range(d)] for i in range(d)],p)
            tests.append(dict(p=int(p),A=A,B=B,d=d,det=det))
    json.dump(tests,open(Path(__file__).with_name('aux_compression_scan.json'),'w'),indent=2)
    zeros=[x for x in tests if not x['det']]
    print('AUX COMPRESSION TESTS',len(tests),'ZEROS',len(zeros));print(zeros[:20])
