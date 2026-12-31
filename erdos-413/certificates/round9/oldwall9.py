# Upper bound D*G on boxes. All endpoints are integers in units 1/N or 1/P.
from fractions import Fraction as Q
from math import perm
P=4000;T=10**14
U=[T];V=[0];L=[T];W=[0]
for i in range(1,P*16+1):
 j=i-P
 U.append(U[-1]+((V[j]+j-2)//(j-1) if i>3*P else 0))
 V.append(V[-1]+((U[j]+j-2)//(j-1) if i>2*P else 0))
 L.append(L[-1]+(W[j-1]//j if i>3*P else 0))
 W.append(W[-1]+(L[j-1]//j if i>2*P else 0))
N=2000
def loglo(x,y):
 assert x>=y>0
 k=0
 while x>2*y:
  y*=2;k+=1
 return k*series(2,1)+series(x,y)
def series(x,y):
 # x>=y
 w=(x-y)*T//(x+y);v=w;s=0
 for j in range(1,32,2):
  s+=v//j
  v=v*w*w//T**2
 return 2*s
assert loglo(125,16)>2*T # a>=.032
# A box [i,i+1], B box [b,b+1]. Omit boundary cells.
I={}
for b in range(500,1000):
 row=[0]*(N+1)
 for t in range(999,64,-1):
  p=max(b+1,N-b-2-t)
  z=loglo(p,b+1)*N//((t+1)*(N-t))
  row[t]=row[t+1]+(z if t<b else 2*z//3)
 I[b]=row
bounds=[]
for d in range(900,1001,4):
 mx=-10*T
 for i in range(64,d//2+1):
  u=V[(P*d+i-1)//i]
  J=0
  for b in range(i,d):
   if b>=500:
    mx=max(mx,u-(J+I[b][i+1])//2)
   if b>=i+1:
    J+=L[max(0,P*(d-b-1)//(i+1))]*d//((b+1)*(d-b))
 bounds.append((d,mx))
 print(d,mx)
# prices with exponent units /20000
scale=20000
def lower(h,y):
 lo=y;hi=scale+1
 while hi-lo>1:
  c=(lo+hi)//2
  if (c-y)*h*T<=scale*loglo(c,y):lo=c
  else:hi=c
 z=loglo(lo,y)
 return min(z**r//(T**(r-1)*perm(h,r)) if r else T for r in range((h-1)//2+1))
from functools import cache
@cache
def vals(h):return [lower(h,y) for y in range(1,701)]
prices=[i for i in range(0,601,5)]
@cache
def dual(h,j):
 z=vals(h)
 return min(v+i*j*T//(10*scale) for i,v in enumerate(z))
for start in range(7,15):
 worst=-10*T
 hh=[k+1-(k%2==0)-(k%3==0) for k in range(start,26)]
 for d,mx in bounds:
  if mx<=0:continue
  # all slots together, ignoring head
  y=(N//2-d+4)*5
  worst=max(worst,mx-max(sum(dual(h,j) for h in hh)-j*y*T//(10*scale) for j in prices))
 print("start",start,worst)

 if start==11:assert worst<0
