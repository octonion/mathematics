"""Numerical diagnostic for the h^2 coefficient, using independent Hurwitz-zeta values."""
from math import comb
import mpmath as mp
mp.mp.dps=55
def harmonic(n,p):
    return mp.fsum(mp.mpf(k)**(-p) for k in range(1,n+1))
def term(n):
    e=mp.mpf((-27)**(n-1))/(n**3*comb(2*n,n)**2*comb(3*n,n))
    a1=9*harmonic(3*n-1,2)-5*harmonic(n-1,2)
    a2=81*harmonic(3*n-1,4)-17*harmonic(n-1,4)
    return e*((15*n-4)*(a1**2+a2)/2-18*a1/(3*n-1))
value=81*(mp.zeta(6,mp.mpf(1)/3)-mp.zeta(6,mp.mpf(2)/3))/3**6
error=abs(mp.fsum(term(n) for n in range(1,101))-value)
assert error<mp.mpf('1e-45')
print("100-term numerical check of 81 L_{-3}(6): discrepancy",mp.nstr(error,5))
