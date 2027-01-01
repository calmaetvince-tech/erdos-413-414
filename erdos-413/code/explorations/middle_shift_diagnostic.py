# Where does the "tolerance 16" of the GRH rounds come from?  Model truth vs certified charges for the middle shifts.
# Witness: round 10, schedule W, cap 16, exact from shift 19, residues (0,4,7,0) at (5,7,11,13).
# Slot s is X^(1/(4129*1.9^s))-rough.  Model: number of prime factors above X^E of a rough integer
#   Z = Poisson(log(1/(36E))) + Z_36,  Z_36 = model law at roughness X^(1/36) (round12/truth.py).   Heuristic, not a theorem.
import json, math, numpy as np
exec(open('/home/claude/erdos-413-414/erdos-413/round12/truth.py').read().split("q=39/25")[0].split("import cert")[0])
D36=dist(1/36)[0]
c=json.load(open('/home/claude/erdos-413-414/erdos-413/certificates/round10/cost_W.json'))
POP=max(max(r) for r in c['exact'])/1e12; G=c['G']/1e12
def law(E):
    lam=math.log(1/(36*E)); po=np.array([math.exp(-lam)*lam**j/math.factorial(j) for j in range(80)])
    return np.convolve(po,D36)
def primes_of(k): return {p for p in range(2,k+1) if k%p==0 and all(p%d for d in range(2,p))}
def sk(k):
    s=len(primes_of(k)-{7,11}); return s+(k%7==4)+(k%11==7)
laws=[law(1/(4129*1.9**s)) for s in range(9)]
print(f"population mass {POP:.4f}, certified head {G:.4f} ({G/POP:.4f} of the population); model share of true primes 0.50/2.92 = {0.5/2.92:.3f}")
print("mean number of large prime factors, slots 0..3:",[round(float(np.dot(np.arange(len(l)),l)),2) for l in laws[:4]])
def run(cap,K,show=False):
    T=Cc=0; S=1
    hs=sorted((min(k+(cap if k<K else 0)+1-sk(k),46),k) for k in range(3,43))      # sorted matching: smallest reserve gets the roughest slot
    for i,(h,k) in enumerate(hs):
        s=c['slots'][i]
        p=float(laws[s][h:].sum()); ce=c['exact'][s][h]/1e12/POP
        T+=p; Cc+=ce; S*=1-p
        if show and i<14: print(f"  shift {k:2d} slot {s} reserve {h:2d}: model failure {p:.5f}  certified {ce:.5f}  ratio {ce/max(p,1e-12):.2f}")
    return T,Cc,S
T,Cc,S=run(16,19,True)
print(f"cap 16, exact from 19: sum of model failures {T:.4f}; sum of certified {Cc:.4f}; allowed {G/POP:.4f};  product of survival {S:.4f}")
print("smallest cap that would pass, exact from 19, under different accounting:")
for label,budget,useprod in (("certified charges, certified head",G/POP,None),("model truth, certified head (sum)",G/POP,False),("model truth, true prime share 0.171 (sum)",0.5/2.92,False),("model truth, product > 1 - 0.171",0.5/2.92,True)):
    for cap in range(0,40):
        T,Cc,S=run(cap,19)
        ok=(Cc<budget-c['tail']/1e12/POP) if useprod is None else ((1-S)<budget if useprod else T<budget)
        if ok: print(f"  {label}: cap {cap}"); break
for K in (3,):
    for label,budget in (("model truth, certified head",G/POP),("model truth, true prime share",0.5/2.92)):
        for cap in range(0,40):
            T,Cc,S=run(cap,43)
            if T<budget: print(f"  uniform cap on ALL shifts 3..42, {label}: cap {cap}"); break
