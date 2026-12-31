from head8 import *
from solve8 import read,dual,order,rs,val,ks,hs
def bands(E,D,m):
 # x,y in units .0001. y = .5 - width of high band
 def fee(i,j):
  x=720+i;y=5000-j
  return up(U*E/D*Q(3*log(x*9280,720*(10000-x))+8*log(10000-y,y),8*T))
 # high and low costs separate, advance frontier monotonically
 s=[];j=200
 for i in range(1,201):
  while j>=1 and fee(i,j)>=m:j-=1
  if not j:break
  s.append((i,j,m-fee(i,j)))
 assert j<200 and s[-1][0]<200
 assert fee(200,0)>m and fee(0,200)>m
 width=max(s,key=lambda t:(t[0]+t[1],t[2]))
 w=max(min(i,j) for i,j,z in s)
 print('bands total',width,'equal',w,m-fee(w,w),'high',s[0],'low',s[-1])
def check(n,c,k):
 z,R=read(n)
 if c:
  v,r=min((val(R,[h for h,i in order(r,c,k)]),r) for r in rs)
  pairs=order(r,c,k)
 else:
  r=(0,6,10,0)
  t=[19,18,17,18,14,14,14,15,11,12,11,9,9,7,6,6,4,5,3,1]+[0]*20
  pairs=sorted((h+x,i) for i,h,x in zip(ks,hs[r],t))
 v=dual(R,pairs)
 _,_,_,_,D,_,_,L,E=schedule(n)
 S,J,K,V=constants(72,200,'pair',D,L)
 G=int(U*(S-J+K-V))
 assert G==json.loads(Path('r8_'+n+'.json').read_text())['G']
 m=z-v;cost=G-m
 assert m>0
 print('row',n,c,k,'margin',m,'charges',cost,'ppm S J K V tail',*[int(m/x/10**6) for x in (S,J,K,V,Q(cost,U))],'I room',int(2*m*D/E))
 bands(E,D,m)
for t in [('T',15,27),('W',16,21),('X',17,20),('X',18,19),('Y',0,23),('X',18,20),('V',20,19)]:check(*t)
