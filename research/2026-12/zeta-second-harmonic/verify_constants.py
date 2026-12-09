"""Exact reproduction of the two optimized integrals in the conditional note."""
import sympy as s
q = s.Rational
a = s.symbols("a", positive=True)
for breakpoint, left, expected in (
    (q(1,3), 2/(1+a)**3, 16/(17+8*s.log(q(4,3)))),
    (q(2,5), 3/((a+2)*(a+1)**2), 2/(3+5*s.log(q(6,7)))),
):
    integral = s.integrate(left,(a,0,breakpoint))
    integral += s.integrate(1/(2*a*(1+a)**2),(a,breakpoint,q(1,2)))
    assert s.simplify(s.expand_log(integral+q(2,3)-1/expected,force=True)) == 0
print("PASS: both exact optimized constants")
