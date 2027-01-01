# Decoys s = a*b (a < b primes > 1000) with p = 2ab+1 prime, s near 10^12.  Is the symbol between the two factors tilted?
# And, for a, b = 1 mod 4: write a = x^2+y^2, b = u^2+v^2 and look at the angles of the lattice vectors (and between them).
import random, math, gmpy2, numpy as np
random.seed(2027); N=10**12; isp=gmpy2.is_prime
def rp(lo,hi):
    while True:
        x=random.randrange(lo|1,hi,2)
        if isp(x): return x
def sample(M,need_prime):
    out=[]
    while len(out)<M:
        a=int(gmpy2.next_prime(int(math.exp(random.uniform(math.log(1000),math.log(N)/2)))))
        b=rp(N//a+1,2*N//a)
        if b>a and (not need_prime or isp(2*a*b+1)): out.append((a,b))
    return out
def two_sq(p):                       # p = 1 mod 4 prime -> (x,y), x odd, y even, x,y>0
    g=2
    while pow(g,(p-1)//2,p)!=p-1: g+=1
    r=pow(g,(p-1)//4,p); a,b=p,r; lim=math.isqrt(p)
    while b>lim: a,b=b,a%b
    x,y=b,math.isqrt(p-b*b)
    return (x,y) if x%2 else (y,x)
def z(v): v=np.asarray(v,float); return v.sum()/math.sqrt((v**2).sum())
for label,need in (("decoys with 2ab+1 prime",True),("control: same products, no condition on 2ab+1",False)):
    S=sample(150000,need)
    leg=[int(gmpy2.legendre(a,b)) for a,b in S]
    print(f"{label}: {len(S)} pairs")
    print(f"   symbol (a/b): mean {np.mean(leg):+.4f}, z = {z(leg):+.2f}")
    for m in (1,3):
        sub=[l for (a,b),l in zip(S,leg) if a%4==m]; print(f"   ... among a = {m} mod 4: mean {np.mean(sub):+.4f}, z = {z(sub):+.2f}")
    T=[(a,b) for a,b in S if a%4==1 and b%4==1]
    rows=[]
    for a,b in T:
        x,y=two_sq(a); u,v=two_sq(b); ta=math.atan2(y,x); tb=math.atan2(v,u)
        rows.append((ta,tb,int(gmpy2.legendre(a,b)),int(gmpy2.jacobi(abs(x*v-y*u),b)) if (x*v-y*u)%b else 0))
    R=np.array(rows); ta,tb,lg,cr=R[:,0],R[:,1],R[:,2],R[:,3]
    print(f"   both = 1 mod 4: {len(T)} pairs; angle tests (z-scores, 0 = uniform):")
    tests={}
    for k in (1,2,3):
        tests[f"cos({4*k}·angle a)"]=z(np.cos(4*k*ta)); tests[f"cos({4*k}·angle b)"]=z(np.cos(4*k*tb))
        tests[f"cos({4*k}·(a-b))"]=z(np.cos(4*k*(ta-tb))); tests[f"cos({4*k}·(a+b))"]=z(np.cos(4*k*(ta+tb)))
        tests[f"(a/b)·cos({4*k}·(a-b))"]=z(lg*np.cos(4*k*(ta-tb))); tests[f"(a/b)·cos({2*k}·(a-b))"]=z(lg*np.cos(2*k*(ta-tb)))
    tests["cross-term symbol ((xv-yu)/b)"]=z(cr); tests["(a/b) x cross-term symbol"]=z(lg*cr)
    top=sorted(tests.items(),key=lambda t:-abs(t[1]))[:5]
    print("      "+"; ".join(f"{k}: {v:+.2f}" for k,v in top)+f"   [{len(tests)} tests, median |z| {np.median([abs(v) for v in tests.values()]):.2f}]")
    sel=lg==1
    print(f"      among pairs with (a/b)=+1 ({sel.sum()}): cross-term symbol mean {cr[sel].mean():+.4f}, z = {z(cr[sel]):+.2f}   (Burde's law ties it to quartic symbols)")
