from solve6 import *
from build6 import Q,A,B,up,head,parts,log,T,coarse
from math import isqrt,perm
D=Q(4889,10000);a=Q(105,1000);b=Q(1,3)
E=Q(1001,1000);L=Q(1,10000)
rho=Q(48,100)
@cache
def val5(h,j,sharp):
 if sharp==0:return coarse(Q(862,100)+j*Q(694,1000),h,rho,Q(276,100))
 return coarse(Q(log(5520*2**j)+1,T),h,rho,E*A(D/a)/rho)
def margins(cap,K,sharp):
 v=0
 for k in range(3,2500):
  j=0
  while 7*3**j<k*2**j:j+=1
  s=int(k%7==5);m=k
  for p in range(2,k+1):
   if m%p==0:
    s+=int(p!=7)
    while m%p==0:m//=p
   if m==1:break
  h=min(k+1+cap*(k<K)-s,40+isqrt(k))
  v+=val5(h,j,sharp)
 return 59520570000-v-10000
for cc,K in [(20,28),(21,27),(19,28),(20,27),(21,26)]:
 print('old/strict',cc,K,*[margins(cc,K,j) for j in (0,1)])
for n in ('old','A','B'):
 for kind in ('crude','fixed','exact'):
  z,R=read(n,kind)
  for cc,K in ([(20,28),(19,23)] if n=='old' else [(15,23),(24,18)]):
   def cost(r,assign):
    t=order(r,cc,K)
    if not assign:t.sort(key=lambda i:i[1])
    return val(R,[h for h,k in t])
   r0=(0,5,0,0)
   print(n,kind,cc,K,'plain/slots/210/all',z-cost(r0,False),z-cost(r0,True),z-min(cost(r,True) for r in rs if r[2:]==(0,0)),z-min(cost(r,True) for r in rs))
for d in (470,475,480,485,489):
 for aa,bb in [(105,Q(1,3)),(105,Q(3,10)),(105,Q(1,4)),(100,Q(1,4)),(110,Q(1,4))]:
  print('G',d,aa,bb,int(U*head(Q(d,1000),Q(aa,1000),bb,Q(451,10**7),Q(10**7,9999549))))
