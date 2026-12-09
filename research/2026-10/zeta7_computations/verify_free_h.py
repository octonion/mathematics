from free_h import *
import mpmath as mp

checks=[]
for k,K,N,r,h in [(5,4,1,4,2),(7,4,1,4,2),(5,4,1,4,5),(7,4,1,4,5),(7,6,1,3,8),(7,8,1,4,9)]:
    out,poly=compute(k,K,N,r,h)
    A=prod_factors(1,N)**(r-1);D=prod_factors(N+1,K)
    a,b=moments(k,A,D,2*h-1)
    C=fmpq_mat([[a[i+j] for j in range(h)] for i in range(h)])
    B=fmpq_mat([[b[i+j] for j in range(h)] for i in range(h)])
    direct=primitive(detpoly(C,B))
    assert poly==direct,(k,K,N,r,h)
    checks.append([k,K,N,r,h])
print('Schur/full-Hankel exact agreements:',checks)

mp.mp.dps=70
def w7(y):
    x=2*mp.pi*y;z=mp.exp(-x);d=-mp.expm1(-x)
    return 2*(2*mp.pi)**6*y**7/mp.factorial(6)*z*(1+57*z+302*z*z+302*z**3+57*z**4+z**5)/d**7
def mpq(q):return mp.mpf(str(q.numerator))/mp.mpf(str(q.denominator))
errs=[]
for e in range(3):
    exact=mpq(moment(7,e));value=mp.quad(lambda y:y**(2*e)*w7(y),[0,1,mp.inf])
    errs.append(abs(value-exact))
for j in [1,2,5]:
    exact=j**6*(mp.zeta(7)-sum(mp.mpf(v)**-7 for v in range(1,j+1)))-mp.mpf(1)/6+mp.mpf(1)/(2*j)
    value=mp.quad(lambda y:w7(y)/(y*y+j*j),[0,1,mp.inf])
    errs.append(abs(value-exact))
print('Maximum moment/pole numerical absolute discrepancy:',mp.nstr(max(errs),10))
assert max(errs)<mp.mpf('1e-60')
