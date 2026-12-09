import sympy as s
from functools import lru_cache
from math import factorial
X,t=s.symbols('X t')
@lru_cache(None)
def D(k):
    return s.Poly(s.prod(t+j*j for j in range(1,k+1)),t,domain=s.QQ)
@lru_cache(None)
def moment(e): return s.Rational((2*e+1)*(-1)**e*s.euler(2*e),2**(2*e+1))
@lru_cache(None)
def tail(j): return sum((s.Rational((-1)**k,(2*k+1)**2) for k in range(j)),s.S.Zero)
def matrix(K,N=0,r=1):
    h=K-N; den=D(K).exquo(D(N)); W=D(N)**(2*r-1)
    nodes=list(range(N+1,K+1))
    residues=[W.eval(-j*j)/den.diff().eval(-j*j) for j in nodes]
    vals=[]; num=W
    for k in range(2*h-1):
        Q,_=num.div(den)
        c=sum((a*moment(e[0]) for e,a in Q.terms()),s.S.Zero)
        a=s.S.Zero
        for j,z in zip(nodes,residues):
            v=4*(-1)**j*z*(-j*j)**k
            a+=v;c-=v*tail(j)
        vals.append((c,a))
        num=num*s.Poly(t,t)
    A=s.Matrix(h,h,lambda i,j: vals[i+j][0])
    B=s.Matrix(h,h,lambda i,j: vals[i+j][1])
    return A,B

def primitive(K,N=0,r=1):
    A,B=matrix(K,N,r)
    # Rational matrix pencil: use constant leading invertible coefficient.
    P=s.Poly(((-B).inv()*A).charpoly(X).as_expr(),X)
    # det H(X) sign (-1)^h
    P=P*((-1)**(K-N))
    return P.clear_denoms()[1].primitive()[1]

if __name__=='__main__':
    import sys,time
    maxK=int(sys.argv[1]) if len(sys.argv)>1 else 10
    for K in range(1,maxK+1):
        tick=time.time(); P=primitive(K)
        print(K, s.factor(P.as_expr()),'seconds',round(time.time()-tick,3),flush=True)
