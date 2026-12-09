from flexible import *

def shiftedprim(d,M,h=None,power=0):
    h=d if h is None else h
    den=D(M+d).exquo(D(M));W=s.Poly(t**power,t)
    nodes=list(range(M+1,M+d+1)); residues=[W.eval(-j*j)/den.diff().eval(-j*j) for j in nodes]
    vals=[]; num=W
    for k in range(2*h-1):
        Q,_=num.div(den); c=sum((a*moment(e[0]) for e,a in Q.terms()),s.S.Zero); a=s.S.Zero
        for j,z in zip(nodes,residues):
            v=4*(-1)**j*z*(-j*j)**k;a+=v;c-=v*tail(j)
        vals.append((c,a));num*=s.Poly(t,t)
    A=s.Matrix(h,h,lambda i,j:vals[i+j][0]);B=s.Matrix(h,h,lambda i,j:vals[i+j][1])
    P=s.Poly((-B.inv()*A).charpoly(X).as_expr(),X)
    # slope constant sign (-1)^(M+1+power)
    P*=(-1)**((M+1+power)*h)
    return P.clear_denoms()[1].primitive()[1]

def sr(d,M,h=None,power=0):
    start=time.time();P=shiftedprim(d,M,h,power);cs=list(map(int,P.all_coeffs()));digs=max(len(str(abs(c))) for c in cs)
    mp.mp.dps=digs+80;val=mp.polyval(cs,mp.catalan);assert val>0
    out={'d':d,'M':M,'h':h if h is not None else d,'power':power,'log_value':float(mp.log(val)),'rate':float(mp.log(val)/d**2),'digits_height':digs,'seconds':round(time.time()-start,3)}
    print(out,flush=True);return out
if __name__=='__main__':
    cases=[(d,M,None,0) for d in [10,20,30] for M in [1,2,3,5,10,15,20,30,50]]
    results=[]
    for d,M,h,power in cases:
        results.append(sr(d,M,h,power))
        with open('shifted.json','w') as f: json.dump(results,f,indent=2)
