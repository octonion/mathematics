"""Exact rational certificates for the endpoint density and radius bounds."""
from fractions import Fraction as Q
from decimal import Decimal, getcontext
import json
from pathlib import Path

getcontext().prec = 30

def log_interval(x, n=100):
    z = (x - 1) / (x + 1)
    assert 0 < z < 1
    lower = 2 * sum((z**(2*j+1) / (2*j+1) for j in range(n)), Q(0))
    upper = lower + 2*z**(2*n+1)/((2*n+1)*(1-z*z))
    return lower, upper

def decimal(x):
    return Decimal(x.numerator) / Decimal(x.denominator)

def integral_positive_part(c, k, a):
    u = max(Q(0), Q(c)-k*a)
    return u*u/(2*k)

def good_cost(a):
    I = integral_positive_part
    return 83*a + 20*(I(3,1,a)-I(2,1,a)) + 8*sum(
        (I(c,k,a) for c in (3,2,1) for k in range(1,30)), Q(0))

def bad_cost(a):
    I = integral_positive_part
    return good_cost(a)+8*(I(3,1,a)-I(1,1,a))

l1,u1 = log_interval(Q(16,3))
l2,u2 = log_interval(Q(8,3))
Alo,Ahi = 16*l1+8*l2, 16*u1+8*u2
D0 = good_cost(Q(2,3))
Dg = good_cost(Q(89,136))
Db = bad_cost(Q(13,16))
S = Q(676,7)
assert D0 == Q(1163,9)
assert Dg == Q(105437,816)
assert Db == Q(4787,32)
assert D0-S == Q(2057,63)
assert Dg-S == Q(186443,5712)
assert Db-Dg+S == Q(1336073,11424)
assert 8*((Q(8,7)**2-1)/2)+(16**2-Q(8,7)**2)/2 == Q(900,7)
delta_lower = Q(7,900)*(Alo-Q(2057,63))
assert delta_lower > Q(1,65)
D_dense=good_cost(Q(21,32))
assert D_dense==Q(99235,768)
assert D_dense-S==Q(175477,5376)
delta_dense=Q(14,1653)*(Alo-Q(175477,5376))
assert delta_dense>Q(1,60)
print("final upper-density lower bound:",decimal(delta_dense),"> 1/60")
print("A interval:",decimal(Alo),decimal(Ahi))
print("D_good(simple), D_good(optimal), D_bad:",D0,Dg,Db)
print("earlier upper-density lower bound:",decimal(delta_lower),"> 1/65")
rho_lower=(Alo-Dg+S)/(Db-Dg+S)
assert rho_lower > Q(1,59)
print("exception-density threshold:",decimal(rho_lower),"> 1/59")
for n in (64,60,59):
    expense=(1-Q(1,n))*(Dg-S)+Q(1,n)*Db
    assert Alo>expense
    print("exception density 1/"+str(n),"expense",expense,
          "certified margin",decimal(Alo-expense))
assert (1-Q(1,64))*(D0-S)+Q(1,64)*Db == Q(70611,2048)
assert (1-Q(1,59))*(Dg-S)+Q(1,59)*Db == Q(23336347,674016)
assert all(709%d for d in range(2,27))
assert 708==12*59

certificate=Path(__file__).with_name("certificates_q64.json")
if certificate.exists():
    data=json.loads(certificate.read_text())
    G,B=Q(data["True"]["D"]),Q(data["False"]["D"])
    assert G<Q(124099,1000) and B<Q(138963,1000)
    assert G<Q(2481973,20000) and B<Q(69481027,500000)
    assert Alo>Q(2164391,62500)
    rho=(Q(2164391,62500)-Q(2481973,20000)+S)/(Q(69481027,500000)-Q(2481973,20000)+S)
    assert rho==Q(24860621,390021914)
    assert rho>Q(1,16)
    expense=Q(15,16)*(Q(124099,1000)-S)+Q(1,16)*Q(138963,1000)
    assert expense==Q(120723,3500)
    assert Alo>Q(138521,4000)
    assert Q(138521,4000)-expense==Q(3863,28000)
    print("unshifted16 rational expense upper bound:",expense)
    print("unshifted16 certified rational margin >",Q(3863,28000))
print("ALL CONSTANT CHECKS PASSED")
