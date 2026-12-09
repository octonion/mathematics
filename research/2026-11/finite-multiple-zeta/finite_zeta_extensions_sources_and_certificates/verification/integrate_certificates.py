import sys,json
from pathlib import Path
from fractions import Fraction as F
from math import log
from denominator_lp import solve,solve_piece

def envelope_integral(lines,L,U):
    pts={L,U}
    for a,b in lines:
      for c,d in lines:
        if b!=d:
          x=F(c-a,b-d)
          if L<x<U:pts.add(x)
    pts=sorted(pts);out=F(0)
    for x,y in zip(pts,pts[1:]):
        mid=(x+y)/2
        a,b=min(lines,key=lambda z:z[0]+z[1]*mid)
        out+=a*(y-x)+b*(y*y-x*x)/2
    return out

def lowline(z):
    rs=list(map(sum,z['row']));cs=list(map(sum,z['col']))
    q=z['q'];nr=z['nr'];nc=z['nc']
    return (F(2*rs[-1]+cs[-1]),F(sum(rs[:-1])+sum(cs[:-1])-(nr-1)*rs[-1]-(nc-1)*cs[-1],q))

def highline(z,region):
    r=list(map(sum,z['row']));c=list(map(sum,z['col']))
    if region==0:return F(r[0]-r[1]+3*r[2]-2*c[0]+3*c[1]),F(r[1]-2*r[2]+2*c[0]-2*c[1])
    if region==1:return F(r[0]+2*r[1]+c[0]),F(-r[1])
    return F(3*(r[0]+c[0])),F(-r[0]-c[0])

q=int(sys.argv[1]) if len(sys.argv)>1 else 16
lowest=F(2,5)
all_results={}
for good in [True,False]:
    total=83*lowest;cert=[]
    for k in range(2*q,5*q):
        L=F(2*q,k+1);U=F(2*q,k)
        z=solve(float((L+U)/2),q,good,False)
        line=lowline(z)
        integral=envelope_integral([line,(F(83),F(0))],L,U)
        total+=integral
        cert.append(dict(L=str(L),U=str(U),line=list(map(str,line)),integral=str(integral),solution=z))
        print(f'low good={good} k={k} t={float((L+U)/2):.5f} cost={z["cost"]:.5f}',flush=True)
    high=[]
    for region,(L,U) in enumerate([(F(1),F(3,2)),(F(3,2),F(2)),(F(2),F(3))]):
        lines=set();solutions=[]
        for j in range(1,20):
            t=L+(U-L)*F(j,20)
            z=solve_piece(float(t),good);line=highline(z,region)
            if line not in lines:lines.add(line);solutions.append(z)
        integral=envelope_integral(lines,L,U);total+=integral
        high.append(dict(L=str(L),U=str(U),lines=[list(map(str,x)) for x in sorted(lines)],integral=str(integral),solutions=solutions))
    all_results[str(good)]=dict(D=str(total),D_float=float(total),low=cert,high=high)
    print('TOTAL',good,str(total),float(total),flush=True)
out=Path(__file__).with_name(f'certificates_q{q}.json');out.write_text(json.dumps(all_results,indent=2))
DG=F(all_results['True']['D']);DB=F(all_results['False']['D']);R=F(676,7);A=16*log(16/3)+8*log(8/3)
for eps in [F(0),F(1,64),F(1,32),F(1,16),F(1,8)]:
    bound=(1-eps)*R-(1-eps)*DG-eps*DB
    print('epsilon',str(eps),'lower',float(bound),'analytic',-A,'margin',float(bound)+A)
print('density threshold',(A+float(R-DG))/float(R+DB-DG))
