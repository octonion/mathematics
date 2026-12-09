from fractions import Fraction as F
from math import floor

def ell(x,z):return floor(x-z)+floor(x+z)+1

def innerR(x,s,m,a):
    lam=1-a;u=F(m,2);H=lam+u*a
    T=floor(2*H*x);rem=H*x-F(T,2);q=floor(2*x);np=x-F(q,2)
    cuts={F(0),F(1,2)}
    for y in (x,a*x):
        t=y-floor(y)
        cuts.add(min(t,1-t))
    cuts=sorted(cuts)
    G=F(0)
    for lo,hi in zip(cuts,cuts[1:]):
        z=(lo+hi)/2;b=u*ell(a*x,z);l=ell(x,z)
        G+=(hi-lo)*(T-b)*(T+b-l-s)
    G+=rem*(2*T-q-s)+max(0,rem-np)
    t=floor(2*lam*x);J=t*lam*x-F(t*(t+1),4)
    Ns=2*lam*x*floor(x)-2*m*lam*x*floor(a*x)-2*J
    return -G-Ns

def integrate(s,m,a,lo=F(3),hi=F(20)):
    lam=1-a;H=lam+F(m,2)*a
    cuts={lo,hi}
    for c in (F(2),2*a,2*H,2*lam,1+a,1-a,2*(H-1)):
        if not c: continue
        for k in range(floor(lo*c),floor(hi*c)+2):
            x=F(k,c)
            if lo<x<hi:cuts.add(x)
    cuts=sorted(cuts);I=F(0)
    for l,h in zip(cuts,cuts[1:]):
        x1=(2*l+h)/3;x2=(l+2*h)/3
        r1=innerR(x1,s,m,a);r2=innerR(x2,s,m,a)
        B=(r2-r1)/(x2-x1);A=r1-B*x1
        assert innerR((l+h)/2,s,m,a)==A+B*(l+h)/2,(s,m,a,l,h)
        I+=A*(1/l**2-1/h**2)/2+B*(1/l-1/h)
    return I,len(cuts)
if __name__=='__main__':
    for s,m in [(5,6),(7,8),(7,6),(7,4)]:
        for M in [20,200,1000]:
            I,n=integrate(s,m,F(3,40),hi=F(M))
            print(s,m,M,float(I),n, str(I) if M==20 else '',flush=True)
