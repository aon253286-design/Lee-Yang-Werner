from itertools import product
from cmath import exp,cosh,sinh
from math import acos
def test(a,b,d,t):
    def T(i,j,k):
        return exp(1j*t*(i+j)/2)*sum(exp(1j*t*(l+r))*(2*cosh(l*b+r*d+i*a+1j*t))**(4-k)*(2*cosh(l*b+r*d+j*a+1j*t))**k for l,r in product([-1,1],repeat=2))
    def det(k):
        return T(1,1,k)*T(-1,-1,k)-T(1,-1,k)*T(-1,1,k)
    H,K=b+d,abs(b-d)
    p=cosh(2*a)
    z=exp(2j*t)*2*(p+cosh(2*H+2j*t))
    w=2*(p+cosh(2*K+2j*t))
    rhs=(4*sinh(2*a))**2*(sinh(2*H)**2*abs(z)**2+sinh(2*K)**2*abs(w)**2+2*sinh(H-K)**2*(z*w).real+2*sinh(H+K)**2*(z*w.conjugate()).real)
    assert rhs.real>0
    err=abs(det(2)-det(1)-rhs)/max(abs(rhs),1)
    assert err<1e-8
    return err
E=[test(a,b,d,f*acos(-exp(-2*a).real)/2) for a,b,d,f in product([.1,.4,.9],[.1,.5,.8],[.1,.3,.5],[0,.25,.7,1])]
print(len(E),'transfer matrix tests, max scaled error',max(E))
def energy(C):
    return sum(z.conjugate()*v*elem(x,y,u,w) for (x,y),z in C.items() for (u,w),v in C.items()).real
def elem(x,y,u,w):
    from math import prod
    return prod((a==c and b==d)-.5*(a==b and c==d) for a,b,c,d in zip(x,y,u,w))
S=[(a,b,(a+b)%3,(a-b)%3) for a,b in product(range(3),repeat=2)]
z=exp(2j*acos(-1)/3)
C={(x,y):(1+z**(x[0]-y[0]))/(9*2**.5) for x,y in product(S,repeat=2)}
for c,e in [(C,7/24),({(x,x):3**(-.5) for x in S[:3]},-1/16),({('0000','1100'):2**(-.5),('0011','1111'):-2**(-.5)},0)]:
    print(energy(c),e)
    assert abs(energy(c)-e)<1e-12
