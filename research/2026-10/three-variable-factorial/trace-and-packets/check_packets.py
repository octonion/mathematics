"""Check affine cocycles and the source's cancellation for two equal vanishing cycles."""
from itertools import product
from sympy import Matrix, Rational, eye

j=Matrix([[0,1],[-1,0]])
cycles=[Matrix(v) for v in ((1,0),(0,1),(1,1))]
e=eye(2)
tests=0
for u,v in product(cycles,repeat=2):
    a=e+u*u.T*j
    b=e+v*v.T*j
    assert a.T*j*a==j and b.T*j*b==j
    for k,l in product((-1,0,1),repeat=2):
        left,right=k*u,l*v
        beta=left+a*right
        for h in cycles:
            relifted=(left+(a-e)*h)+a*(right+(b-e)*h)
            assert relifted-beta==(a*b-e)*h
            tests+=1
        if u==v and k==1 and l==-1:
            assert k-l==2 and beta==Matrix.zeros(2,1)
assert [Rational(i,4)+Rational(1,2)-1 for i in range(1,4)]==[Rational(-1,4),0,Rational(1,4)]
print(f"{tests} relift identities, equal-cycle cancellations and the three quartic exponents")
