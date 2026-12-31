# Round 6 directed enclosures. Standard library only.
from fractions import Fraction as Q
from math import perm,factorial,isqrt
from functools import cache
import sys,json
P=40000;T=10**16;U=10**12
def up(x):return -(-x.numerator//x.denominator)
AU=[T];BL=[0];AL=[T];BU=[0]
for i in range(1,P*6+1):
 j=i-P
 AU.append(AU[-1]+((BU[j]+j-2)//(j-1) if i>3*P else 0))
 BU.append(BU[-1]+((AU[j]+j-2)//(j-1) if i>2*P else 0))
 AL.append(AL[-1]+(BL[j-1]//j if i>3*P else 0))
 BL.append(BL[-1]+(AL[j-1]//j if i>2*P else 0))
def A(x):return Q(AU[up(P*x)],T)
def B(x):return Q(BL[int(P*x)],T)
def lg(x,y):
 # upper log(x/y), 1<=x/y<=2. ceil each multiplication.
 assert y<=x<=2*y
 z=-(-(x-y)*T//(x+y));w=z;s=0
 for i in range(1,32,2):
  s+=-(-w//i)
  w=-(-w*z*z//T**2)
 return 2*s+w  # 2/(33*(1-1/9)) < 1
def log(x,y=1):
 t=0
 while x>2*y:y*=2;t+=lg(2,1)
 return t+lg(x,y)
@cache
def parts(D,a,b):
 # mesh 30000 aligns 1/3 and all named parameters
 M=30000
 d=int(D*M);l=int(a*M);v=int(b*M)
 assert d==D*M and l==a*M and v==b*M and 4*v>=M and 3*v<=M
 J=sum(-(-AU[-(-(d-i)*P//l)]*M//(i*(d-i-1))) for i in range(l,v))
 # one-small triples and all-large triples
 I=sum(-(-log(M-v-i,v)*M//(i*(M-i-1)*(1 if i<v else 3))) for i in range(l,M-2*v))
 # one-small quadruples. t+u=s integrated analytically
 K=0
 for i in range(l+v,M-2*v):
  x=log(M-v-i,v)
  y=log(i+1-l,v)+log(i+1-v,l)
  K+=-(-x*y*M//(T*3*i*(M-i-1)))
 return B(D/a)/D,Q(J,T),Q(I,T),Q(K,T)
def head(D,a,b,L,E):
 f,J,I,K=parts(D,a,b)
 return f-E*(L*A(D/a)/D+(J+(I+K)/D)/2)
custom={
'G':(5740,20,[19,22,25,29,34,41],[54,60,68,78,90,108]),
'H':(6450,22,[20,23,26,29,32,36,43],[62,70,80,88,96,108,128]),
'I':(2210,24,[4,7,10,14,18,23,31,42],[18,28,38,50,62,78,104,138]),
'C':(6899,22,[21,25,27,31,35,45],[64,76,82,94,106,134]),
'D':(2303,26,[4,8,12,17,23,30,44],[18,34,48,66,86,110,158]),
'E':(2958,23,[5,11,17,20,23,27,33,46],[20,38,58,66,76,88,106,146]),
'F':(2651,20,[4,9,11,18,21,24,28,37,42],[14,28,34,52,60,68,78,100,112])}
def schedule(name):
 if name=='old':
  return 11500,Q(2),6,Q(3,2),Q(4889,10000),Q(105,1000),Q(1,3),Q(1,10**4),Q(1001,1000)
 if name=='A':
  Y,q,n,g=2020,Q(13,5),4,Q(3,2)
  R=[18,26,36,52,76,110]
 elif name in ('B','B475','B485'):
  Y,q,n,g={'B':2500,'B475':2000,'B485':3340}[name],Q(11,5),5,Q(7,5)
  R=[20,26,32,44,62,82,112,156]
 elif name in custom:
  Y,q,ns,R=custom[name]
  q=Q(q,10);g=Q(7,5);n=ns[-1]/g**(len(R)-1)
  assert all(t>=int((2 if name=='F' else 4)*g**j) for j,t in enumerate(ns))
 else:raise ValueError(name)
 if name not in custom:ns=[int(n*g**j) for j in range(len(R))]
 D=Q(477,1000) if name=='G' else Q(48,100);a=Q(105,1000);b=Q(1,4)
 if name in ('B475','B485'):D=Q(int(name[1:]),1000)
 t=len(R);assert int(n*g**t)>=45
 beta=(sum(r/q**j for j,r in enumerate(R))+4*n*(g/q)**t/(1-g/q))/Y
 assert beta+D<Q(49999,100000)
 lam=Q(log(q.numerator,q.denominator),T)
 assert lam<Q(96,100)
 # limiting inverse avoidance = q^m. Subsequent R=4m.
 loss=sum(q**ns[j]*(lam*ns[j])**r/factorial(r) for j,r in enumerate(R))
 loss+=Q(16,27)**45/(1-Q(16,27))
 L=Q(up(loss*10**7)+1,10**7);E=1/(1-L)
 print('schedule',name,'beta upper',up(U*beta),'loss',L,'E',E)
 return Y,q,n,g,D,a,b,L,E
def slots(name):
 Y,q,n,g,*_=schedule(name)
 def slot(k):
  j=0
  if name in custom and k-1<=custom[name][2][-1]:return next(i for i,t in enumerate(custom[name][2]) if t>=k-1)
  while (int((7 if name=='old' else n)*g**j)-(name=='old'))<k-1:j+=1
  return j
 return slot
def coarse(mu,h,rho,mul):
 return min(up(mul*U*mu**r/(perm(h,r)*(1-r/(rho*h)))) for r in range(up(rho*h)))
def build(name):
 Y,q,n,g,D,a,b,L,E=schedule(name)
 slot=slots(name)
 G=head(D,a,b,L,E)
 print('G',name,int(U*G),'components',[up(x*U) for x in parts(D,a,b)])
 # k>=43 uniform. h = min(k+1-s_k,40+isqrt(k)), s_k<=6+floor(log_17 k)
 rho=Q(12,25) if name=='old' else Q(47,100)
 assert D-rho>Q(1,Y) and E*A(D/a)/rho<3
 def mu(j):
  v=rho*Y*q**j
  return Q(log(v.numerator,v.denominator)+1,T)
 tail=0
 for k in range(43,2500):
  s=6
  while 17**(s-5)<=k:s+=1
  h=min(k+1-s,40+isqrt(k))
  m=mu(slot(k))
  r=h//3
  tail+=up(U*3*m**r/(perm(h,r)*(1-r/(rho*h))))
 # >=2500. mu <= log(5520)+.96*(1+3 log(k/4)) <= .32 h
 assert Q(log(5520),T)<Q(862,100)
 assert g**3>Q(27,10) and sum(Q(1,factorial(i)) for i in range(12))+Q(2,factorial(12))<g**3
 assert Q(862,100)+Q(96,100)*(1+3*Q(log(625),T))<Q(32*89,100)
 if name=='F':
  assert q==2 and Q(862,100)+Q(7,10)*(1+3*Q(log(1250),T))<Q(32*89,100)
 x=Q(48,100)
 tail+=up(U*33*x**30*(105/(1-x)+6*x/(1-x)**2))
 print('tail upper',tail)
 H=46
 # contribution for each integer h, each slot. All costs in units 1/U.
 grid=4000
 gaps=[1,3,5,8,12,16,20,25,30,40,50,65,80,100,120]
 rhos=[D-Q(x,1000) for x in gaps]
 if name=='old':rhos.insert(0,Q(48,100))
 assert D-max(rhos)>Q(1,Y)
 M=up(grid*max(rhos))
 W=[]
 for rho0 in rhos:
  W.append([up(T*(rho0-Q(i,grid))*A((D-Q(i,grid))/a)/(D-Q(i,grid))) for i in range(up(grid*rho0))])
 def pack(z):
  return int.from_bytes(b''.join(i.to_bytes(24,'little') for i in z),'little')
 out=[];fixed=[];crude=[]
 for j in range(slot(42)+1):
  y=1/(Y*q**j)
  assert isinstance(y,Q)
  z=[0 if Q(i+1,grid)<=y else log((i+1)*y.denominator,max(grid*y.numerator,i*y.denominator)) for i in range(M)]
  z0=pack(z);p=[T];nums=[]
  for r in range(1,16):
   assert sum(p)*sum(z)<2**192
   t=((pack(p)*z0)&((1<<(192*M))-1)).to_bytes(24*M,'little')
   p=[-(-int.from_bytes(t[i:i+24],'little')//T) for i in range(0,len(t),24)]
   nums.append([sum(x*y for x,y in zip(p,w)) for w in W])
  def row(h,single):
   if h<2:return U*10
   best=10*U
   for r,V in enumerate(nums,1):
    if r*2>=h:break
    for i,w in enumerate(V[:1] if single else V):
     ro=rhos[i]
     if r>=ro*h:continue
     x=E.numerator*w*U*ro.denominator*h
     den=E.denominator*T*T*perm(h,r)*(ro.numerator*h-r*ro.denominator)
     best=min(best,-(-x//den))
   return best
  out.append([row(h,False) for h in range(H+1)])
  fixed.append([row(h,True) for h in range(H+1)])
  crude.append([coarse(mu(j),h,rho,E*A(D/a)/rho) if h>=2 else 10*U for h in range(H+1)])
 print('slots', [slot(k) for k in range(3,43)])
 return dict(G=int(U*G),tail=tail,slots=[slot(k) for k in range(3,43)],exact=out,fixed=fixed,crude=crude)
if __name__=='__main__':
 for name in sys.argv[1:]:
  data=build(name)
  # emit data for a separate checker
  from pathlib import Path
  Path(__file__).with_name('r6_'+name+'.json').write_text(json.dumps(data,separators=(',',':')))
