from pathlib import Path
"""Orthogonal residue coupling for two Hurwitz zeta values.
All matrices and primitive polynomials are exact. Logarithmic evaluations
are high-precision numerical diagnostics unless separately certified.
"""
from quarter_exact import *
from functools import lru_cache

@lru_cache(None)
def raw_matrix(A,a):
    a=s.Rational(a)
    H2=[s.Rational(0)];H3=[s.Rational(0)]
    for k in range(A):
        H2.append(H2[-1]+(k+a)**-2)
        H3.append(H3[-1]+(k+a)**-3)
    return s.Matrix(A+1,A+1,lambda i,j:-H3[i] if i==j else (H2[j]-H2[i])/(2*(j-i)))

def coupling(A,kind):
    if kind=='identity':return s.eye(A+1)
    if kind=='reverse':return s.zeros(A+1).applyfunc(lambda x:x)+s.Matrix(A+1,A+1,lambda i,j:int(i+j==A))
    if kind=='alternating':return s.diag(*[(-1)**k for k in range(A+1)])
    if kind=='signed_reverse':return coupling(A,'alternating')*coupling(A,'reverse')
    if kind.startswith('shift'):
        off=int(kind[5:]);return s.Matrix(A+1,A+1,lambda i,j:int(j==(i+off)%(A+1)))
    raise ValueError(kind)

def coupled_matrices(A,B,h=None,rho=2,kind='reverse',B2=None):
    if B2 is None:B2=B
    maxh=A+1-B-B2
    if h is None:h=maxh
    if min(A,B,B2)<0 or not 1<=h<=maxh:raise ValueError('Invalid dimensions')
    N=A+1;O=coupling(A,kind)
    if kind in ('identity','reverse'):
        vv=[]
        for k in range(N):
            if kind=='reverse':
                num=prod(4*k+4*j+1 for j in range(B))*prod(4*(A-k)+4*j+3 for j in range(B2))
            else:
                num=prod(4*k+4*j+1 for j in range(B))*prod(4*k+4*j+3 for j in range(B2))
            vv.append((-1)**k*comb(A,k)*num)
        V=s.Matrix(N,h,lambda k,i:vv[k]*(-k)**i)
    else:
        rows=[]
        for j in range(B):rows.append([s.Rational(4,4*(k+j)+1) for k in range(N)])
        for j in range(B2):
            r=s.Matrix(1,N,lambda _,k:s.Rational(4,4*(k+j)+3))*O
            rows.append(list(r))
        E=s.Matrix(rows) if rows else s.zeros(0,N)
        cols=E.nullspace()
        if len(cols)<h:raise ArithmeticError('Insufficient nullity')
        V=s.Matrix.hstack(*cols[:h])
    # Check exactly that the actual basis satisfies the zeros.
    for j in range(B):assert s.Matrix(1,N,lambda _,k:s.Rational(4,4*(k+j)+1))*V==s.zeros(1,h)
    for j in range(B2):assert s.Matrix(1,N,lambda _,k:s.Rational(4,4*(k+j)+3))*O*V==s.zeros(1,h)
    u=(1+s.Rational(rho))/2;v=(1-s.Rational(rho))/2
    S=u*raw_matrix(A,s.Rational(1,4))+v*O.T*raw_matrix(A,s.Rational(3,4))*O
    C=V.T*V
    return V.T*S*V,C

if __name__=='__main__':
    cases=[]
    for kind in ('identity','reverse','alternating','signed_reverse','shift1'):
        for A in (4,8,12,16):
            for B in (max(1,A//8),max(1,A//4),max(1,3*A//8)):
                h=A+1-2*B
                t=time.time();M,C=coupled_matrices(A,B,h,2,kind);ns=primitive(M,C)
                lv,ht,sgn=diagnostic(ns,2)
                d=dict(kind=kind,A=A,B=B,h=h,rho=2,log_primitive=lv,per_A2=lv/A**2,log_height=ht,sign=sgn,seconds=time.time()-t)
                cases.append(d);print(json.dumps(d),flush=True)
    with open(Path(__file__).with_name('coupled_scan.json'),'w') as f:json.dump(cases,f,indent=2)
