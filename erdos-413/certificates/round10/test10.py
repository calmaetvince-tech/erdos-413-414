from dp10 import *
from random import Random
from itertools import combinations,combinations_with_replacement
rng=Random(73)
# direct integer checks of ordered-list witnesses using unordered sums
for it in range(3000):
 h=rng.randint(3,46);r=rng.randint(1,min(3,h))
 x=[rng.randint(1,9999) for _ in range(h)]
 if it%3==0:x=[1]*h
 if it%3==1:x=[1]*(h-1)+[10**7]
 M=sum(x)+rng.choice([0,0,rng.randrange(3000)])
 b=M*r//h+1+rng.choice([0,10,10000])
 vals=[max(0,b-sum(u)) for u in combinations(x,r)]
 assert h*sum(vals)>=len(vals)*(b*h-M*r)
 l=rng.randint(1,h)
 assert sum(t*l<=M for t in x)>=h-l+1
for it in range(500):
 R=70;N=150
 f=np.array(sorted(rng.randrange(1100*U) for _ in range(R)),np.int64)
 p=np.array([rng.randint(0,Z//R) for _ in range(R)],np.int64)
 h=rng.randint(10,46);r=rng.randint(1,3)
 phi=np.array([rng.randrange(4097) if r==1 else 0 for _ in range(R)],np.int64)
 idx=rng.randrange(20);m=r*(N-max(0,idx-1))
 B,c,b,v,l=map(int,scan(f,p,phi,N,R,h,r)[idx])
 vals=[];tests=[];a=d=0
 for j in range(R-idx-r+1):
  u=-(-int(f[idx+j+r-1])*int(p[j])//Z)
  a+=u;d+=j*u+u*int(phi[j])//4096
  if (j+1)*h>m:
   vals.append(Q((j+1)*a-d,(j+1)*h-m))
   if r==1:tests.append(Q(a,h-up(Q(m,j+1))+1))
 assert Q(c,B*h-m)==min(vals)
 if r==1:assert Q(v,l)==min(tests)
print('3000 multisets, 500 brute-force cut searches passed')
exc=[]
for l in range(3,14):
 for x in combinations_with_replacement(range(4),l):
  i,j,k=[x.count(a) for a in range(3)]
  if 8-5*(i+j)-3*k+i*(i-1)+2*i*j>0 and sum([480,600,1000,3000][a] for a in x)<3000:exc.append(x)
print(exc)
assert len(exc)==4
from collections import Counter
cnt=Counter()
for n in 'PQRSTUVWXYZ':
 p=np.load('actions_'+n+'.npz')['p']
 cnt.update(map(int,p[:,:,:,0].flatten()))
print('base all node action counts',cnt)
Y,q,_,_,D,_,_,L,E=schedule('X')
for N in (1000,2000):
 a,p=solve10(Q(1,Y),D,E,N)
 print('grid',N,'X slot0 h20',a[20])
 if N==2000:assert a==json.load(open('cost_X.json'))['exact'][0]
