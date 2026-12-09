import sys, math
from flint import fmpq, fmpz, fmpq_poly, fmpz_poly, fmpq_mat, arb, arb_poly, ctx

def Dpoly(m):
    p = fmpz_poly([1])
    for j in range(1,m+1): p *= fmpz_poly([j*j,1])
    return p

def moments(s,K,N,m,h):
    DN, DK = Dpoly(N), Dpoly(K)
    Wq, DKq = fmpq_poly(DN**m), fmpq_poly(DK)
    mus = [(-1)**e * fmpq.bernoulli(2*e+2) * fmpq(math.factorial(2*e+s),math.factorial(s-1)*math.factorial(2*e+2)) for e in range(max(0,m*N+2*h-2-K)+1)]
    H=[fmpq(0)]
    for j in range(1,K+1): H.append(H[-1]+fmpq(1,j**s))
    base={}
    for j in range(N+1,K+1):
        num=fmpq(DN(fmpz(-j*j)))**m
        den=fmpq(1)
        for k in range(1,K+1):
            if k!=j: den*=k*k-j*j
        base[j]=num/den
    a,b=[],[]
    for e in range(2*h-1):
        q=(Wq*fmpq_poly([0]*e+[1]))//DKq
        ae=sum((q[k]*mus[k] for k in range(q.degree()+1)),fmpq(0)); be=fmpq(0)
        for j,cj in base.items():
            c=cj*fmpq(-j*j)**e
            be+=c*j**(s-1)
            ae+=c*(-fmpq(j**(s-1))*H[j]-fmpq(1,s-1)+fmpq(1,2*j))
        a.append(ae);b.append(be)
    return a,b

def detpoly(s,K,N,m,h=None):
    if h is None:h=K-N
    a,b=moments(s,K,N,m,h)
    A=fmpq_mat(h,h,[a[i+j] for i in range(h) for j in range(h)])
    B=fmpq_mat(h,h,[b[i+j] for i in range(h) for j in range(h)])
    if h<=K-N:
        return (-B.inv()*A).charpoly()*B.det()
    P=K-N; d=h-P; D=fmpq_poly(Dpoly(K)//Dpoly(N))
    def shift(p,i): return fmpq_poly([0]*i+list(p))
    basis=[fmpq_poly([0]*i+[1]) for i in range(P)]+[shift(D,i) for i in range(d)]
    T=fmpq_mat(h,h,[basis[j][i] for i in range(h) for j in range(h)])
    At=T.transpose()*A*T; Bt=T.transpose()*B*T
    C=fmpq_mat(P,P,[At[i,j] for i in range(P) for j in range(P)])
    B0=fmpq_mat(P,P,[Bt[i,j] for i in range(P) for j in range(P)])
    E=fmpq_mat(P,d,[At[i,P+j] for i in range(P) for j in range(d)])
    H=fmpq_mat(d,d,[At[P+i,P+j] for i in range(d) for j in range(d)])
    C-=E*H.inv()*E.transpose()
    return (-B0.inv()*C).charpoly()*B0.det()*H.det()

def vpint(n,p):
    if not n:return 10**10
    n=abs(int(n));v=0
    while n%p==0:v+=1;n//=p
    return v

def vpq(c,p):return vpint(c.p,p)-vpint(c.q,p)
def poly_modp(delta,p):
    v=min(vpq(c,p) for c in delta)
    d2=delta*fmpq(p)**(-v)
    coeffs=[(int(c.p)%p)*pow(int(c.q)%p,-1,p)%p for c in d2]
    while coeffs and not coeffs[-1]:coeffs.pop()
    return v,coeffs

def primitive(delta):
    g=0;l=1
    for c in delta:g=math.gcd(g,int(c.p));l=math.lcm(l,int(c.q))
    return fmpz_poly([int(c.p)*(l//int(c.q))//g for c in delta])

def size(s,delta):
    poly=primitive(delta);h=delta.degree();bits=max(abs(int(c)).bit_length() for c in poly)
    ctx.prec=max(500,bits*2+400)
    z=arb(s).zeta();val=arb_poly([int(c) for c in poly])(z)
    return float(val.log()), bits

if __name__=='__main__':
    for s,K,N,m in [(5,12,1,6),(7,12,1,6),(7,20,2,6),(7,24,2,6),(7,30,3,6)]:
        de=detpoly(s,K,N,m)
        print(s,K,N,m)
        for p in range(7,K+1):
            if not fmpz(p).is_prime() or p*3<=2*K:continue
            v,co=poly_modp(de,p)
            print(p,v,co, 'roots',[x for x in range(p) if sum(c*pow(x,i,p) for i,c in enumerate(co))%p==0])
