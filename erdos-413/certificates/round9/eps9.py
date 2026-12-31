# Barriers for eps*omega: n is a barrier for eps*omega iff omega(n-k) <= k/eps for all 1 <= k < n.
# Using the Round 9 certified tables (conditional on GRH): n-1 prime, omega(n-2) <= 3, omega(n-k) <= k + c_k (3<=k<=42), exact from 43.
from fractions import Fraction as Q
from math import floor
import front9 as F
names="P Q R S T U V W X Y Z".split()
tabs={n:F.read(n) for n in names}
def best(c):                      # c[k] tolerance for k=3..42
    out=None
    for n,(z,R) in tabs.items():
        for r in F.rs:
            pairs=sorted((F.col(h+c[k]),k) for k,h in zip(F.ks,F.hs[r]))
            v=F.val(R,[h for h,k in pairs])-z
            if out is None or v<out[0]: out=(v,n,r,pairs)
    return out
def prof(M): return {k:floor(M*k)-k for k in F.ks}
cands=sorted({Q(a,b) for b in range(1,43) for a in range(b,8*b+1) if Q(3,2)<=Q(a,b)<=8})
lo=None
for M in cands:
    v,n,r,pairs=best(prof(M))
    if v<0:
        lo=(M,v,n,r,pairs); break
M,v,n,r,pairs=lo
z,R=tabs[n]; assert F.dual(R,pairs)==z+v
print("smallest M on the grid a/b (b<=42) that passes:",M,"=",float(M)," eps =",1/M,"=",float(1/M))
print("schedule",n,"residues",r,"margin",-v/1e12)
print("tolerances c_k, k=3..24:",[prof(M)[k] for k in range(3,25)])
for M in [Q(3,2),Q(2),Q(3),Q(4),Q(5),Q(6),Q(7)]:
    v,n,r,_=best(prof(M)); print("M =",M,"eps =",1/M,"margin",-v/1e12,n)
