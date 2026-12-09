"""Exact certificate for the anchor ell = 5*m/2, for even m.

Run with the environment's Python (requires SymPy). This is an audit of
identities, finite-field matrices, and leading profile integrals, not a
replacement for the proof of the denominator envelope or asymptotics.
"""

from functools import lru_cache

import sympy as s

T, X = s.symbols("t x")


@lru_cache(None)
def H(n, k):
    return sum((s.Rational(1, j**k) for j in range(1, n + 1)), s.Rational(0))


def E(a, r):
    return (T + a) ** (-r) + (-1) ** r * (T - a) ** (-r)


def O(a, r):
    return (T + a) ** (-r) - (-1) ** r * (T - a) ** (-r)


@lru_cache(None)
def coefficients(a, r, b, ss):
    R = s.cancel(E(a, r) * O(b, ss))
    out = {}
    assert s.cancel(E(a, r).subs(T, -T) - E(a, r)) == 0
    assert s.cancel(O(b, ss).subs(T, -T) + O(b, ss)) == 0
    for x in sorted(set([a, -a, b, -b])):
        order = (r if abs(x) == a else 0) + (ss if abs(x) == b else 0)
        P = s.cancel((T + x) ** order * R)
        for k in range(1, order + 1):
            val = s.cancel(s.diff(P, T, order - k).subs(T, -x) / s.factorial(order - k))
            if val:
                out[x, k] = val
    assert s.cancel(R - sum(c * (T + x) ** (-k) for (x, k), c in out.items())) == 0
    assert all(out.get((-x, k), 0) == (-1) ** (k + 1) * c for (x, k), c in out.items())
    assert sum(c for (x, k), c in out.items() if k == 1) == 0
    cubic = sum(c for (x, k), c in out.items() if k == 3)
    assert cubic == (2 if a == b and r + ss == 3 else 0)
    return out


def Dx(x, k, z):
    if x > 0:
        return sum((z + j) ** (-k) for j in range(1, x + 1))
    return -sum((z - j) ** (-k) for j in range(-x))


def TR(a, r, b, ss, ell, z):
    return sum(c * (Dx(x, k, z) - H(ell + x, k)) for (x, k), c in coefficients(a, r, b, ss).items())


def modrat(x, p):
    x = s.cancel(x)
    return int(s.numer(x)) * pow(int(s.denom(x)), -1, p) % p


def rankmod(M, p):
    A = [list(row) for row in M]
    nr, nc = len(A), len(A[0])
    row = 0
    for col in range(nc):
        pivot = next((i for i in range(row, nr) if A[i][col] % p), None)
        if pivot is None:
            continue
        A[row], A[pivot] = A[pivot], A[row]
        u = pow(A[row][col], -1, p)
        A[row] = [a * u % p for a in A[row]]
        for i in range(nr):
            if i == row:
                continue
            c = A[i][col]
            A[i] = [(x - c * y) % p for x, y in zip(A[i], A[row])]
        row += 1
        if row == nr:
            break
    return row


def oriented_nodes(ell, h):
    return (list(range(ell + 1, h + 1)), 1) if h >= ell else (list(range(h + 1, ell + 1)), -1)


def check_matrix(m):
    assert m % 2 == 0
    ell = 5 * m // 2
    inds = [(a, r) for a in range(1, m + 1) for r in (1, 2)]
    K = [[TR(a, r, b, ss, ell, s.Rational(-1, 6)) for b, ss in inds] for a, r in inds]
    C = [[2 if a == b and r + ss == 3 else 0 for b, ss in inds] for a, r in inds]
    exact_checks = 0
    for i, (a, r) in enumerate(inds):
        for j, (b, ss) in enumerate(inds):
            assert K[i][j] == TR(a, r, b, ss, ell, s.Rational(-5, 6))
            for h in (m, ell, ell + 2 * m):
                nodes, sign = oriented_nodes(ell, h)
                actual = sign * sum((E(a, r).subs(T, n) * O(b, ss).subs(T, n) for n in nodes), s.Rational(0))
                predicted = TR(a, r, b, ss, ell, s.Integer(h)) + H(h, 3) * C[i][j]
                assert actual == predicted, (m, ell, a, r, b, ss, h)
                exact_checks += 1
    print(f"m={m}, anchor={ell}: parity, reflection, cubic blocks and {exact_checks} oriented moments PASS", flush=True)

    entry_checks = 0
    seed_primes = []
    for p in s.primerange(6 * m + 2, 150):
        c = modrat(s.bernoulli(p - 3) / 3, p)
        h = p // 6
        nodes, sign = oriented_nodes(ell, h)
        Ev = [[(pow(n + a, -r, p) + (-1) ** r * pow(n - a, -r, p)) % p for n in nodes] for a, r in inds]
        Ov = [[(pow(n + a, -r, p) - (-1) ** r * pow(n - a, -r, p)) % p for n in nodes] for a, r in inds]
        Gram = [[sign * sum(x * y for x, y in zip(Ev[i], Ov[j])) % p for j in range(2 * m)] for i in range(2 * m)]
        shifted = [[(modrat(K[i][j], p) - 90 * c * C[i][j]) % p for j in range(2 * m)] for i in range(2 * m)]
        assert shifted == Gram, (m, p, c)
        rank = rankmod(shifted, p)
        assert rank <= abs(h - ell), (m, p, rank, h, ell)
        entry_checks += (2 * m) ** 2
        if h == ell + 2 * m:
            assert len(nodes) == 2 * m
            assert rank == 2 * m
            assert rankmod(Ev, p) == 2 * m
            assert rankmod(Ov, p) == 2 * m
            seed_primes.append(p)
            print(f"Seed q={p}, m={m}, anchor={ell}, c={c}: E-rank=O-rank=Gram-rank={rank}; nodes={nodes}", flush=True)
    print(f"m={m}: {entry_checks} exact modular shifted-Gram entries PASS; seeds={seed_primes}", flush=True)
    if m == 2:
        assert 59 in seed_primes
    if m == 4:
        assert 109 in seed_primes
    return exact_checks, entry_checks


denominator_pieces = [s.integrate(6, (X, 0, s.Rational(5, 2))),
                      s.integrate(21 - 6 * X, (X, s.Rational(5, 2), 3)),
                      s.integrate(6 - X, (X, 3, 6))]
rank_pieces = [s.integrate(X / 6 - s.Rational(1, 2), (X, 6, 15)),
               s.integrate(s.Rational(9, 2) - X / 6, (X, 15, 27))]
D, S = sum(denominator_pieces), sum(rank_pieces)
assert denominator_pieces == [15, s.Rational(9, 4), s.Rational(9, 2)]
assert rank_pieces == [s.Rational(45, 4), 12]
assert D == s.Rational(87, 4)
assert S == s.Rational(93, 4)
assert S - D == s.Rational(3, 2)
assert (S - D) / S == s.Rational(2, 31)
print(f"Denominator integral: pieces={denominator_pieces}, sum={D}", flush=True)
print(f"Rank integral: pieces={rank_pieces}, sum={S}", flush=True)
print(f"Gap={S-D}; existing-density threshold={(S-D)/S}", flush=True)

# Algebraic check of the sharp upper-density loss envelope supplied by the
# density argument. The saturated interval has endpoints a+b=30 and
# a=(1-delta)*b; beyond b the bad-prime measure has density delta.
delta = s.symbols("delta", real=True)
a_delta = 30 * (1 - delta) / (2 - delta)
b_delta = 30 / (2 - delta)
loss = s.factor(s.integrate(X / 6 - s.Rational(1, 2), (X, a_delta, 15))
                + s.integrate(s.Rational(9, 2) - X / 6, (X, 15, b_delta))
                + delta * s.integrate(s.Rational(9, 2) - X / 6, (X, b_delta, 27)))
assert s.cancel(loss - (42 * delta - s.Rational(75, 4) * delta**2 / (2 - delta))) == 0
upper_threshold = (19 - 5 * s.sqrt(13)) / 27
assert s.simplify(loss.subs(delta, upper_threshold) - (S - D)) == 0
assert s.cancel(4 * (2 - delta) * (loss - (S - D)) + 3 * (81 * delta**2 - 114 * delta + 4)) == 0
print(f"Sharp density-loss envelope={loss}; gap equation root={upper_threshold}", flush=True)

for p in s.primerange(7, 300):
    bm = modrat(s.bernoulli(p - 3), p)
    hm = sum(pow(n, -3, p) for n in range(1, p // 6 + 1)) % p
    assert hm == (-30 * bm) % p
print("Bernoulli cube congruence at every prime 7<=p<300 PASS", flush=True)

totals = [check_matrix(m) for m in (2, 4)]
print(f"TOTAL: {sum(x for x, _ in totals)} exact oriented moments and {sum(y for _, y in totals)} modular entries PASS", flush=True)
