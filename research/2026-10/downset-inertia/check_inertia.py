"""Verify the cross-block rank and each transformed kernel coefficient exactly."""
from itertools import combinations
from sympy import Matrix, diag, zeros


def subsets(faces):
    for k in range(len(faces) + 1):
        yield from combinations(faces, k)


def zeta(rows, cols):
    return Matrix(len(rows), len(cols), lambda i,j: int(rows[i] & cols[j] == cols[j]))


def disjoint(rows, cols):
    return Matrix(len(rows), len(cols), lambda i,j: int(not rows[i] & cols[j]))


checked = parity = 0
for n in range(1, 4):
    faces = tuple(range(1 << n))
    for d in subsets(faces):
        if not d or any(0 <= b < a and b & a == b and b not in d for a in d for b in faces):
            continue
        z = zeta(d, d)
        signs = diag(*[(-1)**a.bit_count() for a in d])
        assert z * signs * z.T == disjoint(d, d)
        for i in range(n):
            t = [a for a in d if not a & (1 << i)]
            e = [a for a in t if a | (1 << i) in d]
            boundary = [a for a in t if a not in e]
            b = disjoint(e, t)
            assert b.rank() == len(e)
            inv = zeta(t,t).T.inv()
            basis = inv[:, [t.index(a) for a in boundary]] if boundary else zeros(len(t),0)
            assert b * basis == zeros(len(e),len(boundary))
            expected = diag(*[(-1)**a.bit_count() for a in boundary])
            assert basis.T * disjoint(t,t) * basis == expected
            parity += len({a.bit_count()%2 for a in boundary}) <= 1
            checked += 1
print(f"{checked} coordinate decompositions, {parity} parity-pure boundaries")
