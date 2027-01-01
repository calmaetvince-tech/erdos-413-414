(1) ACTION VALIDITY: SOUND. Every action in the menu (stop, order-r hinge with additional cutoff b, one-factor quota step = the "nonconvex threshold witness") satisfies Q >= 1 on every failing configuration with nonnegative terms; proved from scratch (F1-F3) and confirmed on 8,200 exact evaluations of the STORED policies (0 violations, min Q = 1 - 1e-15 at equal exponents, F4). The quota step is valid but is used in none of the 18 stored policy files.
(2) COST ENCLOSURE: SOUND. dp10.py implements an upper bound of the Bellman cost; convolution normalisation appears exactly once; integers only, no floats; no overflow. My own big-integer implementation of the enclosure, fed with the stored actions, reproduces all 11 base tables, all 5 fine tables and both extra tables exactly (F5-F8).
(3) INDEPENDENT RECOMPUTATION: AGREES. Monte Carlo over ordered lists (no normalised convolutions anywhere) gives certified >= true in every cell tested: 20 requested cells at 64M samples (certified/true 1.002 to 1.066 where the value is not at the integer floor), all 280 witness cells, and a sweep of all 4,278 table cells (F9-F11). X slot 0, h = 20: certified 0.007011794285, true 0.0069197 +- 0.0000014. It is a genuinely better policy than Round 9's (true 0.0070108), not an under-estimate.
ROWS PROVED (tail-charge side; conditional on GRH, the unchanged head G and the inherited lemmas, none of which I re-reviewed): (16,19) W 0.028188075740; (21,18) Q 0.013580507945; (20,18) Q 0.007122765157; (15,21) V 0.032513853300; old graded 191 Y 0.006412185067. THIN BUT VALID: (14,29) P 0.000227790358 (needs the N=8000 rows; fails with 2000 and with 4000); (15,20) W 0.000335571078 (needs N>=4000; fails with 2000); graded 190 Y 0.001073770951 (survives with 2000: 0.000171885704). FAILED: none.
No FATAL. One NEEDS FIX, packaging only: `python regress10.py --rebuild` crashes in the shipped folder and ZIP because r6_X.json and r6_V.json are missing (F13). Six MINOR (F16).

Work directory: /home/claude/reviews/v10dp/work (regen/ = copy of the package run as shipped, mine/ = my code, out/ = logs). Nothing under /home/claude/v10, /home/claude/v9 or /home/claude/erdos-413-414 was modified. Python 3.13 with assertions on throughout (never -O); numpy 2.5.3, numba 0.68.1, scipy 1.18.1. The uploaded ZIP (126 files) is byte-identical to /home/claude/v10.

---------------------------------------------------------------------------------------------------

## A. Action validity (task 1)

Setting, as in Round 9. A node is (h, t): h = remaining reserve, t = sum of the marked exponents. "Failing" means the integer n-k has at least h unmarked distinct prime factors above the slot cutoff theta; all primes are factors of one integer below X, so the unmarked exponents sum to at most 1-t. dp10.py stores, per reserve h and per cell of t, one action (r, B). State index 0 is the exact point t = 0; index i >= 1 is the closed cell [(i-1)/N, i/N] (dp10.py line 7: `i=max(0,idx-1)` is the left endpoint a).

### F1. OK - order-r hinge (dp10.py lines 13-26, 60-67)

Action: g(u) = (b-u)_+ with b = B/N the ADDITIONAL cutoff and u the sum of the r new marks; normaliser c = b - r(1-t)/h; weight g/((h)_r c) on each ordered r-list of distinct unmarked factors.

Proof. Let N_f >= h be the true number of unmarked factors; pick any h of them, x_1..x_h, sum <= 1-t. All terms are >= 0, so the sum over all ordered r-lists is at least the sum over lists from the chosen h. There, sum of (b-u)_+ >= sum of (b-u) = (h)_r b - r (h-1)_{r-1} sum x_i >= (h)_r b - r (h-1)_{r-1} (1-t) = (h)_r (b - r(1-t)/h) = (h)_r c (each factor lies in r (h-1)_{r-1} ordered lists). A child reached by any list has N_f - r >= h - r unmarked factors and reserve h-r, so it is failing and Q_child >= 1 by induction. Hence Q >= 1. The constant (h)_r c is right.

Conditions enforced by the code:
- c > 0 on the whole closed cell: the code uses the smallest value of c on the cell, c' = (Bh - r(N-a))/(Nh) with a the LEFT endpoint (c increases with t because b is an additional cutoff), and requires Bh - r(N-a) >= 1 (lines 10, 18, 64-65). Dividing by c' instead of c(t) only makes Q larger, so either normaliser gives a valid witness.
- r < h: line 59 breaks when rN >= hR, so r/h < R/N < 1/2. A child with reserve 0 never occurs.
- Support: B <= R - idx - r + 1 (line 8), so the child time is below R/N <= D - .001 and the child's cell exists.
- The weight depends on the list only through (h, cell of t, u): a function of the ordered list of primes, which is what allows "expand before sieving" in the cost derivation.

### F2. OK - "one-factor quota step" = "nonconvex threshold witness" (lines 27-36, 68-70). Valid, never used

These are the same object (README calls it a quota step, proof10 a nonconvex step). r = 1, g(x) = 1[x <= b], for an integer 1 <= l <= h with l b >= 1-t; c = (h-l+1)/h.
Proof. Among any h unmarked factors with sum <= 1-t at most l-1 can exceed b (l of them would sum to more than l b >= 1-t). So at least h-l+1 satisfy x <= b and the sum of g over the h one-element lists is >= h-l+1 = h c. Rest as in F1.
Code: `(j+1)*l>=m` with m = N-a is "l b >= 1 - a/N >= 1-t" (left endpoint: correct side); cost = ceil(A P/(T (h-l+1))) with A the mass-weighted child bound over x < b: correct. proof10's remark that raising the lower cutoff without a count is invalid is also correct.
In the files: the first coordinate is >= 0 in every entry of all 18 npz files (11 actions_*, 5 fine_*, 2 extra_*), so the step is never selected. Orders present: base {0,1,2,3}; fine and extra {0,1} only.

### F3. OK - stop, including stop at the root (lines 41-44)

Q = 1. New in Round 10: the root may stop, so small reserves get the trivial value E A_*(D)/D (2.749 for X; h <= 9 on slot 0, up to h <= 15 on the last slots; 1,086 of 4,278 cells). This is the sieve bound with an empty forced list; it is far above the budget (about 0.13) so no such cell can occur in a passing assignment. Smallest reserve in any witness is 17.

### F4. OK - brute-force test on the stored policies (mine/point.py)

The author's test10.py checks only the one-stage inequality on random integers; it never touches the stored policy. Mine: exact evaluation of Q by memoised recursion over sub-multisets, action read from the npz for (h, cell of t), exponents as integers in units 1/(N*720720) so that cells are decided exactly, both boundary conventions (t on a grid line assigned to the left or the right cell), every 7th case in exact rational arithmetic, r = 2, 3 summed over ordered lists.
- 5,000 cases with the cell-constant normaliser c' (what the DP bounds) and 3,200 cases with the proof's normaliser c(h,t) at the actual t (smaller Q, the stricter test).
- 19 (schedule, slot) pairs over all 11 schedules, all three tiers (base 2000, fine 4000, extra 8000), h = 2..46, h to h+5 factors.
- Families: all equal with sum 1; exactly h equal; many at the cutoff theta; one huge factor; two levels; three levels; exponents on grid lines; generic random with sum exactly 1 or below.
- Result: 0 violations. Minimum Q = 0.9999999999999994 and 0.999999999999999 (equal exponents, float noise; threshold asked: 1 - 1e-12). 35.7 million non-leaf nodes evaluated. Equality at equal exponents shows the normalisation is tight, i.e. not too large by any factor.

## B. Cost enclosure (task 2)

### F5. OK - Bellman recursion from scratch

Because weights depend on the list only, the tree expands into terminal ordered lists; for a terminal list with total exponent T the inherited forced-divisor bound gives the multiplier E A_*(D-T)/(D-T), A_*(v) = (3/8)A(v/.072) + 5/8, once, and Mertens turns each prime sum into dx/x on x >= theta. Hence
F_h(t) = min( E A_*(D-t)/(D-t) , min over actions of [ integral of g(u) F_{h-r}(t+u) prod dx_j/x_j ] / ((h)_r c) ),
over all r-tuples (not only distinct ones: upper bound), ordered lists, so no 1/r!. Minimising children first is legitimate because all coefficients are >= 0. This is proof10's objective.

### F6. OK - dp10.py is an upper bound of that recursion, line by line

- Stop (41-44): numerator A_* at the left endpoint of the cell, 1/(D-t) at the right endpoint. A is nondecreasing (A' = B(u-1)/(u-1) >= 0) and build6.A is an upper enclosure, so this is the cell supremum. Rounded up.
- Child off the grid (54, 14): Round 9 took the max over the r+1 cells the child can fall in. Round 10 replaces each row by its running maximum over cell indices 1..k (`np.maximum.accumulate(v[1:])`) and uses the entry at the largest reachable index: parent t <= idx/N, bin-index sum j, so child time < (idx+j+r)/N, i.e. child cell <= idx+j+r, array index idx+j+r-1. This is a maximum over a superset of the reachable cells. No monotonicity or Lipschitz property of the true cost is assumed or needed.
- Bin masses: inherited charge9.powers, upper log mass per bin clipped at theta, exact packed integer convolution, ceil after each product (reviewed in Round 9). I re-checked them against a float convolution for four (schedule, slot, N) cases including N = 8000: author/mine between 1.000000000015 and 1.00025 in every bin, never below 1.
- Hinge kernel, r >= 2: (B-j) at the bin-sum j (left sum). Since Nu >= j this is >= (B-Nu)_+; bins j >= B contribute zero. Upper.
- Hinge kernel, r = 1 (47-52, 17): exact first moment. For j < B the hinge is linear on the whole bin, and the integral of (B-Nx) dx/x over the bin equals mass x (B - j - mean(Nx-j)), mean = (j+1-a_j)/log((j+1)/a_j) - j. The code uses a lower bound phi_j/4096 of the mean (log rounded up, floor) and the upper mass; since B-j-mean >= 0 and the child bound is >= 0, the product of the two upper bounds is an upper bound. e_j <= v_j always.
- Normaliser: 1/c replaced by 1/c' with c' at the left endpoint, the minimum of c on the cell. Upper.
- Scale (61-67): cost = ceil( (BA-C) * total * h / (T * (h)_r * (Bh - r(N-a))) ). With v_j = ceil(f_j p_j / Z), mass_j <= p_j total/(Z T): the factor Z is divided out once, inside v_j, and nowhere else. CONFIRMED: normalisation exactly once. A second division would be wrong by a factor total/T = 7.65 (X slot 0, r = 1) per stage; the Monte Carlo of F9, which contains no normalised vector at all, agrees to about 1%.
- Terminal level: idx + B + r - 1 <= R = floor(N(D-.001)), so T < D - .001. Observed maximum terminal exponent in the Monte Carlo: <= D - .001 in all 4,278 cells (asserted).
- Fine and extra tiers (fine10.py 11, extra10.py 8): entry = min(base, finer). Each is the root value of a stand-alone policy, so the minimum is a valid bound.

### F7. OK - dtypes, overflow, floats

No float enters a certified quantity: Fractions and Python integers in solve10; int64 only inside the numba routine `scan`; the final division (66, 69) is in Python integers. Bounds: f < 1100 U (asserted, line 45), p_j <= 1e9, so every product in line 16 is < 1.1e18; A < 1.11e15; C, B*A and the crossing test < 4.5e18 < 2^63 = 9.22e18 for R <= 4000 (asserted, line 40). All array indices stay inside the arrays (numba does not check): idx+j+r-1 <= R-1, j < R.

### F8. OK - exact recomputation of every table with big integers (mine/direct.py)

My own implementation written from the text of proof10.md: no optimiser, the action of every state is read from the npz; sums of j*v_j are split into 31-bit halves so nothing can overflow; final division in Python integers.
- Base: all 93 slots of the 11 schedules, 47 reserves each: my directed cost of the stored policy == cost_*.json, every entry.
- Fine (P, Q, V, W, Y; slots 0-4; h <= 28): min(base, mine) == fine_*.json, every entry (the finer policy wins in 16 to 20 of 29 reserves per slot).
- Extra (P, W; slot 0; h <= 21): min(fine, mine) == extra_*.json (wins in 13 and 12 of 22).
- Mismatches: 0. Largest B*A met on chosen actions: 1.2e16.
So every table entry is the directed upper cost of a concrete stored policy, and the numba code did not overflow. This also covers the N = 8000 tier, which recheck10.py does not check.

## C. Independent recomputation of the true cost (task 3)

### F9. OK - Monte Carlo over ordered lists (mine/mc.py, cells.py, cells_exact.py)

Algorithm: sample the tree stage by stage; r = 1 marks are drawn exactly from the density proportional to (b-x)/x on [theta, b] by rejection (stage weight = [b log(b/theta) - (b-theta)]/(h c), deterministic); r = 2, 3 marks log-uniform with weight L^r (b-u)_+/((h)_r c); stop multiplier once at the leaf with my own solution of the delay equations (inside the author's enclosure [AL, AU] at 400 test points). Two versions of the normaliser: c' (cell-constant, exactly what the DP bounds) and c(h,t) at the actual t (proof10's witness; this is also what the author's compare10.py evaluates).

X slot 0 (theta = 1/4341, D = .486), base tier N = 2000:

| h | certified | true, c' (64M) | true, c(h,t) (32M) | author's quadrature | certified/true (c' ; c(h,t)) |
|---|---:|---:|---:|---:|---:|
| 8 | 2.749128894524 | root stop: 2.749116031512 exact | same | - | 1.0000047 |
| 12 | 1.452150437431 | 1.4493327 +- 0.000069 | 1.4492388 +- 0.000098 | 1.4491285 | 1.00194 ; 1.00201 |
| 16 | 0.175029392068 | 0.17403616 +- 0.000016 | 0.17399394 +- 0.000022 | 0.17394766 | 1.00571 ; 1.00595 |
| 20 | 0.007011794285 | 0.0069262346 +- 0.00000098 | 0.0069196551 +- 0.0000014 | 0.0069201495 | 1.01235 ; 1.01332 |
| 24 | 0.000117724308 | 0.00011517713 +- 2.5e-8 | 0.0001150063 +- 3.7e-8 | 0.00011497691 | 1.02212 ; 1.02363 |
| 32 | 0.000000004406 | 4.1413526e-9 +- 2.3e-12 | 4.1310429e-9 +- 3.2e-12 | 4.1319495e-9 | 1.06390 ; 1.06656 |
| 40 | 0.000000000003 | 2.2888603e-14 +- 5.6e-17 | 2.2811563e-14 +- 4.7e-17 | 2.2794843e-14 | 131.07 ; 131.51 (integer floor: the entry is 3 units) |

With the c(h,t) normaliser my Monte Carlo and the author's quadrature agree within 2.1 standard errors in all nine cells compared (two independent methods). The author's 0.00692015 is confirmed.

Other cells, final-table policy, c' normaliser, 64M samples (certified / true / ratio):

| cell | tier | certified | true | ratio |
|---|---|---:|---:|---:|
| Q slot 0, h 17 | fine 4000 | 0.069282225593 | 0.069021738 +- 0.0000073 | 1.00377 |
| Q slot 0, h 20 | fine 4000 | 0.005216291396 | 0.0051821885 +- 0.00000077 | 1.00658 |
| Q slot 3, h 20 | fine 4000 | 0.124217763263 | 0.12377609 +- 0.000012 | 1.00357 |
| W slot 0, h 19 | extra 8000 | 0.015835565463 | 0.015794739 +- 0.0000021 | 1.00258 |
| W slot 0, h 20 | extra 8000 | 0.006426701929 | 0.0064065674 +- 0.00000093 | 1.00314 |
| W slot 2, h 20 | fine 4000 | 0.036225965312 | 0.036065555 +- 0.0000042 | 1.00445 |
| P slot 0, h 17 | extra 8000 | 0.055107944655 | 0.054996421 +- 0.0000061 | 1.00203 |
| P slot 0, h 20 | extra 8000 | 0.003813414099 | 0.0038002414 +- 0.00000058 | 1.00347 |
| P slot 3, h 22 | fine 4000 | 0.025517648999 | 0.025385557 +- 0.0000030 | 1.00520 |
| Y slot 0, h 21 | fine 4000 | 0.009017083701 | 0.0089643936 +- 0.0000012 | 1.00588 |
| Y slot 3, h 24 | fine 4000 | 0.013327557049 | 0.01324499 +- 0.0000017 | 1.00623 |
| V slot 0, h 18 | fine 4000 | 0.036098735801 | 0.035933557 +- 0.0000042 | 1.00460 |
| V slot 0, h 21 | fine 4000 | 0.002405785418 | 0.0023879748 +- 0.00000038 | 1.00746 |

Certified exceeds true by at least 18 standard errors in every recursive cell above.

### F10. OK - is the Round 10 value a new policy or an under-estimate?

A new, better policy with a valid bound. At X slot 0, h = 20:
- Round 9 policy: true cost 0.0070108 +- 0.0000016 (predecessor), table 0.007309353791 (+4.25%).
- Round 10 policy: true cost 0.0069197 +- 0.0000014 (mine) = 0.0069201 (author), certificate 0.007011794285 (+1.33%).
The true cost fell by 1.30% (about 40 standard errors) and the enclosure overhead fell from 4.25% to 1.33% (grid 2000 instead of 1000, exact first moment for r = 1). That the new certificate (0.0070118) lands on the old policy's true cost (0.0070115) is a coincidence of these two numbers. The policies differ visibly: Round 9 chose cutoffs from a list of 10 values (root .216, then .256, .296, ...); Round 10 uses 515 distinct cutoffs at h = 20 (root .228, then .246, .265, .285, .306, ... along a path of small primes). Orders 2 and 3 are selected only at reserves >= 33, where entries sit at the integer floor of a few units of 1e-12.

### F11. OK - all witness cells and all table cells

Every cell of each witness (mine/mcw.py, 4M samples per cell, c' normaliser):

| witness | certified total charge | true total (MC) | overhead | certified margin | margin with true costs |
|---|---:|---:|---:|---:|---:|
| (16,19) W | 0.105370519 | 0.104917395 +- 0.000018 | 0.432% | 0.028188076 | 0.028641200 |
| (20,18) Q | 0.119115357 | 0.118584805 +- 0.000032 | 0.447% | 0.007122765 | 0.007653317 |
| (21,18) Q | 0.112657614 | 0.112178436 +- 0.000032 | 0.427% | 0.013580508 | 0.014059685 |
| (15,21) V | 0.101462042 | 0.100894666 +- 0.000021 | 0.562% | 0.032513853 | 0.033081229 |
| (14,29) P | 0.123188474 | 0.122802842 +- 0.000029 | 0.314% | 0.000227790 | 0.000613422 |
| (15,20) W | 0.133223024 | 0.132724769 +- 0.000025 | 0.375% | 0.000335571 | 0.000833826 |
| graded 190 Y | 0.126675135 | 0.125952487 +- 0.000017 | 0.574% | 0.001073771 | 0.001796418 |

Smallest single-cell ratio certified/true among witness cells: 1.00108 (P slot 0, h 17; re-run at 64M: 1.00203 +- 0.00011).

Sweep of all 4,278 cells (11 schedules, every slot, h = 1..46; mine/sweep.py, 500k samples each): 1,086 root-stop cells, certificate >= exact stop value in each; 3,192 recursive cells, none with certified < MC - 3 s.e. (9 had certified < MC, minimum z = -0.70, as expected from noise at 0.03% overhead). I re-ran the lowest-z cells at 40M samples, in increasing order of z: 194 of the 272 cells with z < 3 were completed (all those with sweep z <= 2.58), and every one has certified > MC by at least 4.2 s.e. The slot-2, h = 11 cells of W, V, P, X (the most negative in the sweep), re-run at 100M: certified/true - 1 = +0.043% to +0.088%, z = 22 to 44. The remaining 78 cells (sweep z between 2.58 and 3) were not re-run.

## D. Regression (task 4)

### F12. OK - everything reproduces

Run in work/regen in the README order: dp10.py (all 11), front10.py, fine10.py W Y V, fine10.py P Q, extra10.py, solver10.py, deficit10.py, test10.py, toy10.py, compare10.py, recheck10.py. Total about 4 minutes.
- All 51 JSON files byte-identical after the rebuild; all 18 npz files identical in content (their hashes differ only through zip metadata).
- Outputs identical to logs/: front10, fine10, finePQ, extra10, sol10, def10, retest10, toy10, compare10, recheck10, and dp10 against correct10.txt.
- Round 9 with the new features off: `charge9.py` rebuilt all eleven d9 tables byte-for-byte; d9_*, f9_*, r8_* are identical to the copies in /home/claude/v9; the 13 inherited scripts are unchanged from Round 9; baseline/*.txt are byte-identical to the Round 8 and Round 9 logs they claim to be; head8, classical8, sensitivity8, classical9, final9, front9, sensitivity9 reproduce them exactly, with the 7 + 8 regression margins and 4G in [0.687542823999, 0.689684739564]. This needs the fix of F13.

### F13. NEEDS FIX (packaging, no effect on any number) - regress10.py does not run as shipped

`python regress10.py --rebuild` prints "identical d9 tables 11" and then crashes: head8.py line 121 reads `r6_X.json` (and r6_V.json), which are in neither /home/claude/v10 nor the ZIP (package10.py line 7 lists the tags r8 d9 f9 cost fine extra actions, not r6). After copying r6_V.json and r6_X.json from /home/claude/v9 the output is identical to logs/reg10.txt. Fix: add the two files to the package and to package10.py.

## E. Margins (task 5)

### F14. OK - all seven margins recomputed (mine/margins.py)

First-principles reserves h_k = k + 1 + c_k - [2|k] - [3|k] - #{p in 5,7,11,13 : k = r_p mod p} - #{p in 17..41 : p|k}, capped at 46; G and tail read from the table files (identical to f9, which is identical to Round 9); (a) the assignment logged in sol10.txt, (b) my own optimal assignment (scipy on exact integers). Units 1e-12.

| row | claimed | logged assignment | my optimum | with 2000 tables only | with 4000 | with 8000 | cells from 2000 / 4000 / 8000 |
|---|---:|---:|---:|---:|---:|---:|---|
| (16,19) W (0,4,7,0) | 28188075740 | 28188075740 | 28188075740 | 27339929129 | 28002471944 | 28188075740 | 21 / 15 / 4 |
| (20,18) Q (0,3,6,4) | 7122765157 | 7122765157 | 7122765157 | 6496321593 | 7122765157 | - | 21 / 19 / 0 |
| (21,18) Q (0,3,6,12) | 13580507945 | 13580507945 | 13580507945 | 13007823193 | 13580507945 | - | 24 / 16 / 0 |
| (15,21) V (0,6,9,0) | 32513853300 | 32513853300 | 32513853300 | 31913403529 | 32513853300 | - | 22 / 18 / 0 |
| (14,29) P (0,0,0,0) | 227790358 | 227790358 | 227790358 | -693678993 FAILS | -16211803 FAILS | 227790358 | 26 / 10 / 4 |
| (15,20) W (0,5,8,0) | 335571078 | 335571078 | 335571078 | -675734865 FAILS | 106416265 | 335571078 | 21 / 15 / 4 |
| graded 190 Y (0,6,10,0) | 1073770951 | 1073770951 | 1073770951 | 171885704 | 1073770951 | - | 13 / 27 / 0 |
| old graded 191 Y | 6412185067 | 6412185067 | 6412185067 | 5541601798 | 6412185067 | - | - |

The four comfortable rows do not depend on the refinements. (14,29) P exists only because of four slot-0 cells computed at N = 8000; its margin is 0.18% of its charges, while the enclosure overhead in those charges is 0.31%, so the row is real (true margin about 0.00061) but has no room for any other error. (15,20) W needs at least N = 4000.

### F15. OK - frontier and graded minimum, checked without the author's lower relaxation

mine/frontier.py: exact optimal assignment on the RAW final tables for all 11 schedules x 1,485 residues. Passes: (14,29), (15,20), (16,19), (20,18) with exactly the claimed margins and schedules. Fails: (13,43) by 151952069761, (14,28) by 2003772335, (15,19) by 35922329580, (19,18) by 1855699488, saturated start 17 by 36768053171, start 16 by 194999690067 (the last two equal the author's "deficit upper" values). mine/graded.py: a Lagrangian lower bound with exact assignment excludes every graded profile of total <= 189 for all 16,335 (schedule, residue) pairs; the closest is Y (0,6,10,0), short by 350169395. So "190 is the minimum within these tables" holds. These are statements about the finite tables only.

## F. Minor remarks

### F16. MINOR - none affects validity

1. recheck10.py verifies the base and N = 4000 tiers only. The N = 8000 tier, on which (14,29) P depends, is verified only by re-running extra10.py (identical) and by my F8. Add it to recheck10.py.
2. test10.py's 3,000 multisets test the one-stage inequality and the step count, not the stored recursive policy. My F4 fills the gap; the README's description should say so.
3. proof10 should state the witness normaliser explicitly: c(h,t) = b - r(1-t)/h at the actual t, bounded in the table by its value at the left end of the cell, and say which cell a t on a grid line belongs to (either choice is valid; I tested both). compare10.py evaluates the c(h,t) witness; the DP also covers the slightly costlier cell-constant one (0.09% dearer at X slot 0, h = 20).
4. Thin rows: the README should say in the table which grid each needs (see F14). (14,29) P and (15,20) W do not survive on the 2000-grid tables.
5. The action counts in the README (186,025 three-mark, 65,577 two-mark) come only from reserves >= 33 where the entries are at the integer floor (certified/true up to 8e6 at slot 0, h = 46). Harmless, but they say nothing about the usefulness of orders 2 and 3.
6. Root-stop entries (small h) are the trivial sieve bound with no forced prime, a case the Round 9 recursion never produced. They are far above the budget and enter no witness.

## Scope

Not reviewed: the head G and tail (read from f9, unchanged), wall10 and the obstruction 11 <= K_opt <= 18, toy10, deficit10 beyond F15, the "split160" type list, and the inherited analytic lemmas (forced-divisor estimate, level, block loss). The lists now carry up to 46 forced primes instead of 32 (31 marks observed at h = 40); proof10 states that only constants change, which I did not re-derive. Everything is conditional on Dirichlet GRH.

## Files

- /home/claude/reviews/v10dp/work/regen/ - package copy run as shipped (plus r6_V.json, r6_X.json for F13)
- /home/claude/reviews/v10dp/work/out/ - runall.sh, timing.txt, all regenerated logs, sha_before/after, point.log, point_exact.log, direct.log, cells.log, cells_exact.log, mcw.log, sweep1.log, sweep2.log, recheck_low.log
- /home/claude/reviews/v10dp/work/mine/pol.py - loader of the stored policies and tiers
- /home/claude/reviews/v10dp/work/mine/point.py - exact pointwise evaluation of Q (F4)
- /home/claude/reviews/v10dp/work/mine/direct.py - big-integer directed cost of the stored policy (F8)
- /home/claude/reviews/v10dp/work/mine/mc.py, cells.py, cells_exact.py, mcw.py, sweep.py, recheck_low.py - Monte Carlo (F9-F11)
- /home/claude/reviews/v10dp/work/mine/margins.py, frontier.py, graded.py - margins, frontier, graded minimum (F14-F15)
