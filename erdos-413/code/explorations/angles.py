# Number of ways to write s as a sum of two squares (points on the circle of radius sqrt(s), up to symmetry)
import numpy as np, math
raw=np.fromfile('pop.bin',dtype=np.uint8).reshape(-1,5)
m=raw[:,:4].copy().view(np.uint32).ravel().astype(np.int64); om=raw[:,4]
rng=np.random.default_rng(11)
def reps(s):
    a=np.arange(1,math.isqrt(s//2)+1,dtype=np.int64); b2=s-a*a; b=np.sqrt(b2).astype(np.int64)
    return int(((b*b==b2)|((b+1)*(b+1)==b2)).sum())
for name,sel in [("s prime",om==1),("s = r*u",om==2)]:
    for cls in (1,3):
        S=rng.choice(m[sel&(m%4==cls)],3000,replace=False)
        c=np.bincount([reps(int(s)) for s in S],minlength=3)
        print(f"{name}, s = {cls} mod 4: representations 0/1/2 -> {c[0]}/{c[1]}/{c[2]}   mean {np.dot(c,range(len(c)))/3000:.3f}  mean square {np.dot(c,np.arange(len(c))**2)/3000:.3f}")
