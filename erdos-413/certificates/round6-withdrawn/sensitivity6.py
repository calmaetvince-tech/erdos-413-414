from solve6 import *
from fractions import Fraction as Q
def show(n,c,K,profile=None):
 z,R=read(n)
 data=json.loads(Path(__file__).with_name('r6_'+n+'.json').read_text())
 low=check(R,z)
 if profile is not None:
  r,t=profile
  pairs=sorted((h+x,k) for k,h,x in zip(ks,hs[r],t+[0]*40))
 else:
  v,r=min((val(R,[h for h,k in order(r,c,K)]),r) for r in rs)
  pairs=order(r,c,K)
 v=dual(R,pairs)
 M=z-v
 total=v+data['tail']
 D=Q(477,1000) if n=='G' else Q(475,1000) if n=='B475' else Q(485,1000) if n=='B485' else Q(48,100)
 print(n,c,K,r,'net',M,'charge',total,'relative ppm',M*10**6//total,'J increase',int(2*M*Q(999,1000)),'I increase',int(2*M*D*Q(999,1000)))
 if M>0:print('order',[k for h,k in pairs])
for n in list('ABCDEFGHI')+['old','B475','B485']:
 z,R=read(n)
 check(R,z)
 # free shifts before 17; match exact shifts with strongest slots
 x=min(val(R,sorted(map(col,h[14:]))) for h in hs.values())
 print('free17',n,z-x)
 assert x>=z
for n,c,K in [('E',15,22),('F',16,20),('E',17,19),('D',23,18),('I',25,18),('B475',15,23),('B',15,23),('B485',15,23),('B475',24,18),('B',24,18),('B485',24,18)]:
 show(n,c,K)
t=[19,18,17,17,15,14,13,14,10,11,9,9,8,6,5,5,3,3,3,0,0,1]
assert sum(t)==200
show('C','graded',25,((0,0,10,0),t))
