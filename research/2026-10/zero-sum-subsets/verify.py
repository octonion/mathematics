"""Enumerate bounded partitions of the given total and compute subset sums."""
from math import gcd


def candidates(n, left, count, minimum=1):
    if count==0:
        if left==0:
            yield ()
        return
    lower=max(minimum,left-(n-1)*(count-1))
    for v in range(lower,min(n-1,left//count)+1):
        for more in candidates(n,left-v,count-1,v):
            yield (v,)+more


if __name__=='__main__':
    checked=exceptions=0
    for n in range(2,13):
        for j in (2,3):
            for values in candidates(n,j*n,n):
                sums=1
                for v in values:
                    sums |= sums<<v
                exception=values==(j,)*n and gcd(j,n)==1
                assert bool(sums & (1<<n)) == (not exception)
                checked+=1
                exceptions+=exception
    print(f'{checked} multisets; {exceptions} exceptions')
