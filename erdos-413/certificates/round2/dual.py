"""Dual lower bound for all q=39/25 schedules, including variable top."""
from fractions import Fraction as F
from math import factorial
q=F(39,25)
N=600
U=10**12
T=10**18
hs=[5,5,6,7,8,8,10,11,12,12,14,14,16,16]
def pack(p):
    return int.from_bytes(b''.join(x.to_bytes(24,'little') for x in p),'little')
def lower(E):
    ans={h:U for h in hs}
    x0=E.numerator*N
    d=E.denominator
    a=[]
    for i in range(N):
        x=max(i*d,x0); y=(i+1)*d
        a.append(2*T*(y-x)//(x+y) if x<y else 0)
    A=pack(a);p=[T]
    for r in range(1,16):
        assert sum(p)*sum(a)<2**192
        v=(pack(p)*A)&((1<<(192*N))-1)
        w=v.to_bytes(24*N,'little')
        p=[int.from_bytes(w[i:i+24],'little')//T for i in range(0,len(w),24)]
        s=t=0
        den={h:factorial(h-1)//factorial(h-r)*T for h in ans if h>r}
        for i in range(r,N+1):
            s+=p[i-r];t+=i*p[i-r]
            num=U*(s*i-t)
            for h,f in den.items():
                if i*h>N*r:ans[h]=min(ans[h],num//((i*h-N*r)*f))
    return ans
x=F(7,32)
loglo=2*sum(x**j/j for j in range(1,18,2))
def price(m,e):
    if not m:return 0
    z=q**m
    v=100*U
    for r in range(2,102,2):
        z*=(m*loglo)**2/(r*(r-1))
        v=min(v,int(U*(z+r*e*F(9,5))))
    return min(v,int(U*102*e*F(9,5)))
def dual(lo,hi):
    a={b:lower(hi/(36*q**b)) for b in range(-5,11)}
    assert max(a[-5].values())==0
    total=sum(a[10][h] for h in hs)-9*U//5
    for b in range(-5,10):
        gains=sorted((a[b+1][h]-a[b][h] for h in hs),reverse=True)
        assert min(gains)>=0
        total+=min(price(m,lo/(36*q**b))-sum(gains[:m]) for m in range(15))
    return total
for i in range(14):
    v=dual(F(25+i,25),F(26+i,25))
    print(i,v)
    assert v>U
