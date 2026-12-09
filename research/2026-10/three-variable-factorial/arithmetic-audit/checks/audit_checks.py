#!/usr/bin/env python3
"""Exact regression checks for the FC arithmetic draft.

These checks are not substitutes for the manuscript proofs.  Run with Python 3
and SymPy: python audit_checks.py --output audit_results.json
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import factorial
from pathlib import Path
import json
import random
import sympy as sp

Poly = dict[tuple[int, ...], int]
COUNTS: dict[str, int] = defaultdict(int)

def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)
    COUNTS[label] += 1

def mul(f: Poly, g: Poly, p: int | None = None) -> Poly:
    out = defaultdict(int)
    for a, c in f.items():
        for b, d in g.items():
            e = tuple(x+y for x,y in zip(a,b))
            if p is not None and max(e) >= p:
                continue
            out[e] += c*d
    return {a: (c % p if p else c) for a,c in out.items()
            if (c % p if p else c)}

def power(f: Poly, n: int, m: int, p: int | None = None) -> Poly:
    out = {(0,)*m: 1}
    for _ in range(n):
        out = mul(out, f, p)
    return out

def moment(f: Poly, n: int, m: int) -> int:
    return sum(c*prod_int(factorial(j) for j in a)
               for a,c in power(f,n,m).items())

def prod_int(it):
    out=1
    for x in it: out*=x
    return out

def cmod(f: Poly, n: int, m: int, p: int) -> int:
    val, rem = divmod(moment(f,n,m), factorial(n))
    require(rem == 0, 'integral_divided_moments')
    return val % p

def truncated_exp(f: Poly, m: int, p: int) -> dict[tuple[int,tuple[int,...]],int]:
    out={(0,(0,)*m):1}
    for e,c in f.items():
        if max(e)>=p: continue
        assert sum(e)>=2
        cap=min((p-1)//a for a in e if a)
        terms=[(j,tuple(j*a for a in e),pow(c,j,p)*pow(factorial(j),-1,p)%p)
               for j in range(cap+1)]
        nxt=defaultdict(int)
        for (n,a),d in out.items():
            for j,b,t in terms:
                z=tuple(x+y for x,y in zip(a,b))
                if max(z)<p: nxt[(n+j,z)]+=d*t
        out={k:v%p for k,v in nxt.items() if v%p}
    return out

def substitution(f: Poly, subs: list[Poly], m: int, p: int | None = None) -> Poly:
    out=defaultdict(int)
    for e,c in f.items():
        term={(0,)*m:c}
        for sub,j in zip(subs,e): term=mul(term,power(sub,j,m,p),p)
        for a,d in term.items():out[a]+=d
    return {a:(c%p if p else c) for a,c in out.items() if (c%p if p else c)}

def dict_from_expr(expr, xs):
    return {a:int(c) for a,c in sp.Poly(sp.expand(expr),*xs).terms()}

def vp_factorial(n,p):
    out=0
    while n:
        n//=p;out+=n
    return out

def run():
    rng=random.Random(20261008)
    # The factorial-ratio lemma, including indices >= p.
    for m in (2,3,4):
        for _ in range(80):
            es=[]
            for j in range(3):
                while True:
                    e=tuple(rng.randrange(3) for _ in range(m))
                    if sum(e)>=2:break
                es.append(e)
            kap=[rng.randrange(9) for _ in es]
            a=[sum(k*e[i] for k,e in zip(kap,es)) for i in range(m)]
            num=prod_int(factorial(j) for j in a)
            den=prod_int(factorial(j) for j in kap)
            require(num%den==0,'factorial_ratio_integrality')
            for p in (3,5,7):
                if max(a)>=p:require((num//den)%p==0,'factorial_ratio_truncation')
    # Prime-power unweighted factorial corner, randomized above its total-degree wall.
    for m,p,k in ((2,3,2),(3,3,2),(3,5,2),(4,2,3)):
        q=p**k; V=m*vp_factorial(q-1,p)
        require(sum(vp_factorial(q-1,p) for _ in range(m))==V,'prime_power_corner')
        for _ in range(150):
            a=[rng.randrange(m*q) for _ in range(m-1)]
            a.append(max(0,m*(q-1)-sum(a))+rng.randrange(8))
            if sum(a)>=m*(q-1):
                val=sum(vp_factorial(t,p) for t in a)
                require(val>=V and (val==V)==(a==[q-1]*m),'prime_power_corner')
    # Truncated-exponential coefficients versus characteristic-zero factorial sums.
    for m,p in ((2,3),(2,5),(3,3),(3,5)):
        for _ in range(4):
            f={}
            while len(f)<4:
                a=tuple(rng.randrange(3) for _ in range(m))
                if 2<=sum(a)<=3:f[a]=rng.choice((-2,-1,1,2))
            E=truncated_exp(f,m,p)
            for n in range(1,m*(p-1)//2+2):
                rhs=sum(c*prod_int(factorial(j) for j in a)
                        for (j,a),c in E.items() if j==n)%p
                require(cmod(f,n,m,p)==rhs,'exponential_moment_reduction')
    # Full nonlinear functoriality, including T degrees >= p.
    for p in (3,5,7):
        m=2
        f={(2,0):2,(1,1):1,(0,3):-1}
        subs=[{(1,0):1,(0,1):1,(0,2):1}, {(0,1):1,(2,0):1}]
        lhs=truncated_exp(substitution(f,subs,m,p),m,p)
        rhs=defaultdict(int)
        for (n,a),c in truncated_exp(f,m,p).items():
            for b,d in substitution({a:c},subs,m,p).items():rhs[(n,b)]+=d
        rhs={k:v%p for k,v in rhs.items() if v%p}
        require(lhs==rhs,'nonlinear_functoriality')
    # Three-variable nonlinear checks really include n >= p, unlike dimension two.
    for p in (3,5,7):
        for kind in ('A2','D4'):
            m=3
            f=({(2,0,0):1,(0,2,0):1,(0,0,3):1} if kind=='A2'
               else {(2,0,0):1,(0,2,1):1,(0,0,3):1})
            subs=[{(1,0,0):1,(0,2,0):1},
                  {(0,1,0):1,(0,0,2):1},
                  {(0,0,1):1,(2,0,0):1}]
            lhs=truncated_exp(substitution(f,subs,m,p),m,p)
            rhs=defaultdict(int)
            original=truncated_exp(f,m,p)
            for (n,a),c in original.items():
                for b,d in substitution({a:c},subs,m,p).items():rhs[(n,b)]+=d
            rhs={k:v%p for k,v in rhs.items() if v%p}
            require(lhs==rhs,'nonlinear_functoriality')
            if kind=='A2' and p>=5:
                require(any(n>=p for n,a in original),'nonlinear_high_index_present')
    x,y,z,w=sp.symbols('x y z w')
    # Universal quadratic determinant formula: all ranks and arbitrary cubic tails.
    for m,p in ((2,5),(3,3),(3,5),(3,7),(4,3)):
        xs=(x,y,z,w)[:m]; k=(p-1)//2;n=m*k
        for it in range(5):
            A=sp.Matrix(m,m,lambda i,j:0)
            for i in range(m):
                for j in range(i,m): A[i,j]=A[j,i]=rng.randrange(-2,3)
            Q=(sp.Matrix(xs).T*A*sp.Matrix(xs))[0]
            if it%2:Q+=xs[0]**3
            f=dict_from_expr(Q,xs)
            if not f:continue
            rhs=((-1)**m*pow(int(A.det())%p,k,p)*pow(factorial(k)**m,-1,p))%p
            require(cmod(f,n,m,p)==rhs,'quadratic_determinant_formula')
    # ADE and non-ADE diagonal examples, using exact characteristic-zero moments.
    examples=[('A2',x*x+y*y+z**3,7,(3,3,2)),
              ('D4',x*x+y*y*z+z**3,7,(3,3,1)),
              ('E6',x*x+y**3+z**4,13,(6,4,3)),
              ('E7',x*x+y**3+y*z**3,19,(9,4,6)),
              ('E8',x*x+y**3+z**5,31,(15,10,6)),
              ('non_ADE',x*x+y**3+z**7,43,(21,14,6))]
    for name,expr,p,kap in examples:
        f=dict_from_expr(expr,(x,y,z));n=sum(kap)
        expected=-pow(prod_int(factorial(a) for a in kap),-1,p)%p
        require(cmod(f,n,3,p)==expected,'weighted_normal_forms')
    # General common-null-direction formula with arbitrary higher layers.
    U=x+2*z;V=y+3*z;vec=(-2,-3,1);sigma=sum(vec)
    h=U**2+2*U*V+3*V**2+U**3-U*V**2
    f=dict_from_expr(h,(x,y,z))
    for n in range(1,5):
        rhs=0
        for i,vi in enumerate(vec):
            xx=(x,y,z);other=tuple(t for j,t in enumerate(xx) if j!=i)
            rhs+=vi*moment(dict_from_expr(h.subs(xx[i],0),other),n,2)
        require(sigma*moment(f,n,3)==rhs,'boundary_identity_exact')
    for p in (5,7,11):
        k=(p-1)//2;n=p-1
        predicted=pow(2,k,p)*pow(sigma,p-1,p)*pow(factorial(k)**2,-1,p)%p
        require(cmod(f,n,3,p)==predicted,'common_null_quadratic_transfer')
    # Concurrent cubic transfer, beyond the ternary cubic Hasse invariant.
    h=U*V*(U-V)+U**4+V**4
    f=dict_from_expr(h,(x,y,z))
    for p in (7,13):
        k=(p-1)//3;n=2*k
        predicted=(-1)**k*pow(factorial(k)**2,-1,p)*pow(sigma,p-1,p)%p
        require(cmod(f,n,3,p)==predicted,'concurrent_cubic_transfer')
    # Ternary singular cubic corner coefficients.
    cubics=[(x*y*z+x**3+y**3,True),(x*y*z,True),
            (x*(y*z+x*x),True),(y*y*z-x**3,False),
            (x*(x*z+y*y),False)]
    for expr,nonzero in cubics:
        for p in (5,7,11):
            a=power(dict_from_expr(expr,(x,y,z)),p-1,3,p)
            H=a.get((p-1,)*3,0)%p
            require(bool(H)==nonzero,'singular_cubic_corners')
    # Direct finite-field point counts certify the coefficient/trace congruences.
    for p in (5,7):
        for _ in range(10):
            F={(3,0,0):rng.randrange(p),(0,3,0):rng.randrange(p),
               (0,0,3):rng.randrange(p),(1,1,1):rng.randrange(p),
               (2,1,0):rng.randrange(p)}
            H=power(F,p-1,3,p).get((p-1,)*3,0)%p
            zeros=sum(sum(c*prod_int(pow(t,j,p) for t,j in zip(pt,a))
                          for a,c in F.items())%p==0
                      for pt in product(range(p),repeat=3))
            N=(zeros-1)//(p-1)
            require(H==(1-N)%p,'cubic_point_count_trace')
            coeff=[rng.randrange(p) for _ in range(5)]
            coeff[4]=rng.randrange(1,p)
            B={(j,4-j):c for j,c in enumerate(coeff)}
            HB=power(B,(p-1)//2,2,p).get((p-1,p-1),0)%p
            def chi(v):
                a=pow(v%p,(p-1)//2,p)
                return -1 if a==p-1 else a
            S=sum(chi(sum(c*pow(t,j,p) for j,c in enumerate(coeff)))
                  for t in range(p))
            trace=-S-chi(coeff[4])
            require(HB==trace%p,'quartic_point_count_trace')
    # Exact B-spline moment identity for the tangent-kernel quadratic proof.
    for aa in ((1,2,4),(1,-1,3),(0,2,5),(-2,1,4)):
        L=aa[0]*x+aa[1]*y+aa[2]*z
        Q=L**2+2*(x+y+z)**2
        f=dict_from_expr(Q,(x,y,z))
        t=sp.symbols('t')
        for n in range(7):
            lhs=Fraction(moment(f,n,3),factorial(2*n+2))
            rhs=0
            for i,a in enumerate(aa):
                D=prod_int(a-b for j,b in enumerate(aa) if i!=j)
                rhs+=sp.integrate((a-t)*(t*t+2)**n,(t,0,a))/D
            require(sp.Rational(lhs.numerator,lhs.denominator)==rhs,'triangle_bspline_moments')
    for a,b in ((0,2),(1,-1),(1,3)):
        f=dict_from_expr((a*x+a*y+b*z)**2+2*(x+y+z)**2,(x,y,z))
        t=sp.symbols('t')
        for n in range(6):
            lhs=sp.Rational(moment(f,n,3),factorial(2*n+2))
            rhs=sp.integrate((1-t)*((a+(b-a)*t)**2+2)**n,(t,0,1))
            require(lhs==rhs,'repeated_knot_moments')
    # Countercheck: weighted prime-power isolation is false.
    require(vp_factorial(48,5)<3*vp_factorial(24,5),'weighted_prime_power_countercheck')
    # Powers: exact divided-factorial multiplier identity.
    f={(1,0):1,(0,3):2}
    for r,n in product((2,3),(1,2,3)):
        left=moment(power(f,r,2),n,2)//factorial(n)
        right=(factorial(r*n)//factorial(n))*(moment(f,r*n,2)//factorial(r*n))
        require(left==right,'powers_multiplier_identity')
    return {'status':'passed','seed':20261008,'checks':dict(sorted(COUNTS.items())),
            'total_assertions':sum(COUNTS.values()),
            'scope':'Exact regression checks, not a formal proof or independent external audit.'}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path)
    args=ap.parse_args();result=run();text=json.dumps(result,indent=2)
    if args.output:args.output.write_text(text+'\n')
    print(text)
