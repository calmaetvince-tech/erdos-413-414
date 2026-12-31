# Views in 2, 3 and 4 dimensions: lattice points on circle / sphere / 3-sphere of radius sqrt(s)
import numpy as np, math
def isp(x):
    if x<2: return False
    i=2
    while i*i<=x:
        if x%i==0: return False
        i+=1
    return True
rng=np.random.default_rng(3)
primes=[];semis=[]
small=[q for q in range(101,2000) if isp(q)]
while len(primes)<400:
    s=int(rng.integers(10**6,3*10**6))|1
    if s%8==3 and isp(s) and isp(2*s+1): primes.append(s)
while len(semis)<400:
    r=int(rng.choice(small)); u=int(rng.integers(10**6//r,3*10**6//r))|1
    if u>r and isp(u) and (r*u)%8==3 and isp(2*r*u+1): semis.append((r*u,r,u))
def sphere(s):                       # positive solutions of x^2+y^2+z^2=s (all odd when s=3 mod 8); r_3 = 8*count = 24 h(-s)
    R=math.isqrt(s); x=np.arange(1,R+1,2,dtype=np.int64); X2=x*x
    T=s-X2[:,None]-X2[None,:]; T=T[T>0]; z=np.sqrt(T).astype(np.int64)
    return int(((z*z==T)|((z+1)*(z+1)==T)).sum())
def sigma(s,fac): 
    out=1
    for p in fac: out*=(1+p)
    return out
for name,L in [("s prime",[(s,) for s in primes]),("s = r*u",semis)]:
    h=[]; ex=[]
    for t in L:
        s=t[0]; c=sphere(s); assert c%3==0; h.append(c//3)
        fac=t[1:] if len(t)>1 else (s,)
        ex.append((sigma(s,fac)-s-1)/s)          # 4D: r_4(s)/8 = sigma(s); excess over s+1
    h=np.array(h); S=np.array([t[0] for t in L])
    print(f"{name}: N={len(L)}")
    print(f"   3D sphere: points/24 = class number h; odd in {int((h%2==1).sum())}, even in {int((h%2==0).sum())};  mean h/sqrt(s) = {np.mean(h/np.sqrt(S)):.4f}  (std {np.std(h/np.sqrt(S)):.3f})")
    print(f"   4D sphere: (points/8 - (s+1))/s: mean {np.mean(ex):.5f}, max {np.max(ex):.5f}, zero in {int((np.array(ex)==0).sum())}")
