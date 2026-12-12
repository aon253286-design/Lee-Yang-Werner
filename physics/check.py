"""Python 3 + NumPy. All operators omit the positive Werner normalization."""
import numpy as np
from itertools import product
rng=np.random.default_rng(20261212)
def rand(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)
def ket(x):
    return np.outer(x,x.conj())
def certificate(s):
    r=len(s)
    D=np.diag(s).flatten()
    W=np.eye(r*r)-ket(D)/2
    C=np.zeros_like(W,dtype=complex)
    for i in range(r):
        C[i*r+i,i*r+i]+=1-s@s/2
        for j in range(i+1,r):
            a=np.array([i,j])
            for z in [1,1j,-1,-1j]:
                x=np.zeros(r,complex); y=x.copy()
                x[a]=[np.sqrt(s[j]),z*np.sqrt(s[i])]
                y[a]=[np.sqrt(s[j]),-z.conjugate()*np.sqrt(s[i])]
                C+=ket(np.kron(x,y))/8
            for k in (i*r+j,j*r+i):
                C[k,k]+=1-s[i]*s[j]/2
    return np.max(abs(C-W)),np.linalg.eigvalsh(W)[0]
for s in [np.array([1.,.8,.6]),np.array([1.,.7,.6]),np.ones(3)]:
    err,lo=certificate(s)
    assert err<1e-12
    print('s',s,'min',round(lo,9),'identity error %.2e'%err,'PSD certificate',s@s<=2)
# Four pairs, Alice and Bob each have 3^4 dimensions after compression.
# Use interleaved indices for direct action, separate indices for partial traces.
n=4
def run(t):
    S=np.array([[1.,.8,t]]+[[1.,1.,1.]]*3)
    lowest=1e9; error=0
    for _ in range(100):
        M=rand((81,2))@rand((2,81))
        M/=np.linalg.norm(M)
        X=M.reshape((3,)*8)
        v=X.transpose(0,4,1,5,2,6,3,7).reshape((9,)*4)
        y=v
        for s in S:
            y=np.tensordot(y,np.eye(9)-ket(np.diag(s).flatten())/2,axes=(0,0))
        val=np.vdot(v,y).real
        q=0.
        for bits in product((0,1),repeat=n):
            Y=X
            k=n
            for i in reversed(range(n)):
                if bits[i]:
                    Y=np.tensordot(Y,np.diag(S[i]),axes=((i,i+k),(0,1)))
                    k-=1
            q+=(-.5)**sum(bits)*np.vdot(Y,Y).real
        lowest=min(lowest,val)
        error=max(error,abs(q-val))
    print('t',t,'100 samples min %.9f max discrepancy %.3g'%(lowest,error))
    assert error<1e-11
for t in (.6,.65): run(t)
