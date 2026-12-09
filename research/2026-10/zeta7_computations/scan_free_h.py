from free_h import *
from pathlib import Path
outpath=Path(__file__).with_name('free_h_results.jsonl')
with outpath.open('w') as stream:
    for k,K,N,r in [(5,8,1,6),(7,8,1,4),(7,12,1,6),(7,16,2,4),(7,16,2,6),(7,24,3,4),(7,24,3,6)]:
        P=K-N
        for h in sorted(set([max(1,P//4),max(1,P//2),3*P//4,P,5*P//4,3*P//2,2*P,3*P])):
            result,poly=compute(k,K,N,r,h)
            stream.write(json.dumps(result)+'\n');stream.flush()
            print(json.dumps(result),flush=True)
