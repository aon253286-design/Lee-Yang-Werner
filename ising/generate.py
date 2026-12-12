from itertools import permutations,product
from collections import Counter
S=list(permutations(range(3)))
mul=[[S.index(tuple(a[i] for i in b)) for b in S] for a in S]
inv=[r.index(0) for r in mul]
def change(w,r,c,g):
    A=[[0]*4,[0,*w[:3]],[0,*w[3:]]]
    def p(i,j):return A[r[i]][c[j]]
    def b(i,j):return mul[inv[p(0,j)]][p(i,j)]
    return tuple(mul[mul[g][b(i,j)]][inv[mul[g][b(i,0)]]] for i in [1,2] for j in [1,2,3])
def connected(w):
    return all(any(S[g][i]!=i for g in w) for i in range(3))
if __name__=='__main__':
    seen=set()
    with open('orbits.txt','w') as f:
        for w in product(range(6),repeat=6):
            if w in seen or not connected(w):continue
            O={change(w,r,c,g) for r in S for c in permutations(range(4)) for g in range(6)}
            assert w==min(O) and seen.isdisjoint(O) and all(map(connected,O))
            seen.update(O)
            print(''.join(map(str,w)),len(O),file=f)
    assert len(seen)==6**6-1-3*(2**6-1)
    print(len(seen),len(open('orbits.txt').readlines()))
