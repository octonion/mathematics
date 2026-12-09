"""Exact local-content tests and outward-rounded finite-value certificates."""
from pathlib import Path
import sys, json, time
sys.set_int_max_str_digits(0)
HERE=Path(__file__).parent
sys.path.insert(0,str(HERE/'prior/zeta3_pi3_refinement_audit'))
from exact_intervals import zeta_interval,certify_case
from certify_refinements import pi_scaled,theta_interval
from biorthogonal_private_poles import build
from sympy.polys.matrices import DomainMatrix
import sympy as s

def vp(a,p):
    a=s.Rational(a)
    if not a:return 10**9
    n,d=abs(int(a.p)),int(a.q);v=0
    while n%p==0:n//=p;v+=1
    while d%p==0:d//=p;v-=1
    return v

def local_checks():
    checks=[]
    for h,B in [(2,2),(3,3),(4,4),(5,2),(6,3),(8,4),(9,5),(10,3)]:
        A=h+2*B-1
        for rho in (0,1,2,-1):
            T=build(h,B,rho)
            cs=[s.Rational(c) for c in DomainMatrix.from_Matrix(-T).to_field().charpoly()]
            for p in s.primerange(4*(h+B)+1,4*A+1):
                a=p%4;r=A-(p-a)//4
                bound=-2*min(h,max(0,r))
                value=min(vp(c,p) for c in cs)
                assert value>=bound,(h,B,rho,p,bound,value)
                checks.append(dict(h=h,B=B,A=A,rho=rho,p=int(p),bound=bound,actual_gauss_valuation=value))
    return checks

if __name__=='__main__':
    t=time.time();checks=local_checks();print('Local checks:',len(checks),flush=True)
    z,S,e=zeta_interval(3,digits=3000,N=4000,m=1000)
    pi=pi_scaled(S);th=theta_interval(2,z,pi,S)
    cases=[]
    for fn,label in [('primitive_private_h18_b2_m1.json','private_poles_balanced'),('primitive_private_h18_b2_m2.json','private_poles_unbalanced'),('prior/zeta3_pi3_refinement_audit/primitive_identity.json','previous_common_square')]:
        data=json.load(open(HERE/fn))
        cs=[int(c) for c in (data['descending_integer_coefficients'] if isinstance(data,dict) else data)]
        cert=certify_case(cs,th,S)
        cert.update(kind=label,A=21,B=2,h=18,rho=2,degree=len(cs)-1,max_coefficient_digits=len(str(max(map(abs,cs)))))
        cases.append(cert);print(cert,flush=True)
    out=dict(local_checks=checks,number_of_local_checks=len(checks),finite_value_certificates=cases,digits=3000,EM_N=4000,EM_m=1000,zeta_error_units=e,all_assertions_passed=True)
    (HERE/'private_pole_certificates.json').write_text(json.dumps(out,indent=2))
    print('Finished seconds',time.time()-t,flush=True)
