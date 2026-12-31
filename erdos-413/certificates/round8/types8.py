"""Observed squarefree factor patterns versus upper integrals. Pure integer arithmetic."""
from head8 import *
from math import isqrt,prod
import csv
Y=4000000
sieve=np.arange(Y+1,dtype=np.int32)
for p in range(2,isqrt(Y)+1):
 if sieve[p]==p:sieve[p*p::p]=p
def root(x,n):
 l,r=0,Y+1
 while r>l+1:
  u=(l+r)//2
  if u**n<=x:l=u
  else:r=u
 return l
def table(a,c,mode):
 e,F,W,H=spec(a,c,mode)
 b=[root(Y**cut(x).numerator,cut(x).denominator) for x in e]
 obs=Counter();sums=Counter()
 for s in range(Y//2+1,Y+1,2):
  t=s;h=[];seen=set()
  while t>1:
   p=int(sieve[t])
   if p<=b[0] or p in seen:break
   seen.add(p)
   t//=p
   h.append(sum(p>k for k in b)-1)
  else:
   C=tuple(sorted(h));obs[C]+=1
   # Direct formula per integer independent of the combination evaluator
   if mode=='pair':raw=8-5*h.count(0)-3*h.count(1)+h.count(0)*(h.count(0)-1)
   elif mode=='basic':raw=8-4*h.count(0)
   else:
    i,j,k=map(h.count,range(3))
    raw=6+2*(i==0)-4*(i+j)-2*k+i*(i-1)+2*i*j
    if mode=='cai':raw-=2*h.count(3)+2*k*(i==0)
   sums[C]+=raw
 n=obs[(len(W)-1,)]
 print(mode,b,'primes',n,'types',len(obs))
 with open('types-'+mode+'.csv','w',newline='') as f:
  wr=csv.writer(f)
  wr.writerow(['bins','raw_eighths','count','count_per_prime_ppm','density_upper_ppm','switched_I_upper_ppm','observed_I_ppm'])
  pen=0;nc=0
  for C,v,ds in switched(a,c,mode)[1]:
   assert sums[C]==v*obs[C]
   j=len(C);d=Q(ds)
   if v>0 and j>=3:
    den=prod(factorial(k) for k in Counter(C).values())
    labeled=d*den
    route1=2*Q(v,8)*d
    route2=Q(v,4)*labeled*Q(factorial(j)//den,factorial(j))
    assert route1==route2
    pen+=v*obs[C];nc+=1
   else:route1=0
   wr.writerow([''.join(str(i) for i in C),v,obs[C],obs[C]*10**6//n,up(d*10**6) if d else '',up(route1*10**6),v*obs[C]*250000//n if route1 else 0])
  print('positive switched types',nc,'I observed ppm',pen*250000//n,'I upper ppm',up(switched(a,c,mode)[0]*2*10**6))
  unseen=set(obs)-{row[0] for row in switched(a,c,mode)[1]}
  for C in sorted(unseen):
   v=weight(C,F,W,H)-2*C.count(2)*(mode=='cai' and 0 not in C)
   assert sums[C]==v*obs[C]
   wr.writerow([''.join(str(i) for i in C),v,obs[C],obs[C]*10**6//n,'outside',0,max(v,0)*obs[C]*250000//n if len(C)>=3 else 0])
  print('finite-only patterns outside limiting simplex',len(unseen),sum(obs[k] for k in unseen))
for t in [(96,303,'basic'),(75,275,'wu'),(75,272,'cai'),(72,200,'pair')]:table(*t)
