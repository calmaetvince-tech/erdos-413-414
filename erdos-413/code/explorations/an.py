import numpy as np
L=open('out.txt').read().split('\n'); nb,nu=map(int,L[0].split())
B=np.array([list(map(int,l.split())) for l in L[1:14]],float); U=np.array([list(map(int,l.split())) for l in L[14:27]],float)
print("barriers",nb,"random multiples of 6:",nu)
print("k | mean w: random | truncated prediction | barriers | P(w<=k) random")
logp=0
for k in range(0,13):
    u=U[k]/U[k].sum(); b=B[k]/B[k].sum(); j=np.arange(12)
    if k==0: print(f"n itself: random {u@j:.3f}  barriers {b@j:.3f}"); print("   dist random  ",np.round(u[:8],3)); print("   dist barriers",np.round(b[:8],3)); continue
    t=u.copy(); t[k+1:]=0; pk=t.sum(); t/=pk; logp+=np.log(pk)
    print(f"{k:2d} | {u@j:.3f} | {t@j:.3f} | {b@j:.3f} | {pk:.4f}")
    if k<=6:
        print("     pred ",np.round(t[:k+1],3)); print("     real ",np.round(b[:k+1],3))
print("independent prediction of barrier density among multiples of 6:",np.exp(logp)," actual:",nb/(9e8/6))
