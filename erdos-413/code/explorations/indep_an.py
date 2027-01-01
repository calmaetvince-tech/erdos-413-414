import numpy as np, itertools, math
a=np.fromfile('om.bin',dtype=np.uint8).reshape(-1,21)      # columns: shifts 2..22
# spot check of the sieve on the first rows
def om(x):
    c=0;d=2
    while d*d<=x:
        if x%d==0:
            c+=1
            while x%d==0:x//=d
        d+=1
    return c+(x>1)
def isp(x): return om(x)==1 and x>1
L=int((60060*10**7)**.5)+2   # the sieve drops the few n-1 <= L
m=0;r=0;bad=0
while r<300:
    m+=1;n=60060*m
    if n-1<=L: continue
    if isp(n-1):
        bad+= [om(n-k) for k in range(2,23)]!=a[r].tolist(); r+=1
print("spot check of 300 rows against direct factoring: mismatches =",bad)
def study(A,label):
    N=len(A); W=A[:,1:]                                   # shifts 3..22
    print(f"\n{label}: {N} integers, 20 shifts (3..22)")
    print("target p | sum of risks | simple interest 1-sum | compound prod(1-p) | ACTUAL none fail | pair ratio mean [min,max] | triple ratio")
    for target in (0.05,0.20):
        F=np.zeros(W.shape,bool)
        for j in range(20):
            col=W[:,j]; t=next(t for t in range(1,20) if (col>=t).mean()<=target); F[:,j]=col>=t
        p=F.mean(0); S=p.sum(); none=(~F.any(1)).mean()
        rat=[]
        for i,j in itertools.combinations(range(20),2):
            rat.append((F[:,i]&F[:,j]).mean()/(p[i]*p[j]))
        rat=np.array(rat)
        tri=[]
        rng=np.random.default_rng(0)
        for _ in range(300):
            i,j,k=rng.choice(20,3,replace=False); tri.append((F[:,i]&F[:,j]&F[:,k]).mean()/(p[i]*p[j]*p[k]))
        print(f"  {target:4.2f} | {S:5.3f} | {1-S:+6.3f} | {np.prod(1-p):.4f} | {none:.4f} | {rat.mean():.3f} [{rat.min():.2f},{rat.max():.2f}] | {np.mean(tri):.3f}")
study(a,"population: n = 60060m, n-1 prime")
study(a[a[:,0]<=3],"sub-population: also omega(n-2) <= 3")
