"""Independent algebraic checks used in the proofs; no simulations required."""
import json
import platform
from pathlib import Path
import numpy as np
import scipy
import sympy as sp
import mpmath
import networkx


def verify_green() -> float:
    max_error=0.0
    for N in [3,5,11,25]:
        for r in [1.1,2.,5.]:
            B=np.diag(np.full(N-1,r+1.))
            B+=np.diag(np.full(N-2,-np.sqrt(r)),1)
            B+=np.diag(np.full(N-2,-np.sqrt(r)),-1)
            ref=np.linalg.inv(B)
            pred=np.empty_like(ref)
            for i in range(1,N):
                for j in range(1,N):
                    lo,hi=min(i,j),max(i,j)
                    pred[i-1,j-1]=(r**(-(hi-lo)/2)*(1-r**(-lo))*(1-r**(-(N-hi)))
                                   /((r-1)*(1-r**(-N))))
            max_error=max(max_error,float(np.max(np.abs(pred-ref))))
    assert max_error<1e-11
    return max_error


def verify_star_probabilities() -> None:
    n,k,r=sp.symbols('n k r',positive=True)
    F0=n+1+(r-1)*k
    F1=n+1+(r-1)*(k+1)
    alpha=r*k/F0; v=k/(n*F0)
    u=r*(n-k)/(n*F1); beta=(n-k)/F1
    C=sp.Matrix([[alpha+v,-alpha],[-beta,beta+u]])
    p=C.inv()*sp.Matrix([0,u])
    den=n*(r*r+1)+r
    assert sp.simplify(p[0]-r*r*n/den)==0
    assert sp.simplify(p[1]-(r*r*n+r)/den)==0
    assert sp.simplify(C.det()-den*k*(n-k)/(n*n*F0*F1))==0


def verify_two_fitness_ratio() -> None:
    N,i,r,v=sp.symbols('N i r v',positive=True)
    F=r*i+N-i
    birth=r*i/F *v*(N-i)/(v*(N-i)+i-1)
    death=(N-i)/F*i/(v*(N-i-1)+i)
    H=lambda j:N*v+(1-v)*j-1
    assert sp.simplify(birth/death-r*v*H(i+1)/H(i))==0


if __name__ == '__main__':
    e=verify_green()
    verify_star_probabilities()
    verify_two_fitness_ratio()
    result={'green_inverse_max_absolute_error':e,
            'exact_star_embedded_probabilities':'PASS',
            'exact_star_killed_determinant':'PASS',
            'two_fitness_telescoping_ratio':'PASS',
            'python':platform.python_version(), 'numpy':np.__version__,
            'scipy':scipy.__version__, 'sympy':sp.__version__,
            'mpmath':mpmath.__version__, 'networkx':networkx.__version__}
    Path(__file__).with_name('verify_core_results.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))
