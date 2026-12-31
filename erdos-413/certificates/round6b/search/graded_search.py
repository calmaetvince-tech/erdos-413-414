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
D=float(__import__('sys').argv[1]);a=.096;grid=3800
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
# target closes
objectives=[bases(hs+cc*(ks<kk)) for cc,kk in [(15,38),(16,22),(17,20),(19,19)]]
best=[(10000,)]*4
# shortlist most common winners
rs0=[(0,0,0,0),(0,0,0,9),(0,0,10,0),(0,6,9,7),(4,5,7,12),(3,4,7,12),(3,4,7,0),(3,4,7,5),(3,4,6,5),(3,4,6,0),(3,0,7,0),(3,4,8,0)]
targets=np.array([np.sort(hs[rs.index(r)]+cc*(ks<kk)).clip(0,45) for cc,kk in [(15,38),(16,22),(17,20),(19,19)] for r in rs0])
def rr(n,q,j,epsilon):
 l=n*m.log(q)
 r=2*m.ceil(1.796*l)
 while l+r*m.log(l)-m.lgamma(r+1)>m.log(epsilon/q**j):r+=2
 return r
import math
def cost(q,ns,R,i):
 Y=m.ceil((sum(r/q**j for j,r in enumerate(R))+4*ns[-1]*1.4/q**len(R)/(1-1.4/q))/(.49998-D))
 z=np.minimum(1599,np.rint(100*(m.log(Y/grid)+np.searchsorted(ns,ks-1)*m.log(q))).astype(int))
 if min(z)<0:return (1,)
 l=sum(m.exp(nn*m.log(q)+r*m.log(nn*m.log(q))-m.lgamma(r+1)) for nn,r in zip(ns,R))
 h=np.maximum(h0,21)
 left=223-int((h-h0).sum())
 start=T[z,h].sum()
 steps=T[z[:,None],np.minimum(h[:,None]+np.arange(12),45)]
 saves=(steps[:,:-1]-steps[:,1:]).ravel()
 v=start-np.partition(saves,-left)[-left:].sum()+6*l-g0
 return float(v),q,Y,ns,R
h0=np.sort(hs[rs.index((0,6,0,0))])
for i in [1]:
 best=(1,)
 for q in [1.8,1.9,2,2.1,2.2]:
  ns=[22,25,27,30,33,38,41]
  R=[rr(n,q,j,.0009) for j,n in enumerate(ns)]
  c=cost(q,ns,R,i)
  for _ in range(480):
   x=ns.copy(); y=R.copy();j=random.randrange(len(x))
   if random.random()<.57:
    x[j]+=random.choice([-2,-1,1,2])
    if x!=sorted(x) or x[0]<2 or x[-1]<41:continue
    y[j]=rr(x[j],q,j,random.choice([.0001,.0003,.0009,.002]))
   else:y[j]+=random.choice([-2,2])
   v=cost(q,x,y,i)
   if v<c:ns=x;R=y;c=v
  best=min(best,c)
 print(i,best)
