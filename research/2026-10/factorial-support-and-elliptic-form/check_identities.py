"""Check factorial moments by integer monomial convolution and the elliptic identity."""
from collections import defaultdict
from math import factorial, prod
from sympy import factor, symbols


def moments(a,b,c,m):
    terms={(2,1,0,0):a,(1,0,1,0):b,(0,0,0,1):c}
    power={(0,0,0,0):1}
    for _ in range(m):
        nxt=defaultdict(int)
        for alpha,v in power.items():
            for beta,w in terms.items():
                nxt[tuple(x+y for x,y in zip(alpha,beta))]+=v*w
        power=nxt
    actual=sum(prod(factorial(i) for i in alpha)*v for alpha,v in power.items())
    formula=factorial(m)*sum(factorial(2*k+l)*a**k*b**l*c**(m-k-l)
                             for k in range(m+1) for l in range(m-k+1))
    assert actual==formula


for a,b,c in ((2,-1,3),(-1,0,2),(0,2,-3),(0,0,5)):
    for m in range(1,10):
        moments(a,b,c,m)
r,w=symbols("r w",nonzero=True)
c=(r**3+3*r*w**2)/4
dw=-(r**2+w**2)/(2*r*w)
assert factor(w-(w+r*dw)/2-c/(r*w))==0
print("36 factorial moments and the elliptic differential identity")
