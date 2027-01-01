# Measurement: does the parity of the number of prime factors of (p-1)/2 cancel along primes p?
# S(x) = sum_{p <= x, p odd prime} lambda((p-1)/2),  lambda(m) = (-1)^Omega(m).  "Second equation" the sieve lacks: S(x) = o(pi(x)).
import numpy as np
N=50_000_000
om=np.zeros(N+1,dtype=np.int8); rem=np.arange(N+1,dtype=np.int64)
isp=np.ones(N+1,dtype=bool); isp[:2]=False
for p in range(2,int(N**0.5)+1):
    if isp[p]:
        isp[p*p::p]=False
        q=p
        while q<=N:
            om[q::q]+=1; q*=p
# primes above sqrt(N): each m has at most one such factor (with multiplicity 1 unless counted): handle via remaining cofactor
small=np.flatnonzero(isp[:int(N**0.5)+1])
for p in small:
    q=p
    while q<=N:
        rem[q::q]//=p; q*=p
om+= (rem>1).astype(np.int8)
lam=1-2*(om&1)
ps=np.flatnonzero(isp); ps=ps[ps>2]
vals=lam[(ps-1)//2].astype(np.int64); cs=np.cumsum(vals)
for x in (10**4,10**5,10**6,10**7,5*10**7):
    i=np.searchsorted(ps,x,side='right'); print(f"x={x:>9}: primes {i:>8}  S={cs[i-1]:>7}  S/pi={cs[i-1]/i:+.5f}  S/sqrt(pi)={cs[i-1]/i**0.5:+.2f}")
