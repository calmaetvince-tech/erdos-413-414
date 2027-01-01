from charge9 import *
from numba import njit
@njit(cache=True)
def scan(f,p,frac,N,R,h,r):
 out=np.zeros((R+1,5),np.int64)
 for idx in range(R+1):
  i=max(0,idx-1)
  end=R-idx-r+1
  m=r*(N-i)
  if end*h<=m:continue
  a=c=0
  b0=0;best=0;l=h
  for j in range(end):
   z=f[idx+j+r-1]
   w=p[j]
   v=(z//Z)*w+((z%Z)*w+Z-1)//Z
   e=(v//4096)*frac[j]+(v%4096)*frac[j]//4096
   if h*j>m:
    # test h*(c+j*(v-e)) >= m*(a+v-e), exact
    z1=a+v-e
    if c+j*(v-e)>=m*(z1//h)+(m*(z1%h)+h-1)//h:break
   a+=v;c+=j*v+e
   # thresholds separately below
  else:j=end
  out[idx,0]=j
  out[idx,1]=j*a-c
  if r==1:
   a=0
   for j in range(end):
    z=f[idx+j];w=p[j]
    a+=(z//Z)*w+((z%Z)*w+Z-1)//Z
    while l and (j+1)*l>=m:
     if not b0 or a*out[idx,4]<best*(h-l+1):
      b0=j+1;best=a;out[idx,4]=h-l+1
     l-=1
   out[idx,2]=b0;out[idx,3]=best
 return out
def solve10(y,D,E,N=2000,lim=46):
 R=int((D-Q(1,1000))*N)
 assert N<=8000 and R<=4000
 def stop(i):
  u=D-Q(max(0,i-1),N)
  return up(U*E*(3*A(u/Q(72,1000))+5)/8/(D-Q(i,N)))
 s=[stop(i) for i in range(R+1)]
 assert max(s)<1100*U
 J=powers(y,R,N,3,1)
 phi=np.zeros(R,np.int64)
 for i in range(R):
  a=max(y*N,i)
  if a<i+1:
   m=Q(log(((i+1)/Q(a)).numerator,((i+1)/Q(a)).denominator),T)
   phi[i]=max(0,int(4096*((i+1-a)/m-i)))
 assert max(phi)<=4096
 def arr(v):return np.maximum.accumulate(np.array(v[1:],np.int64))
 rows=[s[0]];F=[arr(s)];pol=[[(0,0)]*(R+1)]
 for h in range(1,lim+1):
  best=s.copy();action=[(0,0)]*(R+1)
  for r,total,p in J:
   if r*N>=h*R:break
   res=scan(F[h-r],p,phi if r==1 else np.zeros_like(phi),N,R,h,r)
   den=T*perm(h,r)
   for idx,(B,c,b,v,l) in enumerate(res.tolist()):
    if not B:continue
    z=B*h-r*(N-max(0,idx-1))
    assert z>0 and c>=0
    u=-(-c*total*h//(den*z))
    if u<best[idx]:best[idx]=u;action[idx]=(r,B)
    if b:
     u=-(-v*total//(T*l))
     if u<best[idx]:best[idx]=u;action[idx]=(-l,b)
  rows.append(best[0]);F.append(arr(best));pol.append(action)
 return rows,np.array(pol,np.int16)
def make10(n,N=2000):
 Y,q,_,_,D,_,_,L,E=schedule(n)
 d=json.loads(Path('f9_'+n+'.json').read_text())
 z=[];pol=[]
 for j in range(len(d['exact'])):
  a,p=solve10(1/(Y*q**j),D,E,N)
  z.append(a);pol.append(p)
  print(n,j,a[18:21],a[-4:],flush=True)
 if N==2000:
  np.savez_compressed('actions_'+n+'.npz',p=np.array(pol))
  Path('cost_'+n+'.json').write_text(json.dumps(dict(G=d['G'],tail=d['tail'],slots=d['slots'],exact=z)))
if __name__=='__main__':
 for n in sys.argv[1:]:make10(n)
