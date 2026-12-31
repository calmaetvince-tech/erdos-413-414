from build6 import *
# All densities including the corrected 2/3 are computed in build6.parts.
new={
'Y':(9486,21,[23,26,28,31,33,38,41],[66,74,80,90,96,114,124],4850,96,303),
'Z':(10912,21,[23,26,28,29,34,38,41],[66,74,80,84,100,114,122],4870,96,303),
'V':(4055,19,[5,9,13,16,19,25,30,35,41,41,41],[16,26,36,42,50,64,76,88,104,108,116],4860,96,303),
'W':(4129,19,[5,9,14,17,20,25,30,35,41,41,41],[16,26,38,44,52,64,76,90,108,104,118],4860,96,303),
'X':(4341,19,[5,10,15,20,21,26,31,35,39,40,41],[16,28,40,52,54,66,78,90,98,102,104],4860,96,303),
'P':(2972,24,[5,7,9,12,17,20,26,27,42],[20,28,34,44,60,70,90,92,140],4850,94,303),
'Q':(3592,24,[5,10,12,20,23,30,36,45],[20,38,44,70,80,102,120,150],4850,94,303),
'R':(4185,22,[7,10,16,18,21,25,36,41],[24,34,52,58,66,78,110,124],4850,94,303),
'S':(5431,20,[9,16,18,19,22,29,31,37,43],[28,46,52,54,62,80,84,100,116],4850,94,303),
'T':(3720,22,[6,8,13,18,19,24,34,35,50],[22,28,44,58,62,76,104,106,150],4850,94,303),
'U':(9842,22,[25,26,27,28,30,33,45],[76,80,82,86,92,100,136],4850,94,303),
}
custom={
'G':(5740,20,[19,22,25,29,34,41],[54,60,68,78,90,108]),
'H':(6450,22,[20,23,26,29,32,36,43],[62,70,80,88,96,108,128]),
'I':(2210,24,[4,7,10,14,18,23,31,42],[18,28,38,50,62,78,104,138]),
'C':(6899,22,[21,25,27,31,35,45],[64,76,82,94,106,134]),
'D':(2303,26,[4,8,12,17,23,30,44],[18,34,48,66,86,110,158]),
'E':(2958,23,[5,11,17,20,23,27,33,46],[20,38,58,66,76,88,106,146]),
'F':(2651,20,[4,9,11,18,21,24,28,37,42],[14,28,34,52,60,68,78,100,112])}
@cache
def schedule(name):
 if name=='old':
  return 11500,Q(2),6,Q(3,2),Q(4889,10000),Q(105,1000),Q(1,3),Q(1,10**4),Q(1001,1000)
 if name in new:
  Y,q,ns,R,d,l,cut=new[name]
  q=Q(q,10);g=Q(7,5);n=ns[-1]/g**(len(R)-1)
  assert len(R)==len(ns) and ns==sorted(ns) and all(r>0 and r%2==0 for r in R)
  assert ns[-1]>=41
 elif name=='A':
  Y,q,n,g=2020,Q(13,5),4,Q(3,2)
  R=[18,26,36,52,76,110]
 elif name in ('B','B475','B485'):
  Y,q,n,g={'B':2500,'B475':2000,'B485':3340}[name],Q(11,5),5,Q(7,5)
  R=[20,26,32,44,62,82,112,156]
 elif name in custom:
  Y,q,ns,R=custom[name]
  q=Q(q,10);g=Q(7,5);n=ns[-1]/g**(len(R)-1)
  assert all(t>=int((2 if name=='F' else 4)*g**j) for j,t in enumerate(ns))
 else:raise ValueError(name)
 if name not in custom and name not in new:ns=[int(n*g**j) for j in range(len(R))]
 D=Q(477,1000) if name=='G' else Q(48,100);a=Q(105,1000);b=Q(1,4)
 if name in ('B475','B485'):D=Q(int(name[1:]),1000)
 if name in new:D=Q(d,10000);a=Q(l,1000);b=Q(cut,1000)
 t=len(R);assert int(n*g**t)>=45
 beta=(sum(r/q**j for j,r in enumerate(R))+4*n*(g/q)**t/(1-g/q))/Y
 assert beta+D<Q(49999,100000)
 lam=Q(log(q.numerator,q.denominator),T)
 assert lam<Q(96,100)
 # limiting inverse avoidance = q^m. Subsequent R=4m.
 loss=sum(q**ns[j]*(lam*ns[j])**r/factorial(r) for j,r in enumerate(R))
 loss+=Q(16,27)**45/(1-Q(16,27))
 L=Q(up(loss*10**7)+1,10**7);E=1/(1-L)
 print('schedule',name,'beta upper',up(U*beta),'loss',L,'E',E)
 return Y,q,n,g,D,a,b,L,E
def slots(name):
 Y,q,n,g,*_=schedule(name)
 def slot(k):
  j=0
  if name in new and k-1<=new[name][2][-1]:return next(i for i,t in enumerate(new[name][2]) if t>=k-1)
  if name in custom and k-1<=custom[name][2][-1]:return next(i for i,t in enumerate(custom[name][2]) if t>=k-1)
  while (int((7 if name=='old' else n)*g**j)-(name=='old'))<k-1:j+=1
  return j
 return slot
def coarse(mu,h,rho,mul):
 return min(up(mul*U*mu**r/(perm(h,r)*(1-r/(rho*h)))) for r in range(up(rho*h)))
def build(name):
 Y,q,n,g,D,a,b,L,E=schedule(name)
 slot=slots(name)
 G=head(D,a,b,L,E)
 print('G',name,(U*G)//1,'components',[up(x*U) for x in parts(D,a,b)])
 # k>=43 uniform. h = min(k+1-s_k,40+isqrt(k)), s_k<=6+floor(log_17 k)
 rho=Q(12,25) if name=='old' else Q(47,100)
 mul=Q(33,10) if name in new else Q(3)
 assert D-rho>Q(1,Y) and E*A(D/a)/rho<mul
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
  W.append([up(T*(rho0-Q(i,grid))*A((D-Q(i,grid))/a)/(D-Q(i,grid))) for i in range(up(grid*rho0))])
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
  Path(__file__).with_name('r6_'+name+'.json').write_text(json.dumps(data,separators=(',',':')))

if __name__=='__main__':generate(sys.argv[1:])
