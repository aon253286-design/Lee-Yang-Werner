from verify import *


data=json.load(open('polys.json'))
Q=P(data['000003']).exquo(A)
def calc_ext(w):
    B=P(data[w])
    R=Q.resultant(B)
    assert not R.is_zero
    n=R.degree()
    c=list(map(int,R.all_coeffs()[::-1]))
    C=[sum(c[i]*comb(n-i,j-i) for i in range(j+1)) for j in range(n+1)]
    sg=[x>0 for x in C if x]
    v=sum(a!=b for a,b in zip(sg,sg[1:]))
    assert v==0 and sg and n==350
    assert B.eval(y,s.Rational(63,10000)).eval(s.S.Half)<0
    return w,[n,v,len(sg),1 if sg[0] else -1]
if __name__=='__main__':
    assert list(data)==[line.split()[0] for line in open('orbits.txt')]
    assert len(data)==112 and list(data)[0]=='000003'
    for T in [A,Q]:
        for j in range(T.degree()+1):
            assert (-1)**j*T.diff((y,j)).eval(y,s.Rational(63,10000)).eval(s.S.Half)>0
    with Pool(5) as p: result=dict(p.map(calc_ext,list(data)[1:],chunksize=1))
    print(len(result),'strict comparisons, all resultants degree 350, zero sign changes')
    json.dump(result,open('extreme.json','w'),indent=1)
