"""Independent unordered enumeration. No certificate functions used.
Counts exact. Continuous density comparison uses floating point Riemann sums."""
from bisect import bisect_right
from math import isqrt,log
import sys
Y=int(sys.argv[1]) if len(sys.argv)>1 else 40_000_000
# No largest prime exceeds Y/4.
M=Y//4
s=bytearray([1])*(M+1)
s[:2]=bytes(2)
for i in range(2,isqrt(M)+1):
 if s[i]:s[i*i::i]=bytes((M-i*i)//i+1)
P=[i for i in range(2,M+1) if s[i]]
def last(num,den):
 x=Y**num;i=0
 while P[i]**den<=x:i+=1
 return i
def count(A,B,j,small,strict):
 # unique sorted factorization, multiplicities optional
 def rec(prod,i,r):
  end=B if small and r==j else len(P)
  if r==1:return max(0,bisect_right(P,Y//prod)-max(i,bisect_right(P,(Y//2)//prod)))
  tot=0
  while i<end and prod*P[i]**r<=Y:
   tot+=rec(prod*P[i],max(i+strict,B),r-1)
   i+=1
  return tot
 return rec(1,A if small else B,j)
def integrate(f,l,u):
 if u<=l:return 0.
 n=40000;w=(u-l)/n
 return w*sum(f(l+(i+.5)*w) for i in range(n))
from build6 import parts,Q
for an,ad,x,y in [(21,200,1,4),(21,200,29,100),(21,200,1,3),(21,200,7,20),(47,500,303,1000)]:
 a=an/ad;b=x/y;A=last(an,ad);B=last(x,y)
 def H(t):return log((1-b-t)/b)/(t*(1-t))
 d1=integrate(H,a,min(b,1-2*b))
 d0=integrate(H,b,1-2*b)/3 if 3*x<y else 0.
 # integrate over smallest prime first; distinct derivation via remaining unordered triples
 def rest(t):
  return integrate2(t)/t
 def integrate2(t):
  l=b/(1-t)
  if l>=1/3:return 0.
  n=600;w=(1-3*l)/n
  return w*sum(log((1-l-u)/l)/(u*(1-u)) for u in (l+w*(i+.5) for i in range(n)))/(3*(1-t))
 d4=0.
 if 1-3*b>a:
  w=(1-3*b-a)/600
  d4=w*sum(rest(a+(i+.5)*w) for i in range(600))
 _,_,I3,I4=parts(Q(485,1000),Q(an,ad),Q(x,y))
 print('production minus independently normalized I3,I4',float(I3)-d1-2*d0,float(I4)-d4)
 assert -1e-6<=float(I3)-d1-2*d0<.001 and -1e-6<=float(I4)-d4<.001
 print('a',a,'Y',Y,'b',b,'first primes',P[A],P[B],'unordered densities',d1,d0,d4,'ratio',d0/d1)
 for strict in (True,False):
  v=[count(A,B,j,m,strict) for j,m in [(3,True),(3,False),(4,True)]]
  print('squarefree' if strict else 'with multiplicity',v,'ratio',v[1]/v[0],'scaled',[round(i*2*log(Y)/Y,7) for i in v])
  if b>=1/3:assert v[1]==v[2]==0
  if b==.25:assert abs(v[1]/v[0]-d0/d1)<.04 and v[2]>0
