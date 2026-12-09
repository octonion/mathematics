"""Check unique surviving exponent tuples independently by coefficient expansion."""
from collections import defaultdict
from fractions import Fraction as Q
from math import factorial, prod


def check(exponents, coefficients, tau, weights, prime):
    m = (prime-1)/tau
    ns = [m*w for w in weights]
    if m.denominator != 1 or any(n.denominator != 1 for n in ns):
        return 0
    ns = [int(n) for n in ns]
    m = int(m)
    variables = len(exponents[0])
    terms = {(0,)*variables: 1}
    for _ in range(m):
        nxt = defaultdict(int)
        for vector, coeff in terms.items():
            for monomial, value in zip(exponents, coefficients):
                power = tuple(a+b for a,b in zip(vector,monomial))
                if all(k<prime for k in power):
                    nxt[power] = (nxt[power] + coeff*value) % prime
        terms = nxt
    power = tuple(sum(n*v[i] for n,v in zip(ns,exponents)) for i in range(variables))
    expected = factorial(m)//prod(factorial(n) for n in ns)
    expected *= prod(c**n for c,n in zip(coefficients,ns))
    assert terms == {power:expected%prime}
    value=expected*prod(factorial(a) for a in power)
    assert value%prime
    return 1


if __name__ == '__main__':
    primes=(7,11,13,17,19,23,29,31,37,43)
    examples=[
        ([(2,0),(0,3),(4,2)],[2,3,5],Q(6,5),[Q(3,5),Q(2,5),0]),
        ([(1,1,1),(4,0,0),(0,1,3)],[5,2,3],Q(1),[1,0,0]),
        ([(3,0,0),(0,3,0),(0,0,3),(1,1,2)],[2,3,5,1],Q(1),[Q(1,3)]*3+[0]),
    ]
    for d in range(3,8):
        exponents=[(d-1,1,0),(0,d-1,1),(1,0,d-1),(2,d-1,0)]
        examples.append((exponents,[2,3,5,1],Q(d,3),[Q(1,3)]*3+[0]))
    count=sum(check(*case, p) for case in examples for p in primes)
    print(f'{count} support/prime pairs passed truncated polynomial expansion')
