"""Independent checks of the nested recurrences and finite Narayana blocks."""
from math import isqrt


def below_root(k, n):
    return k**3+k*n*n < n**3


if __name__=='__main__':
    size=200_000
    H=[0]
    G=[0]
    male=[0]
    female=[1]
    word='3'
    while len(word)<size:
        word=''.join({'3':'31','1':'2','2':'3'}[c] for c in word)
    fib=[0,1]
    while fib[-1]<=size+1:
        fib.append(fib[-1]+fib[-2])
    even=set(fib[2::2])
    odd=set(fib[3::2])
    ones=corrections=0
    for n in range(1,size+1):
        H.append(n-H[H[H[n-1]]])
        G.append(n-G[G[n-1]])
        male.append(n-female[male[n-1]])
        female.append(n-male[female[n-1]])
        ones+=word[n-1]=='1'
        assert H[n]==n-ones
        assert G[n]==(isqrt(5*(n+1)**2)-(n+1))//2
        assert female[n]==G[n]+(n+1 in even)
        assert male[n]==G[n]-(n+1 in odd)
        assert below_root(H[n]-1,n) and not below_root(H[n]+1,n)
        corrections+=not below_root(H[n],n)
    A=[1,2,3]
    B=[1,1,1]
    for _ in range(12):
        A.append(A[-1]+A[-3])
        B.append(B[-1]+B[-3])
    tested=0
    for m in range(3,len(A)):
        counts=[0]*m
        for n in range(A[m]):
            remainder=n
            for j in range(m-1,-1,-1):
                if remainder>=A[j]:
                    remainder-=A[j]
                    counts[j]+=1
            assert remainder==0
        for j in range(m-2):
            assert counts[j]==B[j]*A[m-j-3]
            tested+=1
    print(f'{size} recurrence/word comparisons, {tested} exact finite digit counts, observed correction frequency {corrections/size:.8f}')
