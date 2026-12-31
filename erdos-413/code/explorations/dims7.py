# Views in 5, 6, 7, 8 dimensions: exact numbers of lattice points on the sphere of radius sqrt(s)
import numpy as np, math
N=3_000_001
def isp(x):
    if x<2: return False
    i=2
    while i*i<=x:
        if x%i==0: return False
        i+=1
    return True
chi=np.zeros(N,dtype=np.int64); chi[1::4]=1; chi[3::4]=-1
r4=np.zeros(N,dtype=np.int64); A=np.zeros(N,dtype=np.int64); B=np.zeros(N,dtype=np.int64)
for d in range(1,N):
    m=len(range(d,N,d))
    if d%4: r4[d::d]+=d
    A[d::d]+=d*d*chi[1:m+1]          # sum chi(n/d) d^2
    if d%2: B[d::d]+=chi[d]*d*d      # sum chi(d) d^2
r4*=8; r4[0]=1; r6=16*A-4*B; r6[0]=1
rng=np.random.default_rng(3); primes=[]; semis=[]
small=[q for q in range(101,2000) if isp(q)]
while len(primes)<400:
    s=int(rng.integers(10**6,3*10**6))|1
    if s%8==3 and isp(s) and isp(2*s+1): primes.append((s,))
while len(semis)<400:
    r=int(rng.choice(small)); u=int(rng.integers(10**6//r,3*10**6//r))|1
    if u>r and isp(u) and (r*u)%8==3 and isp(2*r*u+1): semis.append((r*u,r,u))
def v2(n):
    v=0
    while n%2==0: n//=2; v+=1
    return v
def conv(tab,s):
    R=math.isqrt(s); x=np.arange(1,R+1,dtype=np.int64)
    return int(tab[s])+2*int(tab[s-x*x].astype(object).sum())
for name,L in [("s prime",primes),("s = r*u",semis)]:
    v5=[];v7=[];n5=[];n7=[];e6=[];e8=[]
    for t in L:
        s=t[0]; a=conv(r4,s); b=conv(r6,s)
        v5.append(v2(a)); v7.append(v2(b)); n5.append(a/s**1.5); n7.append(b/s**2.5)
        fac=t[1:] if len(t)>1 else (s,)
        s3=1
        for p in fac: s3*=(1+p**3)
        e8.append((s3-s**3-1)/s**3)
        e6.append(int(r6[s])/s**2)
    print(name)
    print("  5D: power of 2 dividing the count:",dict(zip(*np.unique(v5,return_counts=True))),"| size/s^1.5 mean %.4f std %.4f"%(np.mean(n5),np.std(n5)))
    print("  6D: count/s^2 mean %.5f std %.5f"%(np.mean(e6),np.std(e6)))
    print("  7D: power of 2 dividing the count:",dict(zip(*np.unique(v7,return_counts=True))),"| size/s^2.5 mean %.4f std %.4f"%(np.mean(n7),np.std(n7)))
    print("  8D: (count/16 - (s^3+1))/s^3: mean %.2e max %.2e"%(np.mean(e8),np.max(e8)))
