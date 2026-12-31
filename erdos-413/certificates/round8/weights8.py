from head8 import *
from itertools import product
# Wu 4.2 columns. Superscript cut p_(j-1) means first j-1 factors, then any later one.
def slack(n):
 a,b,c,d=n
 z='A'*a+'B'*b+'C'*c+'D'*d
 def pref(patterns):
  return sum(z[:len(t)-1]==t[:-1] and z[i]==t[-1] for t in patterns.split() for i in range(len(t)-1,len(z)))
 ga=[4+(a==0),-sum(n),-a-b,-a-b-c,(a+b)*(a+b-1)//2,a*c,pref('AA'),pref('AB'),pref('BBB BBC BCC CCC'),pref('BBC BBD'),pref('BCC'),pref('AAD'),pref('ABC ABD'),pref('ACC ACD ADD'),pref('BCD'),pref('CCCC'),pref('CCCD'),pref('CCDD'),pref('BDDD'),pref('CDDDD'),pref('DDDDDD')]
 return sum(ga)-5*(not z)
def check():
 for n in product(range(7),repeat=4):
  assert slack(n)>=0,n
  for i,t in enumerate(n):
   if t==6:
    m=list(n);m[i]+=1
    assert slack(m)>=slack(n),(n,i)
 print('Wu 4.2 combinatorial test passed',7**4)
def simple():
 _,_,_,_,D,a,b,L,E=schedule('X')
 for end in (296,300,303,306):
  e=(96,200,end,1000);l=edges(e,3000)
  costs={}
  for j in range(3,6):
   for C in combinations_with_replacement(range(3),j):
    if sum(l[i] for i in C)>=3000 or sum(l[i+1] for i in C)<3000:continue
    if sum(i<2 for i in C)<=2:costs[C]=density(C,e)
  N=60000;d=int(D*N)
  t=edges(e,N)
  J=[single(t[i],t[i+1],t[0],d,N) for i in range(2)]
  best=None
  for i,j in product(range(6,11),repeat=2):
   W=(Q(i,16),Q(j,16),0)
   V=sum(v*max(0,1-sum(W[h] for h in C)) for C,v in costs.items())
   S=(B(D/a)-L*E*A(D/a))/D
   G=S-E*(V/D+sum(u*v for u,v in zip(J,W)))
   best=max(best or (G,i,j),(G,i,j))
  print('cut, best G, weights/16',end,int(U*best[0]),best[1:])
check()
simple()
