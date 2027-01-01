# Round 14 (Claude, 1 Jan 2027).  CONDITIONAL ON DIRICHLET GRH and on the transplant described in round14/README.md.
# Barriers for eps*omega through primes:  p = n-1 prime,  omega(n-k) <= M*k for all k >= 2   (eps = 1/M).
#
# The unconditional graded certificate (cert_graded.py) is a statement in "level units": the sequence of integers has level of
# distribution X^0.998 and a prime X^u costs u.  For the sequence n = p+1 (p prime) GRH gives level X^0.499, so a prime factor
# X^u of n-k costs 2u.  Block sieve, block loss, Selberg denominators and divisor measure du/u are unchanged in level units.
# The ONLY change is the pigeonhole step: the h smallest large prime factors of n-k <= X have exponents summing to <= 1 in X-units,
# i.e. <= 2 in level units, so the witness inequality reads  sum_{r-tuples} (rho - sum)_+ >= (h)_r (rho - 2r/h).
# Slots: the prime shift k = 1 is not sieved or charged; slot j of the old certificate is shift k = j+1.
import sys
from fractions import Fraction as F
from math import isqrt, floor
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cert_graded as C
N,T,S,U=C.N,C.T,C.S,C.U
HMAX=64
def table2():
    length=3024; out={}
    for b in range(12):
        a=C.coefficients(b,length,False); A=C.pack(a); p=[T]; B=T
        for r in range(1,14):
            assert sum(p)*sum(a)<C.BASE
            raw=C.unpack(B*A,length); p=[C.ceildiv(x,T) for x in raw]; B=C.pack(p)
            total=first=0
            for i in range(length):
                j=17834-5*(i+r); assert j>=0
                f=C.ceildiv(p[i]*200*S,199*C.CDF[j]); total+=f; first+=i*f
                if i%6: continue
                num=U*(i*total-first)
                for H in range(2,HMAX+1):
                    if i*H<=2*N*r: continue                    # <-- factor 2
                    den=T*(i*H-2*N*r)                          # <-- factor 2
                    for z in range(1,r): den*=H-z
                    val=C.ceildiv(num,den)
                    if (b,H) not in out or val<out[(b,H)]: out[(b,H)]=val
    return out
Q2=table2()
def reserve(M,k):                      # shift k >= 2, slot j = k-1
    return min(floor(M*k)+1-C.omega(k), 100+isqrt(k-2)+1)
def charge2(M,k):
    H=min(reserve(M,k),HMAX); b=C.block(k-1)
    return Q2.get((b,H),None)
def tail2(M):                          # slots 23..127 (shifts 24..128), same crude bound as cert_graded with 2r/H
    t=0
    for j in range(23,128):
        k=j+1; H=reserve(M,k); mu=F(2037+445*C.block(j),1000); best=F(1); a=F(1)
        for r in range(1,H):
            if 40*r>=11*H: break
            a*=mu/(H-r+1); best=min(best,a/(1-F(40*r,11*H)))
        t+=C.ceildiv(U*best.numerator,best.denominator)
    return t
if __name__=="__main__":
    for M in (F(4),F(7,2),F(3),F(5,2),F(2),F(3,2)):
        ch=[charge2(M,k) for k in range(2,24)]
        if any(c is None for c in ch): print("M",M,"missing entries"); continue
        t=tail2(M); fixed=F(244,10000)+(F(t,U)+F(1,1000))/F(77,100)
        tot=fixed+F(sum(ch),U)
        print(f"M={M} eps={float(1/M):.4f}: shifts 2..6 charges "+" ".join(f"{c/U:.4f}" for c in ch[:5])+f" | sum(2..23) {sum(ch)/U:.6f} tail {t/U:.6f} fixed {float(fixed):.6f} TOTAL {float(tot):.6f} {'PASS' if tot<1 else 'fail'}")
