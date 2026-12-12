from calc import *
from fractions import Fraction as F
A=P(poly([]))
def lower(D,a,b):
    return sum(F(v)*(a if v>0 else b)**k for (k,),v in D.terms())
def first(T,c):
    z=np.polynomial.polynomial.polyroots([sum(float(v)*float(c)**k for (i,k),v in T.terms() if i==j) for j in range(T.degree()+1)])
    return min(x.real for x in z if abs(x.imag)<1e-6 and x.real>0)
def witness(B,a,b):
    c=(a+b)/2
    t=F(round((first(A,c)+first(B,c))*5*10**11),10**12)
    assert t>0
    z=s.Rational(t.numerator,t.denominator)
    D=A
    for i in range(4):
        assert lower(D.eval(y,z)*(-1)**i,a,b)>0
        D=D.diff(y)
    assert lower(-B.eval(y,z),a,b)>0,(a,b,t)
    return str(t)
def check(item):
    w,M=item
    B=P(M)
    R=A.resultant(B)
    shared=R.is_zero
    if shared:
        R=A.resultant(B.exquo(A))
    assert not R.is_zero
    I=[(F(1,2),F(1,2))]
    for (a,b),m in R.intervals(inf=0,sup=1,eps=s.Rational(1,10**14)):
        if a==b and a in (0,1):continue
        assert 0<a<=b<1
        I.append((F(a),F(b)))
    return w,dict(shared=bool(shared),degree=int(R.degree()),tests=[[str(a),str(b),witness(B,a,b)] for a,b in I])
if __name__=='__main__':
    data=json.load(open('polys.json'))
    assert list(data)==[l.split()[0] for l in open('orbits.txt')]
    with Pool(5) as p:out=dict(p.map(check,data.items(),chunksize=1))
    print(len(out),sum(len(v['tests'])-1 for v in out.values()),sum(len(v['tests'])>1 for v in out.values()))
    json.dump(out,open('certificate.json','w'),indent=1)
