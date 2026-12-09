"""Exact recursive lower bounds on edges of triangle-free Ramsey graphs.

For G triangle-free on n vertices, sum_v e(G[V minus (N(v) union {v})])
= n*e(G)-sum_v deg(v)^2. Thus sum_v f(deg(v)) >= 0, where
f(d)=n*d/2-d*d-lower_bound(k-1,n-d-1).
If d-lambda*f(d)>=alpha for every allowed degree and lambda>=0,
then e(G)>=ceil(n*alpha/2). This is a rational two-row LP dual proof.
"""
from fractions import Fraction as Q
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'ramsey-upper-bounds-2026'/'src'))
import exact_model_stdlib as em


def generate():
    upper=dict(em.R3_PUBLISHED_UP,**{})
    upper.update({16:97,17:108})
    table={};proofs=[];impossible=[]
    for k in range(2,18):
        for n in range(upper[k]):
            old=em.e3_lb(k,n)
            if k==2 or n<k:
                table[k,n]=old;continue
            ds=list(range(max(0,n-upper[k-1]),min(n-1,k-1)+1))
            fs={d:Q(n*d,2)-d*d-table[k-1,n-d-1] for d in ds}
            if max(fs.values())<0:
                impossible.append(dict(k=k,n=n,maximum_f=str(max(fs.values()))))
                # Do not propagate a finite fake lower bound for an empty family.
                table[k,n]=old
                continue
            candidates={Q(0)}
            for i,d in enumerate(ds):
                for e in ds[i+1:]:
                    if fs[e]>fs[d]:candidates.add(Q(e-d,1)/(fs[e]-fs[d]))
            alpha,lam=max((min(Q(d)-lam*fs[d] for d in ds),lam) for lam in candidates)
            rational=Q(n,2)*alpha
            lb=-(-rational.numerator//rational.denominator)
            table[k,n]=max(old,lb)
            if lb>old:
                assert lam>=0 and all(Q(d)-lam*fs[d]>=alpha for d in ds)
                proofs.append(dict(k=k,n=n,old=old,lower=lb,alpha=str(alpha),multiplier=str(lam)))
    result=dict(identity='sum_v e(G_v)=n*e(G)-sum_v d(v)^2',upper_bounds=upper,
                improved_bounds=proofs,empty_families=impossible,
                table={f'{k},{n}':v for (k,n),v in table.items()})
    (ROOT/'deficiency_bounds.json').write_text(json.dumps(result,indent=2)+'\n')
    print('Improved entries:',len(proofs),'empty families:',impossible)
    print('e(3,16;n):',{n:table[16,n] for n in range(90,97)})
    print('e(3,17;107):',table[17,107])
    return result


def checked_table():
    """Check every submitted scalar dual inequality, without running optimization."""
    data=json.loads((ROOT/'deficiency_bounds.json').read_text())
    upper=dict(em.R3_PUBLISHED_UP);upper.update({16:97,17:108})
    assert {int(k):v for k,v in data['upper_bounds'].items()}==upper
    proofs={(p['k'],p['n']):p for p in data['improved_bounds']}
    assert len(proofs)==len(data['improved_bounds']) and not data['empty_families']
    table={};used=set()
    for k in range(2,18):
        for n in range(upper[k]):
            old=em.e3_lb(k,n);value=old
            if (k,n) in proofs:
                p=proofs[k,n];used.add((k,n))
                assert k>=3 and n>=k and p['old']==old
                lam=Q(p['multiplier']);alpha=Q(p['alpha']);assert lam>=0
                ds=range(max(0,n-upper[k-1]),min(n-1,k-1)+1)
                for d in ds:
                    f=Q(n*d,2)-d*d-table[k-1,n-d-1]
                    assert Q(d)-lam*f>=alpha
                q=Q(n,2)*alpha
                derived=-(-q.numerator//q.denominator)
                assert p['lower']==derived and derived>old
                value=derived
            table[k,n]=value
            assert data['table'][f'{k},{n}']==value
    assert used==set(proofs)
    return table


if __name__=='__main__':generate()
