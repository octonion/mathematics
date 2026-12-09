"""Compute all subpermanent sums by enumerating partial matchings."""
from fractions import Fraction
from sympy import Poly, Rational, symbols


def matching_sums(matrix):
    n=len(matrix)
    counts={0:1}
    for row in matrix:
        updated=counts.copy()
        for mask,value in counts.items():
            for j,x in enumerate(row):
                if x!=0 and not mask & (1<<j):
                    used=mask | (1<<j)
                    updated[used]=updated.get(used,0)+value*x
        counts=updated
    return [sum(v for m,v in counts.items() if m.bit_count()==k) for k in range(n+1)]


if __name__=="__main__":
    rows=["102000000","210000000","001001001","010100100","000020100",
          "000002010","010100100","000100020","000010002"]
    b=[[int(x) for x in row] for row in rows]
    assert all(sum(row)==3 for row in b) and all(sum(col)==3 for col in zip(*b))
    sigma=matching_sums(b)
    assert sigma[9]==96 and sigma[8]==2640
    derivative=9*Fraction(sigma[9],3**9)-Fraction(sigma[8],9*3**8)
    assert derivative==Fraction(-16,19683)
    t=symbols('a:d')
    matrix=[[Rational(1,3) for _ in range(3)] for _ in range(3)]
    for index,x in enumerate(t):
        i,j=divmod(index,2)
        matrix[i][j]+=x
        matrix[2][2]+=x
        matrix[i][2]-=x
        matrix[2][j]-=x
    for value in matching_sums(matrix):
        assert all(c>=0 for c in Poly(value,*t).coeffs())
    print("Permanent 96, minor sum 2640, derivative -16/19683 and anchored polynomials verified.")
