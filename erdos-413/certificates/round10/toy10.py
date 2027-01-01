from fractions import Fraction as F
from random import Random
from itertools import product
from math import perm
from functools import cache
rng=Random(72)
for trial in range(90):
 H=rng.randrange(3,7)
 pts=[1,2,7] if trial%3 else [2,2,2]
 M=rng.randint(3,7)*H
 D=(M-1)//2
 mu=F(rng.randint(1,20),4)
 @cache
 def pol(k,t):
  h=H-k
  if not h or (D-t)*h<=M-t or (k and rng.randrange(3)==0):return 0
  return rng.randint((M-t)//h+1,D-t)
 @cache
 def cost(k,t):
  b=pol(k,t)
  if not b:return F(1)
  return sum(mu*(b-x)*cost(k+1,t+x) for x in pts if x<b)/(len(pts)*(b*(H-k)-M+t))
 @cache
 def witness(p,t):
  b=pol(H-len(p),t)
  if not b:return F(1)
  return sum((b-x)*witness(p[:j]+p[j+1:],t+x) for j,x in enumerate(p) if x<b)/F(b*len(p)-M+t)
 sums=[(sum(p),witness(p,0)) for p in product(pts,repeat=H)]
 assert all(w>=1 for s,w in sums if s<=M)
 z=min(mu**k/perm(H,k) for k in range(H+1))
 assert cost(0,0)>=z*sum(w for s,w in sums)/len(sums)
 m=F(sum(s for s,w in sums),len(sums))
 v=sum((s-m)**2 for s,w in sums)/len(sums)
 if m<M:assert F(sum(s<=M for s,w in sums),len(sums))>=(M-m)**2/((M-m)**2+v)
print('90 discrete wall and one-sided variance tests passed')
