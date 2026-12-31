import numpy as np
raw=np.fromfile('pop.bin',dtype=np.uint8).reshape(-1,5)
m=raw[:,:4].copy().view(np.uint32).ravel().astype(np.int64); om=raw[:,4]
rng=np.random.default_rng(9); S=rng.choice(m[om==2],60000,replace=False)
bases=[q for q in range(2,230) if all(q%d for d in range(2,int(q**.5)+1))][:50]
edges=[100,200,400,800,1600,3200,6400,12800,10**9]; K=[1,6,50]
tot=np.zeros(len(edges)-1); hit=np.zeros((len(edges)-1,3))
for x in S:
    x=int(x); p=2*x+1; r=101
    while x%r: r+=2
    b=next(i for i in range(len(edges)-1) if r<edges[i+1]); tot[b]+=1
    e=(p-1)//r; first=None
    for j,a in enumerate(bases):
        if pow(a,e,p)==1: first=j; break
    for t,k in enumerate(K):
        hit[b,t]+= first is not None and first<k
print("smaller factor r | decoys | caught with 1 base | 6 bases | 50 bases   (prediction 1-(1-1/r)^k)")
for i in range(len(tot)):
    print(f"{edges[i]:>6}-{edges[i+1]:<10} {int(tot[i]):6d}  "+"  ".join(f"{100*hit[i,t]/tot[i]:6.2f}%" for t in range(3)))
