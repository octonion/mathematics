import sympy as S
l=S.symbols('l')
for e in [1,-1]:
 for d in [0,1,2,3,4]:
  def f(n):
   if e==1:return S.sin(2*S.pi*n*(d+1)/10)-S.sin(2*S.pi*n*d/10)
   return S.cos(2*S.pi*n*d/10)-S.cos(2*S.pi*n*(d+1)/10)
  Ps=[]
  for u in [1,3]:
   z=(16-l**4)*f(u)+sum(16*(l/2)**a*f((2**a*u)%10) for a in range(1,5))
   if e==-1:z=z*(5*l-1)+(16-l**4)*f(5)
   Ps.append(S.Poly(z,l,extension=True))
  print(e,d,S.factor(S.polys.polytools.gcd(Ps[0],Ps[1]).as_expr(),extension=True))
