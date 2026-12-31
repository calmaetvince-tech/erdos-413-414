# Exact parity identity (measurement, 1 January 2027).
# Population: s <= N squarefree, s = 1 mod 4, no prime factor below 100, 2s+1 prime.
# P(M) = number of prime s <= M in the population; T(M) = number of lattice points (x > y > 0) with x^2 + y^2 = s, s <= M in the population.
# A prime s contributes one point; a product of k >= 2 primes contributes 0 or 2^(k-1) points. Hence P(M) = T(M) mod 2 for every M.
import numpy as np
N=20_000_000
sv=np.ones(2*N+2,bool); sv[:2]=False
for i in range(2,int((2*N+2)**.5)+1):
    if sv[i]: sv[i*i::i]=False
rough=np.ones(N+1,bool); rough[0]=False
for p in [q for q in range(2,100) if sv[q]]: rough[p::p]=False
sqf=np.ones(N+1,bool)
for p in range(101,int(N**.5)+1):
    if sv[p]: sqf[p*p::p*p]=False
idx=np.arange(N+1)
pop=rough & sqf & sv[1:2*N+2:2][:N+1] & (idx%4==1)
prime_s=pop & sv[:N+1]
cnt=np.zeros(N+1,np.int32)
for y in range(1,int(N**.5)+1):
    x=np.arange(y+1,int((N-y*y)**.5)+1,dtype=np.int64)
    if len(x)==0: break
    s=x*x+y*y; s=s[pop[s]]; np.add.at(cnt,s,1)
cs=np.cumsum(cnt); ps=np.cumsum(prime_s)
assert np.all((cs-ps)%2==0)
print("population",int(pop.sum()),"primes",int(ps[-1]),"lattice points",int(cs[-1]))   # 96745, 51200, 95030
print("points per number:",dict(zip(*[a.tolist() for a in np.unique(cnt[pop],return_counts=True)])))  # {0: 24011, 1: 51200, 2: 21153, 4: 381}
