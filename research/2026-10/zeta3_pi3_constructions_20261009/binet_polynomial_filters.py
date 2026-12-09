"""Exact primitive-polynomial tests of W(z)=z^2 S(z)^2, z=16t.
The target is h=28*zeta(3)/pi^3. All polynomial/matrix arithmetic is rational.
M=2*(N+deg(S)+1), nodes z_m=-(2m+5)^2. Scalar multiples of S
are deliberately omitted because primitive normalization makes them irrelevant.
"""
import importlib.util, json, sys, time
from fractions import Fraction as F
from math import comb,gcd,lcm,prod
from functools import lru_cache,reduce
from decimal import Decimal as D,localcontext
from pathlib import Path
BASE_DIR=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('base',str(BASE_DIR/'odd_hankel_probe.py'));base=importlib.util.module_from_spec(s);s.loader.exec_module(base)

def pmul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c

def roots_poly(negative_roots_squared):
 p=[1]
 for c in negative_roots_squared:p=pmul(p,[c,1])
 return p

def peval(p,x):
 v=0
 for a in reversed(p):v=v*x+a
 return v

def vp_int(a,p):
 if not a:return None
 a=abs(a);v=0
 while a%p==0:a//=p;v+=1
 return v

def vp(q,p):return vp_int(q.numerator,p)-vp_int(q.denominator,p)

@lru_cache(None)
def prepare(N,degree,start=1):
 M=2*(N+degree+1);vv=[4*start+1+2*m for m in range(M)];xx=[-v*v for v in vv]
 ss=[F(1,prod(x-y for j,y in enumerate(xx) if i!=j)) for i,x in enumerate(xx)]
 maxe=max(0,2*N-3);bern=[F(1)]
 for m in range(1,2*maxe+3):bern.append(-sum((F(comb(m+1,k))*bern[k] for k in range(m)),F(0))/F(m+1))
 mm=[F((-1)**e*(2*e+3),2)*bern[2*e+2]*16**e for e in range(maxe+1)]
 CC=[]
 for v in vv:
  j,r=divmod(v,4);T=sum((F(64,(4*l+r)**3) for l in range(j)),F(0))
  CC.append(T/256+F(1,32*v*v)+F(1,8*v**3))
 stencil=[]
 for order in range(2*N-1):
  row=[]
  for v,x,s,c in zip(vv,xx,ss,CC):
   qv=sum((F(x**(order-1-e))*mm[e] for e in range(order)),F(0))
   row.append(s*x*x*(qv/F(v*v)-c*x**order))
  stencil.append(row)
 return vv,xx,ss,stencil

def evaluate(N,name,S,start=1,save=True):
 began=time.time();degree=len(S)-1
 vv,xx,ss,stencil=prepare(N,degree,start)
 Svals=[peval(S,x) for x in xx];weights=[v*v for v in Svals]
 # Verify maximal-degree barycentric period cancellation independently.
 for power in [0,2*N-2]:
  assert sum((s*x*x*w*x**power for s,x,w in zip(ss,xx,weights)),F(0))==0
 moments=[]
 for row in stencil:
  vals=[a*w for a,w in zip(row,weights)]
  moments.append([sum(((-1)**i*a for i,a in enumerate(vals)),F(0)),-sum(vals,F(0))])
 samples=[base.det([[moments[i+j][0]+h*moments[i+j][1] for j in range(N)] for i in range(N)]) for h in range(N+1)]
 poly=base.poly_from_values(samples);ints,clear=base.primitive(poly)
 assert reduce(gcd,ints,0)==1
 degQ=max(i for i,x in enumerate(ints) if x);assert degQ<=N
 lcd=reduce(lcm,(v.denominator for v in poly),1)
 content=reduce(gcd,(int(v*lcd) for v in poly),0)
 prec=max(350,max(len(str(abs(v))) for v in ints)+120)
 for attempt in range(3):
  with localcontext() as ctx:
   ctx.prec=prec;pi,z,h=base.constants(prec);value=D(0)
   for c in reversed(ints):value=value*h+c
   if abs(value)>D('1e-80'):break
  prec=2*prec+200
 with localcontext() as ctx:
  ctx.prec=prec
  logq=abs(value).ln();logc=D(abs(clear.numerator)).ln()-D(clear.denominator).ln();v2=vp(clear,2)
  assert value*D(clear.numerator)>0, 'Computed Gram determinant must be positive.'
  row={'N':N,'name':name,'S':S,'degree_S':degree,'nodes':len(vv),'degree_Q':degQ,
   'normlog':float(logq),'normlog_N2':float(logq/N**2),'rawlog':float(logq-logc),
   'normalization_log':float(logc),'normalization_v2':v2,
   'normalization_oddlog':float(logc-D(v2)*D(2).ln()),
   'lcd_v2':vp_int(lcd,2),'content_v2':vp_int(content,2),
   'erased_nodes':sum(v==0 for v in Svals),'minimum_node_v2':min(vp_int(v,2) for v in Svals if v),
   'seconds':round(time.time()-began,4)}
 if save:
  out=BASE_DIR/('binet_filter_'+str(N)+'_'+name+'.json')
  out.write_text(json.dumps({'summary':row,'primitive_coefficients_ascending':list(map(str,ints)),
   'primitive_multiplier':[str(clear.numerator),str(clear.denominator)]},indent=2))
 print(json.dumps(row),flush=True)
 return row

def strategic_cases(N):
 d=N//2
 cases=[('congruence_1',[1,1]),('node_even_25',[25,1]),('node_odd_49',[49,1]),
        ('central_2',roots_poly([1,9])),('first_pair',roots_poly([25,49])),
        ('central_half',roots_poly([(2*j+1)**2 for j in range(d)])),
        ('repeat_half',roots_poly([1]*d)),
        ('first_nodes_half',roots_poly([(2*j+5)**2 for j in range(d)]))]
 seen=set()
 for name,S in cases:
  if tuple(S) in seen:continue
  seen.add(tuple(S));yield name,S

if __name__=='__main__':
 Ns=list(map(int,sys.argv[1:])) or [4,8]
 rows=[]
 for N in Ns:
  for name,S in strategic_cases(N):rows.append(evaluate(N,name,S))
 (BASE_DIR/'binet_filter_strategy_results.json').write_text(json.dumps(rows,indent=2))
