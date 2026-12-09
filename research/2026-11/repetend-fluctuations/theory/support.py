exec(open('/workspace/scratch/0b8c8f62a282/theory/rank.py').read().split('for e in')[0])
for e in [1,-1]:
 for s in [1,-1]:
  def f(n,d):
   if e==1:return S.sin(2*S.pi*n*(d+1)/10)-S.sin(2*S.pi*n*d/10)
   return S.cos(2*S.pi*n*d/10)-S.cos(2*S.pi*n*(d+1)/10)
  M=S.Matrix([[S.simplify(f(u,d)+sum(S.Rational(s,2)**a*S.Rational(16,15)*f((2**a*u)%10,d) for a in range(1,5))+(S.Rational(s,5-s)*f(5,d) if e==-1 else 0)) for u in [1,3]] for d in range(10)])
  inds=[0,1] if not(e==-1 and s==-1) else[1,3]
  B=M[inds,:]
  C=S.simplify(M*B.inv())
  print(e,s,inds,'support',C.applyfunc(lambda z:S.Rational(str(float(z.evalf()))).limit_denominator(100)))
