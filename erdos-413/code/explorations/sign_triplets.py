# "Structure invariants" test (idea from crystallographic direct methods): is the hidden sign at n-2 tied to products of other signs?
# p prime (p = n-1).  Signs lambda = (-1)^Omega at a list of linear forms in p.  Target: lambda((p-1)/2), and, on the sifted set,
# the label "(p-1)/2 is prime" versus "(p-1)/2 = product of two primes > 50".  Measurement only.
import numpy as np, itertools, math
N=40_000_100
om=np.zeros(N+1,dtype=np.int8); rem=np.arange(N+1,dtype=np.int64)
isp=np.ones(N+1,dtype=bool); isp[:2]=False
for p in range(2,int(N**0.5)+1):
    if isp[p]:
        isp[p*p::p]=False
        q=p
        while q<=N:
            om[q::q]+=1; rem[q::q]//=p; q*=p
om+=(rem>1).astype(np.int8); del rem
lam=(1-2*(om&1)).astype(np.int8)
ps=np.flatnonzero(isp[:20_000_000]); ps=ps[ps>100]
forms={"p+1":ps+1,"(p+1)/2":(ps+1)//2,"p-2":ps-2,"p+2":ps+2,"p-3":ps-3,"p+3":ps+3,"p-4":ps-4,"p+4":ps+4,"2p-1":2*ps-1,"2p+1":2*ps+1,"2p+3":2*ps+3,"p-6":ps-6}
L={k:lam[v].astype(np.int64) for k,v in forms.items()}
tgt=lam[(ps-1)//2].astype(np.int64)
n=len(ps); print("primes:",n)
def z(x): return float(x.sum())/math.sqrt(len(x))
res=[]
names=list(L)
for a in names: res.append((abs(z(tgt*L[a])),z(tgt*L[a]),"target x "+a))
for a,b in itertools.combinations(names,2): res.append((abs(z(tgt*L[a]*L[b])),z(tgt*L[a]*L[b]),f"target x {a} x {b}"))
for a,b,c in itertools.combinations(names,3): res.append((abs(z(tgt*L[a]*L[b]*L[c])),z(tgt*L[a]*L[b]*L[c]),f"target x {a} x {b} x {c}"))
res.sort(reverse=True)
print(f"all primes: {len(res)} products of the target sign with 1, 2 or 3 other signs; z-scores (0 = no tie, |z| up to ~3.5 expected by chance):")
for r in res[:6]: print(f"   z = {r[1]:+8.2f}   {r[2]}")
print("   ... median |z| =",round(float(np.median([r[0] for r in res])),2))
# sifted set: (p-1)/2 has no prime factor <= 50; label prime vs exactly two prime factors
s=(ps-1)//2; rough=np.ones(n,dtype=bool)
for q in [3,5,7,11,13,17,19,23,29,31,37,41,43,47]: rough&=(s%q!=0)
rough&=(s%2==1)
O=om[s]; selP=rough&(O==1); sel2=rough&(O==2)
print(f"sifted set: (p-1)/2 prime: {selP.sum()},  product of two primes > 50: {sel2.sum()}")
idx=np.flatnonzero(selP|sel2); y=selP[idx].astype(int)
res=[]
def zz(x):   # difference of means between the two classes, in standard errors
    a=x[y==1]; b=x[y==0]; return (a.mean()-b.mean())/math.sqrt(1/len(a)+1/len(b))
F={k:v[idx] for k,v in L.items()}
for a in names: res.append((abs(zz(F[a])),zz(F[a]),a))
for a,b in itertools.combinations(names,2): res.append((abs(zz(F[a]*F[b])),zz(F[a]*F[b]),f"{a} x {b}"))
for a,b,c in itertools.combinations(names,3): res.append((abs(zz(F[a]*F[b]*F[c])),zz(F[a]*F[b]*F[c]),f"{a} x {b} x {c}"))
res.sort(reverse=True)
print(f"does any sign or product of 2 or 3 signs differ between primes and decoys? {len(res)} tests:")
for r in res[:6]: print(f"   z = {r[1]:+8.2f}   {r[2]}")
print("   ... median |z| =",round(float(np.median([r[0] for r in res])),2))
