from explore import *
import mpmath as mp, time, json, sys

def mpq(q): return mp.mpf(int(s.numer(q)))/int(s.denom(q))
def row(K,N,r):
    start=time.time();P=primitive(K,N,r);cs=list(map(int,P.all_coeffs()))
    digs=max(len(str(abs(c))) for c in cs)
    mp.mp.dps=digs+60
    val=mp.polyval(cs,mp.catalan)
    assert val>0
    out={'K':K,'N':N,'r':r,'degree':P.degree(),'digits_height':digs,'log_value':float(mp.log(val)),'rate':float(mp.log(val)/(K*K)),'v2_lead':(abs(cs[0]) & -abs(cs[0])).bit_length()-1,'v2_const':(abs(cs[-1]) & -abs(cs[-1])).bit_length()-1,'seconds':round(time.time()-start,3)}
    print(out,flush=True)
    return out
if __name__=='__main__':
    cases=[(K,0,1) for K in [5,10,15,20,25,30]]
    cases += [(K,N,r) for K in [10,20,30] for r in [1,2,3,4] for N in sorted(set([max(1,K*3//40),K//5,K//3,K//2]))]
    results=[]
    for K,N,r in cases:
        results.append(row(K,N,r))
        with open('grid.json','w') as f: json.dump(results,f,indent=2)
