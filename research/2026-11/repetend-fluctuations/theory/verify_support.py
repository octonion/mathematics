import sympy as S
Cs={
(1,1):[[1,0],[0,1],[0,1],[-1,-3],[0,1],[0,1],[-1,-3],[0,1],[0,1],[1,0]],
(1,-1):[[1,0],[0,1],[2,1],[-1,-1],[-2,-1],[-2,-1],[-1,-1],[2,1],[0,1],[1,0]],
(-1,1):[[1,0],[0,1],[0,3],[0,-1],[0,-1],[0,1],[0,1],[0,-3],[0,-1],[-1,0]],
(-1,-1):[[0,0],[1,0],[-1,0],[0,1],[1,0],[-1,0],[0,-1],[1,0],[-1,0],[0,0]]}
for (e,s),C in Cs.items():
 def f(n,d):
  if e==1:return S.sin(2*S.pi*n*(d+1)/10)-S.sin(2*S.pi*n*d/10)
  return S.cos(2*S.pi*n*d/10)-S.cos(2*S.pi*n*(d+1)/10)
 M=S.Matrix([[S.simplify(f(u,d)+sum(S.Rational(s,2)**a*S.Rational(16,15)*f((2**a*u)%10,d) for a in range(1,5))+(S.Rational(s,5-s)*f(5,d) if e==-1 else 0)) for u in [1,3]] for d in range(10)])
 inds=[1,3] if (e,s)==(-1,-1) else[0,1]
 E=M-S.Matrix(C)*M[inds,:]
 print((e,s), all(S.simplify(z)==0 or S.polys.numberfields.to_number_field(z)==0 for z in E))
counts={k:0 for k in Cs}
for p in S.primerange(7,20000):
 if pow(10,(p-1)//2,p)!=1:continue
 e=(-1 if p%4==3 else 1)
 s=1 if p%8 in [1,7] else -1
 Q=set(x*x%p for x in range(1,(p+1)//2))
 T=[sum(1 if a in Q else -1 for a in range((d*p+9)//10,((d+1)*p+9)//10) if a>0 and a<p) for d in range(10)]
 inds=[1,3] if(e,s)==(-1,-1) else[0,1]
 B=[T[i] for i in inds]
 assert T==[a*B[0]+b*B[1] for a,b in Cs[e,s]],(p,T)
 counts[e,s]+=1
print('integer verification',counts)
