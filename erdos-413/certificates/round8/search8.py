import numpy as np,itertools as it,math
from scipy.optimize import linprog
from scipy.sparse import hstack,eye,csr_matrix
from scipy.signal import fftconvolve
def run(a=96,D=486,step=20,N=3000,mode=2):
 A=np.ones(8001);B=np.zeros_like(A)
 for i in range(2001,len(A)):
  B[i]=B[i-1]+A[i-1001]/(i-1000.5)
  if i>3000:A[i]=A[i-1]+B[i-1001]/(i-1000.5)
 ends=[a,*step,1000]
 E=[round(x*N/1000) if x!=333 else N//3 for x in ends]
 D=D*N/1000;a=E[0]
 grid=np.arange(N)+.5
 def f(t,d,pos=True):
  return np.interp(1000*t/d,np.arange(len(A)),B if pos else A)/np.maximum(t,1)
 basis=[];cost=[]
 for i,l in enumerate(E[:-1]):
  if i==0 or (mode>=1 and 2*l<D):
   basis.append(('S',i));cost.append(f(D,l))
  if E[i+1]<D:
   basis.append(('w',i));cost.append(-sum(f(D-grid[l:E[i+1]],a,False)/grid[l:E[i+1]]))
  if mode>=2:
   for j,r in enumerate(E[i:-1],i):
    if l+r+2*a>=D:break
    u=grid[l:E[i+1],None];v=grid[r:E[j+1]]
    basis.append(('p',i,j));cost.append(np.sum(f(D-u-v,a)/u/v)/(1+(i==j)))
 def row(C):
  return [int(not C or C[0]>=i) if x=='S' else -C.count(i) if x=='w' else C.count(i)*(C.count(j[0])-(i==j[0]))/(1+(i==j[0])) for x,i,*j in basis]
 rows=[];mass=[];types=[]
 def rec(C,left,right,g):
  if left>N:return
  if right>=N and len(C)>=3:
   types.append(C);rows.append(row(C))
   t=N-left-len(C)/2
   mass.append(N*np.interp(t,np.arange(len(g)),g,left=0,right=0)*N/D)
  for i in range(C[-1] if C else 0,len(E)-1):
   if left+E[i]>=N:break
   if i==len(E)-2 and len(C)<2 and left+2*E[i]>=N:continue
   v=grid[E[i]:min(E[i+1],N-left)]
   rec(C+(i,),left+E[i],right+E[i+1],fftconvolve(g,1/v/(C.count(i)+1)))
 rec((),0,0,np.array([1.]))
 m=len(rows)
 z=linprog(np.r_[-N*np.array(cost),mass],A_ub=hstack([csr_matrix(rows),-eye(m)]),b_ub=np.zeros(m),A_eq=[row(())+[0]*m],b_eq=[1],bounds=(0,None),method='highs')
 return (-z.fun,[(x,ends[i],ends[j[0]] if j else '',round(float(v),5)) for (x,i,*j),v in zip(basis,z.x) if v>1e-5])
 print('RESULT',ends[0],mode,-z.fun,m)
 print([(x,ends[i],ends[j[0]] if j else '',round(v,5)) for (x,i,*j),v in zip(basis,z.x) if v>1e-5])
 print('penalty',[(k,sum(v*w for v,w,c in zip(z.x[len(basis):],mass,types) if len(c)==k)) for k in range(3,10)])

if __name__=='__main__':
 for a in [82,80,78,76,74,72,70,68,66]:
  t=max((run(a,step=[c,333],N=1500),c) for c in range(170,221,10))
  print(a,t,run(a,step=[115,200,333],N=1500))
