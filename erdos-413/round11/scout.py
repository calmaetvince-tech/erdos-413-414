# Scouting (heuristic, floating point): can a schedule that concentrates roughness on the first shifts reach larger eps?
# Model of the unconditional block architecture: levels d_j = d0*q^-j, block j forbids the first m_j shifts,
# R_j even with block loss e^lam lam^R/R! <= eta, budget sum R_j d_j <= 0.986. Charges: ideal one-stage integral (denominator 1) times a
# calibration factor taken from the certified table at (h=4, E=1/36).
import numpy as np, math, itertools, sys
sys.path.insert(0,'/home/claude/erdos-413-414/erdos-413/certificates')
def om(k):
    c=0;p=2
    while p<=k:
        if k%p==0:
            c+=1
            while k%p==0:k//=p
        p+=1
    return c
G=4000
def ideal(h,E):
    if E*h>=1: return 0.0
    u=(np.arange(G)+0.5)/G; dens=np.where(u>=E,1/(u*G),0.0)         # du/u on cells
    best=1.0; conv=None
    for r in range(1,min(h,14)):
        conv=dens.copy() if r==1 else np.convolve(conv,dens)[:G]     # density of sum of r marks (cell index sums)
        s=(np.arange(G)+0.5*r)/G
        pref=1.0
        for z in range(r): pref*=(h-z)
        cm=np.cumsum(conv); cs=np.cumsum(conv*s)
        rho=(np.arange(G)+1)/G
        val=(rho*cm-cs)/(pref/math.factorial(r)*(rho-r/h))/math.factorial(r)
        ok=rho>r/h+1e-9
        if ok.any(): best=min(best,float(np.min(val[ok])))
    return best
import cert_graded as C
calib=(C.Q[(0,4)]/C.U)/ideal(4,1/36); calib7=(C.Q[(0,7)]/C.U)/ideal(7,1/36)
print("calibration factors (table / ideal) at h=4 and h=7:",round(calib,3),round(calib7,3))
cal=max(calib,calib7)
def schedule(d0,q,ms,eta=0.004,J=30):
    d=[d0*q**-j for j in range(J+1)]; budget=0; loss=0
    for j in range(J):
        m=ms[min(j,len(ms)-1)]*(1 if j<len(ms) else 1.15**(j-len(ms)+1))
        lam=m*math.log(q); R=2
        lf=lambda R: lam+R*math.log(lam)-math.lgamma(R+1)
        while lf(R)>math.log(eta) or R<=2*lam: R+=2
        budget+=R*d[j]; loss+=math.exp(lf(R))
    return d,budget,loss
def cost(M,d0,q,ms,K=30):
    d,budget,loss=schedule(d0,q,ms)
    if budget>0.986: return None
    tot=0
    for k in range(1,K+1):
        j=next((j for j,m in enumerate(ms) if m>=k),len(ms)-1+math.ceil(math.log(max(k/ms[-1],1))/math.log(1.15)))
        E=d0*q**-j; h=math.floor(M*k)+1-om(k)
        tot+=cal*ideal(h,E)
        if tot>3: break
    return tot,budget,loss
res={}
for M in (2,2.5,3,3.5):
    best=None
    for d0 in (0.06,0.08,0.1,0.12,0.15,0.18,0.22):
        for q in (1.3,1.5,1.8,2.2,3.0):
            for ms in ([1,2,3,5],[1,1,2,3,5],[1,2,4,8],[2,3,5,8],[1,1,2,2,3,5],[1,2,2,3,4,6],[1,3,6,10]):
                c=cost(M,d0,q,ms)
                if c and (best is None or c[0]+c[2]<best[0]): best=(c[0]+c[2],c,d0,q,ms)
    print(f"M={M} eps={1/M:.3f}: best estimated cost+loss {best[0]:.3f}  (charges {best[1][0]:.3f}, budget {best[1][1]:.3f}, loss {best[1][2]:.3f})  d0={best[2]} q={best[3]} m={best[4]}",flush=True)
