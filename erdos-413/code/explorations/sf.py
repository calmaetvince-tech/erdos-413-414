import numpy as np, sys
from fractions import Fraction
rng=np.random.default_rng(12345)
b=np.loadtxt('barriers_all.txt',dtype=np.int64)
big=b[b>10**8]
print("classes mod 6 above 1e8:",np.unique(big%6,return_counts=True))
r6=int(big[0]%6)
M=1<<26
n0=400_000_002 - (400_000_002-r6)%6   # start aligned to class
lo=n0; hi=n0+6*M
sel=b[(b>=lo)&(b<hi)]
m=(sel-lo)//6
N=len(m); print("window",lo,hi,"points",N,"mean gap",(hi-lo)/N)
w=np.hanning(M)

def spectrum(m):
    x=np.zeros(M); x[m]=w[m]
    F=np.fft.rfft(x); S=(F.real**2+F.imag**2)/np.sum(w[m]**2)
    return S
S=spectrum(m)

# mask around rationals a/q, q<=1000
mask=np.zeros(M//2+1,bool)
for q in range(1,1001):
    a=np.arange(0,q//2+1)
    pos=np.rint(a*M/q).astype(np.int64)
    for d in range(-6,7):
        p=pos+d; p=p[(p>=0)&(p<=M//2)]; mask[p]=True
print("masked fraction",mask.mean())

def report(S,name):
    bg=S[~mask]
    print(f"[{name}] background mean {bg.mean():.4f} median {np.median(bg):.4f} (exp: {np.log(2)*bg.mean():.4f}) var {bg.var():.4f} P(S>5) {np.mean(bg>5):.5f} (exp {np.exp(-5/bg.mean()):.5f})")
    for a,bn in [(8,100),(100,1000),(1000,10000),(10000,60000)]:
        seg=S[a:bn]; print(f"   low-k band j {a}-{bn} (wavelength {6*M/bn:.0f}-{6*M/a:.0f}): mean S {seg.mean():.4f} +- {seg.std()/np.sqrt(len(seg)):.4f}")
report(S,"barriers")

# peaks
def peak(S,a,q):
    j=int(round(a*M/q)); return S[max(j-2,0):j+3].max()
print("peak heights as fraction of N (|p_hat|^2), a/q in m-space:")
for q in [5,7,11,13,17,19,23,29,31,35,55,77,143,37,41,101]:
    best=max((peak(S,a,q),a) for a in range(1,q//2+1) if np.gcd(a,q)==1)
    print(f"   q={q:4d} best a={best[1]:3d}  S={best[0]:10.2f}  S/N={best[0]/N:.5f}")
np.save('S_real.npy',S[:200000].astype(np.float32))

# null: Bernoulli with class probabilities mod 5005 (n mod 30030), slow density trend
Q=5005
mall=(big-r6)//6
cls=np.bincount(mall%Q,minlength=Q).astype(float)
# density trend: local density in window vs global
edges=np.linspace(0,M,65); cnt,_=np.histogram(m,edges); dens=cnt/(M/64)
glob=len(big)/((10**9-10**8)/6)
for t in range(3):
    idx=np.arange(M)
    p=cls[idx%Q]/cls.sum()*Q*np.repeat(dens,M//64)
    mm=idx[rng.random(M)<p]
    S0=spectrum(mm)
    print("null sample",t,"points",len(mm))
    report(S0,"null")
    for q in [5,7,11,13,17,19,23,35]:
        best=max((peak(S0,a,q),a) for a in range(1,q//2+1) if np.gcd(a,q)==1)
        print(f"   q={q:4d} a={best[1]:3d} S/N={best[0]/len(mm):.5f}")
