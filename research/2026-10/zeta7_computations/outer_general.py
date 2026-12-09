from fractions import Fraction as F
from math import floor
from inner_general import ell

def outerR(y,s,m,a):
    lam=1-a;r=F(s-1,2)
    scalar=-2*lam*floor(1/y)+2*m*lam*floor(a/y)+sum(max(0,2*lam-j*y) for j in range(1,floor(2*lam/y)+1))
    if y>1:return scalar
    x=1/y
    cuts={F(0),F(1,2),min(F(1,2),a/y)}
    t=x-floor(x);cuts.add(min(t,1-t));cuts=sorted(cuts)
    g=F(0)
    for lo,hi in zip(cuts,cuts[1:]):
        z=(lo+hi)/2;l=ell(x,z);delta=int(z<a/y)
        c=sum(min(0,2*i+m*delta-l-(s-1)) for i in range(l-2))
        g+=(hi-lo)*c
    rnk=min(lam,max(0,1+(m-2)*a-r*y))
    return scalar-y*g+rnk

def integrate_outer(s,m,a):
    lam=1-a;r=F(s-1,2);lo=F(1,3);hi=2*lam
    cuts={lo,hi,F(1),F(1,2)}
    for num in (F(2),1+a,1-a,2*lam):
        for k in range(1,30):
            y=num/k
            if lo<y<hi:cuts.add(y)
    for num in (1+(m-2)*a,(m-1)*a):
        y=num/r
        if lo<y<hi:cuts.add(y)
    cuts=sorted(cuts);I=F(0)
    for l,h in zip(cuts,cuts[1:]):
        y1=(2*l+h)/3;y2=(l+2*h)/3
        r1=outerR(y1,s,m,a);r2=outerR(y2,s,m,a)
        B=(r2-r1)/(y2-y1);A=r1-B*y1
        assert outerR((l+h)/2,s,m,a)==A+B*(l+h)/2,(s,m,a,l,h)
        I+=A*(h-l)+B*(h*h-l*l)/2
    return I
if __name__=='__main__':
    from inner_general import integrate
    for s,m in [(5,6),(7,8),(7,6),(7,4)]:
        a=F(3,40);I=integrate_outer(s,m,a);inner,_=integrate(s,m,a,hi=F(1000))
        print(s,m,I,float(I),'A1000',float(I+inner+F(s+1)*(1-a)/1000))
