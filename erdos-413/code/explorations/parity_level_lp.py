# "Partial identification" model of the n-2 wall (heuristic LP, not a theorem).
# Unknown: a non-negative measure nu on factorisation types of s = (n-2)/2, s ~ X, all prime factors >= X^a.
# A type = multiset of exponents (parts) summing to 1, on a grid (N steps, minimal part A steps).
# Truth (Hardy-Littlewood model): mass(type) = (1/2) * g^(j-1) * prod(1/t_i) / prod(mult!),  primes (j=1) = 1/2.
# Known without parity (Type I, level th1): for every divisor pattern D with total exponent <= th1: nu(D | s) = truth.
# Parity information at level th: for every D with total exponent <= th:  sum nu(type)*(-1)^j*[D | type] = truth.   (th = 0: D empty only)
# Question: the largest possible composite mass  C = nu(j >= 2, least part in [a, 0.48]).  Needed: C <= 1.119 * truth.
import itertools, math, sys, numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
def parts(n,mn):
    def rec(n,lo):
        if n==0: yield (); return
        for k in range(lo,n+1):
            if n-k==0 or n-k>=k:
                for r in rec(n-k,k): yield (k,)+r
    return list(rec(n,mn))
def subs(t):
    out={}
    for r in range(0,len(t)):
        for c in set(itertools.combinations(t,r)):
            out[c]=sum(1 for cc in itertools.combinations(range(len(t)),r) if tuple(t[i] for i in cc)==c)
    return out
def model(N,A,th1,th,slack=None):
    g=1/N; T=parts(N,A)
    mass=np.array([0.5*g**(len(t)-1)*np.prod([N/k for k in t])/np.prod([math.factorial(t.count(k)) for k in set(t)]) for t in T])
    sign=np.array([(-1)**len(t) for t in T]); S=[subs(t) for t in T]
    inC=np.array([len(t)>=2 and t[0]<=0.48*N+1e-9 for t in T])
    pats=sorted({c for s in S for c in s})
    rows=[]; rhs=[]
    for c in pats:
        w=np.array([s.get(c,0) for s in S],float); e=sum(c)/N
        if e<=th1+1e-9: rows.append(w); rhs.append(w@mass)
        if th is not None and e<=th+1e-9: rows.append(w*sign); rhs.append((w*sign)@mass)
    res=linprog(-inC.astype(float),A_eq=np.array(rows),b_eq=np.array(rhs),bounds=(0,None),method="highs")
    res2=linprog(np.array([len(t)==1 for t in T],float),A_eq=np.array(rows),b_eq=np.array(rhs),bounds=(0,None),method="highs")
    return len(T),mass.sum(),mass[inC].sum(),-res.fun,res2.fun

for N,A in ((50,5),(60,6)):
    print(f"grid N={N}, roughness a={A/N:.3f}, Type I level 0.5")
    for th in (None,0.0,0.1,0.2,0.22,0.24,0.26,0.28,0.3,0.4,0.5):
        nT,tot,truthC,sup,minprime=model(N,A,0.5,th)
        print(f"  parity level {'none' if th is None else f'{th:.2f}'}: types {nT}, total {tot:.3f}, true composite {truthC:.3f}, max composite {sup:.3f} (ratio {sup/truthC:.3f}; need <= 1.119), min prime mass {minprime:.3f}",flush=True)
