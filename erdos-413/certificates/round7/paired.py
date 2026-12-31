"""Additional independent finite test with primality on 2s+1. No graded tail."""
from math import isqrt
from fractions import Fraction as Q
from build6 import log,T
X=40_000_000
b=bytearray(b'\1')*(X+1)
b[:2]=bytes(2)
for p in range(2,isqrt(X)+1):
    if b[p]:b[p*p::p]=bytes((X-p*p)//p+1)
cuts=[Q('.096'),Q('.36'),Q('.45')]
P=sum(b[s] and b[2*s+1] for s in range(X//4+1,X//2,6) if s%6==5)
assert X//4%6==4 and P>0
print('n=0 mod12 prime pair count',P)
for a in cuts:
    C=0
    for p in range(5,isqrt(X//2)+1,2):
        if not b[p]:continue
        hi=X//(2*p)
        if p**a.denominator<(hi*p)**a.numerator:
            lo=0
            while lo<hi:
                m=(lo+hi+1)//2
                if (p*m)**a.numerator<=p**a.denominator:lo=m
                else:hi=m-1
        for q in range(max(p,X//(4*p)+1),hi+1):
            if b[q] and b[2*p*q+1] and p*q%6==5:C+=1
    print(a,'semis',C,'ratio ppm',10**6*C//P,'asymptotic model upper ppm',-(-10**6*log(a.denominator-a.numerator,a.numerator)//T))
assert P==46741
