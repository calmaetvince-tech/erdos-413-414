# Round 12, step 2: three numbers per shift -- the true probability, the "parity floor", the certified charge.
# Parity floor (heuristic, Selberg/Bombieri parity phenomenon): linear sieve information of level < 1 cannot distinguish the true
# population from one carrying double weight on m with an even (or odd) number of prime factors.  So no per-shift sieve charge for
# {Z >= h} can go below  max( 2 P(Z>=h, Z even), 2 P(Z>=h, Z odd) ).
import numpy as np, math, sys
sys.path.insert(0,'/home/claude/erdos-413-414/erdos-413/certificates')
exec(open('truth.py').read().split("import cert_graded")[0].split("D={}")[0])
D={b:dist(1/(36*q**b))[0] for b in set(blocks)}
print("block 0 (E=1/36) distribution of the number of prime factors j=1..10:"," ".join(f"{x:.4f}" for x in D[0][1:11]))
import cert_graded as C
def floor_(d,h):
    j=np.arange(len(d)); t=d*(j>=h); return 2*max(t[j%2==0].sum(),t[j%2==1].sum())
rows=[]
for M in (4,3.5,3,2.5,2,1.5,1):
    T=F=Q=0; S=1; SF=1
    for k in range(1,9):
        h=math.floor(M*k)+1-om(k); b=blocks[k-1]
        p=float(D[b][h:].sum()); f=float(floor_(D[b],h)); c=float(C.Q.get((b,min(h,28)),0)/C.U)
        T+=p;F+=f;Q+=c;S*=1-p; SF*=max(0,1-f)
    print(f"eps={1/M:.3f}: sum of true p {T:.3f} | sum of parity floors {F:.3f} | sum of certified charges {Q:.3f} || product: true {S:.3f}, with floors {SF:.3f}")
