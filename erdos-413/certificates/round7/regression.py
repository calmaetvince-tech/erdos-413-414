"""Independent finite count. Thresholds relative to each integer, to reduce edge effects."""
from math import isqrt,factorial
from bisect import bisect_right
from fractions import Fraction as Q
Y=40_000_000
b=bytearray(b'\1')*(Y+1)
b[:2]=bytes(2)
for i in range(2,isqrt(Y)+1):
    if b[i]: b[i*i::i]=bytes((Y-i*i)//i+1)
P=[i for i in range(2,Y+1) if b[i]]
def root(x,n):
    l,r=0,Y+1
    while r-l>1:
        m=(l+r)//2
        if m**n<=x:l=m
        else:r=m
    return l
def counts(a):
    # unique nondecreasing prime lists, final prime via bisection
    C=[0]*(1+int(1/a))
    def go(t,i,lim,j):
        C[j]+=max(0,bisect_right(P,lim//t)-max(i,bisect_right(P,Y//(2*t))))
        while t*P[i]**2<=lim:
            p=P[i]
            cap=min(lim,root(p**a.denominator,a.numerator)) if j==1 else lim
            if cap>Y//2:go(t*p,i,cap,j+1)
            i+=1
    go(1,0,Y,1)
    return C
def bounds(a,N=4000):
    # delta_j = integral over sum <=1-a of j-1 log differentials / (j-1)!
    l=int(a*N)
    assert l==a*N
    T=10**10
    for upper in (False,True):
        v=[1]
        w=[0]*l+[(T+i-1)//i if upper else T//(i+1) for i in range(l,N-l+1)]
        def pack(z):return int.from_bytes(b''.join(i.to_bytes(60,'little') for i in z),'little')
        W=pack(w)
        assert (N*T)**9<2**480
        for d in range(1,int(1/a)):
            q=pack(v)*W
            r=N-l-(0 if upper else d)
            raw=(q%(1<<(480*(r+1)))).to_bytes(60*(r+1),'little')
            v=[int.from_bytes(raw[i:i+60],'little') for i in range(0,len(raw),60)]
            yield (upper,d+1),Q(sum(v),T**d*factorial(d))
for a in map(Q,['.096','.36','.45']):
    C=counts(a)
    B=dict(bounds(a))
    print('cut',a,'prime count',C[1],'j, count, ratio ppm, integral bounds ppm')
    for j in range(2,len(C)):
        lo=B[False,j];hi=B[True,j]
        print(j,C[j],10**6*C[j]//C[1],int(lo*10**6),-(-hi*10**6//1))
        if j==2:
            # independent log((1-a)/a) by rational series
            z=1-2*a
            x=2*sum(z**i/i for i in range(1,201,2))
            assert lo<=x and x+2*z**201/(201*(1-z*z))<=hi
            assert abs(Q(C[j],C[1])-x)<x/5
# direct classification by v2 for the two-prime experiment
bins=[0]*4
for p in P[bisect_right(P,Y//2):]:
    t=p-1
    m=t&-t
    if b[t//m]:bins[min(3,m.bit_length()-2)]+=1
print('two primes only, a=1,2,3,>=4',bins,'ppm',[10**6*v//sum(bins) for v in bins])
