"""Round 5. Integer/rational enclosures for a Chen head and a graded tail, revised.
No floating point calculations. Python 3 standard library only."""
from fractions import Fraction as Q
from math import comb
a=Q(105,1000); b=Q(1,3); D=Q(4889,10000); rho=Q(12,25)
beta=Q(124,11500)
assert D+beta<Q(4997,10000)
assert (D-rho)>Q(1,11500)
# A(s)=sF(s)/(2 exp(gamma)), B(s)=sf(s)/(2 exp(gamma)).
# On ((i-1)/N,i/N), use monotone endpoint numerators,
# and the opposite endpoint of the positive denominator.
N=50000; T=10**22
AL=[T];AU=[T];BL=[0];BU=[0]
def ceil(q):return -(-q.numerator//q.denominator)
for i in range(1,6*N+1):
    j=i-N
    AL.append(AL[-1]+(BL[j-1]//j if i>3*N else 0))
    AU.append(AU[-1]+((BU[j]+j-2)//(j-1) if i>3*N else 0))
    BL.append(BL[-1]+(AL[j-1]//j if i>2*N else 0))
    BU.append(BU[-1]+((AU[j]+j-2)//(j-1) if i>2*N else 0))
def A(s):return Q(AU[ceil(s*N)],T)
def B(s):return Q(BL[int(s*N)],T)
def logup(x):
    y=(x-1)/(x+1)
    assert 0<=y<=Q(1,3)
    return 2*sum(y**j/j for j in range(1,16,2))+2*y**17/(17*(1-y*y))
f=B(D/a)/D
J=I=0; M=4000
for i in range(M):
    l=a+(b-a)*i/M; u=a+(b-a)*(i+1)/M
    J+=ceil(T*A((D-l)/a)/(l*(D-u)))
    I+=ceil(T*logup(2-3*l)/(l*(1-u)))
J=J*(b-a)/(M*T); I=I*(b-a)/(M*T)
margin=f-J/2-I/(2*D)

# m>=7+3b for active blocks eventually. 0.7*e/4 < 1/2.
loss=Q(1,64)*Q(3,16)**7/(1-Q(3,16)**3)
assert loss<Q(1,10000)
E=Q(1001,1000)
assert E>1/(1-Q(1,10000))
head=f-E*Q(1,10000)*A(D/a)/D-E*(J+I/D)/2
assert head>Q(59,1000)
assert E*A(D/a)/rho<Q(276,100)
for name,t in zip(('f','A','J','I','bare','head'),(f,A(D/a),J,I,margin,head)):
 print(name,t*10**8//1,ceil(t*10**8),'units 1e-8')
def explow(x):
 q=s=Q(1)
 for i in range(1,60):
  q*=x/i
  s+=q
 return s
assert explow(Q(862,100))>11500*rho
assert explow(Q(694,1000))>2
assert explow(Q(6))>Q(2500,7)
assert logup(Q(3,2)) - 2*Q(1,5)**17/(17*(1-Q(1,25)))>Q(2,5)
# for k>=2500, 8.62+.694*(1+2.5*log(k/7)) < (39+sqrt(k))/4
assert Q(862,100)+Q(694,1000)*16<Q(89,4)
assert Q(694,1000)*Q(5,2)<Q(50,8)
# group by j=floor(sqrt(k))=50+3i,...,52+3i
x=Q(3,8)
assert Q(276,100)/(1-Q(1,3)/rho)<10
tail=30*x**30*(105/(1-x)+6*x/(1-x)**2)
assert tail<Q(1,10**8)
from math import isqrt,perm
from functools import cache
@cache
def charge(b,h):
 mu=Q(862,100)+b*Q(694,1000)
 return Q(276,100)*min(mu**r/(perm(h,r)*(1-r/(rho*h))) for r in range(ceil(rho*h)))
def term(k,c):
 b=0
 while k*2**b>7*3**b:b+=1
 s=int(k%7==5)
 m=k
 for p in range(2,k+1):
  if m%p==0:
   s+=int(p!=7)
   while m%p==0:m//=p
  if m==1:break
 h=min(k+c+1-s,40+isqrt(k))
 return charge(b,h)
for cap,start in [(20,28),(21,27)]:
 small=sum(ceil(T*term(k,cap if k<start else 0)) for k in range(3,2500))
 net=head-Q(small,T)-tail
 print(cap,start,'finite upper',ceil(Q(small*10**8,T)),'net lower',net*10**8//1,'units 1e-8')
 assert net>Q(5,1000)
