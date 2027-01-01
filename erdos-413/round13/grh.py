# Model scouting for the GRH route (n-1 prime, level 1/2): shifts k>=k0 are X^(E_k)-rough with sum E_k <= B.
import numpy as np, math, itertools
exec(open('/home/claude/erdos-413-414/erdos-413/round12/truth.py').read().split("q=39/25")[0].split("import cert")[0])
Es=[1/x for x in (4.05,5.05,6.05,7.05,8.05,10,12,14,16,20,24,30,36,48,64,96,128,200)]
D={E:dist(E,jmax=90)[0] for E in Es}
def p(E,h): return float(D[E][h:].sum())
def f(E,h):
    d=D[E]; j=np.arange(len(d)); out=0
    for par in (0,1):
        m=d[j%2==par].sum()
        if m>1e-12: out=max(out,(d*(j>=h))[j%2==par].sum()/m)
    return float(out)
def om(k): return len({q for q in range(2,k+1) if k%q==0 and all(q%d for d in range(2,q))})
def run(M,k0,B,label,nsh=5):
    ks=list(range(k0,k0+nsh)); hs=[math.floor(M*k)+1-om(k) for k in ks]
    for name,fn in (("truth",p),("floor",f)):
        best=None
        for combo in itertools.combinations_with_replacement(Es,nsh):   # non-increasing E
            if sum(combo)>B: continue
            val=sum(fn(E,h) for E,h in zip(combo,hs))
            if best is None or val<best[0]: best=(val,combo)
        print(f"{label} B={B:.3f} shifts {ks} reserves {hs}: {name} sum {best[0]:.3f} at 1/E={[round(1/E) for E in best[1]]} per shift "+" ".join(f"{fn(E,h):.3f}" for E,h in zip(best[1],hs)),flush=True)
for B in (0.25,0.125,0.0625):
    run(2,2,B,"eps=1/2 (n-1 prime; shift 2 charged)")
for B in (0.25,0.125,0.0625):
    run(1.5,3,B,"eps=2/3 (n-1 prime, n-2=2*P2 by Chen; shifts 3+)")
