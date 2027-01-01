import math, time, sys, warnings, random
warnings.filterwarnings("ignore")
import fcert
from fcert import *
class S2(Sched):
    def __init__(s,d0,q,ms,tau,nb=26):
        s.d0,s.q=d0,q; s.m=[min(m,300) for m in ms[:nb]]; s.d=[d0*q**-b for b in range(nb+1)]
        s.R=[];s.loss=0
        for b,m in enumerate(s.m):
            lam=m*math.log(q); R=2
            f=lambda R: math.exp(lam+R*math.log(lam)-math.lgamma(R+1)) if lam<300 else 0
            while f(R)>tau*0.6**b+1e-12 or R<2*lam: R+=2
            s.R.append(R); s.loss+=f(R)
        s.budget=sum(R*d for R,d in zip(s.R,s.d)); 
        if s.budget<=0.9865: s._F()
def gen(first,g,nb=60):
    ms=list(first)
    while len(ms)<nb: ms.append(max(ms[-1]+1,int(ms[-1]*g)))
    return ms
c=3; K0=4; C2=int(sys.argv[1]); random.seed(1); res=[]; t0=time.time(); tried=0
while time.time()-t0<float(sys.argv[2]):
    d0inv=random.choice([8,10,12,14,16,18,20,24,28,32,36]); q=random.choice([1.3,1.45,1.56,1.7,1.9,2.2,2.6,3.0])
    m0=random.choice([1,1,2,2,3,4,5]); first=[m0]
    for _ in range(3): first.append(first[-1]+random.choice([0,1,1,2,3]))
    g=random.choice([1.1,1.149,1.25,1.4]); tau=random.choice([0.01,0.02,0.04,0.08])
    s=S2(1/d0inv,q,gen(first,g),tau)
    if s.budget>0.9865 or max(s.m)<30: continue
    tried+=1
    t,per=s.total(lambda k:k+(4 if k<=K0 else C2)+1-om(k),K=30)
    res.append((t,d0inv,q,first,g,tau,round(s.budget,3),round(s.loss,4),[round(x,3) for x in per[:6]]))
res.sort(key=lambda r:r[0])
print(f"tolerance 4 for shifts <= {K0}, {C2} after: {tried} admissible schedules; best five (total, 1/d0, q, first blocks, growth, tau, budget, loss, first six charges):")
for r in res[:2]: print("  ",round(r[0],4),*r[1:])
