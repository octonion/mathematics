"""Independent, solver-free verification of saved positive local certificates."""
import json
from pathlib import Path

D=(0,2,3)
def chi(v): return (v & ~32).bit_count() & 1
def raw_common(x): return 2*x + (1 ^ ((x & ~16).bit_count() & 1))
def mex(values):
    v=0
    while v in values: v+=1
    return v
def exact(limit):
    g=[0]*(limit+1)
    for n in range(1,limit+1):
        opts={0} if n==3 else set()
        for d in D:
            for a in range(1,(n-d)//2+1):
                opts.add(g[a]^g[n-d-a])
        g[n]=mex(opts)
    return g

root=Path(__file__).parent
files=sorted(root.glob('*K*_H*_seed*.json'))
positive=[]
for path in files:
    data=json.loads(path.read_text())
    if data['status']=='sat': positive.append((path,data))
limit=max(max(x['K'],x['seed_n']) for _,x in positive)
g=exact(limit)
R=[r for r in range(1,498) if chi(g[r])==0]
assert len(R)==33 and R[-1]==497
T=sorted({(r+d,g[r]//2) for r in R for d in D})
assert len(T)==99
TC={(r+d,g[r]//2) for r in range(1,501) if chi(g[r])==1 for d in D}
assert len(set(T)&TC)==21 and len(set(T)-TC)==78
by_delay={}
for t,w in T: by_delay.setdefault(t,[]).append(w)
duplicates={t:ws for t,ws in by_delay.items() if len(ws)>1}
def binary_rank(values):
    basis={}
    for value in values:
        while value:
            bit=value.bit_length()-1
            if bit in basis: value^=basis[bit]
            else:
                basis[bit]=value
                break
    return len(basis)
assert len(duplicates)==13
assert binary_rank(w^ws[0] for ws in duplicates.values() for w in ws[1:])==5
assert binary_rank(w for _,w in T)==6
print(json.dumps({'literal_twin_taps':21,'unmatched_taps':78,'duplicated_delays':13,'duplicate_difference_rank':5,'gain_rank':6}))
for path,data in positive:
    K,H,W=data['K'],data['H'],data['variables']
    x=[None]+data['normalized_values']; raw=[None]+data['raw_values']
    assert len(x)==W+1
    assert all(0<=x[i]<100 and raw[i]==raw_common(x[i]) and chi(raw[i])==1 for i in range(1,W+1))
    assert all(raw[i]==g[data['seed_n']-i] for i in range(1,H+1))
    exclusions=0
    for i in range(1,W+1):
        for t,w in T:
            if i+t<=W:
                assert x[i] != (x[i+t]^w)
                exclusions+=1
    assert exclusions==data['exclusions']
    for i in range(1,H+1):
        assert x[i]==mex({w^x[i+t] for t,w in T})
    assert mex({g[r]^raw[r+d] for r in range(1,K+1) for d in D})==3
    next_common=raw_common(mex({w^x[t] for t,w in T}))
    assert next_common>3
    report={'file':path.name,'exclusions':exclusions,'next_common_candidate':next_common,'endpoint_mex':3}
    if data['kind']=='full_endpoint_predecessors':
        for i in range(1,H+1):
            assert raw[i]==mex({g[r]^raw[i+r+d] for r in range(1,K+1) for d in D})
        N=K+W+1;seq=g[:K+1]+raw[:0:-1]
        assert len(seq)==N
        cross_count=cross_failures=0
        for n in range(K+1,N):
            for t,w in T:
                if n-t<=K:
                    cross_count+=1
                    cross_failures+=((seq[n]//2)==((seq[n-t]//2)^w))
        failed_equations=[]
        for n in range(K+1,N):
            full_options={seq[a]^seq[n-d-a] for d in D for a in range(1,(n-d)//2+1)}
            if mex(full_options)!=seq[n]:failed_equations.append(n)
        for n in range(N-H,N):
            opts={seq[a]^seq[n-d-a] for d in D for a in range(1,(n-d)//2+1)}
            assert mex(opts)==seq[n]
        opts={seq[a]^seq[N-d-a] for d in D for a in range(1,(N-d)//2+1)}
        next_full=mex(opts)
        witnesses=[(a,N-d-a,d,seq[a],seq[N-d-a]) for d in D for a in range(1,(N-d)//2+1) if seq[a]^seq[N-d-a]==3]
        if data.get('central_forbidden'):
            assert next_full==3 and witnesses==[]
            assert cross_count==10161 and cross_failures==82
            assert len(failed_equations)==994 and failed_equations[0]==1025 and failed_equations[-1]==2051
        else: assert next_full==16 and witnesses==[(1025,1088,3,64,67)]
        report.update(embedded_parent=N,full_predecessors=H,next_full_mex=next_full,target3_witnesses=witnesses,cross_boundary_exclusions=cross_count,cross_boundary_failures=cross_failures,failed_middle_equations=len(failed_equations))
    print(json.dumps(report))
print('All positive certificates verified without a SAT solver.')
