# Necessary condition (Jensen-type lower bound, perfect Selberg denominator, zero block loss) for barriers of eps*omega
# in the block architecture of rounds 1-2: shift k gets roughness exponent E_k, sum E_k <= 1/2, reserve h_k = floor(M k) + 1 - omega(k).
import numpy as np, math
from scipy.optimize import brentq, minimize
def om(k):
    c=0;p=2
    while p<=k:
        if k%p==0:
            c+=1
            while k%p==0:k//=p
        p+=1
    return c
def L(h,E):
    a=E*h
    if a>=1: return 0.0
    f=lambda x: math.exp(x)-1-x/a
    hi=math.log(1/a)+2*math.log(math.log(1/a)+2)+5
    x=brentq(f,1e-12,hi) if f(1e-12)<0 else 0.0
    best=1e9; ff=1.0
    for r in range(1,h):
        ff*= (h-r+1); best=min(best,x**r/ff)
    return best
def best_cost(M,K=40):
    hs=[math.floor(M*k)+1-om(k) for k in range(1,K+1)]
    def tot(z):
        E=np.exp(z); E=E/ max(1.0,E.sum()/0.5)
        return sum(L(h,e) for h,e in zip(hs,E))
    res=None
    for trial in range(6):
        z0=np.log(np.full(K,0.5/K)*np.exp(np.random.default_rng(trial).normal(0,0.5,K))/ (np.arange(1,K+1)**(trial/3)))
        r=minimize(tot,z0,method='Nelder-Mead',options={'maxiter':40000,'xatol':1e-7,'fatol':1e-9})
        if res is None or r.fun<res.fun: res=r
    E=np.exp(res.x); E=E/max(1.0,E.sum()/0.5)
    return res.fun,E,hs
for M in (1.5,2,2.5,3,3.5,4):
    c,E,hs=best_cost(M,K=24)
    print(f"M={M} (eps={1/M:.3f}): lower bound for total cost {c:.4f} | E_1..6 = {np.round(E[:6],3)} | h_1..6 = {hs[:6]} | first costs {[round(L(h,e),3) for h,e in zip(hs[:5],E[:5])]}")
# current architecture: E_k = 1/36 for k<=5
for M in (3,3.5,4):
    hs=[math.floor(M*k)+1-om(k) for k in range(1,6)]
    print("fixed E=1/36:",M,[round(L(h,1/36),3) for h in hs])
