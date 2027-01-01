from cert6 import *
import numpy as np
from pathlib import Path
from functools import cache
assert __debug__
# scale convolution weights to sum ~10^9, values < 2 *10^9. Upward rounding.
Z=10**9
def powers(y,M,N,R,step):
 z=[0 if Q(i+1,N)<=y else log((i+1)*y.denominator,max(N*y.numerator,i*y.denominator)) for i in range(M)]
 # pack powers in integer base 2^192
 def pack(z):
  return int.from_bytes(b''.join(i.to_bytes(24,'little') for i in z),'little')
 z0=pack(z);p=[T];out=[]
 for r in range(1,R+1):
  assert sum(p)*sum(z)<2**192
  t=((pack(p)*z0)&((1<<(192*M))-1)).to_bytes(24*M,'little')
  p=[-(-int.from_bytes(t[i:i+24],'little')//T) for i in range(0,len(t),24)]
  v=[sum(p[i:i+step]) for i in range(0,M,step)]
  tot=sum(v)
  b=np.array([-(-x*Z//tot) for x in v],dtype=np.int64)
  assert int(b.sum())<=Z+len(b)
  out.append((r,tot,b))
 return out
def solve(y,D,E,eta=Q(72,1000),cuts=None,N=1000,n=1000,gap=1,limit=32):
 if cuts is None:cuts=[(eta,Q(3,8)),(Q(1,5),Q(5,8))]
 assert n==N and sum(w for a,w in cuts)==1 and N%n==0
 R=int((D-Q(gap,1000))*n)
 rho=Q(R,n);assert D-rho>=Q(1,1000)
 def stop(i):
  u=D-Q(i,n)
  return up(Z*E*u*sum(w*A(u/a) for a,w in cuts)/u)
 s=np.array([stop(i) for i in range(R)],dtype=np.int64)
 assert 0<min(s)<=max(s)<2*Z and int(max(s))*(Z+R)<2**62
 P0=powers(y,R*(N//n),N,3,N//n)
 arr=[s];rows=[10*U];actions=[]
 for h in range(1,limit+1):
  v=s.copy();first=10*U;arg=0
  for r,total,b in P0:
   if r*n>=R*h:break
   den=perm(h,r)*Z*Z*T
   ext=arr[h-r].copy()
   for off in range(1,r+1):np.maximum(ext[:-off],arr[h-r][off:],out=ext[:-off])
   t=np.arange(R,dtype=np.int64)
   dnum=D.numerator*n-D.denominator*t
   for gap in (1,25,60,100,145,190,230,270,310,345):
    B=int((D-Q(gap,1000))*n)
    if r*n>=B*h:break
    m=(B*h-r*n-1)//(h-r)
    # m may be zero when only root passes
    integrand=-(-(ext[:B]*(B-t[:B])*D.denominator)//dnum[:B])
    dot=np.convolve(integrand[::-1],b[:B])[B-max(m,1):B][::-1]
    f=int(dot[0])*total*h*n*U
    g=den*(B*h-r*n)
    if -(-f//g)<first:first=-(-f//g);arg=(r,B)
    if h==limit:continue
    for i,x in enumerate(dot[:m]):
     g=den*((B-i-1)*h-r*(n-i-1))*D.denominator
     f=int(x)*total*Z*h*(D.numerator*n-D.denominator*(i+1))
     if f<g*int(v[i]):v[i]=-(-f//g)
  arr.append(v)
  rows.append(first);actions.append(arg)
 return rows,actions
def load(n):return json.loads(Path('r8_'+n+'.json').read_text())
def make(n):
 Y,q,_,_,D,a,b,L,E=schedule(n)
 data=load(n);z=[];ar=[]
 for j,row in enumerate(data['exact']):
  y=1/(Y*q**j)
  new,r=solve(y,D,E)
  z.append(list(map(min,row,new))+row[len(new):]);ar.append(r)
  print(n,j,z[-1][16:22])
 data.update(exact=z,orders=ar)
 Path('d9_'+n+'.json').write_text(json.dumps(data,separators=(',',':')))
if __name__=='__main__':
 for n in sys.argv[1:]:make(n)
