"""Exhaustive bounded-displacement examples and exact digit-sum checks."""
from collections import Counter
from itertools import permutations, product


def check_matchings(m, k):
    words = 0
    for colors in product(range(m), repeat=m*k):
        if any(colors.count(j)!=k for j in range(m)):
            continue
        groups = [[i for i,c in enumerate(colors) if c==j] for j in range(m)]
        bound = 0
        for j,left in enumerate(groups):
            right=groups[(j+1)%m]
            monotone=max(abs(a-b) for a,b in zip(left,right))
            optimum=min(max(abs(a-b) for a,b in zip(left,order)) for order in permutations(right))
            assert monotone==optimum
            bound=max(bound,monotone)
        counts=Counter()
        discrepancy=0
        for n,c in enumerate(colors,1):
            counts[c]+=1
            for j in range(m):
                discrepancy=max(discrepancy,abs(m*counts[j]-n))
                assert abs(counts[j]-counts[(j+1)%m])<=bound
        assert bound <= 2*discrepancy
        words+=1
    return words


def digit_sum(n, m):
    total=0
    while n:
        n, digit=divmod(n,m)
        total+=digit
    return total


def check_moments():
    count=0
    for m,k in product(range(2,8),range(1,5)):
        groups=[[] for _ in range(m)]
        for n in range(m**k):
            groups[digit_sum(n,m)%m].append(n)
        for h in range(k):
            assert len({sum(n**h for n in group) for group in groups})==1
            count+=1
    return count


if __name__=='__main__':
    words=sum(check_matchings(m,k) for m,k in [(2,1),(2,2),(2,3),(2,4),(3,2),(3,3)])
    print(f'{words} finite colorings, {check_moments()} exact Prouhet moment identities')
