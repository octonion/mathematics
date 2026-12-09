"""Check all-order complete-graph cumulants via the finite killed spectrum."""
import numpy as np
from scipy.special import zeta
from check_crossovers import weights

if __name__ == '__main__':
    for r in [1.2,2.,5.]:
        for N in [100,400,1600]:
            w=weights(N,r)/N
            ratios=[]
            for k in range(2,7):
                # The common factorial cancels in this comparison.
                target=zeta(k)*(1+r**k)/(r-1)**k
                ratios.append(np.sum(w**k)/target)
            print('r=',r,'N=',N,'finite/limit ratios for cumulants 2..6:',ratios)
