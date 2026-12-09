import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
D=(0,2,3)
def chi(v): return (v & ~32).bit_count() & 1
def prefix(limit):
    g=[0]*(limit+1)
    for n in range(1,limit+1):
        opts={0} if n==3 else set()
        for d in D:
            opts.update(g[a]^g[n-d-a] for a in range(1,(n-d)//2+1))
        v=0
        while v in opts: v+=1
        g[n]=v
    return g

if __name__=='__main__':
    g=prefix(4096)
    rare=[a for a in range(1,len(g)) if chi(g[a])==0]
    rt={(r+d,g[r]//2) for r in rare for d in D}
    ct={(a+d,g[a]//2) for a in range(1,501) if chi(g[a]) for d in D}
    matched=sorted(rt & ct)
    unmatched=sorted(rt-ct)
    result={'limit':4096,'g':g,'rare':[(r,g[r]) for r in rare], 'rare_taps':sorted(rt),'matched_taps':matched,'unmatched_taps':unmatched}
    (ROOT/'prefix_analysis.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k not in ('g','rare_taps')},indent=2))
