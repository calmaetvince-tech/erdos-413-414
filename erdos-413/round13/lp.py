# Scouting LP: the best non-negative divisor weight for the event {Z >= h} (Z = number of prime factors, all >= X^E, E = 1/36).
# Weight: w(m) = sum_{p|m} l1(p) + sum_{p<p'|m} l2(p,p') [+ triples], supported on divisors d <= X^LEV.  Need w >= 1 whenever Z >= h.
# Cost (ideal sieve, denominators = 1): sum l1 dmu + sum l2 dmu dmu ...,  dmu = du/u.  Midpoint discretisation on a log grid: NOT rigorous.
import numpy as np, itertools, math, sys
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
E=1/36; LEV=0.838
def solve(h,G,orders):
    edges=np.exp(np.linspace(math.log(E),0,G+1)); mid=np.sqrt(edges[:-1]*edges[1:]); mu=np.log(edges[1:]/edges[:-1])
    var={}; cost=[]
    for r in orders:
        for c in itertools.combinations_with_replacement(range(G),r):
            if sum(mid[i] for i in c)<=LEV:
                var[c]=len(cost)
                mult=math.factorial(r)/np.prod([math.factorial(c.count(i)) for i in set(c)])
                cost.append(np.prod([mu[i] for i in c])*mult/math.factorial(r))
    rows=[]
    def rec(start,left,cur):
        if len(cur)==h: rows.append(tuple(cur)); return
        for i in range(start,G):
            if mid[i]*(h-len(cur))>left+1e-12: break
            rec(i,left-mid[i],cur+[i])
    rec(0,1.0,[])
    A=lil_matrix((len(rows),len(cost)))
    for a,cfg in enumerate(rows):
        for r in orders:
            seen={}
            for sub in itertools.combinations(range(h),r):
                c=tuple(cfg[i] for i in sub)
                if c in var: seen[c]=seen.get(c,0)+1
            for c,m in seen.items(): A[a,var[c]]=m
    res=linprog(cost,A_ub=-A.tocsr(),b_ub=-np.ones(len(rows)),bounds=(0,None),method="highs")
    return res.fun,len(cost),len(rows)
for h in (3,4,5,6):
    for G in (18,27):
        out=[]
        for orders in ((1,),(1,2),(1,2,3)):
            if len(orders)==3 and (G>18 or h>5): continue
            v,nv,nr=solve(h,G,orders); out.append(f"orders {orders}: {v:.4f} ({nv} vars, {nr} cfgs)")
        print(f"h={h} grid {G}: "+" | ".join(out),flush=True)
