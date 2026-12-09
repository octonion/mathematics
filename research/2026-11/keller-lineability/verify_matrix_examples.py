"""Matrix-space examples only. Requires SymPy."""
import sympy as s
a,b,c,d = s.symbols('a b c d')
left = s.Matrix([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
assert s.expand(left.det()-(a*a+b*b+c*c+d*d)**2) == 0
C = s.Matrix([[0,0,2],[1,0,0],[0,1,0]])
assert C**3 == 2*s.eye(3)
assert s.expand((a*s.eye(3)+b*C+c*C**2).det()) == a**3+2*b**3+4*c**3-6*a*b*c
print('Quaternion and rational cubic norm determinants passed')
