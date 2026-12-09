import itertools, math

def block(v,r):
    a,b=v
    return {(a+i,b+j) for i in range(r) for j in range(r)}

def exact_pair(r,a,b,lam):
    v=(a,b)
    A=block((0,0),r)|block(v,r)
    needs=[]
    for x,y in [(0,0),v]:
        needs += [block((x-1,y),r)-A,block((x,y-1),r)-A]
    if any(not B for B in needs): return 0.0
    ans=0.0
    for mask in range(16):
        union=set()
        for k in range(4):
            if mask>>k&1: union |= needs[k]
        ans+=(-1)**mask.bit_count()*math.exp(-lam*len(union))
    return math.exp(-lam*len(A))*ans

def formula(r,a,b,lam):
    if not a or not b: return 0.0
    aa,bb=abs(a),abs(b)
    union=r*r+r*(aa+bb)-aa*bb
    g=lambda k:-math.expm1(-lam*k)
    extra=0 if a*b>0 else math.exp(-lam*(aa+bb-1))*g(1)
    return math.exp(-lam*union)*g(r)**2*(g(aa)*g(bb)+extra)

maxerr=0
count=0
for r in range(1,9):
    for a in range(-r,r+1):
        for b in range(-r,r+1):
            if not a and not b: continue
            for lam in [0.001,0.02,0.1,0.5,2]:
                u=exact_pair(r,a,b,lam)
                v=formula(r,a,b,lam)
                maxerr=max(maxerr,abs(u-v))
                count+=1
print('Exact inclusion-exclusion comparisons:',count)
print('Maximum absolute discrepancy:',maxerr)


# Additional exact enumeration and reproducible simulation
import math
import numpy as np
from scipy.ndimage import minimum_filter
from scipy.special import gamma,digamma

# Enumerate unseen anchor sets, independently of all asymptotic calculations.
for n,r in [(3,2),(4,2)]:
    N=n*n
    blocks=[]
    for x in range(n):
        for y in range(n):
            blocks.append(sum(1<<(((x+i)%n)*n+(y+j)%n) for i in range(r) for j in range(r)))
    bad=np.zeros(N+1,dtype=np.int64)
    for mask in range(1<<N):
        if any(mask & B == B for B in blocks): bad[mask.bit_count()]+=1
    q=np.array([bad[j]/math.comb(N,j) for j in range(N+1)])
    H=np.r_[0,np.cumsum(1/np.arange(1,N+1))]
    mu=N*sum(q[j]/j for j in range(1,N+1))
    second=2*N*N*sum(q[j]/j*(H[N]-H[j-1]) for j in range(1,N+1))
    print(f'EXACT n={n}, r={r}: mean={mu:.12f}, variance={second-mu*mu-mu:.12f}')

# Reproducible independent exponential-clock simulation and its
# permutation-based Rao--Blackwellization. The seed and sample count are fixed.
rng=np.random.default_rng(20261023)
n,r=8,2
N=n*n; count=200000; batch=5000
H=np.r_[0,np.cumsum(1/np.arange(1,N+1))]
H2=np.r_[0,np.cumsum(1/np.arange(1,N+1)**2)]
means=[]; variances=[]; clocks=[]
for offset in range(0,count,batch):
    m=min(batch,count-offset)
    X=rng.exponential(size=(m,n,n))
    threshold=minimum_filter(X,size=(1,r,r),mode='wrap').max(axis=(1,2))
    K=(X<=threshold[:,None,None]).sum(axis=(1,2))
    h=N*(H[N]-H[N-K])
    v=N*N*(H2[N]-H2[N-K])-h
    means.append(h);variances.append(v);clocks.append(N*threshold)
h=np.concatenate(means);v=np.concatenate(variances);tau=np.concatenate(clocks)
mu=h.mean(); var=v.mean()+h.var(ddof=1)
se=h.std(ddof=1)/math.sqrt(count)
sevar=(v+(h-mu)**2).std(ddof=1)/math.sqrt(count)
M=N/(r*r); a=1/r; eps=N**(-a); eg=0.5772156649015329
mu0=M*(math.log(N)+eg)
mu1=M*(math.log(N)+eg-2*gamma(1+a)*eps)
var1=M*M*(math.pi**2/6+4*gamma(1+a)*(digamma(1+a)+eg)*eps)-mu1
print(f'SIM n=8 r=2 count={count}, seed=20261023')
print(f'Rao-Blackwell mean={mu:.8f}, SE={se:.8f}')
print(f'Rao-Blackwell variance={var:.8f}, approximate SE={sevar:.8f}')
print(f'Clock sample mean={tau.mean():.8f}, SE={tau.std(ddof=1)/math.sqrt(count):.8f}')
print(f'Asymptotic mean first={mu0:.8f}, corrected={mu1:.8f}; corrected variance={var1:.8f}')

# Independent dynamic programming on the set of anchors already seen.
# Supersets have larger bit-mask indices, so descending numeric order is valid.
for n, r in [(3, 2), (4, 2)]:
    N = n*n
    full = (1 << N) - 1
    blocks = [sum(1 << (((x+i) % n)*n + (y+j) % n)
                  for i in range(r) for j in range(r))
              for x in range(n) for y in range(n)]
    E = np.zeros(1 << N)
    S = np.zeros(1 << N)
    for seen in range(full-1, -1, -1):
        unseen = full ^ seen
        if not any(unseen & B == B for B in blocks):
            continue
        children = []
        z = unseen
        while z:
            low = z & -z
            children.append(seen | low)
            z -= low
        d = len(children)
        E[seen] = (N + sum(E[t] for t in children))/d
        S[seen] = (2*N*E[seen] - N + sum(S[t] for t in children))/d
    print(f'INDEPENDENT DP n={n}, r={r}: mean={E[0]:.12f}, '
          f'variance={S[0]-E[0]**2:.12f}')
