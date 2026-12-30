from fractions import Fraction as F
from math import factorial, isqrt

Q = F(39, 25)
G = F(1149, 1000)
S = 10**70

def ceildiv(a, b):
    return (a + b - 1) // b

def omega(n):
    w = 0
    p = 2
    while p <= n:
        if n % p == 0:
            w += 1
            while n % p == 0:
                n //= p
        p += 1
    return w

def m(b):
    return int(5 * G**b)

def R(b):
    return 2 * ceildiv(911 * m(b), 1000)

def block_index(k):
    b = 0
    while m(b) < k:
        b += 1
    return b

# Upper bound log(x), for rational x >= 1.
def log_upper(x, n=1000):
    t = (x - 1) / (x + 1)
    if t == 0:
        return F(0)
    s = sum(t**(2*i+1) / (2*i+1)
            for i in range(n))
    return 2 * (
        s + t**(2*n+1) /
        ((2*n+1) * (1-t*t))
    )

assert log_upper(Q, 12) < F(445, 1000)
assert G**5 > Q

# Block modulus.
Z = sum(F(R(b)) / Q**b for b in range(50))
Z += F(911, 100) * (G/Q)**50 / (1-G/Q)
Z += 2 * Q**(-50) / (1-1/Q)

assert Z < F(35513, 1000)
assert Z / 36 < F(987, 1000)
assert Z / F(831, 10) + F(564, 1000) < F(992, 1000)

# Block Bonferroni loss.
loss = sum(
    Q**m(b) * (F(445, 1000)*m(b))**R(b)
    / factorial(R(b))
    for b in range(20)
)

assert m(20) >= 80
assert F(272,100)*F(445,1000)/F(1822,1000) < F(2,3)
assert Q**500 * F(2,3)**911 < F(3,4)**500

loss += 4 * F(3,4)**80
assert loss < F(244,10000)

# Linear weight reciprocal sums.
for A, rho, bound in [
    (F(831,10), F(564,1000), F(287,100)),
    (F(36), F(55,100), F(2037,1000))
]:
    x = A*rho
    assert log_upper(x) - 1 + 1/x < bound

# Original factored violation bound.
def factored_cost(c, first, rho, mu0):
    total = F(0)
    for k in range(first, 128):
        h = min(k+c+1-omega(k), 101+isqrt(k-1))
        mu = mu0 + F(445,1000)*block_index(k)
        v = F(1)
        best = F(1)
        for r in range(1, h):
            if r >= rho*h:
                break
            v *= mu / (h+1-r)
            best = min(best, v / (1-F(r)/(rho*h)))
        total += best
    return total

assert factored_cost(
    6, 1, F(564,1000), F(287,100)
) < F(760,1000)

assert factored_cost(
    4, 13, F(55,100), F(2037,1000)
) < F(16,1000)

assert factored_cost(
    5, 13, F(55,100), F(2037,1000)
) < F(7,1000)

# Small jumps of the Selberg denominator.
D = 200

def small_moment(j):
    return (
        23 * (F(1,D)**j - Q**(-12*j))
        + 5 * (G/Q**j)**12
          * (1-Q**(-j)) / (1-G/Q**j)
    ) / j

assert small_moment(1) < F(178,1000)
assert small_moment(2) < F(364,10**6)

assert F(364,10**6) / (
    F(364,10**6)+F(122,1000)**2
) < F(3,100)

# Lower logarithm bounds by atanh series.
# Each value below is a lower bound scaled by S.
lam = [0]*(D+1)
p0 = S

for b in range(12):
    a = Q**(-b-1)
    btop = Q**(-b)
    for j in range(2, D+1):
        lo = max(a, F(j-1,D))
        hi = min(btop, F(j,D))
        if hi <= lo:
            continue
        t = (hi-lo)/(hi+lo)
        for z in range(1,12,2):
            lam[j] += int(2*m(b)*S*t**z/z)
        p0 = int(p0*(lo/hi)**m(b))

# Panjer recurrence, rounded down.
p = [p0]
cdf = [p0]

for i in range(1,2200):
    a = sum(j*lam[j]*p[i-j]
            for j in range(2,min(D,i)+1))
    p.append(a//(S*i))
    cdf.append(cdf[-1]+p[-1])

assert 100*cdf[1548] > 79*S
assert 97*cdf[1548] > 77*S

# Exact upper sums for the simplex integrals.
N = 600
C = 432                 # 0.72 * N

def simplex_cost(c, orders):
    total = 0
    for k, r in enumerate(orders, start=1):
        h = k+c+1-omega(k)
        assert h*C > N*r

        E = 1/(36*Q**block_index(k))
        weights = []

        for i in range(C):
            a = max(F(i,N), E)
            b = F(i+1,N)
            if b <= a:
                continue
            # log(b/a) <= (b^2-a^2)/(2ab)
            z = (b*b-a*a)/(2*a*b)
            weights.append((
                i, ceildiv(S*z.numerator,z.denominator)
            ))

        coeff = [S]
        falling = 1

        # Truncated polynomial convolution.
        # All coefficients are rounded upwards.
        for j in range(r):
            new = [0]*C
            for i, a in weights:
                for t in range(min(len(coeff),C-i)):
                    new[i+t] += a*coeff[t]
            coeff = [ceildiv(v,S) for v in new]
            falling *= h-j

        z = 0
        for i, wgt in enumerate(coeff):
            index = min(
                2199,
                D*18*(998*N-1000*(i+r))//(1000*N)-60
            )
            assert index >= 0 and cdf[index] > 0
            z += ceildiv(
                wgt*(C-i)*S*100,
                97*cdf[index]
            )

        total += ceildiv(
            z*h, falling*(h*C-N*r)
        )

    return F(total,S)

r4 = [3,3,4,5,5,5,6,7,7,7,8,8]
r5 = [3,3,4,4,5,4,5,6,6,6,7,7]

assert simplex_cost(4,r4) < F(801,1000)
assert simplex_cost(5,r5) < F(359,1000)

assert F(244,10000)+F(801,1000)+F(17,770) < F(848,1000)
assert F(244,10000)+F(359,1000)+F(8,770) < F(394,1000)

# Lower obstruction. All rounding is downwards.
def obstruction(c):
    B = 10**15
    total = 0
    for k in range(1,51):
        h = k+c+1-omega(k)
        best = B
        for i in range(20*h):
            # x = i/20, y = (i+1)/20
            val = B
            bh = B
            for r in range(1,h):
                val = val*i//(20*(h+1-r))
                bh = min(bh,val)

            y = i+1
            t = (4000+y)**200
            penalty = (
                200*B*(t-4000**200)//(h*y*t)
            )
            best = min(best,bh+penalty)
        total += best
    return F(total,B)

assert obstruction(1) > F(8392,1000)
assert obstruction(2) > F(7320,1000)
assert obstruction(3) > F(6242,1000)

print("All certificate inequalities passed.")