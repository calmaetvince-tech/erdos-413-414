"""Round 4. Integer/rational enclosures for Chen with a divided third shift.
No floating point calculations. Python 3 standard library only."""
from fractions import Fraction as Q
from math import comb
a=Q(105,1000); b=Q(1,3); D=Q(4889,10000); delta=Q(1,500); v=Q(11,2)
assert (D+v*delta)*Q(10001,10000)<Q(1,2)
assert {p for p in range(36) if p%4==3 and p%9 in (5,8)}=={23,35}
assert {(p-1)//2 for p in (23,35)}=={11,17}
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
f=(B(D/a)-A(D/a)*(1-B(v)/A(v)))/D
J=I=0; M=4000
for i in range(M):
    l=a+(b-a)*i/M; u=a+(b-a)*(i+1)/M
    J+=ceil(T*A((D-l)/a)/(l*(D-u)))
    I+=ceil(T*logup(2-3*l)/(l*(1-u)))
J=J*(b-a)/(M*T); I=I*(b-a)/(M*T)
margin=f-J/2-I/(2*D)
# h=15 bad factors above delta. Rounded-up ordered convolution.
G=6000; C=2880; h=15; r=6
assert G*delta==12 and Q(r,h)<Q(C,G) and Q(C+r,G)<D
z=[0]*C
for i in range(12,C):
    z[i]=ceil(T*logup(Q(i+1,i)))
def pack(p):
    return int.from_bytes(b''.join(x.to_bytes(24,'little') for x in p),'little')
p=[T];Z=pack(z)
for _ in range(r):
    assert sum(p)*sum(z)<2**192
    w=(pack(p)*Z)&((1<<(192*C))-1)
    w=w.to_bytes(24*C,'little')
    p=[(int.from_bytes(w[i:i+24],'little')+T-1)//T for i in range(0,len(w),24)]
cost=0
for i,x in enumerate(p):
    if not x:continue
    cost+=ceil(x*(C-i)*A(max(Q(1),(D-Q(i,G))/a))/(D-Q(i+r,G)))
for j in range(r):cost=Q(cost,h-j)
cost/=T*(C-Q(G*r,h))
for key,t in [('base lower',f),('single integral upper',J),('switch integral upper',I),('margin lower',margin),('bad upper',cost),('net lower',margin-cost)]:
    print(key,int(10**8*t),ceil(10**8*t),'units of 1e-8')
assert margin>cost
