"""Verify the four exact index-2 digit character-sum support identities."""
from pathlib import Path
import pandas as pd
import numpy as np
R=Path(__file__).resolve().parent
x=pd.read_csv(R/'prime_counts.csv');x=x[x['index']==2]
p=x.p.to_numpy();C=x[[f'n{d}' for d in range(10)]].to_numpy();d=np.arange(10)
lo=np.maximum(1,(p[:,None]*d+9)//10)
hi=np.minimum(p[:,None]-1,(p[:,None]*(d+1)-1)//10)
K=np.maximum(0,hi-lo+1);S=2*C-K
for i,pp in enumerate(p):
    a,b=S[i,:2]
    if pp%8==1:pred=[a,b,b,-a-3*b,b,b,-a-3*b,b,b,a]
    elif pp%8==5:pred=[a,b,2*a+b,-a-b,-2*a-b,-2*a-b,-a-b,2*a+b,b,a]
    elif pp%8==7:pred=[a,b,3*b,-b,-b,b,b,-3*b,-b,-a]
    else:
        a,b=S[i,1],S[i,3];pred=[0,a,-a,b,a,-a,-b,a,-a,0]
    assert np.array_equal(S[i],pred),(pp,S[i],pred)
message=f'Exact integer index-2 character-sum support identities passed on all {len(x)} sampled index-2 primes.\n'
(R/'rank2_check.txt').write_text(message)
print(message,end='')
