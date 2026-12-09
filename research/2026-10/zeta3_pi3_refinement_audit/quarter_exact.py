from pathlib import Path
"""Exact first-derivative, quarter-lattice determinant construction.
Target X=28*zeta(3)+rho*pi**3. Arithmetic: rational throughout;
floating-point evaluations are diagnostics, not proof certificates.
"""
from fractions import Fraction as F
from math import comb, gcd, lcm, prod
from functools import reduce
import sympy as s
from sympy.polys.matrices import DomainMatrix
import mpmath as mp
import time, json, sys
sys.set_int_max_str_digits(0)

def quarter_matrices(A:int,B:int,h:int,rho=1,power:int=2):
    if min(A,B)<0 or h<1 or 2*B*power+2*h>2*A+2:
        raise ValueError('Require degree(R*t^(2h-2)) <= -2.')
    rho=F(rho); u=(1+rho)/2;v=(1-rho)/2
    H=[F(0)]*(A+1)
    for k in range(1,A+1): H[k]=H[k-1]+F(1,k)
    shift={}
    for a in (1,3):
        for r in (2,3):
            z=[F(0)]*(A+1)
            for k in range(1,A+1):z[k]=z[k-1]+F(4**r,(4*(k-1)+a)**r)
            shift[a,r]=z
    am=[F(0)]*(2*h-1); cm=[0]*(2*h-1)
    for k in range(A+1):
        num=prod(4*k+2*j+1 for j in range(2*B))
        ck=comb(A,k)**2*num**power
        gg=-4*power*sum((F(1,4*k+2*j+1) for j in range(2*B)),F(0))+2*H[k]-2*H[A-k]
        uk=-(u*shift[1,2][k]+v*shift[3,2][k])/2
        vk=gg*uk-u*shift[1,3][k]-v*shift[3,3][k]
        pw=1;old=0
        for ell in range(2*h-1):
            cm[ell]+=ck*pw
            am[ell]+=ck*(uk*ell*old+vk*pw)
            old=pw;pw*=-k
    return s.Matrix(h,h,lambda i,j:am[i+j]),s.Matrix(h,h,lambda i,j:cm[i+j])

def primitive(A,C):
    dc=DomainMatrix.from_Matrix(C).to_field()
    da=DomainMatrix.from_Matrix(A).convert_to(dc.domain)
    q=(-dc.inv().matmul(da)).charpoly()
    coeff=[F(int(z.numerator),int(z.denominator)) for z in q]
    den=lcm(*(z.denominator for z in coeff))
    ns=[z.numerator*(den//z.denominator) for z in coeff]
    g=reduce(gcd,ns)
    return [int(x//g) for x in ns]

def diagnostic(ns,rho):
    mp.mp.dps=max(150, len(str(max(abs(x) for x in ns)))+150)
    x=28*mp.zeta(3)+mp.mpf(F(rho).numerator)/F(rho).denominator*mp.pi**3
    v=mp.polyval(ns,x)
    return float(mp.log(abs(v))), float(mp.log(max(abs(x) for x in ns))),int(mp.sign(v))

if __name__=='__main__':
    cases=[]
    for A in (4,6,8,12,16):
        for B in range(0,A//2):
            hm=A-2*B+1
            for h in sorted(set([hm,max(1,hm*2//3)])):
                if h>18:continue
                t=time.time();M,C=quarter_matrices(A,B,h,1);ns=primitive(M,C)
                lv,ht,sgn=diagnostic(ns,1)
                d=dict(A=A,B=B,h=h,rho=1,log_primitive=lv,per_A2=lv/A**2,log_height=ht,sign=sgn,seconds=time.time()-t)
                cases.append(d);print(json.dumps(d),flush=True)
    with open(Path(__file__).with_name('quarter_scan.json'),'w') as f:json.dump(cases,f,indent=2)
