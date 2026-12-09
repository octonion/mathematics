"""Exact coefficientwise local-bound and auxiliary-prime audits."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
import sympy as s
from sympy.polys.matrices import DomainMatrix
from quarter_exact import quarter_matrices,primitive
from pearson_audit import check_one
from coupled_exact import coupled_matrices


def vp(n,p):
    n=F(n)
    if not n:return float('inf')
    def vi(a):
        a=abs(a);v=0
        while a%p==0:a//=p;v+=1
        return v
    return vi(n.numerator)-vi(n.denominator)


def exact_det(m):return F(str(DomainMatrix.from_Matrix(m).to_field().det()))


def local_bound(A,B,h,p):
    inc=[]
    for t in range(min(p-1,A)+1):
        L=(A-t)//p
        n=sum((4*t+2*j+1)%p==0 for j in range(2*B))
        ss=2*(A//p-L+n-(2*B)//p)
        eta=int(4*t<p)
        ep=int(eta and L==0 and 2*B<p and n==0)
        fs=[m*m+(ss-4)*m+2*eta*max(0,m-2*L)+ep*int(m==1) for m in range(2*L+3)]
        dif=[b-a for a,b in zip(fs,fs[1:])]
        assert dif==sorted(dif)
        inc.extend(dif)
    return sum(sorted(inc)[:h])-2*sum(j//p for j in range(h))


if __name__=='__main__':
    rows=[]
    for A in (4,8,12,16):
        for B in sorted(set([1,A//4])):
            for rho in (1,2):
                h=A-2*B+1
                M,C=quarter_matrices(A,B,h,rho)
                ns=primitive(M,C);dc=exact_det(C)
                for p in s.primerange(5,4*(A+B)+1):
                    if p*p<=4*(A+B):continue
                    actual=vp(dc,p)-vp(ns[0],p)-2*h*vp(factorial(2*B),p)-2*sum(vp(factorial(i),p) for i in range(h))
                    bound=local_bound(A,B,h,p)
                    assert actual>=bound,(A,B,h,rho,p,actual,bound)
                    rows.append(dict(A=A,B=B,h=h,rho=rho,p=p,actual=int(actual),bound=bound))
    aux=[]
    for p,B,rho in [(23,1,2),(43,2,2),(37,3,1)]:
        z=check_one(p,B);A=2*z['r']-1;h=z['selected_h']
        M,C=quarter_matrices(A,B,h,rho)
        for X in (0,1):
            value=exact_det(M+X*C)
            vv=vp(value,p)-2*h*vp(factorial(2*B),p)-2*sum(vp(factorial(i),p) for i in range(h))
            assert vv==z['expected_vp'],(p,B,h,rho,X,vv,z)
            aux.append(dict(A=A,B=B,h=h,rho=rho,X=X,p=p,valuation=int(vv)))
    cross=[]
    for A,B,h,rho in [(4,1,3,2),(8,2,5,-2),(12,1,11,1),(21,2,18,2)]:
        M,C=quarter_matrices(A,B,h,rho)
        M2,C2=coupled_matrices(A,B,h,rho,'identity')
        assert M==M2 and C==C2
        cross.append(dict(A=A,B=B,h=h,rho=rho))
    data={'cross_implementation_equalities':cross,'all_passed':True,'coefficientwise_checks':len(rows),'local_cases':rows,'auxiliary_checks':aux}
    json.dump(data,open(Path(__file__).with_name('finite_audit.json'),'w'),indent=2)
    print('Passed',len(rows),'coefficientwise local estimates and',len(aux),'auxiliary valuations.')
    print(aux)
