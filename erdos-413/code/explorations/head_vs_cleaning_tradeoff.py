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


def mincap(Y,Grel):
    laws=[law(1/(Y*1.9**s)) for s in range(9)]
    for cap in range(0,40):
        hs=sorted((min(k+(cap if k<19 else 0)+1-sk(k),46),k) for k in range(3,43))
        T=sum(float(laws[c['slots'][i]][h:].sum()) for i,(h,k) in enumerate(hs))
        if T<Grel: return cap, round(float(np.dot(np.arange(len(laws[0])),laws[0])),2)
for D,Gh in ((0.486,0.13216),(0.483,0.110),(0.480,0.08663),(0.475,0.045),(0.471,0.011)):
    beta=0.49998-D; Y=4129*0.013979716877/beta
    print(f"head level D={D}: share left for the other neighbours {beta/0.5*100:.1f}%, roughness X^(1/{Y:.0f}), head {Gh:.3f} -> best-case cap (model-true charges) {mincap(Y,Gh/POP)}")
