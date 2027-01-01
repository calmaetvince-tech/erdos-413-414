# Floating lattice interpolation of the continuous, fixed policy. No certified arithmetic.
import numpy as np, json, math
from cert6 import schedule
from scipy.integrate import cumulative_trapezoid
from numba import njit
@njit(cache=True)
def evaluate(P,s,mass,M):
 N=(2000 if len(P)==47 else 4000)*M
 H=len(s)-1
 V=np.zeros((47,H+1))
 for h in range(len(P)):
  for i in range(H+1):
   idx=0 if not i else min(i//M+1,P.shape[1]-1)
   r,B=P[h,idx]
   if not r:
    V[h,i]=s[i];continue
   b=B*M
   k=max(1,r)
   den=-r if r<0 else b-k*(N-i)/h
   if r>0:
    for l in range(k):den*=h-l
   assert den>0
   acc=0.
   for j in range(min(b,H-i)+1):
    acc+=mass[k-1,j]*V[h-k,i+j]*(1 if r<0 else b-j)
   V[h,i]=acc/den
 return V[:,0]
def check(name,j,M,base):
 Y,q,_,_,D,_,_,L,E=schedule(name)
 P=np.load(('actions_' if base==2000 else 'fine_')+name+'.npz')['p'][j]
 H=(P.shape[1]-1)*M
 s=np.arange(H+1)/(base*M)
 # solve delay ODE by trapezoids
 u=np.arange(900001)/100000
 A=np.ones_like(u);B=np.zeros_like(u)
 def delay(f,k):
  return np.r_[np.zeros(k),cumulative_trapezoid(f[k-100000:-100000]/(u[k:]-1),dx=.00001,initial=0)]
 for _ in range(5):B=delay(A,200000);A=1+delay(B,300000)
 v=float(D)-s
 stop=float(E)*(3*np.interp(v/.072,u,A)+5)/(8*v)
 y=float(1/(Y*q**j))*base*M
 a=np.maximum(y,np.arange(H));b=np.maximum(a,np.arange(1,H+1))
 z=np.log(b/a);right=b-a-np.arange(H)*z
 w=np.r_[z-right,0]+np.r_[0,right]
 from scipy.signal import fftconvolve
 w2=fftconvolve(w,w)[:H+1]
 w3=fftconvolve(w2,w)[:H+1]
 return evaluate(P,stop,np.array([w,w2,w3]),M)
for n,j in [('Q',0),('X',0),('W',2)]:
 x=check(n,j,2,2000);y=check(n,j,5,2000)
 if n!='X':
  for a,b in [(x,check(n,j,1,4000)),(y,check(n,j,3,4000))]:a[:29]=np.minimum(a[:29],b[:29])
 tab=json.load(open(('cost_' if n=='X' else 'fine_')+n+'.json'))['exact'][j]
 for h in range(1,47):
  print(n,j,h,tab[h],f'{x[h]:.10g}',f'{y[h]:.10g}',f'{tab[h]/1e12/y[h]-1:.7g}')
