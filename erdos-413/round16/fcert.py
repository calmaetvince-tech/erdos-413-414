# Floating-point model of the unconditional graded certificate for a GENERAL block schedule (scouting, NOT rigorous).
# Blocks b = 0,1,...: primes in (X^(d0 q^-(b+1)), X^(d0 q^-b)] are forbidden for shifts 1..m_b.  Bonferroni order R_b (even).
# budget = sum R_b d_b <= 0.9865;  block loss = sum e^lam lam^R / R!, lam = m_b log q;  Selberg factor 1/F((0.998 - t)/2),
# F = CDF of the compound Poisson law with jump intensity m_b dv/v on block b;  charge as in 413-06 sec. 4.4.
import numpy as np, math
from scipy.signal import fftconvolve
N=3600
def om(k): return len({p for p in range(2,k+1) if k%p==0 and all(p%d for d in range(2,p))})
class Sched:
    def __init__(s,d0,q,ms,kappa=0.911,nb=60,g=None):
        s.d0,s.q=d0,q
        g=g or (ms[-1]/ms[-2] if len(ms)>1 else 1.15)
        s.m=[ms[b] if b<len(ms) else int(ms[-1]*g**(b-len(ms)+1)) for b in range(nb)]
        s.R=[2*math.ceil(kappa*m) for m in s.m]
        s.d=[d0*q**-b for b in range(nb+1)]
        s.budget=sum(R*d for R,d in zip(s.R,s.d))
        lam=[m*math.log(q) for m in s.m]
        s.loss=sum(math.exp(l+R*math.log(l)-math.lgamma(R+1)) for l,R in zip(lam,s.R) if l<200)
        s._F()
    def block(s,k): return next(b for b,m in enumerate(s.m) if m>=k)
    def _F(s):
        n=N//2+2; lamj=np.zeros(n); drift=0.0          # grid 1/N in X-units; jumps rounded UP to the grid (lowers F: conservative-ish)
        for b,m in enumerate(s.m):
            lo,hi=s.d[b+1],s.d[b]
            if hi<1/N: drift+=m*(hi-lo); continue
            j0=max(1,math.ceil(lo*N)); 
            for j in range(j0,min(n-1,math.ceil(hi*N))+1):
                a=max(lo,(j-1)/N); c=min(hi,j/N)
                if c>a: lamj[j]+=m*math.log(c/a) if a>0 else 0
            if lo<1/N: drift+=m*(min(hi,1/N)-lo)*0     # part below first cell already counted in j=1 cell via log; ignore
        P=np.zeros(n); P[0]=math.exp(-lamj.sum()); J=np.arange(n)*lamj
        for i in range(1,n): P[i]=(J[1:i+1]*P[i-1::-1][:i]).sum()/i
        s.cdf=np.cumsum(P); s.drift=drift
    def F(s,x):                                        # x in X-units
        i=np.floor((x-s.drift)*N).astype(int); return np.where(i>=0,s.cdf[np.clip(i,0,len(s.cdf)-1)],1e-300)
    def charges(s,b,hs,rmax=12,rhomax=0.84):
        E=s.d[b]; u=(np.arange(N)+0.5)/N; mu=np.where(u>=E,1/(u*N),0.0)
        best={h:9.9 for h in hs}; conv=None
        for r in range(1,rmax+1):
            conv=mu.copy() if r==1 else fftconvolve(conv,mu)[:N]
            ssum=(np.arange(N)+0.5*r)/N
            f=conv/s.F((0.998-ssum)/2); f[ssum>rhomax]=0
            T=np.cumsum(f); Fi=np.cumsum(f*ssum); rho=(np.arange(N)+0.5*r+0.5)/N
            num=rho*T-Fi
            for h in hs:
                if r>=h: continue
                den=rho-r/h; ok=(den>1e-6)&(rho<=rhomax)
                if ok.any():
                    pref=math.prod(h-z for z in range(r))
                    best[h]=min(best[h],float((num[ok]/den[ok]).min())/pref)
        return best
    def total(s,reserve,K=40,extra=0.003):
        need={}
        for k in range(1,K+1): need.setdefault(s.block(k),set()).add(reserve(k))
        Q={b:s.charges(b,sorted(hs)) for b,hs in need.items()}
        per=[Q[s.block(k)][reserve(k)] for k in range(1,K+1)]
        return s.loss+sum(per)+extra,per
if __name__=="__main__":
    base=Sched(1/36,1.56,[int(5*1.149**b) for b in range(30)],g=1.149)
    print(f"reference schedule: budget {base.budget:.4f} (cert 0.9865), loss {base.loss:.4f} (cert 0.0243)")
    q=base.charges(0,[3,4,5,6,7,8])
    print("block-0 charges h=3..8:",[round(q[h],4) for h in (3,4,5,6,7,8)],"(cert: 1.4348 0.8948 0.5517 0.2539 0.0919 0.0272)")
    t,per=base.total(lambda k:k+4+1-om(k) if k<13 else k+1-om(k),K=22)
    print(f"tolerance 4 below shift 13, exact after: total {t:.4f} (cert 0.919+0.027=0.946)")
    t,per=base.total(lambda k:k+3+1-om(k),K=40)
    print(f"uniform tolerance 3, reference schedule: total {t:.4f}; first shifts",[round(x,3) for x in per[:6]])
