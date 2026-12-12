"""Second check: bound root counts by Descartes, without real-root isolation."""
from verify import A,P,F,json,s,u,y,lower
from math import comb
def bound(C):
    # Bernstein subdivision at midpoint.
    signs=[x>0 for x in C if x]
    V=sum(a!=b for a,b in zip(signs,signs[1:]))
    if V<2:return V
    # Bernstein coefficients scaled by a common positive integer
    L,R=[],[]
    while C:
        scale=1<<(len(C)-1)
        L.append(C[0]*scale)
        R.append(C[-1]*scale)
        C=[a+b for a,b in zip(C,C[1:])]
    return int(L[-1]==0)+bound(L)+bound(R[::-1])
def audit(item):
    w,M=item
    row=cert[w]
    B=P(M)
    D=B.exquo(A) if row['shared'] else B
    R=A.resultant(D)
    assert not R.is_zero
    R=R.sqf_part()
    while R.eval(1)==0:R=R.exquo(s.Poly(u-1,u))
    n=R.degree()
    c=list(map(int,R.all_coeffs()[::-1]))
    # (1+x)^n R(x/(1+x))
    C=[sum(c[i]*comb(n-i,j-i) for i in range(j+1)) for j in range(n+1)]
    from math import factorial
    count=bound([v*factorial(i)*factorial(n-i) for i,v in enumerate(C)])
    assert count==len(row['tests'])-1
    end=0
    for j,(aa,bb,tt) in enumerate(row['tests']):
        a,b,t=map(F,(aa,bb,tt))
        if j:
            assert end<a<=b<1 and R.eval(s.Rational(a)) * R.eval(s.Rational(b))<=0
            end=b
        else:assert a==b==F(1,2)
        for poly,order,sign in [(A,k,(-1)**k) for k in range(4)]+[(B,0,-1)]:
            # Expand each monomial separately for a conservative rational bound
            assert sum(sign*int(v)*comb(i,order)*t**(i-order)*(a if sign*v>0 else b)**k for (i,k),v in poly.terms() if i>=order)>0
    return count
cert=json.load(open('certificate.json'))
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(5) as pool:print('Descartes audit:',sum(pool.map(audit,json.load(open('polys.json')).items(),chunksize=1)))
