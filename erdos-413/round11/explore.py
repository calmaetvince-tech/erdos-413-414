# Round 11 exploration (floating point): adaptive one-prime-at-a-time witness for the unconditional charge, block 0.
import sys, numpy as np, time
sys.path.insert(0,'/home/claude/erdos-413-414/erdos-413/certificates')
import cert_graded as C
N=3600; U=C.U
F=np.array([c/C.S for c in C.CDF])                 # lower CDF on grid 1/1000 (already includes rounding; factor .995 applied below)
def mult(iu):                                       # upper bound for 1/F(18(0.998-t)), t <= iu/N
    j=17834-5*iu
    return np.where(j>=0, 200/(199*F[np.clip(j,0,len(F)-1)]), np.inf)
a=np.array([x/C.T for x in C.coefficients(0,3600,False)])   # upper log-masses of cells [j/N,(j+1)/N), zero below j=100
J=np.arange(3600)
def solve(H0,Bgrid):
    IM=3567
    Cn=[None]*(H0+1)
    stop=mult(np.arange(IM+1)); stop[~np.isfinite(stop)]=1e300
    Cn[0]=stop.copy()                               # reserve exhausted: must stop
    pol={}
    for h in range(1,H0+1):
        depth=H0-h; prev=Cn[h-1]; cur=stop.copy()   # stopping is always allowed
        imin=0 if depth==0 else 101*depth
        for i in ([0] if depth==0 else range(imin,IM-100)):
            tmin=i-depth
            jmax=min(3599,IM-1-i)
            js=J[100:jmax+1]
            if len(js)==0: continue
            child=prev[i+js+1]*a[js]
            best=cur[i]; bb=None
            for B in Bgrid:
                d=(B-i)-(N-i)/h                      # in units 1/N
                if d<=0: continue
                w=np.clip(B-tmin-js,0,None)
                if w[0]<=0: continue
                val=float((w*child).sum()/(h*d))
                if val<best: best=val; bb=B
            cur[i]=best; pol[(h,i)]=bb
        Cn[h]=cur
    return Cn[H0][0],pol,Cn
Bgrid=np.arange(600,3500,12)
for H0 in (3,4,5,6,7,8,9):
    t=time.time(); v,pol,_=solve(H0,Bgrid)
    print(f"H={H0}: table {C.Q[(0,H0)]/U:.6f}   adaptive (float) {v:.6f}   ratio {v/(C.Q[(0,H0)]/U):.4f}   root hinge {pol.get((H0,0))}   [{time.time()-t:.0f}s]",flush=True)
