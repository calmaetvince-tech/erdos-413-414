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
CDFup = poisson(True)

assert CDF[7934] * 10000 > 8245*S
assert CDFup[8064] * 10000 < 8570*S

# Exact truncated convolution by packing coefficients
# in base 2^192. The length and mass bounds below
# keep every convolution coefficient below that base.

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

def table(lower=False):
    length = N if lower else 3024
    maxb = 9 if lower else 11
    maxr = 16 if lower else 13
    out = {}

    for b in range(maxb+1):
        a = coefficients(b, length, lower)
        A = pack(a)

        p = [T]
        B = T

        for r in range(1, maxr+1):
            # No carry between packed coefficients.
            assert sum(p)*sum(a) < BASE

            raw = unpack(B*A, length)

            if lower:
                p = [x//T for x in raw]
            else:
                p = [ceildiv(x,T) for x in raw]

            B = pack(p)

            total = first = 0

            if lower:
                indices = range(r, N+1)
            else:
                indices = range(length)

            for i in indices:
                if lower:
                    f = p[i-r]*S // CDFup[18000-5*(i-r)]
                else:
                    j = 17834-5*(i+r)
                    assert j >= 0
                    f = ceildiv(p[i]*200*S, 199*CDF[j])

                total += f
                first += i*f

                if not lower and i % 6:
                    continue

                num = U*(i*total-first)

                for H in (
                    range(5,18) if lower
                    else range(2,32)
                ):
                    if i*H <= N*r:
                        continue

                    den = T*(i*H-N*r)

                    for z in range(1,r):
                        den *= H-z

                    if lower:
                        val = num//den
                    else:
                        val = ceildiv(num,den)

                    key = (b,H)
                    if key not in out or val < out[key]:
                        out[key] = val

    return out

Q = table(False)
LB = table(True)

def charge(k,c):
    return Q[block(k),h(k,c)]

def profile_cost(s):
    return sum(
        charge(k,int(s[k-1]) if k <= len(s) else 0)
        for k in range(1,23)
    )

assert profile_cost('444444444444') == 919049066166
assert profile_cost('44444443332211') == 966580875910
assert profile_cost('44443443332311') == 962578760407

# Favorable lower bound for K0=12.

lower12 = sum(
    LB[block(k),h(k,4 if k < 12 else 0)]
    for k in range(1,18)
)

assert lower12 == 1044986241992
assert lower12 > U

# Tail, zero tolerance.

tail = 0

for k in range(23,128):
    H = h(k,0)
    mu = F(2037+445*block(k),1000)

    best = F(1)
    a = F(1)

    for r in range(1,H):
        if 20*r >= 11*H:
            break

        a *= mu / (H-r+1)
        best = min(best, a / (1-F(20*r,11*H)))

    tail += ceildiv(U*best.numerator,best.denominator)

assert tail == 985435171

fixed = F(244,10000) + (
    F(tail,U) + F(1,1000)
) / F(77,100)

assert fixed + F(profile_cost('444444444444'),U) < F(947,1000)
assert fixed + F(profile_cost('44444443332211'),U) < F(994,1000)

# Dynamic programming over integer tolerances.

def optimize(monotone):
    dp = {(0,4):(0,'')}

    for k in range(1,23):
        nxt = {}

        for (used,last),(value,s) in dp.items():
            for c in range((last if monotone else 4)+1):
                key = (used+c,c)
                candidate = (value+charge(k,c),s+str(c))

                if key not in nxt or candidate < nxt[key]:
                    nxt[key] = candidate

        dp = nxt

    best = {}

    for (used,last),v in dp.items():
        if used not in best or v < best[used]:
            best[used] = v

    return best

mono = optimize(True)
free = optimize(False)

assert min(mono[i][0] for i in range(43)) == 996140401637
assert min(free[i][0] for i in range(43)) == 987011151229

assert mono[43][0] == 966580875910
assert free[43][0] == 962578760407

assert F(244,10000) + F(free[42][0],U) > 1

print("K0=13:", profile_cost('444444444444'))
print("K0=12 lower bound:", lower12)
print("Monotone optimum:", mono[43])
print("Unrestricted optimum:", free[43])
print("All certificate assertions passed.")

def solve(cap,mono,relax=False):
    dp={(0,cap):(0,())}
    for k in range(1,23):
        nxt={}
        for (used,last),(value,p) in dp.items():
            for c in range(min(43-used,last if mono else cap)+1):
                key=used+c,c if mono else cap
                H=h(k,c)
                z=Q.get((block(k),H),0) if not relax or H<=31 else 0
                candidate=value+z,p+(c,)
                if key not in nxt or candidate<nxt[key]:nxt[key]=candidate
        dp=nxt
    return min((used,v,p) for (used,_),(v,p) in dp.items() if F(v,U)+fixed<1)
def check(p):
    val=fixed+F(sum(charge(k,c) for k,c in enumerate(p+(0,)*(22-len(p)),1)),U)
    print(p,sum(p),ceildiv(val.numerator*U,val.denominator))
for p in [(5,)*10,(6,)*9,(5,5,5,4,3,4,3,2,2,2,1,1)]:check(p)
for cap in [4,5,6,7,8,9,10,43]:
    for mono in (False,True):
        a,b,p=solve(cap,mono,True)
        print(cap,mono,a,b,p)
        assert all(h(k,c)<=31 for k,c in enumerate(p,1))
    print("first strict",next(i for i in range(1,23) if fixed+F(sum(Q.get((block(k),h(k,cap if k<i else 0)),0) for k in range(1,23)),U)<1))
print('tail LB',[(i,sum(LB[block(k),h(k,0)] for k in range(i,18))) for i in range(8,12)])
print('first costs',[(i,Q[0,i]) for i in range(5,14)])
import json
print(json.dumps([[Q[b,H] for H in range(2,32)] for b in range(12)]))
