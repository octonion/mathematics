"""Independent integer/Fraction verifier; does not import the LP construction."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json
import sys
import numpy as np


@lru_cache(None)
def compositions(w):
    if w == 0:
        return ((),)
    return tuple((j,) + t for j in range(1, w + 1) for t in compositions(w - j))


U = tuple(t for w in range(4) for t in compositions(w))
V = tuple(t for w in range(5) for t in compositions(w))


@lru_cache(None)
def stuffle(a, b):
    if not a:
        return frozenset((b,))
    if not b:
        return frozenset((a,))
    return frozenset(
        [(a[0],) + c for c in stuffle(a[1:], b)]
        + [(b[0],) + c for c in stuffle(a, b[1:])]
        + [(a[0] + b[0],) + c for c in stuffle(a[1:], b[1:])]
    )


def hoffman_dual(a):
    if not a:
        return ()
    cuts = {sum(a[:j]) for j in range(1, len(a))}
    newcuts = [0] + [j for j in range(1, sum(a)) if j not in cuts] + [sum(a)]
    return tuple(y - x for x, y in zip(newcuts, newcuts[1:]))


@lru_cache(None)
def pole_tables(good):
    interior = np.zeros((8, 16, 8), dtype=np.int64)
    endpoint = np.full((8, 16, 8), -1000, dtype=np.int64)
    for i, u in enumerate(U):
        for j, v in enumerate(V):
            for s in stuffle(u, v):
                gamma = hoffman_dual(s)
                if not gamma:
                    continue
                d = len(gamma)
                for membership in product((0, 1), repeat=d):
                    selected = [k for k in range(d) if membership[k]]
                    gain = sum(k > 0 and membership[k-1] == 0 for k in selected) if good else 0
                    exponent = sum(gamma[k] for k in selected) - gain
                    table = endpoint if membership[-1] else interior
                    for capacity in range(len(selected), 8):
                        table[i, j, capacity] = max(table[i, j, capacity], exponent)
    return interior, endpoint


@lru_cache(None)
def bound(a, b, carry, good):
    interior, endpoint = pole_tables(good)
    ans = interior[:, :, min(a+b, 7)].copy()
    if carry:
        ans = np.maximum(ans, interior[:, :, min(a+b+1, 7)] - 1)
    if min(a, b) + carry >= 1:
        ans = np.maximum(ans, endpoint[:, :, min(a+b+carry, 7)])
    return ans


def check_values(z):
    assert all(type(x) is int and x >= 0 for row in z['row'] + z['col'] for x in row)
    return np.array(z['row'], dtype=np.int64), np.array(z['col'], dtype=np.int64)


def check_grid(z):
    r, c = check_values(z)
    nr, nc, q = z['nr'], z['nc'], z['q']
    assert r.shape == (nr, 8) and c.shape == (nc, 16)
    # Check ALL bin pairs, not only the reduced antidiagonal constraints.
    for a in range((nr+q-1)//q):
        ra = r[a*q:min((a+1)*q, nr)]
        kr = np.arange(len(ra))[:, None]
        for b in range((nc+q-1)//q):
            cb = c[b*q:min((b+1)*q, nc)]
            kc = np.arange(len(cb))[None, :]
            carry = kr + kc >= q - 2
            needed = np.where(carry[:, :, None, None],
                              bound(a,b,1,z['good']), bound(a,b,0,z['good']))
            available = ra[:,None,:,None] + cb[None,:,None,:]
            assert np.all(available >= needed), ('grid infeasible', z['t'], a, b)
    rs = [sum(x) for x in z['row']]
    cs = [sum(x) for x in z['col']]
    return (Q(2*rs[-1]+cs[-1]),
            Q(sum(rs[:-1])+sum(cs[:-1])-(nr-1)*rs[-1]-(nc-1)*cs[-1],q))


def check_high(z, region):
    r, c = check_values(z)
    M1, I1, M2 = bound(0,0,1,z['good']), bound(1,0,0,z['good']), bound(1,0,1,z['good'])
    blocks = ([[M1,M1],[I1,I1],[I1,M2]] if region == 0 else
              [[M1],[I1]] if region == 1 else [[M1]])
    assert len(r) == len(blocks) and len(c) == len(blocks[0])
    for i in range(len(r)):
        for j in range(len(c)):
            assert np.all(r[i,:,None]+c[j,None,:] >= blocks[i][j])
    rs, cs = list(map(sum,z['row'])), list(map(sum,z['col']))
    if region == 0:
        return (Q(rs[0]-rs[1]+3*rs[2]-2*cs[0]+3*cs[1]),
                Q(rs[1]-2*rs[2]+2*cs[0]-2*cs[1]))
    if region == 1:
        return Q(rs[0]+2*rs[1]+cs[0]), Q(-rs[1])
    return Q(3*(rs[0]+cs[0])), Q(-rs[0]-cs[0])


def integrate_lower_envelope(lines, left, right):
    breaks = {left, right}
    for i, (a,b) in enumerate(lines):
        for c,d in lines[i+1:]:
            if b != d:
                cross = (c-a)/(b-d)
                if left < cross < right:
                    breaks.add(cross)
    breaks = sorted(breaks)
    ans = Q(0)
    for x,y in zip(breaks,breaks[1:]):
        a,b = min(lines,key=lambda z:z[0]+z[1]*(x+y)/2)
        ans += a*(y-x)+b*(y*y-x*x)/2
    return ans


def log_bounds(x, n=64):
    z=(x-1)/(x+1)
    lo=2*sum((z**(2*k+1)/Q(2*k+1) for k in range(n)), Q(0))
    hi=lo+2*z**(2*n+1)/(Q(2*n+1)*(1-z*z))
    return lo,hi


def verify(path):
    data=json.load(open(path))
    totals={}
    for name,d in data.items():
        total=83*Q(2,5)
        intervals=[]
        for item in d['low']:
            z=item['solution']
            assert z['good'] == (name == 'True')
            line=check_grid(z)
            assert line == tuple(map(Q,item['line']))
            L,U=Q(item['L']),Q(item['U'])
            assert L < Q(str(z['t'])) < U
            q,nr,nc=z['q'],z['nr'],z['nc']
            assert L == Q(2*q,nr) and U == Q(2*q,nr-1)
            assert nc == (nr+1)//2
            value=integrate_lower_envelope([line,(Q(83),Q(0))],L,U)
            assert value == Q(item['integral'])
            total += value
            intervals.append((L,U))
        intervals.sort()
        assert intervals[0][0] == Q(2,5) and intervals[-1][1] == 1
        assert all(a[1] == b[0] for a,b in zip(intervals,intervals[1:]))
        for region,item in enumerate(d['high']):
            lines={check_high(z,region) for z in item['solutions']}
            assert lines == {tuple(map(Q,x)) for x in item['lines']}
            L,U=Q(item['L']),Q(item['U'])
            assert (L,U) == [(Q(1),Q(3,2)),(Q(3,2),Q(2)),(Q(2),Q(3))][region]
            value=integrate_lower_envelope(sorted(lines),L,U)
            assert value == Q(item['integral'])
            total += value
        assert total == Q(d['D'])
        totals[name]=total
        print('VERIFIED',path,name,'D=',float(total),flush=True)
    a1,b1=log_bounds(Q(16,3)); a2,b2=log_bounds(Q(8,3))
    A_lo,A_hi=16*a1+8*a2,16*b1+8*b2
    for delta in (Q(1,64),Q(1,32),Q(1,16),Q(1,8)):
        expense=(1-delta)*(totals['True']-Q(676,7))+delta*totals['False']
        print('density',delta,'expense',float(expense),'A-minus-expense interval',
              float(A_lo-expense),float(A_hi-expense),'strict certificate',A_lo>expense,flush=True)


if __name__ == '__main__':
    verify(sys.argv[1])
