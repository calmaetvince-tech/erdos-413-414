from front9 import *
from bands9 import schedule,constants
from solve8 import read as old
import solve9
names='PQRSTUVWXYZ'
def compare(c,k,n,r):
 z,R=read(n)
 if c==0:
  t=[18,17,16,17,13,13,12,13,10,11,10,8,8,6,5,5,3,4,2]+[0]*21
  pairs=sorted((u+x,i) for i,u,x in zip(ks,hs[r],t))
  assert sum(t)==191
 else:pairs=order(r,c,k)
 v=dual(R,pairs)
 d=json.loads(Path('f9_'+n+'.json').read_text())
 *_,D,a,b,L,E=schedule(n)
 m=z-v;cost=d['G']-m
 assert m>0
 S,J,K,V=constants(72,200,'split160',D,L)
 assert int((S-J+K-V)*U)==d['G']
 print('profile',c,k,n,'margin',m,'cost',cost,'ppm S J K V charges',*[int(m/x/10**6) for x in (S,J,K,V)],10**6*m//cost)
 print('three185 alternative margin',m+d['heads']['three185']-d['G'])
 if c and (c,k) in [(17,19),(16,20),(46,18),(21,18),(20,18)]:
  def trial(reader):
   def attempt(label):
    budget,T=reader(label)
    return max((budget-val(T,[i for i,j in order(t,c,k)]),label,t) for t in rs)
   return max(map(attempt,names))
  x=trial(old);y=trial(solve9.read)
  print('Round8',x,'adaptive',y,'gain',y[0]-x[0])
  q,R0=old(n)
  print('same witness previous margin',q-val(R0,[i for i,j in pairs]),'new adaptive at same slots',m-d['G']+old(n)[0]+d['tail'])
for t in [(15,21,'V',(0,6,9,0)),(16,19,'W',(0,4,7,0)),(20,18,'Q',(0,3,6,4)),(21,18,'Q',(0,3,6,12)),(17,19,'V',(3,4,7,0)),(16,20,'W',(4,5,7,0)),(46,18,'P',(0,3,6,3)),(0,22,'Y',(0,6,10,0))]:compare(*t)
