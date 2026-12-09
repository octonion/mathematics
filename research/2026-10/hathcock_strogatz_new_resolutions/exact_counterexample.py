import sympy as s
from check_star import star_system

def exact_values(A,b,weights):
    inv=A.inv();h=inv*b;P=(weights.T*h)[0];u=h;raw=[]
    for k in range(1,4):
        u=k*inv*u;raw.append(s.factor((weights.T*u)[0]/P))
    mean=raw[0]; v=s.factor(raw[1]-mean**2);k3=s.factor(raw[2]-3*mean*raw[1]+2*mean**3)
    vd=s.factor(v-mean);kd=s.factor(k3-3*v+mean)
    return {'fixation_probability':s.factor(P),'mean':mean,'variance_ct':v,'third_cumulant_ct':k3,'skew_squared_ct':s.factor(k3**2/v**3),'variance_steps':vd,'third_cumulant_steps':kd,'skew_squared_steps':s.factor(kd**2/vd**3)}
A,b,idx=star_system(4,2,True);w=s.zeros(len(idx),1);w[idx[(1,0)]]=s.Rational(4,5);w[idx[(0,1)]]=s.Rational(1,5)
star=exact_values(A,b,w)
N=5;r=s.Rational(2);A=s.zeros(N-1);b=s.zeros(N-1,1)
for i in range(1,N):
    di=s.Rational(i*(N-i),(N-1)*(N+(r-1)*i));bi=r*di
    A[i-1,i-1]=di+bi
    if i>1:A[i-1,i-2]=-di
    if i<N-1:A[i-1,i]=-bi
    else:b[i-1]=bi
w=s.zeros(N-1,1);w[0]=1
complete=exact_values(A,b,w)
print('STAR',star); print('COMPLETE',complete)
assert star['fixation_probability']>complete['fixation_probability']
assert s.Rational(159,100)**2<star['skew_squared_steps']<s.Rational(160,100)**2
assert s.Rational(172,100)**2<complete['skew_squared_steps']<s.Rational(173,100)**2
assert star['third_cumulant_steps']>0 and complete['third_cumulant_steps']>0
print('Exact discrete-time counterexample inequalities PASS.')
