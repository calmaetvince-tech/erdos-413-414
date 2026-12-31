from solve6 import *
from cert6 import schedule,parts,head,up
from fractions import Fraction as Q
def show(n,c,K,graded=None):
 z,R=read(n)
 if graded:
  t=graded+[0]*(40-len(graded));r=(0,6,10,0)
  assert sum(t)==222
  pairs=sorted((x+h,k) for k,h,x in zip(ks,hs[r],t))
 else:
  v,r=min((val(R,[h for h,k in order(r,c,K)]),r) for r in rs)
  pairs=order(r,c,K)
 v=dual(R,pairs)
 data=json.loads(Path(__file__).with_name('r6_'+n+'.json').read_text())
 cost=v+data['tail'];m=z-v
 Y,q,_,_,D,a,b,L,E=schedule(n)
 assert int(head(D,a,b,L,E)*U)==data['G'] and m>0
 f,J,I,K4=parts(D,a,b)
 print(n,c,K,r,'net',m,'charges',cost,'ppm',10**6*m//cost,'J-room',int(2*m/E),'I-room',int(2*m*D/E),'zero-density-room',int(m*D/E))
 print('order',[k for h,k in pairs])
 print('net after 0.5%,1%,5%,10% charge inflation',[m-up(cost*Q(i,1000)) for i in [5,10,50,100]])
for n in ['old']+list('PQRSTUVWXYZ'):
 z,R=read(n)
 check(R,z)
 # sorted feasible matching lower test when shifts 3..17 are entirely free
 x=min(val(R,sorted(map(col,h[15:]))) for h in hs.values())
 print('free18',n,z-x)
 assert x>=z
for n,c,K in [('W',16,22),('W',17,21),('X',18,20),('V',19,19),('V',20,19),('V',21,19),('V',22,19)]:show(n,c,K)
show('Y','graded',25,[20,19,18,19,15,15,14,15,11,12,11,9,9,7,6,6,4,5,3,2,1,1])
