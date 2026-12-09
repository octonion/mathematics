"""Check the equal-block obstructions at each Gaussian weight separately."""
from collections import defaultdict
from itertools import combinations


def verify(r,k):
    coefficients=defaultdict(lambda:[0]*5)
    for subset in combinations(range(2*r),k):
        S=set(subset)
        m=sum(j<r for j in S)
        t=k-2*m                         # positive scale times the centered sum
        row=coefficients[t*t]
        row[0]+=2*m-k                    # difference of block gradients
        row[1]+=t*(2*m-k)**2            # collective curvature
        row[2]+=t                       # tangent trace, up to constants
        row[3]+=t*((0 in S)-(1 in S))**2
        row[4]+=t*((r in S)-(r+1 in S))**2
    for grad,collective,trace,low,high in coefficients.values():
        assert (grad,collective,trace)==(0,0,0)
        assert low+high==0 and high>=0
    assert any(row[4]>0 for row in coefficients.values())


if __name__=="__main__":
    cases=0
    for r in range(2,9):
        for k in range(1,r):
            verify(r,k)
            cases+=1
    print(f"{cases} equal-block families passed all exact cancellation and splitting tests.")
