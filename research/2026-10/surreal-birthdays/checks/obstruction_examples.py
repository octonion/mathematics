"""Exact check of a false local bound, not a counterexample to Gonshor."""
from exact_search import *

def blocks(x):
    previous = []
    result = []
    for exponent, coefficient in x.terms:
        er = sign(exponent)
        k = max((commonprefix(er, p) for p in previous), default=ZERO)
        result.append(slen(term_sign(reduce_minus(er, k), coefficient)))
        previous.append(er)
    return result

x = nf({scalar(-1): 1, scalar(-2): 1})
y = nf({scalar(1): 1, SZ: -1})
z = smul(x, y)
assert z == nf({SZ: 1, scalar(-2): -1})
assert blocks(x) == [W, W]
assert blocks(y) == [W, ONE]
assert blocks(z) == [ONE, mul(W, finite(2))]
assert blocks(z)[1] > nmul(blocks(x)[1], blocks(y)[1])
assert birthday(z) <= nmul(birthday(x), birthday(y))
print('x:', x, 'blocks:', blocks(x))
print('y:', y, 'blocks:', blocks(y))
print('xy:', z, 'blocks:', blocks(z))
print('Local estimate fails; Gonshor inequality holds for this example.')
