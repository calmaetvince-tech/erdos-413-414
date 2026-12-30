from fractions import Fraction as F
from math import factorial, isqrt

N = 3600
D = 1000
S = 10**55
T = 10**18
U = 10**12

q = F(39, 25)
g = F(1149, 1000)

def ceildiv(a, b):
    return (a + b - 1) // b

def M(b):
    return 5 * 1149**b // 1000**b

def block(k):
    b = 0
    while M(b) < k:
        b += 1
    return b

def omega(k):
    n = 0
    p = 2
    while p <= k:
        if k % p == 0:
            n += 1
            while k % p == 0:
                k //= p
        p += 1
    return n

def h(k, c):
    return min(k + c + 1 - omega(k),
               100 + isqrt(k - 1) + 1)

# Existing block budget

def R(b):
    return 2 * ceildiv(911 * M(b), 1000)

budget = sum(F(R(b), 1) / q**b for b in range(50))
budget += F(911, 100) * (g/q)**50 / (1 - g/q)
budget += 2 * q**(-50) / (1 - 1/q)

assert budget < F(35513, 1000)

loss = sum(
    q**M(b) *
    (F(445, 1000) * M(b))**R(b) /
    factorial(R(b))
    for b in range(20)
)

loss += 4 * F(3, 4)**80
assert loss < F(244, 10000)

# Small-jump contribution

def moment(j):
    return (
        40 * (F(1, D)**j - q**(-16*j))
        + 5 * (g/q**j)**16
          * (1-q**(-j)) / (1-g/q**j)
    ) / j

mean = moment(1)
var = moment(2)

assert mean < F(5859, 100000)
assert var < F(238, 10**7)
assert var / (var + (F(13,100)-mean)**2) < F(1,200)

# Directed Poisson rounding
# upper=False produces a lower CDF.
# upper=True produces an upper CDF.

def poisson(upper=False):
    lam = [0] * (D + 1)
    p0 = S

    for b in range(16):
        m = M(b)
        for j in range(2, D + 1):
            x = max(
                (j-1) * 39**(b+1),
                25**(b+1) * D
            )
            y = min(
                j * 39**(b+1),
                25**b * 39 * D
            )

            if x >= y:
                continue

            idx = j-1 if upper else j

            p0 = p0 * x**m // y**m + int(upper)

            for t in range(1, 12, 2):
                v = (
                    2*m*S*(y-x)**t
                    // (t*(y+x)**t)
                )
                lam[idx] += v + int(upper)

            if upper:
                lam[idx] += (
                    1 + 3*m*S*(y-x)**13
                    // (13*(y+x)**13)
                )

    P = [p0]
    CDF = [p0]
    J = [j*lam[j] for j in range(D+1)]

    for i in range(1, 18001):
        v = sum(
            J[j]*P[i-j]
            for j in range(1, min(i,D)+1)
        )
        P.append(v // (S*i) + int(upper))
        CDF.append(CDF[-1] + P[-1])

    return CDF

CDF = poisson(False)
BITS = 192
BASE = 1 << BITS
MASK = BASE - 1

def pack(v):
    return int.from_bytes(
        b''.join(x.to_bytes(24, 'little') for x in v),
        'little'
    )

def unpack(v, n):
    v &= (1 << (BITS*n)) - 1
    a = v.to_bytes(24*n, 'little')
    return [
        int.from_bytes(a[24*i:24*i+24], 'little')
        for i in range(n)
    ]

def coefficients(b, length, lower):
    d = 36 * 39**b
    l = N * 25**b
    a = []

    for i in range(length):
        x = max(i*d, l)
        y = (i+1)*d

        if x >= y:
            a.append(0)
        elif lower:
            a.append(2*T*(y-x)//(x+y))
        else:
            a.append(ceildiv(T*(y*y-x*x), 2*x*y))

    return a


# Direct witness for h=5
a=coefficients(0,3024,False)
assert sum(a)**2<BASE
w=unpack(pack(a)**2,3024)
C=2562
total=0
for i in range(C):
    f=ceildiv(ceildiv(w[i],T)*200*S,199*CDF[17834-5*(i+2)])
    total+=f*(C-i)
base=ceildiv(U*total,T*(C*5-7200)*4)
assert base==551670401372
from math import comb
rho=F(C,N)
B=F(7,120)
den=10*(rho-F(2,5))
alpha=F(16,1000)
assert (1-3*B-rho)/den>=alpha
for z in range(4,36):
    assert comb(z,2)*(rho-2*B)/den>=1+alpha*comb(z,3)
assert 3*B==F(175,1000)
# logarithmic lower bound
x=(36*B-1)/(36*B+1)
ell=2*sum(x**i/i for i in range(1,16,2))
saving=alpha*F(476077,10**6)*ell**3/6
print('single shift ceiling, saving floor, new ceiling in trillionths',
      base,int(U*saving),base-int(U*saving))
# Bounds for the explicit logarithmic comparison.
def logbounds(t):
    x=F(t-1,t+1)
    lo=2*sum(x**i/i for i in range(1,1000,2))
    return lo,lo+2*x**1001/(1001*(1-x*x))
assert q**5<g**17
assert F(7,25)*F(17,5)<1
assert F(29,2)*F(7,25)/4>1
assert logbounds(2)[0]>F(2,3)
assert logbounds(F(8,3))[0]*F(29,6)>F(9,2)
assert 8*(F(1,16)+F(1,8)*F(2,7))/F(7,5)<F(57,100)
assert F(57,100)/F(77,100)+F(244,10000)<1
assert 16*logbounds(16)[1]-15<30
assert 16*logbounds(68)[1]<68
assert 16*logbounds(67)[0]>67
assert logbounds(F(99,5))[1]-1+F(5,99)<F(2037,1000)
assert F(445,1000)<F(321,100)*logbounds(g)[0]
assert 5*(1-1/q)/(1-g/q)<7
print('comparison checks pass')
