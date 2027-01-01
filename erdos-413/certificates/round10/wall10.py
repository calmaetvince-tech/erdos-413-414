import build6 as b
from head8 import edges,weight,spec,combinations_with_replacement,Counter,np,factorial
from math import perm
from fractions import Fraction as Q
T=b.T
N=500
def triples():
 c,F,W,H=spec(72,200,'pair')
 e=edges(c,30000);G=0;Z=10**9
 for C in combinations_with_replacement(range(3),3):
  v=weight(C,F,W,H)
  if v<=0:continue
  total=0;den=1
  for i,t in Counter(C).items():
   den*=factorial(t)
   q=list(C);q.remove(i);x,y=q
   u=np.arange(e[x],e[x+1],dtype=np.int64)
   vv=np.arange(e[y],e[y+1],dtype=np.int64)
   S=np.r_[0,np.cumsum(Z//(vv+1))]
   bot=30000-e[i+1]-u-e[y]
   top=30000-e[i]-u-e[y]-1
   total+=t*sum(map(int,(Z//(u+1))*np.maximum(0,S[top.clip(0,len(vv))]-S[bot.clip(0,len(vv))])))
  G+=Q(total*v,8*den*Z**2)
 return G
pen=triples()
def bound(d):
 n=30000;a=2160;c=6000;D=d*60
 J=sum((5 if i<c else 3)*b.AL[(D-i-1)*b.P//a]*D//((i+1)*(D-i)) for i in range(a,10000))
 K=0
 for i in range(2*a,min(D-2*a,2*c)):
  x=max(a,i-c);y=min(c,i+1-a)
  if y<=x:continue
  g=b.log(y,x)+b.log(i-x,i-y)
  K+=-(-g*b.BU[-(-(D-i)*b.P//a)]*D//(i*(D-i-1)*T))
 return b.BU[-(-D*b.P//a)]-J//8+(K+7)//8-int(pen*T)
bounds=[(d,bound(d)) for d in range(225,251,1)]
print('upper boxes',bounds,'triples lower',int(pen*T))
assert all(x<0 for d,x in bounds if d<=220)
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
# prices with exponent units /20000
scale=20000
from functools import cache
assert bounds[0][1]<0
@cache
def opt(y):
 return [(v,loglo(v,y)) for v in range(1000,9001,250)]
def lower(h,y):
 best=0
 for v,z in opt(y):
  g=scale*z-h*(v-y)*T
  if g<=0:break
  # variance of sum divided by squared gap (mu times scale units)
  var=h*((v*v-y*y)*T*z-2*(v-y)**2*T*T)
  # z lower log, use upper in variance numerator
  var+=h*(v*v-y*y)*T*(b.log(v,y)-z)
  assert var>=0
  r=max(0,h-z//T)
  best=max(best,(z**r*T*2*g*g)//(T**r*perm(h,r)*(2*g*g+var)))
 return best
from functools import cache
@cache
def vals(h):return [lower(h,y) for y in range(1,801)]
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
  y=(N//2-d+1)*20
  worst=max(worst,mx-max(sum(dual(h,j) for h in hh)-j*y*T//(10*scale) for j in prices))
 print("start",start,worst)
