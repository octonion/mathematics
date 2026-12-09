"""Finite-spectrum checks for two-fitness complete-graph limits.

The computation is supplementary to the Green-kernel proof in the research note.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh
from scipy.special import roots_legendre, zeta


def finite_moments(N, r, v):
    i = np.arange(1, N, dtype=float)
    F = r*i + N-i
    b = r*i/F * v*(N-i)/(v*(N-i)+i-1)
    d = (N-i)/F * i/(v*(N-i-1)+i)
    ev = eigh_tridiagonal(b+d, -np.sqrt(b[:-1]*d[1:]), eigvals_only=True)
    w = 1/ev
    return np.array([w.sum(), np.dot(w,w), 2*np.sum(w**3)])


def critical_kernel_moments(r, order=400):
    z,w = roots_legendre(order)
    x=(z+1)/2; w=w/2
    f=1+(r-1)*x
    a=r*x*(1-x)/f**2
    s=x if abs(r-1)<1e-12 else np.log(f)/(r-1)
    s1=1. if abs(r-1)<1e-12 else np.log(r)/(r-1)
    H=np.minimum(s[:,None],s[None,:])*(s1-np.maximum(s[:,None],s[None,:]))/s1
    scale=np.sqrt(f/a*w)
    K=H*scale[:,None]*scale[None,:]
    e=eigvalsh(K)
    return np.array([np.trace(K), np.sum(e**2), 2*np.sum(e**3)])


if __name__ == '__main__':
    for r in [0.5, 1., 2., 4.]:
        target=critical_kernel_moments(r)
        print('critical r=',r,'kernel cumulants=',target)
        for N in [100,400,1600]:
            val=finite_moments(N,r,1/r)/np.array([N**2,N**4,N**6],dtype=float)
            print('  N=',N,'cumulants=',val,'relative discrepancy=',val/target-1)
    for r,v in [(2.,2.),(.5,1.),(2.,.8)]:
        R=r*v
        target=np.array([zeta(2)*(v*v+r*r)/abs(R-1)**2,
                         2*zeta(3)*(v**3+r**3)/abs(R-1)**3])
        print('noncritical r,v=',r,v,'target variance,third=',target)
        for N in [100,400,1600]:
            val=finite_moments(N,r,v)[1:]/np.array([N**2,N**3],dtype=float)
            print('  N=',N,'variance,third=',val,'relative discrepancy=',val/target-1)
