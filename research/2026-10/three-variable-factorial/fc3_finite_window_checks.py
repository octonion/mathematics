"""Exact factorial-moment window checks for selected FC(3) supports.

Requires SymPy. All computations are over Q (not floating point).
For each support, the first coefficient c0 is set to 1. Since all
moment polynomials are homogeneous in coefficients, this tests the
nonzero-c0 chart. We eliminate c1 using M1 and compute a Groebner
basis of the remaining moment equations. A basis [1] certifies that
no coefficients in this chart can make the entire window vanish.
"""

from itertools import combinations, combinations_with_replacement
from math import factorial, prod
from sympy import Poly, groebner, solve, symbols, expand, Integer


def moments(support, N):
    """Return moment polynomials M_1,...,M_N in Q[c_0,...,c_(s-1)]."""
    s = len(support)
    cs = symbols(f'c0:{s}')
    out = []
    for n in range(1, N + 1):
        p = Integer(0)
        for picks in combinations_with_replacement(range(s), n):
            ks = [picks.count(i) for i in range(s)]
            coefficient = factorial(n) // prod(factorial(k) for k in ks)
            for axis in range(len(support[0])):
                coefficient *= factorial(sum(ks[j] * support[j][axis]
                                             for j in range(s)))
            p += coefficient * prod(cs[j] ** ks[j] for j in range(s))
        out.append(p)
    return cs, out


def test_window(support, N=None):
    s = len(support)
    if N is None:
        N = s
    if s < 2:
        return {'nonzero_first_coeff': True, 'proper_shorter_window': False}
    cs, ms = moments(support, N)
    # A monomial always has nonzero factorial moment, so M_1 has
    # nonzero rational coefficient of c1 and can be solved for c1.
    eliminated = solve(ms[0], cs[1])[0].subs(cs[0], 1)
    others = cs[2:]
    polys = [expand(m.subs(cs[0], 1).subs(cs[1], eliminated))
             for m in ms[1:]]
    if others:
        basis = groebner(polys, *others, order='grevlex', domain='QQ')
        unit = list(basis) == [Integer(1)]
        shorter = groebner(polys[:-1], *others,
                           order='grevlex', domain='QQ')
        shorter_proper = list(shorter) != [Integer(1)]
    else:
        unit = all(p != 0 for p in polys)
        shorter_proper = True
    return {'nonzero_first_coeff': unit,
            'proper_shorter_window': shorter_proper}


def verify_all_coefficient_strata(support):
    """Check all coefficient supports, including zero-coefficient boundary strata."""
    for k in range(1, len(support) + 1):
        for subset in combinations(support, k):
            # The first listed monomial has nonzero coefficient in this chart.
            if not test_window(subset, k)['nonzero_first_coeff']:
                return False, subset
    return True, None


def main():
    q = (1, 1, 1)
    binary_quartic = [(i, 4-i, 0) for i in range(5)]

    # The ten 4-term supports: a*xyz plus three binary-quartic monomials.
    for tail in combinations(binary_quartic, 3):
        result = test_window((q,) + tail, 4)
        assert result['nonzero_first_coeff']
        assert result['proper_shorter_window']
    print('10/10 four-term xyz + binary-quartic supports: N=4 (optimal).')
    assert all(verify_all_coefficient_strata((q,) + tail)[0] for tail in combinations(binary_quartic, 3))
    print('All their coefficient-boundary strata also verified.')

    # One 5-term mixed support (its first coefficient is a*xyz).
    tail = binary_quartic[:4]
    result = test_window((q,) + tuple(tail), 5)
    assert result['nonzero_first_coeff']
    assert result['proper_shorter_window']
    print('A five-term xyz + binary-quartic support: N=5 (optimal).')
    assert verify_all_coefficient_strata((q,) + tuple(tail))[0]

    # Verify complementary binary-quartic boundary supports.
    for tail in combinations(binary_quartic, 4):
        result = test_window(tail, 4)
        assert result['nonzero_first_coeff']
    print('5/5 four-term binary-quartic supports: N=4 works.')

    result = test_window(tuple(binary_quartic), 5)
    assert result['nonzero_first_coeff']
    assert result['proper_shorter_window']
    print('All homogeneous binary quartics: N=5 (optimal).')
    assert verify_all_coefficient_strata(tuple(binary_quartic))[0]
    print('All coefficient-boundary strata of binary quartics verified.')

    result = test_window((q, (2, 2, 0), (0, 0, 2)), 3)
    assert result['nonzero_first_coeff']
    assert result['proper_shorter_window']
    print('Weighted trinomial xyz, x^2y^2, z^2: N=3 (optimal).')

    print('All computations succeeded over the rational numbers.')


if __name__ == '__main__':
    main()
