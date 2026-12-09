"""Reproducible numerical/algebraic checks for the absorption-time audit.

Run with Python 3, numpy, scipy and sympy. These checks supplement, not replace,
the proofs in the accompanying research note.
"""
from __future__ import annotations
import json
import math
from pathlib import Path
import numpy as np
import sympy as sp
from scipy.linalg import eigvalsh
from scipy.integrate import solve_bvp


def generator(D: np.ndarray, r: np.ndarray) -> np.ndarray:
    n = len(D)
    if len(r) != n or np.any(D <= 0) or np.any(r < 0) or r[-1] != 0:
        raise ValueError('Positive clocks, nonnegative ratios, and r[-1]=0 required.')
    d, b = D / (1 + r), D * r / (1 + r)
    Q = -np.diag(D)
    Q += np.diag(b[:-1], 1) + np.diag(d[1:], -1)
    return Q


def symmetric_green(D: np.ndarray, r: np.ndarray) -> np.ndarray:
    n = len(D)
    A = np.ones(n)
    for i in range(1, n):
        A[i] = 1 + r[i-1] * A[i-1]
    K = np.zeros((n,n))
    for i in range(n):
        prod = 1.0
        for j in range(i,n):
            if j > i:
                prod *= math.sqrt(r[j-1])
            K[i,j] = K[j,i] = A[i] * prod * math.sqrt((1+r[i])*(1+r[j])/(D[i]*D[j]))
    return K


def laplace_cf(D: np.ndarray, r: np.ndarray, s: float) -> float:
    d, b = D/(1+r), D*r/(1+r)
    ph = d[-1]/(D[-1]+s)
    log_lt = math.log(ph)
    for i in range(len(D)-2,-1,-1):
        ph = d[i]/(D[i]+s-b[i]*ph)
        log_lt += math.log(ph)
    return math.exp(log_lt)


def main() -> None:
    rng = np.random.default_rng(23102026)
    max_kernel_error = max_laplace_error = max_cumulant_error = 0.0
    for _ in range(100):
        n = int(rng.integers(2,20))
        D = np.exp(rng.uniform(-2,2,n))  # Deliberately nonmonotone.
        r = rng.uniform(0.01,0.88,n); r[-1] = 0
        Q = generator(D,r)
        G = np.linalg.inv(-Q)
        K = symmetric_green(D,r)
        max_kernel_error = max(max_kernel_error, float(np.max(np.abs(K-np.sqrt(G*G.T)))))
        eigenmeans = eigvalsh(K)
        for s in (0.03,0.4,2.0):
            cf = laplace_cf(D,r,s)
            det = math.exp(np.linalg.slogdet(-Q)[1]-np.linalg.slogdet(-Q+s*np.eye(n))[1])
            spectral = float(np.exp(-np.log1p(s*eigenmeans).sum()))
            max_laplace_error = max(max_laplace_error,abs(cf-det),abs(cf-spectral))
        # Moments from the backward resolvent; cumulants by the exact recurrence.
        moments, cumulants = [1.0], [0.0]
        v = np.ones(n)
        for k in range(1,7):
            v = k * G @ v
            moments.append(float(v[-1]))
            c = moments[k]-sum(math.comb(k-1,j-1)*cumulants[j]*moments[k-j] for j in range(1,k))
            cumulants.append(c)
            exact = math.factorial(k-1)*float(np.sum(eigenmeans**k))
            max_cumulant_error = max(max_cumulant_error, abs(c-exact)/max(1,abs(exact)))

    # Symbolic 3-state check, with arbitrary positive clock/bias symbols.
    a,b,c,x,y,s = sp.symbols('a b c x y s', positive=True)
    D = [a,b,c]; r = [x,y,sp.Integer(0)]
    Q = sp.Matrix([[-a,a*x/(1+x),0],[b/(1+y),-b,b*y/(1+y)],[0,c,-c]])
    A = -Q+s*sp.eye(3)
    rhs = sp.Matrix([a/(1+x),0,0])
    cramer = A.copy(); cramer[:,2] = rhs
    symbolic = sp.factor(cramer.det()-(-Q).det()) == 0
    G = (-Q).inv()
    v = sp.ones(3,1); mm=[sp.Integer(1)]; kk=[sp.Integer(0)]
    sym_cumulants=[]
    for k in range(1,5):
        v=k*G*v; mm.append(v[-1])
        ck=mm[k]-sum(sp.binomial(k-1,j-1)*kk[j]*mm[k-j] for j in range(1,k))
        kk.append(ck)
        sym_cumulants.append(sp.factor(ck-sp.factorial(k-1)*sp.trace(G**k))==0)

    neutral=[]
    for n in (10,100,400):
        idx=np.arange(1,n+1,dtype=float); D=idx**2; r=np.ones(n); r[-1]=0
        K=symmetric_green(D,r)
        mu=2*np.sum(1/idx)-1/n
        var=8*np.sum(1/idx)-4*np.sum(1/idx**2)-4/n+1/n**2
        neutral.append({'N':n,'mean_error':abs(np.trace(K)-mu),'variance_error':abs(np.sum(K*K)-var),
                        'largest_eigenmean':float(eigvalsh(K,subset_by_index=[n-1,n-1])[0]),
                        'mean':float(mu),'variance':float(var)})

    brownian=[]
    for n in (30,100,400,1600):
        D=np.ones(n); r=np.ones(n); r[-1]=0
        values={str(s):laplace_cf(D,r,s/n**2) for s in (0.2,1.0,3.0)}
        err=max(abs(values[str(s)]-1/math.cosh(math.sqrt(2*s))) for s in (0.2,1.0,3.0))
        brownian.append({'N':n,'max_laplace_error_to_sech':err})

    # Joint weak-bias/mixed-clock limit, p=0 avoids a singular ODE endpoint.
    theta, eta, q = 1.3,0.7,1.6
    z=np.linspace(0,1,501)
    bvp_values={}
    for s in (0.2,1.0,3.0):
        def fun(z,u):
            return np.vstack((u[1],theta*u[1]+2*s*u[0]/(1+eta*z**q)))
        def bc(left,right):
            return np.array([left[0]-1,right[1]])
        sol=solve_bvp(fun,bc,z,np.vstack((np.ones_like(z),np.zeros_like(z))),tol=1e-9,max_nodes=20000)
        if not sol.success:
            raise RuntimeError(sol.message)
        bvp_values[str(s)]=float(sol.sol(1)[0])
    joint=[]
    for n in (30,100,400,1600):
        idx=np.arange(1,n+1,dtype=float)
        D=1+eta*(idx/n)**q
        r=np.full(n,math.exp(-theta/n)); r[-1]=0
        err=max(abs(laplace_cf(D,r,s/n**2)-bvp_values[str(s)]) for s in (0.2,1.0,3.0))
        joint.append({'N':n,'max_laplace_error_to_BVP':err})

    # Quadratic criticality survives bounded weak drift and a mixed higher power.
    quadratic_mixed=[]
    for n in (100,400,1600):
        idx=np.arange(1,n+1,dtype=float)
        rr=math.exp(-1.3/n)
        D=idx**2*(1+0.7*(idx/n)**1.6)
        Avec=-np.expm1(idx*math.log(rr))/(1-rr)
        r=np.full(n,rr); r[-1]=0
        ii=np.arange(n)
        K=(Avec[np.minimum.outer(ii,ii)]
           *np.sqrt(np.outer((1+r)/D,(1+r)/D))
           *rr**(np.abs(idx[:,None]-idx[None,:])/2))
        quadratic_mixed.append({'N':n,
            'mean_minus_2logN':float(np.trace(K)-2*math.log(n)),
            'variance_minus_8logN':float(np.sum(K*K)-8*math.log(n))})

    report={'random_trials':100,'max_green_kernel_absolute_error':max_kernel_error,
            'max_laplace_absolute_error':max_laplace_error,'max_cumulant_relative_error':max_cumulant_error,
            'symbolic_cramer_identity':symbolic,'symbolic_cumulants_orders_1_to_4':sym_cumulants,
            'neutral_quadratic':neutral,'neutral_flat_diffusion':brownian,
            'joint_mixed_weak_bias_BVP_values':bvp_values,'joint_mixed_weak_bias':joint,
            'weak_bias_mixed_quadratic_checks':quadratic_mixed}
    target=Path(__file__).with_name('verification_results.json')
    target.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    main()
