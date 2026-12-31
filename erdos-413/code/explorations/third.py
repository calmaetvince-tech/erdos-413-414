import numpy as np, math
raw=np.fromfile('pop.bin',dtype=np.uint8).reshape(-1,5)
m=raw[:,:4].copy().view(np.uint32).ravel().astype(np.int64); om=raw[:,4]
rng=np.random.default_rng(5)
P=rng.choice(m[om==1],150000,replace=False); S=rng.choice(m[om==2],150000,replace=False)
def spf(x):
    d=101
    while x%d: d+=2
    return d
bases=[2,3,5,7,11,13]
def stats(ms,semi):
    n=len(ms); fermat=0; prim={a:0 for a in bases}; bigidx={a:0 for a in bases}; anyidx=0; invr=0.0
    for x in ms:
        x=int(x); p=2*x+1
        fermat+= pow(2,x-1,x)==1
        if semi:
            r=spf(x); u=x//r; invr+=1/r+ (1/u if u!=r else 0)
            divs=[r,u] if u!=r else [r]
        else: divs=[]
        hit=False
        for a in bases:
            # index of a mod p: (p-1)/ord. p-1=2x.
            big=any(pow(a,(p-1)//d,p)==1 for d in divs)      # index divisible by an odd prime
            bigidx[a]+=big; hit|=big
            prim[a]+= (not big) and pow(a,x,p)==p-1            # primitive root
        anyidx+=hit
    return n,fermat,prim,bigidx,anyidx,invr
for name,ms,semi in [("s prime",P,False),("s = r*u",S,True)]:
    n,f,prim,big,anyb,invr=stats(ms,semi)
    print(name,"N",n)
    print("  Fermat test 2^(s-1)=1 mod s passes:",f, f"({100*f/n:.3f}%)")
    print("  a is a primitive root mod p:"," ".join(f"{a}:{prim[a]/n:.4f}" for a in bases))
    print("  index of a has an odd prime factor:"," ".join(f"{a}:{big[a]}" for a in bases),"| any of 6 bases:",anyb, f"({100*anyb/n:.3f}%)", "| predicted per base N*E[1/r+1/u] =",round(invr,1))
