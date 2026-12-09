"""Exhaust the height inequality on two explicitly bounded classes of boards."""
from itertools import permutations

def heights(n, initial, moves):
    distance = {initial: 0}
    queue = [initial]
    for state in queue:
        for take, land in moves:
            if state & take == take and not state & land:
                after = state ^ take ^ land
                if after not in distance:
                    distance[after] = distance[state] + 1
                    queue.append(after)
    return [min((d for state, d in distance.items() if state & t == t),
                default=float('inf')) for t in range(1 << n)]

def check(n, triples):
    moves = sorted({((1 << a) | (1 << b), 1 << c) for a,b,c in triples})
    checks = 0
    for mask in range(1 << len(moves)):
        system = [m for i,m in enumerate(moves) if mask & (1 << i)]
        for initial in range(1 << n):
            h = heights(n, initial, system)
            for a in range(1 << n):
                for b in range(1 << n):
                    if not a & b:
                        assert h[a | b] >= h[a] + h[b]
                        checks += 1
    return checks

if __name__ == '__main__':
    print(check(3, permutations(range(3), 3)))
    print(check(4, [(0,1,2),(2,1,0),(1,2,3),(3,2,1)]))
