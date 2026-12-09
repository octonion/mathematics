"""Check weak-selection ring transforms and the partial-fixation crossover.

Both Poissonized time and discrete Moran update-count cumulants are reported.
The clocks are NOT negligible on the sqrt(N) partial-fixation scale.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import zeta


def weights(N, r, ring=False, alpha=1.):
    M=int(alpha*N)
    i=np.arange(1,M,dtype=float)
    c=N+(r-1)*i
    if not ring:
        c=c*(N-1)/(i*(N-i))
    ev=eigh_tridiagonal((r+1)/c,-np.sqrt(r/(c[:-1]*c[1:])),eigvals_only=True)
    return 1/ev


if __name__ == '__main__':
    for theta in [0,2,10]:
        a=abs(theta)/2
        s=.5
        z=np.sqrt(a*a+s)
        target=(z/np.sinh(z))*(np.sinh(a)/a if a else 1)
        for N in [100,400,1600]:
            w=weights(N,np.exp(theta/N),True)/N**3
            tr=np.exp(-np.sum(np.log1p(s*w)))
            print('ring-weak',theta,N,tr,target)
    for c in [.25,1.,4.]:
        alpha=.5
        mean_bulk=-np.log(1-alpha)
        var_ct=alpha/(1-alpha)+zeta(2)/c**2
        var_steps=var_ct-mean_bulk
        third=2*zeta(3)/c**3
        print('partial-fixation c=',c,'CT variance target',var_ct,
              'steps variance target',var_steps,'third target',third)
        for N in [400,1600,6400]:
            w=weights(N,c*np.sqrt(N),False,alpha)
            mu=w.sum(); v=np.sum(w*w); k3=2*np.sum(w**3)
            print(' N=',N,'CT variance,third=',v/N,k3/N**1.5,
                  'steps variance,third=',(v-mu)/N,(k3-3*v+mu)/N**1.5)
