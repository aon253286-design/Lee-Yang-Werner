from verify import *
from math import atan,sqrt
data={w:P(M) for w,M in json.load(open('polys.json')).items()}
print('u,base_t,min_ratio,min_word,max_ratio,max_word')
for c in [.01,.1,.3,.5,.7,.9,.99]:
    t=lambda T:atan(sqrt(first(T,c)/c))
    base=t(A)
    pairs=[(t(T)/base,w) for w,T in data.items()]
    print(c,base,*min(pairs),*max(pairs),sep=',')
