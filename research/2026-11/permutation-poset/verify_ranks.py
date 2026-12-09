"""Check the generating polynomial and independently count distinct subwords."""
from functools import cache
import sympy as sp

x = sp.symbols('x')
def series(k):
    return sum(x**i for i in range(k+1))

u = (1,)*6 + (2,) + (1,)*6 + (2,) + (1,)*7
@cache
def greedy(i):
    # Each next symbol is taken at its first possible host position.
    result = 1
    for sym in (1, 2):
        j = next((j for j in range(i,len(u)) if u[j] >= sym), None)
        if j is not None:
            result += x**sym * greedy(j + 1)
    return sp.expand(result)

du = series(21) + x**2*(series(6)*series(14)+x**7*series(6)*series(7)) + x**4*series(6)**2*series(7)
assert sp.expand(du-greedy(0)) == 0
fa = (1+x)*du-x-x**2
fp = (1+x)*sum((x+x**2)**j for j in range(22))-x-x**2
r = sp.Poly(31*fp + (fa-x**24)*(1+x)**19-31-30*x**43,x)
ranks = [r.nth(i) for i in (27,28,29)]
assert ranks == [54474455,54388194,54390650]
print(ranks)
