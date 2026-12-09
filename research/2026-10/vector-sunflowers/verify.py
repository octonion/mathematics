"""Check graphical interpolation over a prime field and reproduce the entropy table."""
from itertools import combinations, product
from math import expm1, log


def relative_entropy(p, q):
    if p==1: return -log(q)
    return p*log(p/q)+(1-p)*log((1-p)/(1-q))


def saving(k, D):
    qs=[i/D for i in range(1,k)]
    def budget(target):
        total=0
        for q in qs:
            lo,hi=q,1.
            for _ in range(50):
                mid=(lo+hi)/2
                if relative_entropy(mid,q)<target: lo=mid
                else: hi=mid
            total+=(lo+hi)/2
        return total
    lo,hi=0.,-log(max(qs))
    for _ in range(50):
        mid=(lo+hi)/2
        if budget(mid)<1: lo=mid
        else: hi=mid
    return -expm1(-(lo+hi)/(2*(D-1)))


def graphical_checks():
    count=0
    for m in range(1,5):
        edges=list(combinations(range(1,m+1),2))
        for mask in range(1<<len(edges)):
            graph=[e for j,e in enumerate(edges) if mask>>j&1]
            for a in product(range(4),repeat=m+1):
                residual=1
                slices=0
                for h in range(1,m+1):
                    polynomial=1
                    if residual:
                        for j,k in graph:
                            if k==h:
                                polynomial=polynomial*(a[h]-a[j])*pow(a[0]-a[j],-1,5)%5
                    delta=int(a[h]==a[0])
                    future=all(v==a[0] for v in a[h+1:])
                    slices=(slices+residual*polynomial*future)%5
                    residual=residual*(delta-polynomial)%5
                diagonal=all(v==a[0] for v in a[1:])
                allowed=all(v!=a[0] for v in a[1:]) and all(a[i]!=a[j] for i,j in graph)
                assert slices==(diagonal-residual)%5
                assert bool(slices)==(diagonal or allowed)
                count+=1
    return count


if __name__=='__main__':
    print(f'{graphical_checks()} graph/tuple detector checks')
    for k,D,reference in [(3,11,.03802),(4,25,.01123),(5,44,.004809),(6,67,.002499),(8,128,.000931)]:
        value=saving(k,D)
        assert abs(value-reference)<.0000051
        print(f'k={k}, D={D}, set saving={value:.8f}')
