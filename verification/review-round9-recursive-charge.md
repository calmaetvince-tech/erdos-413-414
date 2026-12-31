POINTWISE INEQUALITY Q_h(t) >= 1 (proof9 §1): SOUND. Proved from scratch (F1), no violation in 2864 exact evaluations of the author's actual policy (min Q = 1 to 1e-15, attained at equal exponents).
COST DERIVATION (proof9 §2): SOUND, conditional on GRH and on the inherited forced-divisor estimate (round5-revised §3, proof8 §4), which is used exactly as in Round 8: one squarefree product, one label, multiplier at the terminal exponent only (F3-F5).
IMPLEMENTATION (charge9.py, read() in solve9/front9): SOUND. All 11 d9 tables regenerate byte-identically; 1147/1147 cells of Q, W, V, X are >= my independent value; every rounding and endpoint goes upward (F6-F9).
Nothing is wrong, so no corrected charge is needed. X slot 0, h=20: best one-stage 0.014673 (mine, any r, any rho<D); true cost of the author's recursive policy 0.0070115 (my DP) = 0.0070108 +- 0.0000016 (my Monte Carlo); table 0.007309353791 (4.2% above true, safe side). The halving is real.
Exactness from shift 18 survives as far as the tail charge is concerned: (21,18) Q margin 0.008705501616 and (20,18) Q 0.001697431296 confirmed (raw tables + true assignment give 0.008881893207 and 0.001984111418). Conditional on the head G in f9_*.json, which I did not review. No FATAL, no NEEDS FIX; six MINOR.

Work directory: /home/claude/reviews/v9charge/work (regen/ = copy of the package run as shipped, mine/ = my own code and logs). Nothing under /home/claude/v9, v8, v6b, erdos-413-414 was modified. Python with assertions on throughout.

---------------------------------------------------------------------------------------------------

## Findings

### F1. OK — the pointwise inequality, proved independently (task 1)

Setting. A node is (h, t, marked set): h = remaining requirement, t = exponent sum of the marked primes. "Failing node" means: n-k has at least h unmarked prime factors above X^theta. All primes involved are distinct prime factors of the one integer n-k < n <= X, so (marked exponents) + (unmarked exponents) <= 1. The bound 1 is the right normalisation; forced small primes and anything below the cutoff only make the sum over the relevant primes smaller.

Claim: Q >= 1 at every failing node. Induction on h.
- Leaf (stop): Q = 1.
- Non-leaf with action (r, b), d = b - t - (r/h)(1-t) > 0. Let N >= h be the true number of unmarked factors above the cutoff. Pick any h of them, exponents x_1..x_h, sum <= 1-t.
  1. Every term of the sum is >= 0, so the sum over all ordered r-lists from the N factors is >= the sum over lists from the chosen h. (Task 1b: yes, superset is fine.)
  2. A child reached by ANY list (inside or outside the chosen h) has N-r >= h-r unmarked factors and requirement h-r, so it is a failing node, and Q_child >= 1 by induction. Needed only where the weight is positive.
  3. Sum over ordered r-lists of the chosen h of (b-t-u)_+ >= sum of (b-t-u) = (h)_r (b-t) - r (h-1)_{r-1} sum x_i >= (h)_r (b-t) - r (h-1)_{r-1} (1-t) = (h)_r d. (Each factor sits in r (h-1)_{r-1} ordered lists: checked.)
  Hence Q >= 1.
- Task 1c (many more than h factors): Q only grows; the cost side integrates over all lists (F3), so nothing is missed.
- Task 1d: the action is a function of (h, cell of t, slot) only (argmin stored per cell; F7). d > 0 is enforced on the whole cell (right endpoint). Where no action is feasible the program stops (value = stop multiplier). In the code r*N < B*h with B < 0.486 N, so r < h/2 always; a child with h-r = 0 never occurs.
- Task 1e: the same cutoff theta is used at all depths (the single clipped bin vector of `powers`, charge9.py lines 8-9).
- Task 1f: one stage, t = 0, children all leaves: (h)_r d = r! C(h,r) (b - r/h), and the ordered sum is r! times the unordered one. This is exactly the Round 5-8 inequality with rho = b. Numerically, the author's recursion with r = 1 and stop children at X slot 0, h = 8 gives 3.326138 (b = .461) against my best one-stage 3.325526 (rho = .4668 free): same object.

Numerical confirmation (mine/mc_point.py): exact evaluation of Q by a bitmask DP over all subsets, using the author's extracted policy, on 2864 multisets: h = 8..21, N = h..h+4 factors, sum = 1 exactly, sum < 1, all equal, many at the cutoff plus a few large, two-level. Minimum Q found: 0.9999999999999992 (equal exponents, float noise). No violation.

### F2. OK — why the gain is plausible (task 5)

The one-stage Markov inequality is tight only when all h exponents equal 1/h, and it can mark fewer than rho*h < h/2 of the h required primes, with one global constraint on their sum. The recursion re-applies the same averaging step to the primes that remain, with the remaining budget 1-t: when the marked primes turned out small (which is where the measure dx/x lives) it keeps demanding more primes, and when they are large it stops. The policy the program finds is almost always r = 1 with a small threshold (X slot 0, h = 20: root b = .216, then .256, .296, ... .485): each marked prime is capped individually (shorter log range per prime), and on average 9.7 primes are marked (max 11) instead of 8. Each extra prime costs a factor about mu/(h-i) < 1. The gain grows with h (ratio new/old: 0.96 at h = 12, 0.50 at 20, 0.24 at 24, 0.035 at 32), as this explanation predicts.

### F3. OK — cost derivation from scratch (task 2)

Because the weights depend on the list of primes only (never on n beyond divisibility), the tree can be expanded before sieving:
sum_n B_+(n) Q(n) = sum over terminal ordered lists (l_1..l_m) of [product of stage weights] x sum_n B_+(n) 1[l_1...l_m | n-k].
The inner count is the Round 8 forced-divisor bound with d_0 = l_1...l_m, total exponent T: at most M x E A_*(D-T)/(D-T) x prod 1/l_i (1+o(1)), A_*(v) = (3/8)A(v/.072) + 5/8. Mertens turns each prime sum into dx/x on x >= theta. Result: the recursion of §2 with terminal value F_stop(T) = E A_*(D-T)/(D-T).
- Ordered lists, so no 1/r! in the integral, and (h)_r in the denominator: consistent with the pointwise sum over ordered lists, and with the old charge (1/(r! C(h,r)) = 1/(h)_r).
- The multiplier appears once, at the terminal exponent. The code stores (D-t)F_h(t); the factor (D-t-u) cancels between the parent kernel (b-t-u)/(D-t-u) and the child's stored value, so no intermediate multiplier is applied. My Monte Carlo (F8) applies the multiplier once at the leaf and reproduces the DP to 0.01%.
- Support: at every stage the weight vanishes unless t+u < b <= D - .001. Largest gap list entry is gap = 1, i.e. b = D - .001. My Monte Carlo observed max terminal T = .485 (X, W, V; D = .486) and .484 (Q; D = .485). Residual level >= .001 > 1/Y for every schedule (largest 1/Y = 1/2972 = .000336). Same extreme as Round 8 (rho = D - .001 was already in its list).
- Weights are bounded: on a used cell d >= 1/(N h) (strict positivity at the right endpoint, integer arithmetic).

### F4. OK — many forced primes on one label (task 2, last part)

Shifts 3..42 only. All forced primes exceed the slot cutoff y_j > z, so they carry no assigned labels: the 1.1 refill factor of round5-revised §3 (large-shift convention) is not involved. Each forced prime is handled by the ordinary deletion rule (relative density 1/(l-1-nu) = 1/l + O((H+1)/l^2)); with at most 31 primes per list the product of corrections is 1 + o(1). Block loss E: deleting primes from a block only helps (round5-revised §3). Level: one modulus d_0 x (sieve level X^(D-T)) x blocks, total D + beta < .49999 (asserted in cert6.py line 50), not D per stage. Multiplicity: a product arises from at most 32! orderings times a bounded number of batch splittings; bounded weights; so X^o(1) per modulus stands. Round 8 already forced up to 15 primes on one label; the step from 15 to 31 changes constants only.

### F5. OK — expected-cost formula checked by direct simulation

mine/mc_cost.py samples ordered lists directly (log-uniform exponents, author's policy looked up per node, stage weights L^r (b-t-u)_+/((h)_r d), terminal multiplier once). 4,000,000 samples each:

| slot, h | Monte Carlo | my DP | table |
|---|---:|---:|---:|
| X 0, 8 (recursive row) | 3.32615 +- 0.00022 | 3.326138 | 3.328508680855 |
| X 0, 12 | 1.45059 +- 0.00018 | 1.450614 | 1.456169522120 |
| X 0, 16 | 0.174822 +- 0.000032 | 0.174828 | 0.177599246811 |
| X 0, 20 | 0.00701083 +- 0.0000016 | 0.00701146 | 0.007309353791 |
| X 0, 24 | 0.000118212 +- 3.1e-8 | 0.000118202 | 0.000129315418 |
| Q 0, 20 | 0.00525426 +- 0.0000012 | 0.00525435 | 0.005496851439 |
| W 0, 20 | 0.00649067 +- 0.0000015 | 0.00649144 | 0.006773206131 |
| V 0, 21 | 0.00242426 +- 5.7e-7 | (not tabulated) | 0.002556974905 |

### F6. OK — charge9.py line by line (task 3)

- `powers` (lines 8-23): bin i = [i/N,(i+1)/N), upper log mass, bin clipped at theta (zero if entirely below). No-carry assert before each packed product. Ceil after each product. Normalised vector b_j = ceil(Z p_j/P), multiplier P/(ZT): upper.
- `stop(i)` (lines 29-31): E A_*(D - i/N), left end of the cell. A_* is nondecreasing, so this is the cell maximum of (D-t)F_stop(t). build6 A is an upper enclosure.
- Child value (lines 41-42): `ext[k] = max(arr[h-r][k..k+r])`. With t in cell i and fresh lower indices summing to j, t+u lies in [(i+j)/N, (i+j+r+1)/N), i.e. cells i+j..i+j+r. So the code does not rely on monotonicity of the child in t; it takes the maximum over every cell the child can be in. Correct. Indices beyond R have zero kernel.
- Kernel (line 50): ceil(ext[k] (B-k)/(DN-k)) at k = i+j, the left end. (b-s)/(D-s) decreases in s because b < D. Upper. Zero for k >= B.
- Correlation (line 51): I checked the index algebra: entry i equals sum_j integrand[i+j] b[j]. int64 is safe: integrand < 2Z, sum b <= Z+R, product < 2^62 (asserted line 33). np.convolve on int64 is exact.
- Outer ratio (lines 56-59): (D-t)/d(t) has derivative of sign D - b + (r/h)(1-D) > 0, so the right end (i+1)/N is the maximum. Feasibility m = floor((Bh - rN - 1)/(h-r)) is exactly "(B-i-1)h - r(N-i-1) > 0", i.e. d > 0 on the closed cell. Python integers for the comparison.
- Root (lines 52-54): exact t = 0, 1/(b - r/h), unscaled cost. Correct.
- h = 32 computes the root only (line 55); it is never a child. h >= 33: old Round 8 row. Rows 0..32: min(old, new) (line 70). Both are valid charges, so the minimum is.
- Regeneration: `python3 charge9.py X P W V T Y Q R S U Z` gives all eleven d9_*.json byte-identical to the shipped files. audit9.py reruns to the shipped log. separate9.py and joint9.py rerun to the shipped numbers.

### F7. OK — independent recomputation (task 4)

mine/policy.py extracts the author's per-cell action (copy of `solve` with the argmin recorded; asserted to reproduce d9). mine/eval.py is my own code: float, grid 1/4000 and 1/8000, measure dx/x projected on the grid preserving mass and first moment per bin, own delay-equation solver for A, (i) best one-stage over r <= 16 and every grid rho < D, (ii) true cost of the author's policy, (iii) pointwise-optimal policy in the same family. Grid 1/4000 against 1/8000 differ by 7e-6 relative at h = 20.

X slot 0 (theta = 1/4341, D = .486):

| h | old table | my best one-stage (r, rho) | table d9 | true cost, author's policy | table/true - 1 | pointwise optimum, same family |
|---|---:|---:|---:|---:|---:|---:|
| 8 | 3.326127948094 | 3.325526 (1, .467) | 3.326127948094 (old row) | 3.326138 | +0.07% (rec. row) | 3.326138 |
| 12 | 1.518794285784 | 1.517656 (3, .468) | 1.456169522120 | 1.450614 | +0.38% | 1.450562 |
| 16 | 0.233657614634 | 0.233224 (6, .483) | 0.177599246811 | 0.174828 | +1.59% | 0.174802 |
| 20 | 0.014716799590 | 0.014673 (8, .483) | 0.007309353791 | 0.00701146 | +4.25% | 0.00700939 |
| 24 | 0.000532256190 | 0.000529854 (10, .483) | 0.000129315418 | 0.000118202 | +9.40% | 0.000118149 |
| 32 | 0.000000186444 | 0.000000179708 (15, .486) | 0.000000006467 | 0.000000004709 | +37.3% | 0.000000004552 |

Other pairs, h = 20 (table / true cost of the author's policy / my best one-stage): Q 0: 0.005496851439 / 0.00525435 / 0.011676; W 0: 0.006773206131 / 0.00649144 / 0.013791; V 0: 0.006587736419 / 0.00631163 / 0.013483; X 3: 0.077920046102 / 0.0763999 / 0.109093; Q 3: 0.126383490036 / 0.1243213 / 0.164281; W 5: 0.226943936283 / 0.2241065 / 0.277994; V 2: 0.036489493812 / 0.0355699 / 0.057387.

Full sweep (mine/allslots.py): every slot of Q (8), W (9), V (9), X (11), h = 2..32, 1147 cells. Recursive row >= true cost of the author's policy in every cell (ratio between 1.00035 and 1.399); shipped entry >= min(my one-stage, my recursive) in every cell. 0 failures.

The author's summary line is confirmed: old one-stage >= 0.01374777636828 (true: my best is 0.014673, so the certified lower bound is 6% loose but correct); new <= 0.007309353791.

### F8. OK — the convex majorant and the solver (task 3, last part)

`read` in solve9.py lines 13-24 (same in front9.py): from h = 45 down, slope = max(previous slope, row[h] - a[h+1], slope of the preceding slot at h), a[h] = a[h+1] + slope, `assert a[h] >= row[h]`. So it only raises entries, and it restores exactly the three inequalities that `check` (lines 60-71) then asserts: nonincreasing in h, convex, crossing with the preceding slot. Those are what the exchange argument (sorted matching) and the greedy heap use. In Q, W, V it changes 91, 96, 95 cells, all at h = 30..32, all upward (e.g. Q slot 0, h = 30: 54299 -> 98064); the cause is the jump back to the old row at h = 33 (X slot 0: 6467 at h = 32 against 54264 at h = 33).
Validity of a witness does not need optimality at all: any assignment of shifts to slots is allowed and only needs total charge < G - tail. Convexity matters only for the minimality statements (frontier, graded 191).
solve9.py reruns to logs/solverA.txt exactly. My own check (mine/margins.py: raw f9 tables, first-principles s_k, scipy assignment on exact integers):

| witness | margin with raw tables, true assignment | claimed (majorant tables) |
|---|---:|---:|
| (21,18) Q (0,3,6,12) | 8881893207 | 8705501616 |
| (20,18) Q (0,3,6,4) | 1984111418 | 1697431296 |
| (16,19) W (0,4,7,0) | 22691703973 | 22448640024 |
| (15,21) V (0,6,9,0) | 27901277427 | 27413171684 |

Mine are larger, as they must be. Minimum reserve in these witnesses is 17 to 19; 24 to 30 of the 40 shifts sit at h <= 32, i.e. on recursive rows.

### F9. OK — Hunter correction is not used (task 6)

joint9.py is imported by nothing; it is named only in the file list of package9.py line 5. solve9.py, front9.py, final9.py, charge9.py contain no intersection term. joint9.py reruns: floor about 7.889e-27 > 1e-28 for all eleven schedules. I did not referee §4 of proof9 beyond this, since no number depends on it.

### F10. MINOR — remarks, none affects validity

1. proof9 §1 should say explicitly that the weights are functions of the list alone (policy depends on (h, t, slot) only), since that is what permits "expand before sieving" in §2; and that r < h (in fact r < h/2) at every non-leaf.
2. audit9.py is a second implementation of the same directed scheme (same maxima, same endpoints). It checks arithmetic, not the scheme. The README's "independent integer implementation" should be read that way. My F5/F7 are the independent checks.
3. The tables are 0.03% to 40% above the true cost of the policy (slack grows with depth because each stage takes a maximum over r+1 cells of width 1/1000 and the first bin holds most of the mass). Safe, but a finer N would add margin to the thin (20,18) row: at h = 20 about 4% of each recursive entry is discretisation.
4. The `orders` field of d9 records the recursive root action even where the old row is the smaller one (e.g. X slot 0, h = 8). Cosmetic.
5. grid9.py is a pilot scan of head cuts (imports search8); it has nothing to do with the t-grid and is not a certificate input.
6. separate9.py: the lower bound 0.013748 is valid but 6% below the true one-stage optimum 0.014673; the separation is larger than claimed.

### Scope

Not reviewed here: the head G (f9 heads, head9.py, bands9.py), walls, the census, proof9 §4-5 beyond F9. Everything is conditional on GRH and on the inherited lemmas of round5-revised §3 and proof8 §4, which this round uses without change.

## Files

- /home/claude/reviews/v9charge/work/regen/ — package copy run as shipped; out/charge.log, audit.log, solve.log
- /home/claude/reviews/v9charge/work/mine/policy.py, policy.pkl — extraction of the author's policy
- /home/claude/reviews/v9charge/work/mine/eval.py, eval_m4.log, eval_m8_X0.log — my DP (one-stage, author's policy, optimum)
- /home/claude/reviews/v9charge/work/mine/mc_cost.py — Monte Carlo of the expanded cost
- /home/claude/reviews/v9charge/work/mine/mc_point.py — exact pointwise evaluation of Q on multisets
- /home/claude/reviews/v9charge/work/mine/allslots.py — 1147-cell sweep of Q, W, V, X
- /home/claude/reviews/v9charge/work/mine/margins.py — four witness margins
