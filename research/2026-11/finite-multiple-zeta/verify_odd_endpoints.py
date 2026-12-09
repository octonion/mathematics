"""Exact sample checks for the harmonic congruences and the Laurent blocks."""
from fractions import Fraction as F
from math import comb
from sympy import bernoulli, primerange

def one_pole(a, r, b, s, j):
    h = r-j
    if h < 0:
        return 0
    return F((-1)**h * comb(s+h-1, h), (a-b)**(s+h))

def c_product(a,r,even_a,b,s,even_b,j):
    aset = ((-a,1),(a,(-1)**r if even_a else -(-1)**r))
    bset = ((-b,1),(b,(-1)**s if even_b else -(-1)**s))
    result = 0
    for x,cx in aset:
        for y,cy in bset:
            if x==y:
                result += cx*cy*(r+s==j)
            else:
                result += cx*cy*(one_pole(x,r,y,s,j)+one_pole(y,s,x,r,j))
    return result

def block(a,r,b,s,j):
    return c_product(a,r,True,b,s,False,j)

for m in (1,2,3,4):
    indices = range(1,m+1)
    P = {(a,b):block(a,2,b,3,3) for a in indices for b in indices}
    Q = {(a,b):block(a,3,b,2,3) for a in indices for b in indices}
    for a in indices:
        for b in indices:
            for j in range(1,7):
                total = block(a,2,b,2,j)
                total += sum(Q[b,h]*block(a,2,h,3,j)-P[a,h]*block(h,3,b,2,j) for h in indices)
                total -= sum(P[a,h]*Q[b,k]*block(h,3,k,3,j) for h in indices for k in indices)
                assert total == (F(-8,(a+b)**2) if j==5 else 0)
for p in primerange(13,100):
    for k in (3,5,7):
        B = F(bernoulli(p-k))
        beta = (6**k-2**k-3**k-1)//2
        actual = sum(pow(i,-k,p) for i in range(1,p//6+1))
        assert (actual*k*B.denominator+beta*B.numerator) % p == 0
print('180 Laurent coefficient checks and odd-weight harmonic congruences passed.')
