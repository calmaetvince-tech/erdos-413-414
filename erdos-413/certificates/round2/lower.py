"""Exact brackets for optimal 1 - sum of normalized block Bonferroni losses.
Python 3 standard library only. Numbers printed in millionths."""
from fractions import Fraction as F
from math import factorial
q=F(39,25)
g=F(1149,1000)
def M(b):return int(5*g**b)
def R(b):return 2*((911*M(b)+999)//1000)
def ceil(x):return -(-x//1)
u=F(7,32)
loglo=2*sum(u**j/j for j in range(1,24,2))
loghi=loglo+2*u**25/(25*(1-u*u))
assert loghi<F(445,1000)
# tail ratios m>=80, exp(1)<2.719, R>=1.822m
assert q**500*(F(2719,1000)*F(445,1822))**911 < F(3,4)**500
assert M(20)==80
U=10**14
grid=100000
B=24
assert M(B)>=80
tailcost=ceil(grid*(F(911,100)*(g/q)**B/(1-g/q)+2*q**(-B)/(1-1/q)))
tailloss=ceil(U*4*F(3,4)**M(B))
def solve(upper):
    # upper=True constructs actual costs rounded up.
    rnd=ceil if upper else int
    a=loghi if upper else loglo
    dp=[(tailcost,tailloss,())] if upper else [(0,0,())]
    for b in range(B):
        m=M(b)
        x=q**m
        choices=[]
        for r in range(2,4*m+102,2):
            x*=(a*m)**2/(r*(r-1))
            if x<1:
                choices.append((rnd(grid*r/q**b),rnd(U*x),r))
                if x*U<1:break
        assert x*U<1
        # optimistic last zero dominates any further order for lower bound.
        tmp={}
        for w,y,s in dp:
            for v,z,r in choices:
                if w+v>36*grid:break
                if y+z>=U:continue
                if w+v not in tmp or tmp[w+v][0]>y+z:
                    tmp[w+v]=(y+z,s+(r,))
        dp=[]
        best=U
        for w,(y,s) in sorted(tmp.items()):
            if y<best:
                dp.append((w,y,s))
                best=y
    out=[]
    for i in range(17):
        limit=36*grid*(40-i)//40
        w,y,s=next((v for v in reversed(dp) if v[0]<limit),(0,U,()))
        out.append(U-y)
        if upper and s:
            print("t",F(i,40),"orders",s)
    return out
lo=solve(True)
hi=solve(False)
for i,(l,h) in enumerate(zip(lo,hi)):
    assert l<=h
    print(i*25,l*10**6//U,ceil(F(h*10**6,U)))
