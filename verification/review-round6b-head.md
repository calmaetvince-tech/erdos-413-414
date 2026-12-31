VERDICT: SOUND (sections 1, 2 and 4 of round6-proof.md, Round 6b) - no FATAL and no NEEDS-FIX finding; four MINOR remarks.
The 2/3 coefficient is now right in the text, the table and build6.parts; the Chen weight inequality holds for every factorisation type at a = .094/.096, b = .303.
I_4 = 0 is exact for every X (not only asymptotically): one prime >= X^a and three primes > X^b multiply to more than X^{a+3b} >= X > s.
All five certified heads reproduce digit for digit and are true lower bounds: my independent values exceed them by 5.4e-4 to 5.5e-4.
All seven frontier rows survive: (16,22) W, (17,21) W, (18,20) X, (19,19) V, (20,19) V, (21,19) V, graded-222 Y.

Scope: sections 1, 2, 4 only (section 3 charges and section 5 wall were not re-refereed here; I only re-ran the solver on the shipped tables). Conditional on GRH and asymptotic, as the author states.
Working files: `/home/claude/reviews/v6bchen/work/` - `indep.py` (own delay-equation solution and quadrature), `sched.py` (budget, loss, E, G), `weight.py` (type table and exhaustive integer check), `cells.py` (direction of every enclosure), `model.py` (finite-size normalisation model), `mut/` (mutation test). Nothing under /home/claude/v6b, /home/claude/v6 or /home/claude/erdos-413-414 was modified. Assertions were on.

---

## 1. OK - Chen weight inequality at the new parameters (section 2, second paragraph)

Facts used: s = (p-1)/2 < X/2; every prime factor of s is >= X^a (round 5 section 2: blocks remove the head unit below y_0, the linear sieve removes (y_0, X^a)). j = number of distinct primes of s in [X^a, X^b], m = number above X^b. Weight

    W = 1 - j/2 - (1/2)[(j,m)=(1,2)] - (1/2)[(j,m)=(1,3)] - [(j,m)=(0,3)].

A type (j,m) can occur only if j*a + m*b < 1 (strictly, because large primes are strictly above X^b and s < X/2). For a in {.094, .096}, b = .303 there are 24 types (j up to 10); `weight.py` lists them all. The ones that matter:

| j | m | exists | Omega | W | needed |
|---|---|---|---|---|---|
| 0 | 1, 2 | yes | 1, 2 | 1 | <= 1 OK |
| 1 | 0, 1 | yes | 1, 2 | 1/2 | <= 1 OK |
| 2 | 0 | yes | 2 | 0 | <= 1 OK (lossy, harmless) |
| 1 | 2 | yes | 3 | 1/2 - 1/2 = 0 | <= 0 OK |
| 0 | 3 | yes (3b = .909 < 1) | 3 | 1 - 1 = 0 | <= 0 OK |
| 1 | 3 | **no**: product > X^{a+3b}, a+3b = 1.003 / 1.005 | - | - | - |
| 0 or 1 | >= 4 | no: 4b = 1.212 > 1 | - | - | - |
| >= 2 | any, j+m >= 3 | yes | >= 3 | <= 0 | OK |

Boundary questions asked in the brief:

- **Is a + 3b = 1.003 a safe margin?** Yes, and no margin is needed. The small prime is >= X^a and each large prime is > X^b, so the product is > X^{a+3b} >= X^1 > X/2 > s. This is an exact inequality for every X > 1; it would hold even at a + 3b = 1. With the actual values the product exceeds s by a factor of more than 2*X^{.003}.
- **s <= X/2 rather than X^1.** Only helps existence questions (fewer types). The densities are computed with exponent sum 1; the difference is a factor X^{-log 2/log X}, i.e. o(1) in every integral. The interval-length bookkeeping is in finding 2.
- **Primes exactly at X^a or X^b.** A prime equal to X^b is "small" (closed interval in the proof), consistently in the single-prime sum, the classes and the integrals; faces have measure zero. Primes of s below X^a do not exist.
- **Non-squarefree s.** If j counts distinct primes, a non-squarefree s can violate the inequality (e.g. r^2 u has W = 1/2 with Omega = 3). These are at most sum_{l >= X^a} X/l^2 = O(X^{1-a}) = o(M), each with W <= 1, as the proof says. Retaining diagonals in the ordered upper bounds only over-subtracts.

Exhaustive check (`weight.py`, all s in (Y/4, Y/2], Y = 2*10^7, all prime factors >= Y^a): for (a,b) = (.094,.303), (.096,.303), (.105,.25) there are 57,639 / 30,737 / 37,976 violations and **every one is non-squarefree**; zero squarefree violations. Type (1,3) has 0 members at b = .303 and 1,407 at b = 1/4; type (0,3) has 618 at b = .303.

Class table against the proof: b = 1/4: (1,2), (0,3), (1,3) all present. 1/4 < b < 1/3: (1,2), (0,3) present, (1,3) present iff a + 3b < 1. b = 1/3: only (1,2), upper limit b. b > 1/3: only (1,2), small exponent limited to t < 1-2b, empty if a + 2b >= 1; the single-prime integral J still runs to b. All as stated in the proof. The weight inequality needs b >= 1/4 (so m <= 3); the code asserts 4v >= M.

## 2. OK - coefficients, re-derived from the assembly of G

**Rule.** Primes p in (X/2, X]: about X/(2 log X). A class with unordered density delta has delta*(X/4)/log X members s in (X/4, X/2], ratio delta/2. Progressions: phi(W)/phi(W/2) = 2, so the ratio of local masses is delta. Block and prescribed factors are identical on both sides (head unit j=2 replaced by j=1). Upper sieve on 2s+1 over (y_0, X^{D/2}) at level D: factor E*F(2)*V_{D/2} = E*e^gamma*(2a/D)*V_a. Dividing by M = 2 e^gamma a M_0 gives N_class/M <= E*delta/D. Subtracting with weight w gives w*E*delta/D = (E/(2D)) * (2*w*delta). **So a class enters I with coefficient 2*w*delta.** Confirmed.

**Is the function A needed on the switched side?** No. The normalised upper multiplier is E*A(D/c)/D with c the sifting exponent; c = D/2 gives A(2) = 2F(2)/(2e^gamma) = 1. Any c >= D/3 gives the same 1/D because A = 1 on [1,3]. This is exactly round 5's treatment. The three classes are separate terms at the same level D; nothing is added to the modulus budget.

**Densities** (exponents t_i, measure prod dt_i/t_i for all but the last prime, 1/(1-sum) for the last):

- (1,2): t in [a, min(b, 1-2b)] (two primes > b must fit in 1-t, so t < 1-2b; for b <= 1/3 the limit is b). Inner integral over the smaller large prime, b < v < (1-t)/2: log((1-b-t)/b)/(1-t). Unordered delta = L_1, w = 1/2, entry **L_1**.
- (0,3): ordered density with first exponent t in [b, 1-2b] is 2 log((1-b-t)/b)/(t(1-t)), total 2 L_0; unordered delta = L_0/3; w = 1; entry **2 L_0/3**.
- (1,3): 2 L_4 ordered over the three large primes, /6, w = 1/2, entry **L_4/3**. The inner integral int_a^{s-b} dt/(t(s-t)) = (1/s) log((s-a)(s-b)/(ab)) is right, and min(b, s-b) = s-b because s - b <= 1-3b <= b for b >= 1/4.

First-principles two-dimensional quadrature over the unordered regions (no closed inner integral), a = .096, b = .303: d(1,2) = 0.730737690691 = L_1; d(0,3) = 0.018746247372 = L_0/3; required I_3 = d(1,2) + 2 d(0,3) = 0.768230185435 = L_1 + (2/3) L_0. All to 28 digits.

**J.** Forcing a prime l = X^t of s: congruence density 1/(l-1), remaining level D - t, s-roughness cutoff min(a, D-t), normalised multiplier E*A(max(1,(D-t)/a))/(D-t), Mertens gives dt/t. Hence J = int_a^b A(max(1,(D-t)/a))/(t(D-t)) dt. At the new parameters (D-b)/a >= 1.89, so the max is inactive. The upper limit is b for every b. Correct.

**Lower term.** S/M >= (B(D/a) - Delta*E*A(D/a))/D with u = D/a in [5.05, 5.16] >= 2. E = 1/(1-Delta) >= e^Delta is a valid replacement for round 5's 1.001.

## 3. OK - independent numbers and direction of every enclosure

Own solution of A' = B(u-1)/(u-1), B' = A(u-1)/(u-1) (closed forms on the first intervals, Chebyshev interpolants of nested quadratures after, 30 digits), own quadrature (`indep.py`). Columns "code" are build6.parts (regenerated).

| (D, a, b) | B(D/a)/D mine / code (lower) | J mine / code (upper) | I_3 mine / code (upper) | I_4 | ideal G mine / code |
|---|---|---|---|---|---|
| .486 .096 .303 | 2.9199176 / 2.9198951 | 4.0641376 / 4.0648462 | 0.7682302 / 0.7683862 | 0 / 0 | 0.0974886 / (V,W,X below) |
| .485 .096 .303 | 2.9197943 / 2.9197669 | 4.0751209 / 4.0758312 | 0.7682302 / 0.7683862 | 0 / 0 | 0.0902440 |
| .487 .096 .303 | 2.9200377 / 2.9200054 | 4.0532903 / 4.0539972 | 0.7682302 / 0.7683862 | 0 / 0 | 0.1046552 |
| .485 .094 .303 | 2.9830690 / 2.9830314 | 4.1662713 / 4.1670119 | 0.7842012 / 0.7843609 | 0 / 0 | 0.0914785 / 0.0909060 |
| .4889 .105 1/3 | 2.6621244 / 2.6620952 | 4.2521045 / 4.2527839 | 0.4623884 / 0.4624997 | 0 / 0 | 0.0631857 / 0.0627029 |
| .48 .105 1/4 (regression) | 2.6593772 | 2.8551848 | 1.1718163 (code 1.1720138) | 0.0265217 (code 0.0265401) | -0.0164840 / -0.0169701 |

Every code value is on the safe side of mine; effects6, regression and count_types logs reproduce byte for byte. The ideal heads in effects6.txt and the README parameter list agree with these.

Direction, cell by cell on [i/M, (i+1)/M], M = 30000:

- Delay tables: AU/BU use the numerator at the right node and denominator j-1, rounded up; AL/BL the left node and denominator j, rounded down. A(x) reads AU at ceil(Px), B(x) reads BL at floor(Px). Sampled against my functions at 160 points: no violation; table width 2.1e-5 at u = 5.06.
- J: A nondecreasing, argument (D-t)/a decreasing in t, so the left endpoint index ceil((d-i)P/l) is an upper value; 1/t <= M/i; 1/(D-t) <= M/(d-i-1), and d-i-1 >= d-v > 0 at the last cell. No singular point in [a,b].
- I_3: log((1-b-t)/b) decreasing, left endpoint; denominators i and M-i-1; the argument is >= 1 because i < M-2v, so the upper-log routine's precondition holds. The integrand vanishes at t = 1-2b; the last cell uses log((v+1)/v) > 0, an upper value. Weight 1 on range(l, min(v, M-2v)), 2/3 on range(v, M-2v). For b > 1/3 the first range is clipped at 1-2b and the second is empty; at b = 1/3 the second is empty.
- I_4: range(l+v, M-2v) is empty exactly when a + 3b >= 1.
- Mesh alignment: D*M, a*M, b*M are asserted integral with exact fractions (14580/2880/9090 etc.), so the sums cover [a,b] and [b,1-2b] exactly.
- Upper log: 2000 random arguments, never below the true value; the remainder bound 2/(33*(8/9)) < 1 is correct.
- Windowed comparison (`cells.py`): on every window of 500 cells the code sum exceeds the true integral (minimum slack 1.8e-5 for J, 2.3e-6 for I_3).

## 4. OK - schedules V, W, X, Y, Z: budget, loss, E, G

Recomputed from the raw lists (`sched.py`), continuation m_j = floor(41 * 1.4^{j-t+1}), R_j = 4 m_j.

| | beta (code bound) | beta (exact continuation) | D + beta | prefix loss sum | Delta used | E | G certified (log) | G mine, exact integrals |
|---|---|---|---|---|---|---|---|---|
| V | 0.013979380 | 0.013978635 | 0.49997938 | 3.11656e-4 | 3.118e-4 | 1.000311897 | 0.095157351 | 0.095694832 |
| W | 0.013979717 | 0.013978985 | 0.49997972 | 3.58826e-4 | 3.590e-4 | 1.000359129 | 0.094885697 | 0.095423203 |
| X | 0.013979288 | 0.013978591 | 0.49997929 | 3.48251e-4 | 3.484e-4 | 1.000348521 | 0.094946706 | 0.095484206 |
| Y | 0.014979394 | 0.014977548 | 0.49997939 | 2.32947e-4 | 2.331e-4 | 1.000233154 | 0.088357895 | 0.088901422 |
| Z | 0.012979198 | 0.012977593 | 0.49997920 | 2.35781e-4 | 2.359e-4 | 1.000235956 | 0.102753827 | 0.103299895 |

- D + beta < 1/2 in all five (also < .49999 as asserted). Regenerated JSON tables for V-Z are byte-identical to the shipped ones; logs/generation.txt matches.
- **beta tail.** The code replaces floor(n g^j) by n g^j and drops the cap H-1: both only increase the sum, and g/q <= 1.4/1.9 < 1 so the geometric series converges. The code bound exceeds the exact continuation sum in every schedule. The first block contributes R_* L^{-5} = o(1).
- **Loss tail.** Per block 3^m (.96 m)^{4m}/(4m)! <= (3 (.96e/4)^4)^m = 0.5434^m <= (16/27)^m; log q <= log 2.4 = 0.8755 < .96 (asserted); inverse avoidance e^{lambda(1+o(1))} <= 2.62^m < 3^m uniformly because every endpoint is >= z. First continuation count is 57 >= 45 and the counts increase by at least 16 per step, so sum <= (16/27)^45/(1-16/27) = 1.5e-10. The exact continuation losses sum to less than 1e-50.
- **Growing-window cap.** Once m_j is capped at H-1, R_j = 4(H-1) still satisfies the per-block bound (16/27)^{H-1}; the number of active blocks is O(log L) while H is about 10L, so 45 + (j - j_0) <= H-1 on all of them eventually and the same geometric majorant covers them. The cap is reached before z because log q/log g <= 2.61 < 5. Correct.
- Prefix losses use the exact limit q^m (m log q)^R/R!; the code adds one unit of 1e-7 after rounding up, which supplies the strict slack needed for "eventually". All R_j are even.

## 5. MINOR - count_types.py is a useful regression test, not an independent check of the normalisation

What it does test: (a) production I_3 equals d1 + 2*d0 and I_4 equals an independently parameterised d4 to within the quadrature slack. My mutation test: changing the weight back to 1/3, or scaling the triple integrand by 0.8, makes regression.py, effects6.py and count_types.py all fail. (b) At b = 1/4 only, the exact integer ratio (0,3):(1,2) is within .04 of d0/d1, which would catch a factor 2 in d0. (c) Zero counts for the classes that should be empty (including (1,3) at b = .303).

What it does not test:

- The "2" in d1 + 2*d0 (weight 1 against 1/2) is typed into the test; it is the same assertion as the production code, not a derivation. The previous FATAL error was exactly of this kind.
- d1 and d0 use the same integrand P_b as production; only d4 is derived differently.
- The integer counts cannot confirm the absolute size of delta: at Y = 4*10^7 the scaled counts are 0.50 against 0.747 and 0.0093 against 0.0187 at the production cut, and no assertion is made there. I re-ran at Y = 10^6, 4*10^7, 10^9: 0.479, 0.501, 0.537 and 0.0098, 0.0093, 0.0130 (slow, not monotone).
- Docstring says "No certificate functions used" but the file imports build6.parts.

To close that gap I checked the normalisation separately (`model.py`): a finite-size logarithmic-integral model of the two classes gives 0.94 of the exact (0,3) count at Y = 10^9, and its scaled value tends to the claimed densities (0.7165, 0.7380, 0.7441, 0.7459 towards 0.7467; 0.01385, 0.01719, 0.01827, 0.01859 towards 0.01875 at Y = 10^9, 10^30, 10^100, 10^300). The (1,2) count is 25% under the model at 10^9 because Y^a is only 7. So the densities are right; the shipped counts are simply too small to show it.

## 6. OK - section 1 (classes, slots, loss) and section 4 (finite optimisation)

- 3*5*9*11 = 1485 classes; s_k formula is the exact number of primes <= w dividing n-k; solve6.base computes k+1-s_k correctly for k <= 42.
- Slot rule: slot k is covered in block j iff m_j >= k-1; counts are asserted nondecreasing, so coverage persists on all lower blocks and the cutoff is X^{1/(Y q^j)} as used.
- Section 4 exchange argument: with decrements nondecreasing in the slot index, sorted cost minus inverted cost = sum over t of (d_i(t) - d_{i'}(t)) <= 0; feasibility of the swapped cells follows from nondecreasing first-feasible columns; adjacent-row checks chain correctly. For the **existence** rows only "cost of the listed assignment < G - tail" is needed, which holds; optimality matters only for the "earliest K / minimum total in these tables" statements.
- solve6 re-run on the shipped tables reproduces all seven margins: W (16,22) 0.005702943; W (17,21) 0.028299313; X (18,20) 0.025959311; V (19,19) 0.000935268; V (20,19) 0.013110668; V (21,19) 0.021768472; Y graded total 222 0.000461957. sensitivity6 log reproduces byte for byte.

## 7. MINOR - presentation

- Section 2 never states the weighted expression as a single display; the table carries it. A one-line display "W = 1 - j/2 - ..." with the type table of finding 1 would make the step checkable at a glance.
- Section 2 "disappears when a + 3b >= 1": add the one-line reason (strict inequality for large primes, s < X/2), since two frontier rows rest on I_4 = 0 with a + 3b = 1.005.
- The two thinnest rows, V (19,19) at 9.35e-4 and Y graded at 4.62e-4, are smaller than the quadrature slack in the head (about 5.4e-4, of which 3.5e-4 is the J upper sum). This is not an error - the slack is on the safe side - but it means those rows have roughly twice the real margin they report, and a finer mesh for J would show it.

## 8. Effect on the heads and frontier

No error found, so no correction. Certified heads stand: V 0.09515735, W 0.09488570, X 0.09494671, Y 0.08835789, Z 0.10275383. All seven frontier rows survive, subject to sections 3 and 5 and the base proof, which are outside this report.
