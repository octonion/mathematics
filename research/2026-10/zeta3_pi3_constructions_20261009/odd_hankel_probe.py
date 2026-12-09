from fractions import Fraction as F
from math import factorial, comb, gcd, lcm, log
from functools import reduce
from decimal import Decimal as D, localcontext
import json, sys, time

def det(mat):
    a=[list(r) for r in mat]; n=len(a); ans=F(1)
    for i in range(n):
        k=next((k for k in range(i,n) if a[k][i]),None)
        if k is None: return F(0)
        if k!=i:a[k],a[i]=a[i],a[k];ans=-ans
        v=a[i][i]; ans*=v
        for k in range(i+1,n):
            u=a[k][i]/v
            if u:
                for j in range(i+1,n):a[k][j]-=u*a[i][j]
            a[k][i]=F(0)
    return ans

def poly_from_values(ys):
    out=[F(0)]*len(ys); basis=[F(1)]; diff=list(ys)
    for k in range(len(ys)):
        for j,c in enumerate(basis):out[j]+=diff[0]*c
        diff=[diff[j+1]-diff[j] for j in range(len(diff)-1)]
        nxt=[F(0)]*(len(basis)+1)
        for j,c in enumerate(basis):
            nxt[j]-=F(k,k+1)*c;nxt[j+1]+=c/F(k+1)
        basis=nxt
    return out

def primitive(poly):
    den=reduce(lcm,(x.denominator for x in poly),1)
    ints=[int(x*den) for x in poly]
    g=reduce(gcd,ints,0)
    if not g:return ints,F(1)
    ints=[x//g for x in ints]
    if next((x for x in reversed(ints) if x),1)<0:
        ints=[-x for x in ints];g=-g
    return ints,F(den,g)

def moments(K,B,N,odd=True):
    H=[F(0)]
    for j in range(1,K+1):H.append(H[-1]+F(1,j))
    T2=T3=U2=U3=F(0)
    arr=[[F(0),F(0)] for _ in range(2*N-1)]
    for j in range(K+1):
        if j:
            for m in range(4*j-3,4*j+1):
                if odd and m%2==0:continue
                chi=0 if m%2==0 else 1 if m%4==1 else -1
                T2+=F(1,m*m);U2+=F(chi,m*m)
                T3+=F(1,m**3);U3+=F(chi,m**3)
        a=F(comb(K,j))
        for l in range(1,B+1):a*=F(4*j+2*l-1,2*l) if odd else F(4*j+l,l)
        a*=a
        q=-2*sum((F(1,4*j+2*l-1 if odd else 4*j+l) for l in range(1,B+1)),F(0))-F(1,2)*(H[K-j]-H[j])
        x=-4*j
        for d in range(2*N-1):
            p=x**d; dp=d*x**(d-1) if d else 0
            arr[d][0]-=a*((dp+q*p)*T2+2*p*T3)
            arr[d][1]+=a*((dp+q*p)*U2+2*p*U3)
    return arr

def atan_inv(q,prec):
    x=D(1)/q; x2=x*x; v=x; total=v; k=1
    eps=D(10)**(-prec-5)
    while abs(v)>eps:
        v*=-x2;total+=v/(2*k+1);k+=1
    return total

def constants(prec=350):
    with localcontext() as ctx:
        ctx.prec=prec+30
        pi=16*atan_inv(D(5),prec+20)-4*atan_inv(D(239),prec+20)
        z=D(0);b=1
        for n in range(1,2*prec+200):
            b=b*(2*n)*(2*n-1)//(n*n)
            z+=D(1 if n%2 else -1)/(D(n**3)*b)
        z*=D(5)/2
        h=28*z/pi**3
        return +pi,+z,+h

def run(K,B,N,prec=350,odd=True):
    start=time.time()
    ms=moments(K,B,N,odd)
    vals=[]
    for h in range(N+1):
        vals.append(det([[ms[i+j][0]+h*ms[i+j][1] for j in range(N)] for i in range(N)]))
    poly=poly_from_values(vals)
    ints,clear=primitive(poly)
    prec=max(prec,max(len(str(abs(c))) for c in ints)+80)
    with localcontext() as ctx:
        ctx.prec=prec
        pi,z,h=constants(prec)
        if not odd:h=32*z/pi**3
        v=D(0)
        for c in reversed(ints):v=v*h+c
        rawlog=abs(v).ln()-(D(abs(clear.numerator)).ln()-D(clear.denominator).ln()) if v else D('-Infinity')
        row={'K':K,'B':B,'N':N,'odd':odd,'degree':max(i for i,c in enumerate(ints) if c),'rawlog':float(rawlog),'clearlog':float(D(abs(clear.numerator)).ln()-D(clear.denominator).ln()),'normlog':float(abs(v).ln()) if v else '-Infinity','normlog_N2':float(abs(v).ln()/N**2) if v else '-Infinity','max_coefficient_digits':max(len(str(abs(c))) for c in ints),'seconds':time.time()-start}
    print(json.dumps(row),flush=True)
    return row,ints

if __name__=='__main__':
    if len(sys.argv)>1:
        run(*map(int,sys.argv[1:]))
    else:
        for N in (2,3,4,6,8):
            for B in (0,N//2,N,2*N):
                run(N+B-1,B,N)
