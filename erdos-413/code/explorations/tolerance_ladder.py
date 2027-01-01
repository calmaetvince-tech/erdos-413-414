# The "tolerance ladder": n with omega(n-k) <= k + c for all 1 <= k < n.  c = 0 is Erdős's barrier.  Counts up to 10^8.
import numpy as np
N=100_000_000
om=np.zeros(N+1,dtype=np.int8); isp=np.ones(N+1,dtype=bool); isp[:2]=False
for p in range(2,int(N**0.5)+1):
    if isp[p]: isp[p*p::p]=False
for p in np.flatnonzero(isp): om[p::p]+=1
for c in range(0,5):
    ok=np.ones(N+1,dtype=bool); ok[:12]=False
    for k in range(1,10):
        if k+c>=9: break                      # omega <= 8 below 10^8... (max omega for n<=1e8 is 8)
        ok[k:]&=(om[:N+1-k]<=k+c)
    idx=np.flatnonzero(ok)
    cnt=[int(np.searchsorted(idx,10**e,side='right')) for e in (4,5,6,7,8)]
    # which neighbour is the binding one: how often is n-1 prime, and n-2 with exactly the allowed maximum
    s=idx[idx>1000]
    print(f"tolerance c={c}: count up to 1e4..1e8 = {cnt};  share with n-1 prime {isp[s-1].mean():.3f}; mean omega(n-1) {om[s-1].mean():.2f}, omega(n-2) {om[s-2].mean():.2f}, omega(n-3) {om[s-3].mean():.2f}")
