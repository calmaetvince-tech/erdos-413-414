# Round 12, step 1: how much of the certificate's cost is the union bound, and how much is the per-shift charge?
# "True" asymptotic failure probability of one shift, in the standard model: m uniform among X^E-rough integers <= X.
#   #{m<=X, exactly j primes, all > X^E} ~ (X/log X) * J_j / j!,  J_j = int_{u_i>=E, sum<=1-E} prod_{i<j} du_i/u_i / (1-sum)
# p(>=h) = sum_{j>=h} J_j/j! / sum_j J_j/j!.  (Marginals only; independence between shifts is the heuristic being tested.)
import numpy as np, sys, math
sys.path.insert(0,'/home/claude/erdos-413-414/erdos-413/certificates')
from scipy.signal import fftconvolve
N=40000
def dist(E,jmax=70):
    u=(np.arange(N)+0.5)/N; mu=np.where(u>=E,1/(u*N),0.0)
    s=(np.arange(N)+0.5)/N
    out=[0.0,1.0]; conv=None
    for j in range(2,jmax):
        conv=mu.copy() if j==2 else fftconvolve(conv,mu)[:N]
        # conv index i ~ sum = (i + (j-1)/2 + 0.5... ) approx (i+ (j-1)*0.5 +0.5)/N
        ss=(np.arange(N)+0.5*(j-1))/N
        ok=ss<=1-E
        if not ok.any(): break
        val=float(np.sum(conv[ok]/(1-ss[ok])))/math.factorial(j)
        out.append(val)
        if val<1e-18 and j>10: break
    a=np.array(out); return a/a.sum(), a.sum()
q=39/25
blocks=[0,0,0,0,0,2,3,4]
def om(k): return len({p for p in range(2,k+1) if k%p==0 and all(p%d for d in range(2,p))})
D={}
for b in set(blocks):
    E=1/(36*q**b); D[b],tot=dist(E)
    print(f"block {b}: E=1/{1/E:.1f}  normaliser {tot:.4f} (theory e^-gamma/E = {0.561459/E:.4f})  P(prime)={D[b][1]:.4f}  mean #primes {np.dot(np.arange(len(D[b])),D[b]):.3f}")
import cert_graded as C
print()
for M in (4,3.5,3,2.5,2,1.5,1):
    ps=[];Qs=[]
    for k in range(1,9):
        h=math.floor(M*k)+1-om(k); b=blocks[k-1]
        ps.append(float(D[b][h:].sum()))
        Qs.append(float(C.Q[(b,h)]/C.U) if (b,h) in C.Q else float('nan'))
    print(f"M={M} (eps={1/M:.3f})  true p_k (k=1..4): "+" ".join(f"{p:.4f}" for p in ps[:4])+f" | charges: "+" ".join(f"{x:.4f}" for x in Qs[:4]))
    print(f"      sum true p = {sum(ps):.4f}   product of survival = {np.prod([1-p for p in ps]):.4f}   sum of charges (8 shifts) = {np.nansum(Qs):.4f}")
