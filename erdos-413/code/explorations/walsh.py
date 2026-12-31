import numpy as np, itertools, math
raw=np.fromfile('pop.bin',dtype=np.uint8).reshape(-1,5)
m=raw[:,:4].copy().view(np.uint32).ravel().astype(np.int64); om=raw[:,4]
keep=m>=(1<<26); m=m[keep]; om=om[keep]            # 26 < log2 m < 27.6
s=np.where(om%2==1,1.0,-1.0); N=len(m); print("N",N,"odd share",(s>0).mean())
strata=m>>21                                        # top bits = size
c=s.copy()
for t in np.unique(strata):
    i=strata==t; c[i]-=s[i].mean()
sd=np.sqrt((c**2).sum())
bits=[((m>>b)&1)*2.0-1 for b in range(1,21)]        # bits 1..20
def z(f):
    f=f.copy()
    for t in np.unique(strata):
        i=strata==t; f[i]-=f[i].mean()
    return (c*f).sum()/np.sqrt((c**2*f**2).sum())
for deg in (1,2,3):
    zs=np.array([z(np.prod([bits[i] for i in S],axis=0)) for S in itertools.combinations(range(20),deg)])
    print(f"Walsh degree {deg}: {len(zs)} tests, max|z| {abs(zs).max():.2f} (chance max ~{math.sqrt(2*math.log(2*len(zs))):.2f}), mean z^2 {np.mean(zs**2):.3f} (chance 1)")
B=np.array([(m>>b)&1 for b in range(1,21)])
maj=(B.sum(0)>10)*2.0-1; print("majority of bits: z =",round(z(maj),2))
run3=np.zeros(N,bool)
for b in range(18): run3|=(B[b]&B[b+1]&B[b+2]).astype(bool)
print("contains 111 (depth-2 circuit): z =",round(z(run3*2.0-1),2))
allpar=np.prod(bits,axis=0); print("parity of all 20 bits: z =",round(z(allpar),2))
dig=np.array([(m//10**k)%10 for k in range(8)]).sum(0); print("decimal digit sum mod 2: z =",round(z((dig%2)*2.0-1),2), " mod 3 (trivial check, should be big only if 3 matters):", round(z(((dig%3)==0)*2.0-1),2))
