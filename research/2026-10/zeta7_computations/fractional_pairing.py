from flint import fmpq, fmpq_poly, fmpq_mat, fmpz_poly, arb, ctx
from functools import lru_cache
from math import factorial
import sys,json,time
from free_h import moment,polmu,primitive,ball_logabs

def pairing(n,q=3,shift=0,M=0,r=0):
    # For q=3,4,6, the two reduced residue classes sum to (prod(1-p^-7))*q^7*zeta(7).
    assert q in (3,4,6)
    k=7
    nodes=[fmpq(q*j+a,q) for j in range(shift,shift+n) for a in (1,q-1)]
    D=fmpq_poly([1])
    for a in nodes:D*=fmpq_poly([a*a,1])
    dp=D.derivative()
    S=fmpq_poly([1])
    for j in range(1,M+1):S*=fmpq_poly([j*j,1])**r
    if any(S(-a*a)==0 for a in nodes):raise ValueError('zero collides with node')
    # Positive base weight sum a^-6/(t+a^2), then multiply by S(t)^2.
    A=fmpq_poly([])
    for a in nodes:A+=(D//fmpq_poly([a*a,1]))/(a**6)
    A*=S*S
    ps=[]
    for i in range(n):
        p=fmpq_poly([])
        for a in nodes[2*i:2*i+2]:
            p+=(D//fmpq_poly([a*a,1]))/(dp(-a*a)*S(-a*a))
        ps.append(p)
    # Constant term of sum of normalized paired transforms, with Z_1+Z_(q-1) isolated.
    constants=[]
    for j in range(shift,shift+n):
        c=fmpq(0)
        for a0 in (1,q-1):
            a=fmpq(q*j+a0,q)
            H=sum((fmpq(q**7,(q*v+a0)**7) for v in range(j)),fmpq(0))
            c-=H+fmpq(1,2)/(a**7)+fmpq(1,6)/(a**6)
        constants.append(c)
    C=[]
    for i in range(n):
        row=[]
        for j in range(n):
            Q,R=divmod(A*ps[i]*ps[j],D)
            if i!=j:assert not R
            else:
                expected=fmpq_poly([])
                for a in nodes[2*i:2*i+2]:expected+=(D//fmpq_poly([a*a,1]))/(a**6)
                assert R==expected
            row.append(polmu(k,Q)+(constants[i] if i==j else 0))
        C.append(row)
    scale={3:3**7-1,4:4**7-2**7,6:6**7-3**7-2**7+1}[q]
    cp=(-fmpq_mat(C)/scale).charpoly()
    pp=primitive(cp)
    val,fl,bits=ball_logabs(pp,k)
    return {'n':n,'q':q,'shift':shift,'M':M,'r':r,'logabs':val,'log_per_n2':fl/n**2,'bits':bits},pp

if __name__=='__main__':
    ns=[1,2,3,4,6,8]
    for q in (3,4,6):
        for n in ns:
            ts=time.time()
            ans,p=pairing(n,q)
            ans['seconds']=round(time.time()-ts,3)
            print(json.dumps(ans),flush=True)
