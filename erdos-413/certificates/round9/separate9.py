# Lower enclosure of the old one-stage integral at X slot zero, h=20.
from math import perm
import json
from pathlib import Path
N=2000;D=972;h=20;T=10**14
def lowerlog(a,b):
 z=(a-b)*T//(a+b);p=z;v=0
 for i in range(1,64,2):
  v+=p//i;p=p*z*z//T**2
 return 2*v
def pack(v):
 return int.from_bytes(b''.join(i.to_bytes(20,'little') for i in v),'little')
w=[0]+[lowerlog((i+1)*4341,max(N,i*4341)) for i in range(D)]
p=[T];best=T
for r in range(1,10):
 assert sum(p)*sum(w)<2**160
 z=(pack(p)*pack(w))%(1<<(160*D))
 p=[((z>>(160*i))%2**160)//T for i in range(D)]
 # lower piece from division by D-t at each right endpoint
 g=[x*N//(D-i) for i,x in enumerate(p)]
 v=q=0;least=T
 for b in range(D):
  if h*(b+1)>r*N:
   least=min(least,v*h//(perm(h,r)*((b+1)*h-r*N)))
  q+=g[b];v+=q
 print('r',r,'lower units 1e-14',least)
 best=min(best,least)
dp=json.loads(Path('d9_X.json').read_text())['exact'][0][h]
print('best lower vs DP upper at 1e-14',best,100*dp)
assert best>100*dp
