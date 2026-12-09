import sympy as S
for e in [1,-1]:
 for s in [1,-1]:
  def f(n,d):
   if e==1:return S.sin(2*S.pi*n*(d+1)/10)-S.sin(2*S.pi*n*d/10)
   return S.cos(2*S.pi*n*d/10)-S.cos(2*S.pi*n*(d+1)/10)
  M=S.Matrix([[S.simplify(f(u,d)+sum(S.Rational(s,2)**a*S.Rational(16,15)*f((2**a*u)%10,d) for a in range(1,5))+(S.Rational(s,5-s)*f(5,d) if e==-1 else 0)) for u in [1,3]] for d in range(10)])
  print('e,s',e,s,'rank',M.rank())
  print(M)
  print('floats',M.evalf(3))
