"""Standard-library checks for the finite diagnostic certificates."""
from array import array
from pathlib import Path
import json, sys

root=Path(__file__).resolve().parent
g=array('H');g.frombytes((root/'scan_1048576.u16').read_bytes())
if sys.byteorder!='little':g.byteswap()
def chi(v):return (v & ~32).bit_count() & 1
D=(0,2,3)
assert len(g)==1048577

# Verify the exact witness-radius obstruction at the new record.
n=109471;v=66
assert g[n]==67
assert all((g[a]^g[n-a-d])!=v for a in range(1,2115) for d in D)
assert g[2115]^g[107356]==66 and g[2115]==64 and g[107356]==2

# Reconstruct the one-sided high-anchor dictionary statistic without NumPy.
anchors=[a for a in range(1,3317) if g[a]>=64 and chi(g[a])]
demands=0;max_first=0;miss2115=0;last=[]
for n in range(998,len(g)):
    if g[n]<=64:continue
    for v in range(64,g[n]):
        if chi(v):continue
        demands+=1
        found=None
        for a in anchors:
            if a>=n:break
            for d in D:
                b=n-a-d
                if b>=1 and chi(g[b]) and (g[a]^g[b])==v:
                    found=(a,b,d);break
            if found:break
        assert found is not None,(n,v)
        a,b,d=found
        max_first=max(max_first,a)
        miss2115+=(a>2115)
        if a==3316:last.append((n,v,a,b,d))
assert demands==17165 and max_first==3316 and miss2115==32
assert last==[(269775,65,3316,266456,3),(733605,66,3316,730287,2),(816828,66,3316,813512,0)]

certificate=json.loads((root/'regeneration_certificate.json').read_text())
n=certificate['n']
assert n==922651 and g[n]==64
assert max(g[922081:922651])==63
for row in certificate['coverage_0_through_31']:
    assert row['index']==n-row['delay']
    assert g[row['index']]==row['raw_value']
    assert (g[row['index']]//2)^row['gain']==row['target']
assert {row['target'] for row in certificate['coverage_0_through_31']}==set(range(32))
assert {row['option']-32 for row in certificate['high_tap_options']}=={2,7,13,21}
print(json.dumps({'record_witness_verified':True,'high_target_demands':demands,'high_anchor_cutoff':max_first,'misses_at_2115':miss2115,'sharp_high_anchor_examples':last,'regeneration_verified':True}))
