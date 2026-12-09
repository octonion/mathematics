import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import eval_legendre

def clock_eigen(N, r, graph):
    i=np.arange(1,N,dtype=float)
    c=N+(r-1)*i
    if graph=='complete': c=c*(N-1)/(i*(N-i))
    diag=(r+1)/c
    off=-np.sqrt(r/(c[:-1]*c[1:]))
    return eigh_tridiagonal(diag,off,eigvals_only=True)

def C(r):
    return 3*np.sqrt(3)/2*(r*r+4*r+1)*(r*r+1)/(np.sqrt(r*r-1)*(r*r+r+1)**1.5)

for r in [1.1,2,5,100]:
    for N in [200,1000,4000]:
        lam=clock_eigen(N,r,'ring')
        w=1/lam
        skew=2*np.sum(w**3)/np.sum(w**2)**1.5
        print('ring',N,r,'sqrtN*skew',skew*np.sqrt(N),'pred',C(r))
for r in [1.5,2,5]:
    for N in [200,1000,4000]:
        w=1/clock_eigen(N,r,'complete')/N
        from scipy.special import zeta
        ratios=[np.sum(w**k)/(zeta(k)*(1+r**k)/(r-1)**k) for k in range(2,7)]
        print('complete',N,r,ratios)
