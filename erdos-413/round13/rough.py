# eps = 1/2 scouting: can a ROUGHER population at the first shifts make a union bound conceivable?
# Constraint taken from Codex reply 413-06 sec. 9.4: the block sieve budget forces sum_k E_k <= 1/2 (E_k = roughness exponent of shift k).
# For each E: model distribution of the number of prime factors of an X^E-rough integer (as in round12/truth.py).
# truth  p(E,h) = P(Z >= h);  parity floor f(E,h) = max over parity of P(Z>=h | parity)  (renormalised, as the round-12 referee asked).
import numpy as np, math, itertools
exec(open('/home/claude/erdos-413-414/erdos-413/round12/truth.py').read().split("q=39/25")[0].split("import cert")[0])
Es=[1/x for x in (3.05,3.5,4.05,4.5,5.05,6.05,7.05,8.05,10,12,14,16,20,24,30,36,48,64)]
D={E:dist(E)[0] for E in Es}
def p(E,h): return float(D[E][h:].sum())
def f(E,h):
    d=D[E]; j=np.arange(len(d)); out=0
    for par in (0,1):
        m=d[j%2==par].sum()
        if m>1e-12: out=max(out,(d*(j>=h))[j%2==par].sum()/m)
    return float(out)
def om(k): return len({q for q in range(2,k+1) if k%q==0 and all(q%d for d in range(2,q))})
for M,label in ((2,"eps=1/2"),(2.5,"eps=2/5"),(3,"eps=1/3")):
    hs=[math.floor(M*k)+1-om(k) for k in range(1,6)]
    for name,fn in (("model truth",p),("parity floor",f)):
        best=None
        for combo in itertools.product(Es,repeat=4):
            if sum(combo)>0.5 or list(combo)!=sorted(combo,reverse=True): continue
            rest=0.5-sum(combo); E5=max([E for E in Es if E<=rest],default=None)
            if E5 is None: continue
            c=list(combo)+[E5]
            val=sum(fn(E,h) for E,h in zip(c,hs))
            if best is None or val<best[0]: best=(val,c)
        print(f"{label} reserves {hs}: best sum of {name} over 5 shifts = {best[0]:.3f} at 1/E = {[round(1/E,1) for E in best[1]]}; per shift "+" ".join(f"{fn(E,h):.3f}" for E,h in zip(best[1],hs)))
