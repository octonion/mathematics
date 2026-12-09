from flint import fmpq, fmpq_poly, fmpz_poly, fmpq_mat, arb, ctx
from math import factorial, gcd, log
from functools import lru_cache
import sys, json, time

@lru_cache(None)
def moment(k,e):
    return (-1)**e*fmpq.bernoulli(2*e+2)*fmpq(factorial(2*e+k),factorial(k-1)*factorial(2*e+2))

def polmu(k,p,shift=0):
    return sum((p[e]*moment(k,e+shift) for e in range(p.degree()+1)),fmpq(0))

def prod_factors(start,end):
    p=fmpq_poly([1])
    for j in range(start,end+1):p*=fmpq_poly([j*j,1])
    return p

def moments(k,A,D,n):
    q,rem=divmod(A,D)
    P=D.degree()
    js=[j for j in range(1,10000) if D(-j*j)==0]
    if len(js)!=P:raise ValueError('integer-square poles missing')
    dp=D.derivative()
    residues=[A(-j*j)/dp(-j*j) for j in js]
    hs={};H=fmpq(0)
    for j in range(1,max(js)+1):
        H+=fmpq(1,j**k)
        if j in js:hs[j]=H
    pole_c=[-j**(k-1)*hs[j]-fmpq(1,k-1)+fmpq(1,2*j) for j in js]
    powers=[fmpq(1) for j in js]
    aa=[];bb=[]
    for m in range(n):
        aa.append(polmu(k,q)+sum((v*z*c for v,z,c in zip(residues,powers,pole_c)),fmpq(0)))
        bb.append(sum((v*z*j**(k-1) for v,z,j in zip(residues,powers,js)),fmpq(0)))
        powers=[v*(-j*j) for v,j in zip(powers,js)]
        c=rem[P-1]
        q=q.left_shift(1)+c
        rem=rem.left_shift(1)-D*c
    return aa,bb

def primitive(p):
    pp=p.numer();c=abs(pp.content())
    if c!=1:pp=fmpz_poly([v//c for v in pp.coeffs()])
    if pp.leading_coefficient()<0:pp=-pp
    return pp

def detpoly(C,B):
    n=C.nrows()
    if B.det()!=0:
        return (-B.inv()*C).charpoly()
    # Exact interpolation if the leading coefficient matrix is singular.
    values=[(C+B*i).det() for i in range(n+1)]
    ans=fmpq_poly([])
    for i,value in enumerate(values):
        poly=fmpq_poly([1]);den=1
        for j in range(n+1):
            if i!=j:poly*=fmpq_poly([-j,1]);den*=i-j
        ans+=poly*(value/den)
    return ans

def ball_logabs(poly,k):
    # Horner evaluation with rigorous Arb balls; increase precision until nonzero.
    bits=128
    while bits<=200000:
        ctx.prec=bits
        z=arb(k).zeta();v=arb(0)
        for c in reversed(poly.coeffs()):v=v*z+arb(c)
        if not v.contains(0):
            result=abs(v).log()
            if result.rel_accuracy_bits()>40 or float(result.rad())<1e-12:
                return result.str(25),float(result.mid()),bits
        bits*=2
    raise RuntimeError('precision insufficient')

def compute(k,K,N,r,h):
    start=time.time();P=K-N
    A=prod_factors(1,N)**(r-1);D=prod_factors(N+1,K)
    n=min(P,h)
    aa,bb=moments(k,A,D,2*n-1)
    C=fmpq_mat([[aa[i+j] for j in range(n)] for i in range(n)])
    B=fmpq_mat([[bb[i+j] for j in range(n)] for i in range(n)])
    if h>P:
        d=h-P
        es=[polmu(k,A,i) for i in range(P+d-1)]
        hs=[polmu(k,A*D,i) for i in range(2*d-1)]
        E=fmpq_mat([[es[i+j] for j in range(d)] for i in range(P)])
        H=fmpq_mat([[hs[i+j] for j in range(d)] for i in range(d)])
        C-=E*H.solve(E.transpose())
    poly=primitive(detpoly(C,B))
    val,fl,bits=ball_logabs(poly,k)
    return {'k':k,'K':K,'N':N,'r':r,'h':h,'degree':poly.degree(),'logabs':val,'margin_h2':fl/h**2,'margin_K2':fl/K**2,'bits':bits,'seconds':round(time.time()-start,3),'coeffbits':max(abs(int(c)).bit_length() for c in poly.coeffs())},poly

if __name__=='__main__':
    args=list(map(int,sys.argv[1:]))
    if args:
        out,poly=compute(*args)
        print(json.dumps(out));print(poly)
