# Can a learner tell "s prime" from "s = product of two large primes" (with 2s+1 prime in both cases) from
#   (i) the bits of s and (ii) many "partial XORs" = Legendre symbols (s / l) for the first 150 odd primes l ?
# Both classes: s in [N, 2N], every prime factor of s > 1000, 2s+1 prime.  Measurement, not a theorem.
import random, math, numpy as np, gmpy2, time
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.ensemble import HistGradientBoostingClassifier
random.seed(413); N=10**12; M=40000
isp=gmpy2.is_prime
def rand_prime(lo,hi):
    while True:
        x=random.randrange(lo|1,hi,2)
        if isp(x): return x
A=[];B=[]
t=time.time()
while len(A)<M:
    s=rand_prime(N,2*N)
    if isp(2*s+1): A.append(s)
lo=1000      # smallest allowed factor: above every prime l used as a feature (otherwise (s/l)=0 gives divisibility away)
while len(B)<M:
    a=int(math.exp(random.uniform(math.log(lo),math.log(N)/2)))      # log-uniform smaller factor, as for real semiprimes
    a=int(gmpy2.next_prime(a)); b=rand_prime(N//a+1,2*N//a)
    s=a*b
    if N<=s<2*N and b>=a and isp(2*s+1): B.append(s)
print("generated",len(A),len(B),"in",round(time.time()-t),"s")
ls=[int(p) for p in list(__import__('sympy').primerange(3,900))[:150]] if False else []
p=3
while len(ls)<150:
    if isp(p): ls.append(p)
    p+=2
def feats(s,mode):
    f=[]
    if mode in ("bits","both"): f+=[(s>>i)&1 for i in range(41)]
    if mode in ("xor","both"): f+=[int(gmpy2.legendre(s,l)) for l in ls]
    return f
y=np.array([1]*M+[0]*M); S=A+B
idx=np.random.RandomState(0).permutation(2*M); tr,te=idx[:60000],idx[60000:]
print(f"test set {len(te)}; chance 50%, one standard deviation {50/math.sqrt(len(te)):.2f}%")
for mode in ("bits","xor","both"):
    X=np.array([feats(s,mode) for s in S],dtype=np.float32)
    for name,clf in (("linear",LogisticRegression(max_iter=300)),("boosted trees",HistGradientBoostingClassifier(max_iter=200)),("neural net 2x128",MLPClassifier(hidden_layer_sizes=(128,128),max_iter=60,random_state=0))):
        clf.fit(X[tr],y[tr]); acc=clf.score(X[te],y[te])*100
        print(f"  features {mode:5s} | {name:17s}: test accuracy {acc:.2f}%  (train {clf.score(X[tr],y[tr])*100:.1f}%)",flush=True)
# control: the same learners CAN find a real XOR when it is visible: label = Legendre symbol (s/3)*(s/5)*(s/7)
yc=np.array([1 if gmpy2.legendre(s,3)*gmpy2.legendre(s,5)*gmpy2.legendre(s,7)==1 else 0 for s in S])
X=np.array([feats(s,"xor") for s in S],dtype=np.float32)
for name,clf in (("linear",LogisticRegression(max_iter=300)),("neural net 2x128",MLPClassifier(hidden_layer_sizes=(128,128),max_iter=60,random_state=0))):
    clf.fit(X[tr],yc[tr]); print(f"  control (XOR of three visible symbols) | {name}: test accuracy {clf.score(X[te],yc[te])*100:.2f}%",flush=True)
