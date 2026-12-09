"""Exact arithmetic certificate for the endpoint determinant estimates."""
from fractions import Fraction as Q

def positive(x):
    return max(Q(0),x)

def good_integral(alpha):
    value=10*(positive(3-alpha)**2-positive(2-alpha)**2)
    for b in (1,2,3):
        for k in range(1,int(Q(b)/alpha)+1):
            value += 4*positive(b-k*alpha)**2/k
    return value

def D_good(alpha):
    return 83*alpha+good_integral(alpha)

def D_bad(beta):
    return 83*beta+good_integral(beta)+4*(positive(3-beta)**2-positive(1-beta)**2)

def log_bounds(x,n=24):
    z=(x-1)/(x+1)
    assert 0<z<1
    lo=2*sum((z**(2*k+1)/Q(2*k+1) for k in range(n)),Q(0))
    error=2*z**(2*n+1)/(Q(2*n+1)*(1-z*z))
    return lo,lo+error

L2,U2=log_bounds(Q(2))
L3,U3=log_bounds(Q(3))
Alo,Ahi=88*L2-24*U3,88*U2-24*L3
assert Ahi-Alo<Q(1,10**12)
S=Q(676,7)
alpha=Q(21,32)
assert D_good(Q(2,3))==Q(1163,9)
assert D_good(Q(89,136))==Q(105437,816)
assert D_good(alpha)==Q(99235,768)
assert D_bad(Q(13,16))==Q(4787,32)
assert D_good(alpha)-S==Q(175477,5376)
C0=8*(Q(8,7)**2-1)/2+(16**2-Q(8,7)**2)/2
assert C0==Q(900,7)
assert C0-16*alpha==Q(1653,14)
delta_lo=(Alo-Q(175477,5376))/Q(1653,14)
delta_hi=(Ahi-Q(175477,5376))/Q(1653,14)
assert delta_lo>Q(1,60)
Dg=D_good(Q(89,136)); Db=D_bad(Q(13,16))
eps_lo=(Alo-Dg+S)/(Db-Dg+S)
eps_hi=(Ahi-Dg+S)/(Db-Dg+S)
assert eps_lo>Q(1,59)
assert eps_hi<Q(1,58)
assert (1-Q(1,59))*(Dg-S)+Q(1,59)*Db==Q(23336347,674016)
assert Alo>Q(23336347,674016)
assert Q(63,64)*(Q(1163,9)-S)+Q(1,64)*Db==Q(70611,2048)
print('All constant identities and strict comparisons certified by rational arithmetic.')
print('A enclosure:',float(Alo),float(Ahi))
print('Upper Chebyshev density escape enclosure:',float(delta_lo),float(delta_hi))
print('Existing density threshold enclosure:',float(eps_lo),float(eps_hi))
print('Degree59 arithmetic margin lower bound:',float(Alo-Q(23336347,674016)))
