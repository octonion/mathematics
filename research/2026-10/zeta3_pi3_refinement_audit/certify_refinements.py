"""Rational interval certificates for constants and primitive values.
No floating-point special-function values are used to certify assertions.
"""
from fractions import Fraction as F
from math import floor
from pathlib import Path
import json,time
from exact_intervals import zeta_interval,ceildiv,certify_case
from quarter_exact import quarter_matrices,primitive
from coupled_exact import coupled_matrices
from compact_exact import compact_primitive


def atan_interval(x,n=48):
    x=F(x);s=sum(((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(n)),F(0))
    e=x**(2*n+1)/F(2*n+1)
    return s-e,s+e

def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,c):return (a[0]*c,a[1]*c) if c>=0 else (a[1]*c,a[0]*c)
def clip(a,d=30):
    S=10**d
    return F(a[0].numerator*S//a[0].denominator,S),F(ceildiv(a[1].numerator*S,a[1].denominator),S)

def log_interval(x,n=24):
    x=F(x);k=0
    while x>2:x/=2;k+=1
    while x<1:x*=2;k-=1
    def ser(z):
        a=2*sum((z**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
        e=2*z**(2*n+1)/((2*n+1)*(1-z*z))
        return a,a+e
    return add(ser((x-1)/(x+1)),mul(ser(F(1,3)),k))

def constant_certificate():
    pi=clip(add(mul(atan_interval(F(1,5)),16),mul(atan_interval(F(1,239)),-4)))
    c1=add(add(mul(log_interval(F(13,400)),F(3,10)),mul(log_interval(F(493,400)),-F(11,10))),mul(log_interval(20),F(2,5)))
    c2=clip(add(add(mul(pi,3),mul(atan_interval(F(2,3)),-6)),mul(atan_interval(F(3,22)),-2)))
    assert c2[0]>0 and c2[1]<2*pi[0]
    lr=(log_interval(pi[0])[0]-log_interval(2*c2[1])[1],log_interval(pi[1])[1]-log_interval(2*c2[0])[0])
    U=clip(add(mul(c1,F(4,5)),mul(lr,F(16,25))),18)
    assert U[1]<-F(108,125)
    data=json.load(open(Path(__file__).with_name('quarter_arithmetic_certificate.json')))
    C=add((F(data['rational_part']),)*2,mul(log_interval(2),F(data['log2_coefficient'])))
    C=clip(C,18);assert C[1]<F(26,5)
    return dict(U_interval=[str(a) for a in U],C_interval=[str(a) for a in C],U_less_than='-108/125',C_less_than='26/5',all_assertions_passed=True)

def atan_scaled(q,S):
    lower=0;terms=0;k=0
    while True:
        den=(2*k+1)*q**(2*k+1)
        if den>S*100:break
        lower+=((-1)**k*S)//den;terms+=1;k+=1
    rem=ceildiv(S,(2*k+1)*q**(2*k+1))
    return lower-rem,lower+terms+rem

def pi_scaled(S):
    a=atan_scaled(5,S);b=atan_scaled(239,S)
    return 16*a[0]-4*b[1],16*a[1]-4*b[0]

def theta_interval(rho,zeta,pi,S):
    p3=(pi[0]**3//S**2,ceildiv(pi[1]**3,S**2))
    r=F(rho)
    if r>=0:z=(p3[0]*r.numerator//r.denominator,ceildiv(p3[1]*r.numerator,r.denominator))
    else:z=(p3[1]*r.numerator//r.denominator,ceildiv(p3[0]*r.numerator,r.denominator))
    return 28*zeta[0]+z[0],28*zeta[1]+z[1]

if __name__=='__main__':
    st=time.time();const=constant_certificate();print('Constants:',const,flush=True)
    iz,S,e=zeta_interval(3,digits=3000,N=4000,m=1000);ip=pi_scaled(S);rho=2;it=theta_interval(rho,iz,ip,S)
    cases=[]
    for kind in ('identity','reverse','alternating'):
        M,C=coupled_matrices(21,2,18,rho,kind)
        ns=primitive(M,C);cert=certify_case(ns,it,S)
        cert.update(kind=kind,A=21,B=2,h=18,rho=rho,degree=len(ns)-1,max_coefficient_digits=len(str(max(map(abs,ns)))))
        json.dump({'descending_integer_coefficients':[str(a) for a in ns]},open(Path(__file__).with_name('primitive_'+kind+'.json'),'w'),indent=2)
        cases.append(cert);print(cert,flush=True)
    ns=compact_primitive(8,2);cert=certify_case(ns,it,S);cert.update(kind='compact_rank_one',h=8,rho=2,degree=1)
    cases.append(cert);print(cert,flush=True)
    data={'constant_certificates':const,'digits':3000,'EM_N':4000,'EM_m':1000,'zeta_error_units':e,'finite_primitive_cases':cases}
    json.dump(data,open(Path(__file__).with_name('refinement_certificates.json'),'w'),indent=2)
    print('Finished in',time.time()-st,'seconds')
