import numpy as np
from build6 import *
def sim(Y=4341,a=.072,D=.486,N=1000):
 n=int(D*N)-3
 c=np.log((np.arange(n)+1)/np.maximum(np.arange(n),N/Y)).clip(0)
 A0=np.array(AU)*1./T
 d=D-np.arange(n)/N
 F=(3*np.interp(d/a*P,np.arange(len(A0)),A0)+5)/8/d
 F0=F.copy()
 mass=[np.array([1.])]
 for i in range(12):mass.append(np.convolve(mass[-1],c)[:n])
 i=np.arange(n)[:,None]
 for h in range(1,26):
  m=F0.copy()
  for r in range(1,min(11,int(h*.5)+1)):
   j=np.arange(n)
   x=Fs[h-r] if h>r else F0
   A1=np.r_[x,np.zeros(n)][i+j]*mass[r]
   v=np.cumsum(np.cumsum(A1,axis=1),axis=1)
   den=j+1-r*(N-i)/h
   m=np.minimum(m,np.min(np.where((den>0)&(j+1+i<n),v/np.maximum(.00001,den)/perm(h,r),10000),axis=1))
  if h==1:Fs=[F0]
  Fs.append(m)
  if h>=14:print(h,m[0])
sim()
