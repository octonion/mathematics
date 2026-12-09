"""Exact checks for the Laguerre matrix, finite fifth-derivative correction and reflection."""
import sympy as sp


def vp(v,p):
    a,b=map(int,sp.fraction(v))
    assert a
    order=0
    while a%p==0:
        a//=p
        order+=1
    while b%p==0:
        b//=p
        order-=1
    return order


for p in (3,5,7):
    for shift in (sp.Rational(1,2),sp.Rational(-5,4),sp.Integer(0)):
        matrix=sp.Matrix(2*p,2*p,lambda i,j: sp.harmonic(i)-shift if i==j else -1/sp.Integer(abs(i-j)))
        assert vp(matrix.det(method="domain-ge"),p)==-2*p
t=sp.symbols("t")
r=sp.factorial(6)**2/sp.factorial(2)**3*sp.rf(t-2,2)**3/sp.rf(t,7)**2
correction=-sum(sp.cancel(r/(t-m)**3).diff(t,2).subs(t,m) for m in (1,2))/12
assert correction==sp.Rational(8011069,561971200)
for n in range(1,7):
    kernel=sp.factorial(n)**6*(2*t+n)*sp.rf(t-n,n)*sp.rf(t+n+1,n)/sp.rf(t,n+1)**8
    assert sp.cancel(kernel.subs(t,-n-t)+kernel)==0
print("9 prime-scale determinants, the exact initial-tail correction, and 6 kernel reflections")
