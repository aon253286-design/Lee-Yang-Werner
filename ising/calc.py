from generate import S
import numpy as np
from math import comb
import sympy as s
from multiprocessing import Pool
import json
u,y=s.symbols('u y')
def poly(w):
    d=3 if w else 1
    n=7*d
    A=[[0]*4,[0,*w[:3]],[0,*w[3:]]] if w else [[0]*4]*3
    edges=[(i*d+k,(3+j)*d+S[A[i][j]][k]) for i in range(3) for j in range(4) for k in range(d)]
    l=np.arange(1<<(3*d),dtype=np.int32)[:,None]
    r=np.arange(1<<(4*d),dtype=np.int32)[None,:]
    cut=np.zeros((l.size,r.size),dtype=np.int8)
    for a,b in edges:cut+=((l>>a)^(r>>(b-3*d)))&1
    m=sum((l>>i)&1 for i in range(3*d))+sum((r>>i)&1 for i in range(4*d))
    E=len(edges)
    hist=np.bincount((m*(E+1)+cut).ravel(),minlength=(n+1)*(E+1)).reshape(n+1,E+1)
    def K(N,k,j):
        return sum((-1)**i*comb(k,i)*comb(N-k,j-i) for i in range(j+1))
    B=np.array([[K(E,k,j) for j in range(E+1)] for k in range(E+1)],dtype=object)
    C=np.array([[K(n,k,2*j)*(-1)**j for k in range(n+1)] for j in range(n//2+1)],dtype=object)
    M=C@(hist@B)
    assert (M%2**n==0).all()
    return (M//2**n).tolist()
def P(m):
    return s.Poly.from_dict({(i,j-i):v for i,row in enumerate(m) for j,v in enumerate(row) if v},y,u,domain=s.ZZ)
def one(w):return w,poly(list(map(int,w)))
if __name__=='__main__':
    with Pool(5) as p:
        data=dict(p.map(one,[l.split()[0] for l in open('orbits.txt')]))
    json.dump(data,open('polys.json','w'))
