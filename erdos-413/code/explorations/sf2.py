import numpy as np
rng=np.random.default_rng(777)
b=np.loadtxt('barriers_all.txt',dtype=np.int64)
big=b[(b>10**8)&(b%6==0)]
M=1<<26; lo=400_000_002-(400_000_002%6); hi=lo+6*M
sel=big[(big>=lo)&(big<hi)]; m=(sel-lo)//6; N=len(m)
w=np.hanning(M)
def spectrum(m):
    x=np.zeros(M); x[m]=w[m]
    F=np.fft.rfft(x); return (F.real**2+F.imag**2)/np.sum(w[m]**2)
mask=np.zeros(M//2+1,bool)
for q in range(1,1001):
    pos=np.rint(np.arange(0,q//2+1)*M/q).astype(np.int64)
    for d in range(-6,7):
        p=pos+d; p=p[(p>=0)&(p<=M//2)]; mask[p]=True
def rep(S,name):
    bg=S[~mask]; out=[name,f"mean {bg.mean():.4f}",f"median/ln2 {np.median(bg)/np.log(2):.4f}",f"var {bg.var():.3f}"]
    for a,bn in [(8,100),(100,1000),(1000,10000),(10000,60000)]:
        seg=S[a:bn]; out.append(f"{seg.mean():.3f}±{seg.std()/np.sqrt(len(seg)):.3f}")
    print(" | ".join(out),flush=True)
print("cols: name | bg mean | bg level from median | var | low-k bands: 4M-50M, 400k-4M, 40k-400k, 6.7k-40k")
rep(spectrum(m),"barriers")
Q=5005; mall=big//6
cls=np.bincount(mall%Q,minlength=Q).astype(float); cls/=cls.mean()
primes=[p for p in range(17,200) if all(p%d for d in range(2,int(p**.5)+1))]
idx=np.arange(M,dtype=np.int64)+lo//6
edges=np.linspace(0,M,65); cnt,_=np.histogram(m,edges); dens=np.repeat(cnt/(M/64),M//64)
base=cls[idx%Q]*dens
extra=np.ones(M)
for p in primes:
    g=np.bincount(mall%p,minlength=p).astype(float); g/=g.mean(); extra*=g[idx%p]
for name,pp in [("null mod 30030",base),("null + primes 17..199",base*extra)]:
    pp=pp*(N/pp.sum())
    for t in range(2):
        mm=np.nonzero(rng.random(M)<pp)[0]
        rep(spectrum(mm),f"{name} #{t} (N={len(mm)})")
