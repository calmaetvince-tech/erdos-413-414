from front9 import *
from bands9 import schedule,constants
names='PQRSTUVWXYZ'
@cache
def table(n):
 d=json.load(open(('extra_' if n in 'PW' else 'fine_' if n in 'WYVPQ' else 'cost_')+n+'.json'))
 z=d['G']-d['tail']
 R=[d['exact'][i] for i in d['slots']]
 # lower relaxation by diminishing returns
 L=[a.copy() for a in R]
 nxt=[10**18]*46
 for a in reversed(L):
  f=next(i for i,v in enumerate(a) if v<z)
  last=10**18
  for i in range(f,46):
   last=nxt[i]=min(nxt[i],last,a[i]-a[i+1])
   assert last>=0
  for i in range(45,f-1,-1):a[i]=a[i+1]+nxt[i]
 assert all(x<=y for a,b in zip(L,R) for x,y in zip(a,b))
 check(L,z)
 return z,R,L
def read(n):
 z,R,L=table(n)
 return z,L
def solve(n):
 z,R=read(n)
 low=check(R,z)
 print('schedule',n,'available',z,'low',low)
 import heapq
 best=(999,)
 for r,hh in hs.items():
  pairs=sorted((h,k) for k,h in zip(ks,hh))
  H=[max(h,f) for (h,k),f in zip(pairs,low)]
  V=val(R,H)
  def item(i):
   h=H[i]
   return (R[i][h+1]-R[i][h] if h<46 else 0,-i)
  heap=[item(i) for i in range(len(ks))]
  heapq.heapify(heap)
  while V>=z:
   cost,j=heapq.heappop(heap)
   assert cost<0
   H[-j]+=1; V+=cost;heapq.heappush(heap,item(-j))
  assert H==sorted(H)
  t=[0]*40
  for (h,k),u in zip(pairs,H):t[k-3]=u-h
  best=min(best,(sum(t),V,r,t,[(u,k) for u,(_,k) in zip(H,pairs)]))
 total,V,r,t,pairs=best
 assert dual(R,pairs)==V
 print('total',total,'margin',z-V,'res',r,'profile',t,'slots',[k for h,k in pairs])
 def cost(c,K):
  return min((val(R,[h for h,k in order(r,c,K)]),r) for r in rs)
 return (total,V,r,t,pairs)

@cache
def opt(c,K):
 best=(10**20,)
 for n in names:
  z,R,L=table(n)
  for r in rs:
   pairs=order(r,c,K)
   best=min(best,(sum(a[h] for a,(h,k) in zip(L,pairs))-z,n,r))
 return best
@cache
def sn(n):
 *_,D,a,b,L,E=schedule(n)
 return constants(72,200,'split160',D,L)
def report(n,r,pairs,label):
 z,R,_=table(n)
 v,idx=match([[row[h] for row in R] for h,k in pairs])
 m=z-v
 S,J,K,V=sn(n)
 g=json.load(open('cost_'+n+'.json'))['G']
 assert int((S-J+K-V)*U)==g
 print('ROW',label,n,r,'margin',m,'cost',g-m,'ppm',*[int(m/x/10**6) for x in (S,J,K,V)],10**6*m//(g-m),'slots',[pairs[i-1][1] for i in idx])
 assert m>0
if __name__=='__main__':
 t,v,n,r,p,x=min((t,v-table(n)[0],n,r,p,x) for n in names for t,v,r,p,x in [solve(n)])
 print('BEST',t,n,p)
 report(n,r,x,'graded')
 print('cap13',opt(13,43));assert opt(13,43)[0]>=0
 K=43
 for c in range(14,47):
  if K==43 and opt(c,K)[0]>=0:continue
  start=K
  while K>3 and opt(c,K-1)[0]<0:K-=1
  if K!=start:
   v,n,r=opt(c,K)
   report(n,r,order(r,c,K),(c,K))
   print('exclusions at lower cap and earlier start',opt(c-1,K),opt(c,K-1))
  if K<=18 and opt(46,K-1)[0]>=0:break
 for K in [17,16]:print('saturated deficit lower',K,opt(46,K))
 for c,K,n,r in [(20,18,'Q',(0,3,6,4)),(21,18,'Q',(0,3,6,12)),(16,19,'W',(0,4,7,0)),(15,21,'V',(0,6,9,0))]:
  report(n,r,order(r,c,K),('old',c,K))
 r=(0,6,10,0)
 t=[18,17,16,17,13,13,12,13,10,11,10,8,8,6,5,5,3,4,2]+[0]*21
 report('Y',r,sorted((u+x,i) for i,u,x in zip(ks,hs[r],t)),'old191')
