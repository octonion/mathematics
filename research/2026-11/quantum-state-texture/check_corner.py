from sympy import Matrix, Rational, Symbol, diff, sqrt

s = Symbol('s', positive=True)
r = Rational(1, 4)
left, right = sqrt(s)/2, r
assert left.subs(s, r) == right
assert diff(left, s).subs(s, r) == Rational(1, 2)
assert diff(right, s) == 0
for t in (r - Rational(1, 100), r, r + Rational(1, 100)):
    y = min(left.subs(s, t), right)
    rho = Matrix([[Rational(1, 2), y, 0], [y, t, 0], [0, 0, Rational(1, 2) - t]])
    assert rho.trace() == 1 and rho.is_positive_definite
print('Boundary values agree, one-sided slopes are 1/2 and 0, and all three example states are positive.')
