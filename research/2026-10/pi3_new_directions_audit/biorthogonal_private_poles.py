"""Exact biorthogonal first-derivative pairings. Evaluations are numerical diagnostics."""
from pathlib import Path
import sys, json, time
sys.set_int_max_str_digits(0)
sys.path.insert(0,str(Path(__file__).parent/'prior/zeta3_pi3_refinement_audit'))
from quarter_exact import primitive, diagnostic
from coupled_exact import raw_matrix, coupled_matrices
import sympy as s
from functools import reduce
from math import prod

def residue_columns(shared, private, zeros):
    all_nodes=sorted(set(shared)|set(private)); A=max(all_nodes)
    R=s.zeros(A+1,len(shared))
    for j,k in enumerate(shared):
        nodes=[k]+list(private)
        ck=prod((s.Rational(u-k) for u in private),start=s.Integer(1))/prod((-k-z for z in zeros),start=s.Integer(1))
        for p in nodes:
            R[p,j]=ck*prod(-p-z for z in zeros)/prod(s.Rational(q-p) for q in nodes if q!=p)
        assert R[k,j]==1
    for z in zeros:
        assert s.Matrix(1,A+1,lambda _,k:1/(z+k))*R==s.zeros(1,len(shared))
    return R

def build(h,B,rho=2,kind='tail'):
    A=h+2*B-1
    if kind=='tail':
        shared=list(range(h)); left=list(range(h,h+B)); right=list(range(h+B,h+2*B))
    elif kind=='ends':
        left=list(range(B)); shared=list(range(B,B+h)); right=list(range(B+h,A+1))
    elif kind=='interlace':
        left=list(range(0,2*B,2)); right=list(range(1,2*B,2)); shared=list(range(2*B,A+1))
    else:raise ValueError(kind)
    blocks=[]
    for a in (s.Rational(1,4),s.Rational(3,4)):
        Z=[a+j for j in range(B)]
        F=residue_columns(shared,left,Z); G=residue_columns(shared,right,Z)
        if F.rows<A+1:F=F.col_join(s.zeros(A+1-F.rows,h))
        if G.rows<A+1:G=G.col_join(s.zeros(A+1-G.rows,h))
        assert F.T*G==s.eye(h)
        blocks.append(F.T*raw_matrix(A,a)*G)
    rho=s.Rational(rho)
    return ((1+rho)*blocks[0]+(1-rho)*blocks[1])/2

if __name__=='__main__':
    cases=[]
    for h,B in [(2,1),(3,1),(4,1),(4,2),(6,1),(6,2),(8,2),(8,3)]:
        A=h+2*B-1
        for kind in ['tail','ends','interlace','old_identity']:
            t=time.time()
            if kind=='old_identity':
                T,C=coupled_matrices(A,B,h,2,kind='identity')
            else:T,C=build(h,B,2,kind),s.eye(h)
            ns=primitive(T,C)
            lv,ht,sgn=diagnostic(ns,2)
            rec=dict(h=h,B=B,A=A,kind=kind,log_primitive=lv,log_height=ht,sign=sgn,seconds=time.time()-t)
            cases.append(rec);print(json.dumps(rec),flush=True)
    out=Path(__file__).with_name('private_pole_scan.json')
    out.write_text(json.dumps(cases,indent=2))

def build_unbalanced(h,B,rho=2,multiplicity=2,offset=0):
    A=offset+h+2*B-1
    shared=list(range(offset,offset+h))
    left=list(range(offset+h,offset+h+multiplicity*B))
    right=list(range(offset+h+multiplicity*B,A+1))
    blocks=[]
    for a in (s.Rational(1,4),s.Rational(3,4)):
        Z=[a+j for j in range(B)]
        F=residue_columns(shared,left,Z*multiplicity)
        G=residue_columns(shared,right,Z*(2-multiplicity))
        if F.rows<A+1:F=F.col_join(s.zeros(A+1-F.rows,h))
        if G.rows<A+1:G=G.col_join(s.zeros(A+1-G.rows,h))
        assert F.T*G==s.eye(h)
        blocks.append(F.T*raw_matrix(A,a)*G)
    rho=s.Rational(rho)
    return ((1+rho)*blocks[0]+(1-rho)*blocks[1])/2
