from head8 import report,switched
from cert6 import *
from pathlib import Path
def build(name):
 Y,q,n,g,D,a,b,L,E=schedule(name)
 slot=slots(name)
 a=Q(72,1000)
 G=report(72,200,'pair',D,L)
 # Upper envelope on allowed prime/semiprime types.
 def AF(t):return (3*A(t/a)+5)/8
 # k>=43 uniform. h = min(k+1-s_k,40+isqrt(k)), s_k<=6+floor(log_17 k)
 rho=Q(12,25) if name=='old' else Q(47,100)
 mul=Q(33,10) if name in new else Q(3)
 assert D-rho>Q(1,Y) and E*AF(D)/rho<mul
 def mu(j):
  v=rho*Y*q**j
  return Q(log(v.numerator,v.denominator)+1,T)
 tail=0
 for k in range(43,2500):
  s=6
  while 17**(s-5)<=k:s+=1
  if name in ('V','W','X','Y','Z'):s-=int(k%2!=0)+int(k%3!=0)
  h=min(k+1-s,40+isqrt(k))
  m=mu(slot(k))
  r=2*h//5 if name in ('V','W','X','Y','Z') else h//3
  tail+=up(U*mul*m**r/(perm(h,r)*(1-r/(rho*h))))
 # for k>=2500 use j<=1+3 log(k/n) for eventual count n*g**j
 assert g**3>sum(Q(1,factorial(i)) for i in range(12))+Q(2,factorial(12))
 nn=7 if name=='old' else n
 # old schedule needs k not k-1. Bound is valid for both.
 assert 0<nn<100 and q<=Q(13,5)
 x0=Q(2500,1)/nn
 bound=mu(1)+Q(log(q.numerator,q.denominator),T)*3*Q(log(x0.numerator,x0.denominator),T)
 assert bound<Q(36*89,100) and (name not in new or new[name][2][-1]<2400)
 x=Q(54,100)
 assert mul/(1-1/(3*rho))<12
 tail+=up(U*36*x**30*(105/(1-x)+6*x/(1-x)**2))
 print('tail upper',tail)
 H=46
 # contribution for each integer h, each slot. All costs in units 1/U.
 grid=4000
 gaps=[1,3,5,8,12,16,20,25,30,40,50,65,80,100,120]
 rhos=[D-Q(x,1000) for x in gaps]
 if name=='old':rhos.insert(0,Q(48,100))
 assert D-max(rhos)>Q(1,Y)
 M=up(grid*max(rhos))
 W=[]
 for rho0 in rhos:
  W.append([up(T*(rho0-Q(i,grid))*AF(D-Q(i,grid))/(D-Q(i,grid))) for i in range(up(grid*rho0))])
 def pack(z):
  return int.from_bytes(b''.join(i.to_bytes(24,'little') for i in z),'little')
 out=[];fixed=[];crude=[]
 for j in range(slot(42)+1):
  y=1/(Y*q**j)
  assert isinstance(y,Q)
  z=[0 if Q(i+1,grid)<=y else log((i+1)*y.denominator,max(grid*y.numerator,i*y.denominator)) for i in range(M)]
  z0=pack(z);p=[T];nums=[]
  for r in range(1,16):
   assert sum(p)*sum(z)<2**192
   t=((pack(p)*z0)&((1<<(192*M))-1)).to_bytes(24*M,'little')
   p=[-(-int.from_bytes(t[i:i+24],'little')//T) for i in range(0,len(t),24)]
   nums.append([sum(x*y for x,y in zip(p,w)) for w in W])
  def row(h,single):
   if h<2:return U*10
   best=10*U
   for r,V in enumerate(nums,1):
    if r*2>=h:break
    for i,w in enumerate(V[:1] if single else V):
     ro=rhos[i]
     if r>=ro*h:continue
     x=E.numerator*w*U*ro.denominator*h
     den=E.denominator*T*T*perm(h,r)*(ro.numerator*h-r*ro.denominator)
     best=min(best,-(-x//den))
   return best
  out.append([row(h,False) for h in range(H+1)])
  fixed.append([row(h,True) for h in range(H+1)])
 print('slots', [slot(k) for k in range(3,43)])
 return dict(G=int(U*G),tail=tail,slots=[slot(k) for k in range(3,43)],exact=out,fixed=fixed,crude=crude)
def generate(names):
 for name in names:
  data=build(name)
  # emit data for a separate checker
  from pathlib import Path
  Path(__file__).with_name('r8_'+name+'.json').write_text(json.dumps(data,separators=(',',':')))

if __name__=='__main__':generate(sys.argv[1:])
