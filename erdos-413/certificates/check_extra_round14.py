# check_extra.py -- referee v14b.  Exact (integers / Fractions) assertions for every "hand check" of
# /home/claude/r14/proof14.md (section 7 list h1..h6, the sums of Props. 5.1 and 5.2, and the small
# numeric side-claims of sections 4-5 and 7) that neither cert_graded.py nor cert_eps_grh.py asserts.
# Transcendental comparisons (e, exp, log) are done with rigorous rational enclosures of exp.
# Part Z imports the certificate modules READ-ONLY to cross-check them against naive recomputation.
import sys
from fractions import Fraction as F
from math import isqrt, factorial, comb

results = []
def check(name, cond):
    results.append((name, bool(cond)))
    print(("PASS  " if cond else "FAIL  ") + name)

# ---------- rigorous exp enclosures for rational x >= 0 ----------
def exp_lo(x, n=40):
    x = F(x); assert x >= 0
    return sum(x**i / factorial(i) for i in range(n + 1))
def exp_hi(x, n=40):
    x = F(x); assert 0 <= x < n + 2
    return exp_lo(x, n) + x**(n + 1) / factorial(n + 1) / (1 - x / (n + 2))
def log_lt(a, c):   # log a < c   <=  a < exp_lo(c)
    return F(a) < exp_lo(c)
def log_gt(a, c):   # log a > c   <=  a > exp_hi(c)
    return F(a) > exp_hi(c)
e_lo, e_hi = exp_lo(1), exp_hi(1)

q = F(39, 25); g = F(1149, 1000)
def M(b): return 5 * 1149**b // 1000**b
def block(k):
    b = 0
    while M(b) < k: b += 1
    return b
def omega(k):
    n = 0; p = 2
    while p * p <= k:
        if k % p == 0:
            n += 1
            while k % p == 0: k //= p
        p += 1
    return n + (1 if k > 1 else 0)
def hk(k): return min(3 * k + 1 - omega(k), 101 + isqrt(k - 2))
def R(b): return 2 * ((911 * M(b) + 999) // 1000)

# ======================= h1 (section 3.2 bullets, l.58 of cert_graded) =======================
check("h1a  0.445 e/1.822 < 2/3", F(445, 1000) * e_hi / F(1822, 1000) < F(2, 3))
check("h1a' 0.445 e/1.822 in (0.663905, 0.663906)  (proof quotes 0.66391 / 0.6639)", F(663905, 10**6) < F(445, 1822) * e_lo and F(445, 1822) * e_hi < F(663906, 10**6))
# q (2/3)^1.822 < 3/4   <=>   q^500 (2/3)^911 < (3/4)^500
check("h1b  q (2/3)^1.822 < 3/4", q**500 * F(2, 3)**911 < F(3, 4)**500)
check("h1b' q (2/3)^1.822 in (0.7452, 0.7453)", F(7452, 10**4)**500 < q**500 * F(2, 3)**911 < F(7453, 10**4)**500)
check("h1b'' log(q(2/3)^1.822) in (-0.29408,-0.29406): i.e. value in (e^-0.29408, e^-0.29406)",
      (1 / exp_hi(F(29408, 10**5)))**500 < q**500 * F(2, 3)**911 < (1 / exp_lo(F(29406, 10**5)))**500)
check("h1c  M(20) = 80 and 80.4 < 5 g^20 < 80.5", M(20) == 80 and F(804, 10) < 5 * g**20 < F(805, 10))
check("h1d  5 g^20 (g-1) > 1 (so floor(5g^b) strictly increasing for b>=20)", 5 * g**20 * (g - 1) > 1)
check("h1e  M(b) strictly increasing for 20<=b<=400 (direct)", all(M(b + 1) > M(b) for b in range(20, 400)))
check("h1f  R_b >= 1.822 m_b for b<=400", all(1000 * R(b) >= 1822 * M(b) for b in range(400)))
check("h1g  direct: q^m (0.445m)^R / R! < (3/4)^m for 20<=b<=60",
      all(q**M(b) * (F(445, 1000) * M(b))**R(b) / factorial(R(b)) < F(3, 4)**M(b) for b in range(20, 61)))
check("h1h  sum_{m>=80}(3/4)^m = 4 (3/4)^80 (identity)", F(3, 4)**80 / (1 - F(3, 4)) == 4 * F(3, 4)**80)

# ======================= h2 =======================
check("h2   log q < 0.445", log_lt(q, F(445, 1000)))
check("h2'  0.444685 < log q < 0.444687", log_gt(q, F(444685, 10**6)) and log_lt(q, F(444687, 10**6)))
# ======================= h3 =======================
c198 = F(198, 10)
check("h3   log 19.8 - 1 + 1/19.8 < 2.037", log_lt(c198, F(2037, 1000) + 1 - 1 / c198))
check("h3'  value in (2.036186, 2.036188)", log_gt(c198, F(2036186, 10**6) + 1 - 1 / c198) and log_lt(c198, F(2036188, 10**6) + 1 - 1 / c198))
check("h3'' 0.55*36 = 19.8", F(55, 100) * 36 == c198)
# ======================= h4 =======================
check("h4a  0.138891 < log g < 0.138893", log_gt(g, F(138891, 10**6)) and log_lt(g, F(138893, 10**6)))
check("h4b  0.445/log g < 3.21", log_gt(g, F(445, 3210)))
check("h4b' 0.445/log g in (3.2039,3.2041)", log_lt(g, F(4450, 32039)) and log_gt(g, F(4450, 32041)))
check("h4c  kappa = log q/log g < 3.21  (q^100 < g^321)", q**100 < g**321)
check("h4c' kappa in (3.2016,3.2018)  (g^32016 < q^10000 < g^32018)", g**32016 < q**10000 < g**32018)
check("h4d  g^5 > q and 2.0026 < g^5 < 2.0027", g**5 > q and F(20026, 10**4) < g**5 < F(20027, 10**4))
# ======================= h5 =======================
check("h5a  q^-16 < 1/1000 < q^-15", q**16 > 1000 > q**15)
check("h5a' q^-16 in (0.000812,0.000814), q^-15 in (0.001267,0.001269)",
      F(812, 10**6) < q**-16 < F(814, 10**6) and F(1267, 10**6) < q**-15 < F(1269, 10**6))
check("h5b  M(15) = 40 and 40.1 < 5 g^15 < 40.2", M(15) == 40 and F(401, 10) < 5 * g**15 < F(402, 10))
# moment(j) of the script equals the proof's bracket (closed form of the geometric series), checked as identity on a long partial sum
for j in (1, 2):
    closed = (40 * (F(1, 1000)**j - q**(-16 * j)) + 5 * (g / q**j)**16 * (1 - q**(-j)) / (1 - g / q**j)) / j
    part = (40 * (F(1, 1000)**j - q**(-16 * j)) + 5 * sum(g**b * (q**(-b * j) - q**(-(b + 1) * j)) for b in range(16, 400))) / j
    rem = 5 * (g / q**j)**400 * (1 - q**(-j)) / (1 - g / q**j) / j
    check(f"h5c  moment({j}) closed form = proof's series (partial sum + exact remainder)", closed == part + rem and g / q**j < 1)
# ======================= h6 =======================
check("h6a  M(11) = 23 >= 22, M(10) < 22, block(22) = 11", M(11) == 23 and M(10) < 22 and block(22) == 11)
check("h6a' 23.0 < 5 g^11 < 23.1", F(230, 10) < 5 * g**11 < F(231, 10))
check("h6b  5 g^24 > 127 ; block(127) <= 24", 5 * g**24 > 127 and block(127) <= 24)
check("h6c  b(k) <= 11 for 2<=k<=23", all(block(k - 1) <= 11 for k in range(2, 24)))

# ======================= section 4.4 lists and constants =======================
check("L1   h_k list for k=2..23", [hk(k) for k in range(2, 24)] == [6, 9, 12, 15, 17, 21, 24, 27, 29, 33, 35, 39, 41, 44, 48, 51, 53, 57, 59, 62, 65, 69])
check("L2   b(k) list for k=2..23", [block(k - 1) for k in range(2, 24)] == [0, 0, 0, 0, 0, 2, 3, 4, 5, 5, 6, 7, 7, 8, 8, 9, 9, 10, 10, 10, 11, 11])
check("C1   rho <= 3018/3600 <= 0.8384 <= 0.84", F(3018, 3600) <= F(8384, 10**4) <= F(84, 100))
check("C2   1000*18*(0.998-(I+r)/3600) - 130 = 17834 - 5(I+r)  (all I+r <= 3036)",
      all(1000 * 18 * (F(998, 1000) - F(m, 3600)) - 130 == 17834 - 5 * m for m in range(0, 3037)))
check("C3   17834 - 5*3030 > 0 and 17834 - 5*(3023+13) >= 0", 17834 - 5 * 3030 > 0 and 17834 - 5 * 3036 >= 0)
check("C4   18(0.998-0.55) = 8.064 ; 8064-130 = 7934", 18 * (F(998, 1000) - F(55, 100)) == F(8064, 1000) and 8064 - 130 == 7934)
check("C5   0.995 * 0.8245 > 0.77", F(995, 1000) * F(8245, 10**4) > F(77, 100))
check("C6   Prop 4.3 range: s in [0.13,18.13]; d=1 gives s=17.964, index 17834 <= 18000", F(13, 100) <= F(17964, 1000) <= F(1813, 100) and 17964 - 130 <= 18000)
check("C7   t<=0.84 gives s = 18(0.998-t) >= 0.13", 18 * (F(998, 1000) - F(84, 100)) >= F(13, 100))
check("C8   binom(h,r) r! = h prod_{z<r}(h-z) ; binom(h-1,r-1)/binom(h,r) = r/h  (h<=64, r<=13)",
      all(comb(h, r) * factorial(r) == h * eval('*'.join(['1'] + [str(h - z) for z in range(1, r)])) and F(comb(h - 1, r - 1), comb(h, r)) == F(r, h)
          for h in range(2, 65) for r in range(1, min(h, 13) + 1)))
check("C9   for all admissible (C,h,r) (C=6..3018 step 6, 2<=h<=64, 1<=r<=13, Ch>2Nr): h > 2r and binom(h,r)(rho-2r/h) >= 1/(3600*64)",
      all(h > 2 * r and comb(h, r) * (F(Cc, 3600) - F(2 * r, h)) >= F(1, 3600 * 64)
          for Cc in range(6, 3019, 6) for h in range(2, 65) for r in range(1, 14) if Cc * h > 2 * 3600 * r))

# Lemma 4.1, brute force on exact rationals (random exponent vectors with sum <= 2): sum_J (rho - sum_J u)_+ >= C(h,r)(rho-2r/h)
import random, itertools
random.seed(1); ok = True
for _ in range(300):
    h = random.randint(2, 9); r = random.randint(1, h)
    w = [random.randint(1, 1000) for _ in range(h)]; tot = F(random.randint(1, 2000), 1000)
    u = [F(x, sum(w)) * tot for x in w]                       # sum u = tot <= 2
    rho = F(2 * r, h) + F(random.randint(1, 500), 1000)       # admissible: rho h > 2r
    lhs = sum(max(F(0), rho - sum(J)) for J in itertools.combinations(u, r))
    ok &= lhs >= comb(h, r) * (rho - F(2 * r, h)) > 0
check("L41  Lemma 4.1 (constant 2) on 300 random exact instances", ok)
# sharpness of the constant 2: equal exponents 2/h give equality
h, r = 6, 1; rho = F(7733, 10**4)
check("L41' equality case u_i = 2/h (constant 2 cannot be lowered)", sum(rho - F(2, h) for _ in range(h)) == comb(h, r) * (rho - F(2 * r, h)))

# ======================= Prop 5.1 (shifts 24..128) =======================
ks = range(24, 129)
check("T1   omega(k) <= 3 for 24<=k<=128", all(omega(k) <= 3 for k in ks))
check("T2   h_k >= 70 for 24<=k<=128", all(hk(k) >= 70 for k in ks))
check("T3   b(k) <= 24 and mu_k <= 12.72 for 24<=k<=128", all(block(k - 1) <= 24 and F(2037 + 445 * block(k - 1), 1000) <= F(1272, 100) for k in ks))
check("T4   (12.72/61)^10 < 1.6e-7 ; 1-400/770 > 0.48 ; 1.6e-7/0.48 < 3.4e-7 ; 105*3.4e-7 < 3.6e-5 ; 3.6e-5 + 105e-12 < 5e-5",
      F(1272, 6100)**10 < F(16, 10**8) and 1 - F(400, 770) > F(48, 100) and F(16, 10**8) / F(48, 100) < F(34, 10**8)
      and 105 * F(34, 10**8) < F(36, 10**6) and F(36, 10**6) + F(105, 10**12) < F(5, 10**5))
U = 10**12
def tail_exact():
    tot_ceil = 0; tot = F(0); never_one = True; r10_ok = True
    for k in ks:
        H = hk(k); mu = F(2037 + 445 * block(k - 1), 1000); best = F(1); a = F(1)
        for r in range(1, H):
            if 40 * r >= 11 * H: break
            a *= mu / (H - r + 1)
            cand = a / (1 - F(40 * r, 11 * H))
            if r == 10: r10_ok &= cand < F(34, 10**8)
            best = min(best, cand)
        never_one &= best < 1
        tot += best; tot_ceil += -((-U * best.numerator) // best.denominator)
    return tot, tot_ceil, never_one, r10_ok
tt, tc, never_one, r10_ok = tail_exact()
check("T5   independent exact tail2(3): integer value = 105 (= 1.05e-10 U), exact rational sum < 4e-17", tc == 105 and tt < F(4, 10**17))
check("T6   the starting value best=1 is never the active value; r=10 bound < 3.4e-7 holds for every k", never_one and r10_ok)

# ======================= Prop 5.2 (shifts >= 129, r = floor(h/4)) =======================
KMAX = 10**6
# smallest-prime-factor sieve for omega
om = [0] * (KMAX + 1)
for p in range(2, KMAX + 1):
    if om[p] == 0:
        for m in range(p, KMAX + 1, p): om[m] += 1
Ms = []; b = 0
while True:
    Ms.append(M(b))
    if Ms[-1] >= KMAX: break
    b += 1
groups = {}; okh = True; okres = True; bb = 0
for k in range(129, KMAX + 1):
    while Ms[bb] < k - 1: bb += 1                 # bb = block(k-1) = b(k)
    h = 101 + isqrt(k - 2)
    okres &= 3 * k + 1 - om[k] > h                # so h_k = 101 + floor(sqrt(k-2))
    okh &= h >= 112
    groups[(h, bb)] = groups.get((h, bb), 0) + 1
check("P1   for 129<=k<=1e6: 3k+1-omega(k) > 101+floor(sqrt(k-2)), so h_k = 101+floor(sqrt(k-2)) >= 112", okres and okh)
check("P2   for 129<=k<=1e6: mu_k <= h_k/4 (exact, actual block index)", all(F(2037 + 445 * b_, 1000) <= F(h_, 4) for (h_, b_) in groups))
check("P3   r=floor(h/4) admissible: 40 r < 11 h, and 1-40r/(11h) >= 1/11", all(40 * (h_ // 4) < 11 * h_ and 1 - F(40 * (h_ // 4), 11 * h_) >= F(1, 11) for (h_, b_) in groups))
crude = sum(cnt * 11 * F(1, 3**(h_ // 4)) for (h_, b_), cnt in groups.items())
sharp = F(0)
for (h_, b_), cnt in groups.items():
    r = h_ // 4; mu = F(2037 + 445 * b_, 1000); a = F(1)
    for i in range(r): a *= mu / (h_ - i)
    sharp += cnt * a / (1 - F(40 * r, 11 * h_))
check("P4   exact: sum_{k=129}^{1e6} 11*3^-floor(h_k/4) < 8.8e-11 < 1e-10", crude < F(88, 10**12) < F(1, 10**10))
check("P5   exact: sum_{k=129}^{1e6} mu^r/((h)_r (1-40r/(11h))), r=floor(h/4), is <= the crude sum and < 1e-10", sharp <= crude and sharp < F(1, 10**10))
print("        crude sum 129..1e6 = %.6e ; actual Lemma-5.0 sum with r=floor(h/4) = %.6e" % (float(crude), float(sharp)))
# old (inadmissible) choice r = floor(h/3)
check("P6   the old choice r=floor(h/3) is inadmissible for every h in 112..1200 (40r >= 11h)", all(40 * (h_ // 3) >= 11 * h_ for h_ in range(112, 1201)))
# analytic majorant for ALL k >= 129:  sum_{s>=11} 11(2s+1) 3^-floor((101+s)/4)
def term(s): return 11 * (2 * s + 1) * F(1, 3**((101 + s) // 4))
check("P7   groups: exponents 28 (s=11..14), 29 (15..18), 30 (19..22), 31+j (23+4j..26+4j, j<=300)",
      all((101 + s) // 4 == 28 for s in range(11, 15)) and all((101 + s) // 4 == 29 for s in range(15, 19))
      and all((101 + s) // 4 == 30 for s in range(19, 23)) and all((101 + 23 + 4 * j + i) // 4 == 31 + j for j in range(301) for i in range(4)))
check("P8   3^-28 < 4.38e-14, 3^-29 < 1.46e-14, 3^-30 < 4.86e-15", F(1, 3**28) < F(438, 10**16) and F(1, 3**29) < F(146, 10**16) and F(1, 3**30) < F(486, 10**17))
check("P9   group sums: < 5.02e-11, < 2.19e-11, < 0.90e-11",
      sum(term(s) for s in range(11, 15)) < F(502, 10**13) and sum(term(s) for s in range(15, 19)) < F(219, 10**13) and sum(term(s) for s in range(19, 23)) < F(90, 10**13))
Gj = lambda j: 11 * (200 + 32 * j) * F(1, 3**(31 + j))
check("P10  G_j = 11(200+32j)3^-(31+j) equals the 4-term group sum (j<=300); G_0 < 0.36e-11; ratio G_{j+1}/G_j <= 232/600 < 0.4 for all j>=0",
      all(Gj(j) == sum(term(23 + 4 * j + i) for i in range(4)) for j in range(301)) and Gj(0) < F(36, 10**13) and F(232, 600) < F(4, 10))
      # ratio = (232+32j)/(3(200+32j)) is decreasing in j, so <= its value 232/600 at j=0
full = sum(term(s) for s in range(11, 23)) + Gj(0) / (1 - F(4, 10))
check("P11  analytic majorant for all k>=129: sum_{s>=11} <= (groups) + G_0/0.6 < 8.8e-11 < 1e-10", Gj(0) / (1 - F(4, 10)) < F(6, 10**12) and full < F(88, 10**12))
check("P12  tail beyond 1e6 (s>=999, j>=244): G_244/0.6 < 1e-120", Gj(244) / (1 - F(4, 10)) < F(1, 10**120))
print("        analytic majorant (all k>=129) = %.6e" % float(full))
# ingredients of the analytic claim mu_k <= h_k/4 (needed only beyond 1e6)
check("Q1   2.037 + 0.445 = 2.482 ; 24.97 - 2.482 = 22.488", F(2037, 1000) + F(445, 1000) == F(2482, 1000) and F(2497, 100) - F(2482, 1000) == F(22488, 1000))
check("Q2   3.21*(4/e)*5^(-1/4) < 3.16   <=>  (3.21*4/(3.16 e))^4 < 5", (F(321, 100) * 4 / (F(316, 100) * e_lo))**4 < 5)
check("Q3   discriminant 3.16^2 - 4*(1/4)*22.488 < 0", F(316, 100)**2 - F(22488, 1000) < 0)
check("Q4   sqrt(k)-sqrt(k-2) < 0.09 for k>=129  (sqrt129 > 11.35, sqrt127 > 11.26, 2/22.61 < 0.09) ; (100-0.09)/4 >= 24.97",
      F(1135, 100)**2 < 129 and F(1126, 100)**2 < 127 and F(2) / (F(1135, 100) + F(1126, 100)) < F(9, 100) and (100 - F(9, 100)) / 4 >= F(2497, 100))
okb = True; bb = 0
for k in list(range(129, 5000)) + list(range(5000, KMAX + 1, 997)):
    while Ms[bb] < k - 1: bb += 1
    okb &= Ms[bb - 1] < k - 1 and 5 * 1149**(bb - 1) < k * 1000**(bb - 1)       # 5 g^(b-1) < k  =>  b-1 < log(k/5)/log g
check("Q5   b(k) - 1 < log(k/5)/log g, i.e. 5 g^(b(k)-1) < k (k=129..4999 and every 997th k to 1e6)", okb)
check("Q6   3k+1-log2(k) > 101+sqrt(k) at k=129 (3*129+1-8 > 101+12) and the difference increases", 3 * 129 + 1 - 8 > 101 + 12)

# ======================= fixed term and section 7 =======================
fixed0 = F(244, 10000) + F(1, 1000) / F(77, 100)
check("F1   0.0244 + 0.001/0.77 in (0.0256987, 0.0256988)", F(256987, 10**7) < fixed0 < F(256988, 10**7))
fixed = F(244, 10000) + (F(tc, U) + F(1, 1000)) / F(77, 100)
check("F2   fixed (with tail2 = 105/U) rounds to 0.025699", abs(fixed - F(25699, 10**6)) < F(1, 2 * 10**6))
check("F3   true tail (tail2/U + 1e-10)/0.77 <= (tail2/U + 0.001)/0.77", F(tc, U) + F(1, 10**10) <= F(tc, U) + F(1, 1000))

# ======================= Z: cross-check of the certificate code (read-only import) =======================
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import cert_eps_grh as G
C = G.C
ch = [G.charge2(F(3), k) for k in range(2, 24)]
check("Z1   sum_{k=2..23} charge2(3,k)/U rounds to 0.889541 ; first four 0.7174 0.1580 0.0133 0.0008",
      abs(F(sum(ch), U) - F(889541, 10**6)) < F(1, 2 * 10**6) and [round(c / U, 4) for c in ch[:4]] == [0.7174, 0.158, 0.0133, 0.0008])
check("Z2   tail2(3) from the script equals my independent value 105", G.tail2(F(3)) == tc)
tot = fixed + F(sum(ch), U)
check("Z3   TOTAL rounds to 0.915239, TOTAL < 1, 1 - TOTAL > 0.084", abs(tot - F(915239, 10**6)) < F(1, 2 * 10**6) and tot < 1 and 1 - tot > F(84, 1000))
check("Z4   CDF non-decreasing, CDF[0] > 0, CDF[7934]/S > 0.8245, 0.995*CDF[17834]/S > 0.77",
      all(C.CDF[i] <= C.CDF[i + 1] for i in range(18000)) and C.CDF[0] > 0 and C.CDF[7934] * 10000 > 8245 * C.S and 995 * C.CDF[17834] * 100 > 77 * 1000 * C.S)
check("Z5   mean < 0.05859, var < 2.38e-5, Cantelli ratio < 1/200 (strict)", C.mean < F(5859, 10**5) and C.var < F(238, 10**7) and C.var / (C.var + (F(13, 100) - C.mean)**2) < F(1, 200))
# naive (un-packed) recomputation of the table for block 0, r = 1, 2, 3 and h in {6, 9, 12, 15, 17} (shifts 2..6)
N, T, S = C.N, C.T, C.S
length = 3024
a = C.coefficients(0, length, False)
# coefficients: independent formula  ceil(T (y^2-x^2)/(2xy)),  x = max(i/N, 1/36), y = (i+1)/N
ok = True
for i in range(length):
    x = max(F(i, N), F(1, 36)); y = F(i + 1, N)
    v = 0 if x >= y else -((-T * (y * y - x * x) / (2 * x * y)).__floor__())
    ok &= v == a[i]
check("Z6   coefficients(0,.) = ceil(T (y^2-x^2)/(2xy)) with x=max(i/3600,1/36), y=(i+1)/3600 (so >= T log(y/x))", ok)
ok = True
for b_ in range(12):
    ab = C.coefficients(b_, 200 * 0 + length, False); E = F(25**b_, 36 * 39**b_)
    for i in (0, 1, 5, 40, 99, 100, 101, 500, 3023):
        x = max(F(i, N), E); y = F(i + 1, N)
        v = 0 if x >= y else -((-T * (y * y - x * x) / (2 * x * y)).__floor__())
        ok &= v == ab[i]
check("Z7   same for blocks 0..11 at sample cells, cut-off E = 1/(36 q^b)", ok)
def naive_table(hs, rmax):
    out = {}
    p = [T] + [0] * (length - 1)
    for r in range(1, rmax + 1):
        new = [0] * length
        for i, pi in enumerate(p):
            if pi == 0: continue
            for j in range(length - i):
                aj = a[j]
                if aj: new[i + j] += pi * aj
        p = [-((-x) // T) for x in new]
        total = first = 0
        for i in range(length):
            j = 17834 - 5 * (i + r)
            f = -((-p[i] * 200 * S) // (199 * C.CDF[j])); total += f; first += i * f
            if i % 6: continue
            for H in hs:
                if i * H <= 2 * N * r: continue
                den = T * (i * H - 2 * N * r)
                for z in range(1, r): den *= H - z
                val = -((-U * (i * total - first)) // den)
                if H not in out or val < out[H][0]: out[H] = (val, r, i)
    return out
nt = naive_table([6, 9, 12, 15, 17], 3)
print("        naive block-0 table (value, r, C):", {H: (v / U, r, i) for H, (v, r, i) in nt.items()})
check("Z8   naive convolution (no packing), r<=3, block 0: >= Q2 for h=6,9,12,15,17 and equal for h=6, 9", all(nt[H][0] >= G.Q2[(0, H)] for H in nt) and nt[6][0] == G.Q2[(0, 6)] and nt[9][0] == G.Q2[(0, 9)])

bad = [n for n, c in results if not c]
print("\n%d checks, %d passed, %d failed" % (len(results), len(results) - len(bad), len(bad)))
for n in bad: print("   FAILED:", n)
