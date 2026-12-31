from build6 import *
def ll(x,y):
 w=(x-y)*T//(x+y);v=w;s=0
 for j in range(1,36,2):
  s+=v//j
  v=v*w*w//T**2
 return 2*s
N=900000
for d in [450000]:
 for a,b in [(90000,300000)]:
  assert a+3*b>=N and 3*b<=N
  J=sum(AL[(d-i-1)*P//a]*N//((i+1)*(d-i)) for i in range(a,b))
  I=sum(ll(N-b-i-1,b)*N*(3 if i<b else 2)//(3*(i+1)*(N-i)) for i in range(a,N-2*b))
  high=Q(2*BU[-(-d*P//a)]*N-d*J-N*I,2*d*T)
  low=head(Q(d,N),Q(a,N),Q(b,N),0,1)
  assert Q(".6875")<=4*low<=4*high<=Q(".6898")
  print(d,a,b,'G bracket',int(U*low),up(U*high),'4G',int(4*U*low),up(4*U*high))
