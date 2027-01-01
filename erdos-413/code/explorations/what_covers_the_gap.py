# What covers the gap?  Same two classes as partial_xor_learning.py; one extra feature of the "seeing" kind.
import random, math, gmpy2, numpy as np
from sklearn.linear_model import LogisticRegression
random.seed(413); N=10**12; M=20000; isp=gmpy2.is_prime
def rp(lo,hi):
    while True:
        x=random.randrange(lo|1,hi,2)
        if isp(x): return x
A=[];B=[]
while len(A)<M:
    s=rp(N,2*N)
    if isp(2*s+1): A.append(s)
while len(B)<M:
    a=int(gmpy2.next_prime(int(math.exp(random.uniform(math.log(1000),math.log(N)/2))))); b=rp(N//a+1,2*N//a); s=a*b
    if N<=s<2*N and b>=a and isp(2*s+1): B.append(s)
S=A+B; y=np.array([1]*M+[0]*M)
ls=[int(q) for q in gmpy2.mpz(3).__class__ and []] 
ls=[];q=3
while len(ls)<150:
    if isp(q): ls.append(q)
    q+=2
base=np.array([[(s>>i)&1 for i in range(41)]+[int(gmpy2.legendre(s,l)) for l in ls] for s in S],dtype=np.float32)
extra={
 "Euler on p = 2s+1:  2^s = +1 or -1 (mod p)":        [1 if pow(2,s,2*s+1)==1 else 0 for s in S],
 "Fermat on s:  2^(s-1) = 1 (mod s)":                  [1 if pow(2,s-1,s)==1 else 0 for s in S],
 "one squaring only:  low bit of 2^2 mod s":           [pow(2,2,s)&1 for s in S],
 "20 squarings:  low bit of 2^(2^20) mod s":           [pow(2,2**20,s)&1 for s in S],
 "39 of the ~40 squarings:  low bit of 2^((s-1)//2) mod s": [pow(2,(s-1)//2,s)&1 for s in S],
}
idx=np.random.RandomState(0).permutation(2*M); tr,te=idx[:30000],idx[30000:]
print("191 blind features alone:",round(LogisticRegression(max_iter=300).fit(base[tr],y[tr]).score(base[te],y[te])*100,2),"%")
for name,f in extra.items():
    X=np.hstack([base,np.array(f,dtype=np.float32)[:,None]])
    print(f"  + {name}: {LogisticRegression(max_iter=300).fit(X[tr],y[tr]).score(X[te],y[te])*100:.2f} %")
