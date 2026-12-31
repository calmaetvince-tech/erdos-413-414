from build6 import *
from cert6 import schedule
from itertools import combinations,combinations_with_replacement
from collections import Counter
import numpy as np
from pathlib import Path
assert __debug__
# use thousandths except code 333 = 1/3
def cut(x):return Q(1,3) if x==333 else Q(x,1000)
def edges(c,N):
 e=[cut(x)*N for x in c]
 assert all(i.denominator==1 for i in e)
 return list(map(int,e))
@cache
def poly(group,c,N):
 # coefficients times Z. left endpoints and ceiling log masses
 Z=10**8
 if not group:return np.array([Z],dtype=np.int64)
 h=group[-1];l,r=edges(c[h:h+2],N)
 a=poly(group[:-1],c,N)
 v=np.arange(l,r,dtype=np.int64)
 b=(Z+v-1)//v
 assert min(a)>=0 and int(max(a))*int(sum(map(int,b)))<2**62
 return (np.convolve(a,b)[:N]+Z-1)//Z
def density(C,c):
 # Unordered density via deleting one exponent using sum t=1.
 N=120000 if len(C)==3 else 3000
 e=edges(c,N)
 den=mathprod(factorial(v) for v in Counter(C).values())
 val=Q(0)
 for h,num in Counter(C).items():
  G=list(C);G.remove(h)
  l=N-e[h+1]-len(G)-sum(e[i] for i in G)
  r=N-e[h]-sum(e[i] for i in G)
  if len(G)==2:
   x,y=G
   u=np.arange(e[x],e[x+1],dtype=np.int64)
   v=np.arange(e[y],e[y+1],dtype=np.int64)
   Z=10**10
   H=np.r_[0,np.cumsum((Z+v-1)//v)]
   ix=u-e[x]
   w=H[(r+1-ix).clip(0,len(v))]-H[(l-ix).clip(0,len(v))]
   assert int(w.max())*int(((Z+u-1)//u).max())<2**62
   val+=num*Q(sum(map(int,w*((Z+u-1)//u))),Z**2)
  else:
   v=poly(tuple(G),c,N)
   val+=num*Q(sum(map(int,v[max(0,l):r+1])),10**8)
 return val/den
from math import prod as mathprod
def single(l,r,a,d,N):
 return Q(sum(-(-AU[-(-(d-i)*P//a)]*N//(i*(d-i-1))) for i in range(l,r)),T)
def pair(l,r,v,w,a,d,N,L,E):
 # integrate by sum s. For whole s cell, shorten common inner interval.
 z=0
 for i in range(l+v,min(r+w,d-2*a)):
  x=max(l,i+1-w);y=min(r,i-v)
  if y<=x:continue
  # lower integral log(y(i+1-x)/(x(i+1-y)))/(i+1) times N
  def low(t,u):
   h=(t-u)*T//(t+u);p=h;b=0
   for j in range(1,24,2):
    b+=p//j;p=p*h*h//T**2
   return 2*b
  g=low(y,x)+low(i+1-x,i+1-y)
  mult=BL[(d-i-1)*P//a]-up(L*E*AU[-(-(d-i)*P//a)])
  z+=max(0,mult)*g*N//((i+1)*(d-i)*T)
 return Q(z,T)

def spec(a,c,mode):
 if mode=='cai':return (a,120,c,277,333,1000),(6,2,0,0,0),(4,4,2,2,0),{(0,0):2,(0,1):2}
 if mode=='wu':return (a,120,c,333,1000),(6,2,0,0),(4,4,2,0),{(0,0):2,(0,1):2}
 if mode=='basic':return (a,c,1000),(8,0),(4,0),{}
 return (a,c,333,1000),(8,0,0),(5,3,0),{(0,0):2}
def weight(C,F,W,H):
 v=sum(t for i,t in enumerate(F) if C[0]>=i)-sum(W[i] for i in C)+sum(H.get(ij,0) for ij in combinations(C,2))
 b=Counter(C)
 v2=sum(t for i,t in enumerate(F) if not sum(b[j] for j in range(i)))-sum(W[i]*x for i,x in b.items())+sum(t*(b[i]*b[j] if i!=j else b[i]*(b[i]-1)//2) for (i,j),t in H.items())
 assert v==v2
 return v
@cache
def switched(a,c,mode):
 e,F,W,H=spec(a,c,mode)
 l=edges(e,3000)
 res=0;rows=[]
 for j in range(1,3000//l[0]+1):
  for C in combinations_with_replacement(range(len(W)),j):
   if sum(l[i] for i in C)>=3000 or sum(l[i+1] for i in C)<3000:continue
   v=weight(C,F,W,H)
   if mode=='cai' and 0 not in C:v-=2*C.count(2)
   if j<=2:assert v<=8
   delta=density(C,e) if j>=3 and v>0 else Q(0)
   cost=delta*v/8
   assert v-8*max(0,v)*(j>=3)//8<=8*(j<3)
   res+=cost
   rows.append([C,v,str(delta)])
 poly.cache_clear()
 return res,rows
@cache
def constants(a,c,mode,D,loss,N=60000):
 E=1/(1-loss)
 e,F,W,H=spec(a,c,mode);ee=edges(e,N)
 d=int(D*N);assert d==D*N
 S=sum(t*(B(D/cut(e[i]))-loss*E*A(D/cut(e[i])))/D for i,t in enumerate(F) if t)/8
 J=sum(E*w*single(ee[i],ee[i+1],ee[0],d,N) for i,w in enumerate(W) if w)/8
 if mode=='cai':J+=E*single(ee[2],ee[3],ee[1],d,N)/4
 K=sum(w*pair(*ee[i:i+2],*ee[j:j+2],ee[0],d,N,loss,E)/(1+(i==j)) for (i,j),w in H.items())/8
 V=E*switched(a,c,mode)[0]/D
 return tuple(map(Q,(S,J,K,V)))
def report(a,c,mode,D,L):
 S,J,K,V=constants(a,c,mode,D,L)
 g=S-J+K-V
 print(a,c,mode,'D,loss',D,L,'S J K V',int(U*S),up(U*J),int(U*K),up(U*V),'G',g*U//1)
 return g
if __name__=='__main__':
 for d in [Q(486,1000),Q(1,2)]:
  for a,b in [(100,Q(1,3)),(96,Q(303,1000))]:
   g=head(d,cut(a),b,Q(0),Q(1))
   print('classical',a,b,d,g*U//1,4*g*U//1)
 for n in ('X','V'):
  _,_,_,_,D,a,b,L,E=schedule(n)
  assert int(U*head(D,a,b,L,E))==json.loads(Path('r6_'+n+'.json').read_text())['G']
  print('regression',n,int(U*head(D,a,b,L,E)))
  if n=='X':
   report(96,303,'basic',D,L)
   report(75,275,'wu',D,L)
   report(75,272,'cai',D,L)
   for a,c in [(72,200),(74,200),(76,200),(78,190),(80,190),(82,190)]:report(a,c,'pair',D,L)
