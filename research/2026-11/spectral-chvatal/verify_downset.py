"""Recreate the seven-point example using exact set counts and congruence."""
from itertools import combinations
sets = [frozenset(a) for k in range(4) for a in combinations(range(1,8),k)]
removed = [frozenset(a) for a in [(1,2,3),(4,5,6),(1,2,7)]]
family = [a for a in sets if a not in removed]
stars = [sum(v in a for a in family) for v in range(1,8)]
even = sum(len(a) % 2 == 0 for a in family)
odd = len(family)-even
assert (len(family), max(stars), even, odd) == (61,21,22,39)
# [A disjoint B] = sum_{S contained in A and B} (-1)^|S|.
for a in family:
    for b in family:
        assert int(a.isdisjoint(b)) == sum((-1)**len(s) for s in family if s<=a and s<=b)
print('61 sets, maximum star 21, congruence inertia (22,39,0).')
