from free_h import *
from pathlib import Path
outpath=Path(__file__).with_name('broader_free_h_results.jsonl')
count=0;best=None
with outpath.open('w') as stream:
    for K in [16,24,32]:
        perK=[]
        for N in sorted(set([K//12,K//8,K//6,K//4,K//3])):
            P=K-N
            for r in [2,3,4,5,6,8,10]:
                for h in sorted(set([P//2,3*P//4,P,5*P//4,3*P//2])):
                    result,poly=compute(7,K,N,r,h)
                    count+=1
                    stream.write(json.dumps(result)+'\n');stream.flush()
                    perK.append(result)
                    if best is None or result['margin_K2']<best['margin_K2']:
                        best=result
        wins=sorted(perK,key=lambda x:x['margin_K2'])[:5]
        print(json.dumps({'K':K,'count':len(perK),'best5':wins}),flush=True)
print('total',count,'best',json.dumps(best),flush=True)
