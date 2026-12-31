from build6 import *
from bisect import bisect_right
Y=40000000
b=bytearray(b'\1')*(Y+1)
b[:2]=bytes(2)
for i in range(2,isqrt(Y)+1):
 if b[i]:b[i*i::i]=bytes((Y-i*i)//i+1)
p=[i for i in range(2,Y+1) if b[i]]
pi=lambda t:bisect_right(p,t)
N=pi(Y)-pi(Y//2)
def cut(x):
 l,r=0,Y
 while r-l>1:
  m=(l+r)//2
  if m**1000<=Y**x:l=m
  else:r=m
 return l
def count(a):
 t=cut(a)
 ordered=sortedcount=0
 for i in p[pi(t):pi(Y//t)]:
  l=Y//(2*i);h=Y//i
  ordered+=max(0,pi(h)-pi(max(t,l)))-int(l<i<=h)
  if h>i:sortedcount+=pi(h)-pi(max(l,i))
 assert ordered==2*sortedcount
 return sortedcount
for lo,hi in [(72,92),(120,200),(360,500),(450,500),(480,500)]:
 C=count(lo)-count(hi)
 upper=Q(log(hi*(1000-lo),lo*(1000-hi)),T)
 print(lo,hi,C,'ratio ppm',10**6*C//N,'limit upper ppm',up(10**6*upper))
print('prime normalizer',N)
