"""Enumerate the recursive strategies and every one-player best response, n<=8."""
from itertools import product

triple = (0,0,1,0,2,2,1,0)
pair = (0,0,1,0)
def select(bits):
    if len(bits) == 1:
        return 0
    if len(bits) == 2:
        return pair[2*bits[0]+bits[1]]
    a,b,c = bits[:3]
    if a == b == c:
        return 2 + select(bits[2:])
    return triple[4*a+2*b+c]

for n in range(1,9):
    stacks = list(product((0,1),repeat=n))
    choices = [(y,select(y)) for y in stacks]
    wins = 0
    for x,s in choices:
        counts = [sum(y[j]*x[t] for y,t in choices) for j in range(n)]
        assert counts[s] == max(counts)
        wins += counts[s]
    assert wins == 7*4**n//20
    print(f"{n} hats: {wins} wins out of {4**n}; best responses checked")
