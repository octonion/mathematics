"""Check the hypergeometric transform for neutral partial fixation."""
import mpmath as mp
import numpy as np
from check_crossovers import weights

if __name__ == '__main__':
    for alpha in [.25,.5,1.]:
        for s in [.1,.5,2.]:
            a=(1+mp.sqrt(1-4*s))/2
            b=(1-mp.sqrt(1-4*s))/2
            target=float(mp.re(1/mp.hyp2f1(a,b,2,alpha)))
            for N in [100,400,1600]:
                w=weights(N,1.,False,alpha)/N**2
                finite=np.exp(-np.sum(np.log1p(s*w)))
                print('alpha,s,N=',alpha,s,N,'finite,target=',finite,target)
