import numpy as np, math as m
from scipy.optimize import minimize
N=20000
A=np.ones(N*14+1);B=A*0
for j in range(2,14):
 i=np.arange(j*N,(j+1)*N+1)
 for f,g in [(A,B),(B,A)]:
  w=g[i-N]/(i-N)
  f[i[1:]]=f[i[0]]+np.cumsum((w[1:]+w[:-1])/2)
def F(x):return A[np.asarray(x*N+.5,dtype=int)]
def G(D,a,b,loss=0):
 t=np.linspace(a,b,500)
 J=np.trapezoid(F((D-t)/a)/t/(D-t),t)
 def I(x,y):
  if x>=y:return 0
  t=np.linspace(x,y,500)
  return np.trapezoid(np.log((1-b-t)/b)/t/(1-t),t)
 u=1-2*b
 I4=0
 if a<1-3*b:
  t=np.linspace(a,1-3*b,60)[:,None]
  v=np.linspace(b,1-2*b-t,60,axis=1)[:,:,0]
  I4=np.trapezoid(np.trapezoid(np.log((1-b-t-v)/b)/(3*t*v*(1-t-v)),v,axis=1),t[:,0])
 return (B[round(D/a*N)]-loss*F(D/a))/D-(1+loss)*(J+(I4+I(a,min(b,u))+2*I(b,u)/3)/D)/2

from scipy.optimize import linear_sum_assignment
from scipy.fft import rfft,irfft
import itertools
mods=[5,7,11,13]
rs=list(itertools.product(*[[i for i in range(p) if i not in (1,2)] for p in mods]))
ks=np.arange(3,43)
hs=np.array([[k+1-(k%2==0)-(k%3==0)-sum(k%p==v for p,v in zip(mods,r))-sum(k%p==0 for p in [17,19,23,29,31,37,41]) for k in ks] for r in rs])
from functools import lru_cache

# fast floating search via a separate zero bin
import random,heapq
random.seed(43)
for D in [.48,.483,.485,.487,.4889,.49,.492]:
 print(D,max((G(D,a,b),a,b) for a in [.082,.085,.088,.09,.092,.094,.096,.098,.1,.102,.105] for b in np.arange(.277,.306,.001)))
D=float(__import__('sys').argv[1]);a=.094;grid=1900
rhos=D-np.array([.001,.003,.006,.010,.015,.020,.025,.03,.04,.05,.06,.08,.10,.12])
g0=G(D,a,.303)
x=np.arange(grid)/grid
c=np.log((np.arange(grid)+1)/np.maximum(1,np.arange(grid)))
p=np.zeros(grid);p[0]=1
ff=rfft(c,n=2*grid)
W=np.array([np.maximum(0,rho-x)/(D-np.minimum(x,rho))*F((D-x)/a) for rho in rhos])
V=[]
for r in range(16):
 V.append(W@p)
 p=irfft(rfft(p,n=grid*2)*ff)[:grid].clip(0)
V=np.array(V)
y=np.arange(0,16,.01)
T=np.ones((len(y),46))*3
for r in range(1,16):
 values=sum(m.comb(r,i)*y[:,None]**(r-i)*V[i] for i in range(r+1))
 for h in range(2*r+1,46):
  T[:,h]=np.minimum(T[:,h],(values/np.maximum(np.array(rhos)-r/h,1.e-10)).min(axis=1)/m.perm(h,r))
def bases(h):
 return np.unique(np.sort(h,axis=1).clip(0,45)[:,:24],axis=0)
objectives=[bases(hs+cc*(ks<kk)) for cc,kk in [(15,40),(16,24),(17,22),(18,21),(19,20),(21,19),(35,18)]]
best=[(10000,)]*8
def rr(n,q,j):
 l=n*m.log(q)
 r=2*m.ceil(1.796*l)
 while l+r*m.log(l)-m.lgamma(r+1)>m.log(.0003/(1+j)**2):r+=2
 return r
for ii in range(650):
 q=random.choice([1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6])
 n=random.choice([2,3,4,5,6,7,9,10,12,16,19,21,23,25])
 ns=[n]
 while ns[-1]<41:
  ns.append(ns[-1]+random.randint(1,min(15,ns[-1]+2)))
 R=[rr(n,q,j) for j,n in enumerate(ns)]
 Y=m.ceil((sum(r/q**j for j,r in enumerate(R))+4*ns[-1]*1.4/q**len(R)/(1-1.4/q))/(.49996-D))
 z=np.minimum(1599,np.rint(100*(m.log(Y/grid)+np.searchsorted(ns,ks-1)*m.log(q))).astype(int))
 if min(z)<0:continue
 l=sum(m.exp(nn*m.log(q)+r*m.log(nn*m.log(q))-m.lgamma(r+1)) for nn,r in zip(ns,R))
 for j,t in enumerate(objectives):
  score=T[z[:24],t].sum(axis=1).min()
  best[j]=min(best[j],(float(score+5.3*l-g0),q,Y,ns,R))
 h=np.sort(hs[0]).clip(14,44)
 v=T[z,h].sum()
 l=sum(m.exp(nn*m.log(q)+r*m.log(nn*m.log(q))-m.lgamma(r+1)) for nn,r in zip(ns,R))
 while max(h)<45 and v>g0-5.3*l-.001:
  saves=T[z,h]-T[z,h+1]
  pos=saves.argmax();v-=saves[pos];h[pos]+=1
 if max(h)<45:best[-1]=min(best[-1],(int(h.sum()-hs[0].sum()),q,Y,ns,R))
for w in best:print(w)
