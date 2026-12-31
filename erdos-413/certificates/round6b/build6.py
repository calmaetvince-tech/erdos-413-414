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
 assert d==D*M and l==a*M and v==b*M and 4*v>=M and l<v<d and a<D/2 and D/a<6
 J=sum(-(-AU[-(-(d-i)*P//l)]*M//(i*(d-i-1))) for i in range(l,v))
 # one-small triples and all-large triples
 # The outside factor is E/(2D). Unordered density delta enters as 2*weight*delta.
 def triple(i,num,den):
  return -(-num*log(M-v-i,v)*M//(den*i*(M-i-1)))
 one=sum(triple(i,1,1) for i in range(l,min(v,M-2*v)))
 zero=sum(triple(i,2,3) for i in range(v,M-2*v))
 I=one+zero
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
# Common certified analysis. Reexport generator only when run as a script.
if __name__=='__main__':
 from cert6 import generate
 generate(sys.argv[1:])
