from pathlib import Path
from itertools import product
from functools import cache
import json,sys
U=10**12
ks=range(3,43)
mods=(5,7,11,13)
rs=list(product(*[[0]+list(range(3,p)) for p in mods]))
assert len(rs)==1485
def base(r):
 return [k+1-(k%2==0)-(k%3==0)-sum(k%p==v for p,v in zip(mods,r))-sum(k%p==0 for p in [17,19,23,29,31,37,41]) for k in ks]
hs={r:base(r) for r in rs}
def read(name,kind='exact'):
 data=json.loads(Path(__file__).with_name('f9_'+name+'.json').read_text())
 z=data['G']-data['tail']
 R=[]
 for row in data[kind]:
  a=row[:];slope=0
  for h in range(45,0,-1):
   if row[h]>=z:break
   slope=max(slope,row[h]-a[h+1],(R[-1][h]-R[-1][h+1]) if R else 0)
   a[h]=a[h+1]+slope
   assert a[h]>=row[h]
  R.append(a)
 return z,[R[i] for i in data['slots']]
def col(h):return min(46,max(0,h))
def order(r,c,K):
 return sorted((col(h+c*(k<K)),k) for k,h in zip(ks,hs[r]))
def val(R,H):return sum(r[h] for r,h in zip(R,H))
def stats(R,z):
 b0=next(i for i,v in enumerate(R[0]) if v<z)
 print('minH',b0)
 print('row constraints',[(h,R[0][h]) for h in range(b0-2,b0+3)])
 print('nonMonge',[(i,h) for i in range(1,len(R)) for h in range(b0,46) if R[i][h]-R[i-1][h]<R[i][h+1]-R[i-1][h+1]][:15])
 print('nonConvex',[(i,h) for i in range(len(R)) for h in range(b0,45) if R[i][h]+R[i][h+2]<2*R[i][h+1]][:15])
def match(a):
    n=len(a)
    u=[0]*(n+1);v=u.copy();p=u.copy();way=u.copy()
    for i in range(1,n+1):
        p[0]=i;j=0;d=[10**30]*(n+1);seen=set()
        while p[j]:
            seen.add(j);k=p[j]
            for l in range(1,n+1):
                if l in seen:continue
                x=a[k-1][l-1]-u[k]-v[l]
                if x<d[l]:d[l]=x;way[l]=j
            delta,nextj=min((d[l],l) for l in range(1,n+1) if l not in seen)
            for l in range(n+1):
                if l in seen:u[p[l]]+=delta;v[l]-=delta
                else:d[l]-=delta
            j=nextj
        while j:
            k=way[j];p[j]=p[k];j=k
    assert sorted(p[1:])==list(range(1,n+1))
    assert all(u[i+1]+v[j+1]<=a[i][j] for i in range(n) for j in range(n))
    cost=sum(a[p[j]-1][j-1] for j in range(1,n+1))
    assert cost==sum(u[1:])+sum(v[1:])
    return cost,p[1:]

def check(R,z):
 # costs can be truncated below feasibility, compare only crossed feasible assignments
 low=[]
 for i,row in enumerate(R):
  h=next(h for h,x in enumerate(row) if x<z)
  low.append(h)
  assert all(x>=y for x,y in zip(row[h:],row[h+1:]))
  assert all(row[t]-row[t+1]>=row[t+1]-row[t+2] for t in range(h,45))
  if i:
   assert low[i-1]<=h
   assert all(row[t]-row[t+1]>=R[i-1][t]-R[i-1][t+1] for t in range(h,46))
 return low
def dual(R,pairs):
 m=[[row[h] for row in R] for h,k in pairs]
 v,p=match(m)
 assert v==val(R,[h for h,k in pairs])
 return v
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
def scan(names):
 tables={}
 best=(999,)
 for n in names:
  z,R=read(n)
  tables[n]=(z,R)
  t,c,r,h,p=solve(n)
  best=min(best,(t,c-z,n,r,h,p))
 print('BEST',best)
 def cost(C,K):
  return min((val(R,[h for h,k in order(r,C,K)])-z,n,r) for n,(z,R) in tables.items() for r in rs)
 def report(C,K,prefix='cap'):
  v,n,r=cost(C,K)
  z,R=tables[n];pairs=order(r,C,K)
  assert dual(R,pairs)==z+v and v<0
  print(prefix,C,K,n,r,'margin',-v,'charges',json.loads(Path('f9_'+n+'.json').read_text())['G']+v,'slots',[k for h,k in pairs])
 K=43
 for C in range(0,47):
  if K==43 and cost(C,K)[0]>=0:continue
  start=K
  while K>3 and cost(C,K-1)[0]<0:K-=1
  if K!=start or C==13:report(C,K)
  if K<=18 and cost(46,K-1)[0]>=0:break
 print('free test',K-1,cost(46,K-1))
 report(17,19,'reg');report(46,18,'saturated');report(21,18,'reg');report(16,20,'reg')
if __name__=='__main__': scan(sys.argv[1:])
