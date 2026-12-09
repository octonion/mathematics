"""High-zero-density private-pole tests; numerical evaluation only."""
from pathlib import Path
import json,time
import sympy as s
from biorthogonal_private_poles import build,primitive,diagnostic
if __name__=='__main__':
    out=[]
    for h,B in [(1,2),(1,4),(1,8),(2,3),(2,6),(3,4),(3,8),(4,6),(5,6),(6,9),(8,9),(8,16),(12,16),(18,19)]:
        t=time.time();T=build(h,B,2);ns=primitive(T,s.eye(h));v,height,sgn=diagnostic(ns,2)
        d=dict(h=h,B=B,A=h+2*B-1,log_value=v,log_height=height,sign=sgn,seconds=time.time()-t)
        print(json.dumps(d),flush=True);out.append(d)
    Path(__file__).with_name('dense_private_scan.json').write_text(json.dumps(out,indent=2))
