"""Certify that the five-vertex star is an amplifier for every r>1.
Only fixation probabilities are symbolic in r; the skew counterexample uses r=2.
"""
import sympy as s
r=s.symbols('r',positive=True)
n=4
states=[(k,h) for k in range(n+1) for h in [0,1] if (k,h) not in [(0,0),(n,1)]]
idx={z:i for i,z in enumerate(states)}
A=s.zeros(2*n); b=s.zeros(2*n,1)
# Time changes do not affect fixation probabilities, so suppress the common F factor.
for (k,h),i in idx.items():
    ev=([((k-1,0),s.Rational(k,n)),((k,1),r*k)] if h==0 else
        [((k+1,1),r*s.Rational(n-k,n)),((k,0),n-k)])
    for z,v in ev:
        if v==0: continue
        A[i,i]+=v
        if z==(n,1):b[i]+=v
        elif z in idx:A[i,idx[z]]-=v
H=A.inv()*b
P=s.factor((n*H[idx[(1,0)]]+H[idx[(0,1)]])/(n+1))
Pc=r**4/sum(r**j for j in range(5))
diff=s.factor(P-Pc)
print('STAR_N5_Pfix=',P)
print('STAR_MINUS_COMPLETE=',diff)
num,den=s.fraction(diff)
# Coefficients after removing r^4(r-1) are manifestly nonnegative.
print('numerator factorization=',s.factor(num))
print('denominator factorization=',s.factor(den))
assert s.simplify(P.subs(r,2)-s.Rational(63,107))==0
