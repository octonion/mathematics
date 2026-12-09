import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize_scalar

def skew(N,theta):
    r=np.exp(theta/N)
    i=np.arange(1,N,dtype=float)
    c=(N-1)*(N+(r-1)*i)/(i*(N-i))
    ev=eigh_tridiagonal((r+1)/c,-np.sqrt(r/(c[:-1]*c[1:])),eigvals_only=True)
    w=1/ev
    return 2*np.sum(w**3)/np.sum(w**2)**1.5
for N in [100,500,2000]:
    res=minimize_scalar(lambda th:skew(N,th),bounds=(0,200),method='bounded')
    print(N,'minimum theta',res.x,'r',np.exp(res.x/N),'skew',res.fun)
    print([(th,skew(N,th)) for th in [0,1,5,10,20,40,80,160]])
