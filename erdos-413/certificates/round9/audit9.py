# Independent integer correlation using packed Python integers. No numpy or DP module.
from cert6 import *
from pathlib import Path
assert __debug__
def ceil(a,b):return (a+b-1)//b
def conv(x,y,n):
 def pack(v):return int.from_bytes(b''.join(t.to_bytes(20,'little') for t in v),'little')
 assert sum(x)*sum(y)<2**160
 z=(pack(x)*pack(y))%(1<<(160*n))
 return [(z>>(160*i))%2**160 for i in range(n)]
def audit(name,j):
 Y,q,_,_,D,a,b,L,E=schedule(name)
 y=1/(Y*q**j)
 N=1000;Z=10**9;d=int(D*N);M=d-1
 u=[0 if y*N>=i+1 else log((i+1)*y.denominator,max(N*y.numerator,i*y.denominator)) for i in range(M)]
 powers=[None,u]
 for k in (2,3):powers.append([ceil(w,T) for w in conv(u,powers[-1],M)])
 stop=[up(Z*E*(3*A(Q(d-i,72))+5)/8) for i in range(M)]
 costs=[stop];answer=[10*U]
 for h in range(1,33):
  v=stop[:];a=10*U
  for r in range(1,4):
   if h*M<=r*N:continue
   p=powers[r];S=sum(p);w=[ceil(x*Z,S) for x in p]
   child=costs[h-r]
   maxima=[max(child[i:i+r+1]) for i in range(M)]
   for gap in [1,25,60,100,145,190,230,270,310,345]:
    b=d-gap
    if h*b<=r*N:continue
    values=[ceil(maxima[i]*(b-i),d-i) for i in range(b)]
    sums=conv(w[:b],values[::-1],b)[::-1]
    normal=T*Z*Z*factorial(h)//factorial(h-r)
    a=min(a,ceil(sums[0]*h*N*S*U,normal*(b*h-r*N)))
    for i,val in enumerate(sums,start=1):
     rem=h*(b-i)-r*(N-i)
     if rem<=0:break
     v[i-1]=min(v[i-1],ceil(val*S*h*(d-i)*Z,normal*rem))
  costs.append(v);answer.append(a)
 data=lambda z:json.loads(Path(z+'_'+name+'.json').read_text())['exact'][j]
 assert [min(x,y) for x,y in zip(answer,data('r8'))]==data('d9')[:33]
 print('independent agreement',name,j,answer[17:23])
for k in 'QVW':audit(k,0)
