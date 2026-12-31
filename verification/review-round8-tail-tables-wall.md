T1 two-cut tail envelope: SOUND (no undercount; normalisation of the 5/8 term is correct). T2 tables: SOUND (11/11 JSON byte-identical, 40/40 spot cells are valid upper bounds). T3 solver/frontier/graded: SOUND (all 7 margins exact; frontier and "213 minimal" confirmed with true assignment).
T4 semiprime bands: SOUND (coefficients 3/8 low, 1 high are right; table reproduced). T5 walls: SOUND, and conservative (numbers reproduced; "11 <= K0_opt <= 19" correct as scoped; my float rerun with an accurate log suggests start 11 is excluded too, F12). T6 sensitivity: SOUND (log reproduced), two rows thin.
PROVED-as-certified, given the head G is right: (16,21) W 0.015537952788; (17,20) X 0.033075109314; (18,20) X 0.062239569519; (20,19) V 0.049284809175; (18,19) X 0.010736504393 (moderate: dies at 0.28% error in S).
THIN (pass in exact arithmetic, but die on a very small head error): (15,27) T 0.002386753476 (612 ppm of S, 1.9% of charges); graded 213 Y 0.003317092091 (850 ppm of S, 2.7% of charges). K0 = 19 does not rest on a thin row: (20,19) V has 0.0493.
FAILED: none. No FATAL and no NEEDS-FIX-for-validity finding. Everything is conditional on the head G (other referee), on GRH, and on the inherited Round 5/6b lemmas.
Reproduction: tail8.py all eleven schedules, replay8.py (11 "bytes identical"), solve8.py, sensitivity8.py, oldwall8.py, wall8.py: every output identical to the shipped logs. Assertions on throughout.

Work directory: /home/claude/reviews/v8tail/work (regen/ = untouched copy of the package run as shipped; shipped/ = the shipped JSON; mine/ = my own code and logs). Nothing under /home/claude/v8, /home/claude/v6b, /home/claude/erdos-413-414 was modified.

---------------------------------------------------------------------------------------------------

## Findings

### F1. OK — T1(a) pointwise envelope  W_+ <= (3/8) 1[P^-(s) >= X^.072] + (5/8) 1[P^-(s) >= X^.2]

Type by type, final weight R = 1 - (5/8)i - (3/8)j + (1/4)C(i,2) on at most two factors, i = number in [.072,.2), j = number in [.2,1/3):
- s prime: W = 1, both indicators hold, bound 3/8 + 5/8 = 1. Equality.
- small x large: W = 3/8, only the first indicator holds, bound 3/8. Equality.
- middle x large: W = 5/8, both hold, bound 1.
- large x large: W = 1, both hold, bound 1. Equality.
- No other two-factor type exists (exponents sum to 1, so the larger factor is >= 1/2).
- three or more factors: W <= 0 (table of proof8 section 2; I rechecked v = 8-5i-3j+i(i-1) row by row), so W_+ = 0.
- not squarefree: O(X^(1-a)), negligible.
The envelope is tight on three of the four good types, so it cannot be improved without a third cut.

### F2. OK — T1(b) the charge, derived from scratch

Logic. #good >= sum_good W = sum W - sum_bad W >= G*M - sum_k sum_n W_+(s) 1[shift k fails]. A failure at k gives r of the h witnessing primes, d0 = X^t | n-k, with the Markov weight (rho-t)_+/(C(h,r)(rho-r/h)). So one needs an UPPER bound for
  sum over p prime, d0 | n-k of  (3/8) 1[P^-(s) >= X^a] + (5/8) 1[P^-(s) >= X^c],   a = .072, c = .2.
Each indicator is a linear sieve on s = (p-1)/2 with the prime variable detected by GRH, residual level X^(D-t).
- First term: count <= N_d0 * V(X^a) * F((D-t)/a).
- Second term: count <= N_d0 * V(X^c) * F((D-t)/c).
Normalising mass: M = 2 e^gamma a N V(X^a). Because a V(X^a) ~ c V(X^c) (Mertens), the SAME M equals 2 e^gamma c N V(X^c). With A(u) = u F(u)/(2 e^gamma):
  first/M = A((D-t)/a)/(D-t),   second/M = [V(X^c) F((D-t)/c)] / [2 e^gamma c V(X^c)] = A((D-t)/c)/(D-t).
So the density ratio V_.2/V_.072 = .072/.2 is exactly absorbed by the factor c in u F(u) = ((D-t)/c) F. Nothing is over- or undercounted. The correct envelope is
  (E/(D-t)) [ (3/8) A((D-t)/.072) + (5/8) A((D-t)/.2) ].
A((D-t)/.2): D/.2 is 2.425 to 2.435 < 3 for all eleven schedules, and F(u) = 2 e^gamma/u on 0 < u <= 3, so A = 1. Below u = 1 the formula still holds: lower the cutoff to X^(D-t) (a larger set), apply F(1), and use V(X^(D-t)) = V(X^c) c/(D-t). This needs X^(D-t) above the block cutoffs, i.e. D - rho > 1/Y: asserted, tail8.py lines 14 and 45. The author's max(1, .) of earlier rounds is therefore unnecessary and its omission is harmless.
Code, line by line:
- tail8.py line 7 `a=Q(72,1000)`: overrides the schedule's .096/.094. Correct; beta and the block loss L do not depend on a.
- line 10 `AF(t) = (3*A(t/a)+5)/8`: the bracket above with A(.../.2) = 1.
- line 49 weight `(rho0 - i/grid) * AF(D - i/grid)/(D - i/grid)`: left end of the sum cell. (rho-t)/(D-t) and AF(D-t) both decrease in t, so this is an upper value. build6 `A(x) = AU[ceil(P x)]` is an upper enclosure; AU stays exactly T through index 3P (A = 1 on [0,3]), checked: A(3) = 1, A(D/.2) = 1, A(.004) = 1. Array extends to 9 > 6.764.
- lines 53-76: identical to cert6.py lines 117-140 (upper log masses clipped at theta, no-carry assert, ceilings, prefactor E w/(T^2 (h)_r (rho - r/h))). Reviewed in the previous report.
The new multiplier is <= the old shape E A((D-t)/a)/(D-t) at the same a, since A >= 1.

### F3. OK — T1(c) crude multiplier 3.3 (tail8.py line 14)

Needed: mul > E * AF(D)/rho, because (rho-t)/(D-t) <= rho/D < 1 and AF is nondecreasing. Line 14 asserts exactly `E*AF(D)/rho < mul` with the NEW AF. My values (regen run, build6 upper A; my own solver gives A(6.75) = 1.894946 against 1.894963):

| schedule | D/.072 | A | E*AF(D)/rho |
|---|---:|---:|---:|
| P..U, Y | 6.7361 | 1.89107 | 2.8388 to 2.8395 |
| V, W, X | 6.75 | 1.89496 | 2.8426 to 2.8427 |
| Z | 6.7639 | 1.89886 | 2.8455 |

All < 3.3. Note: with the OLD one-cut shape at a = .072 the constant would be 4.02 to 4.04 > 3.3, so 3.3 is valid only because of the two-cut envelope. The assert does cover it.

### F4. OK — T1(d) tails 43 <= k < 2500 and k >= 2500 (tail8.py lines 15-37 = cert6.py lines 79-101, unchanged)

- Forced count: brute force over every k in [43,2500) and all 1485 residue vectors, violations of "code s >= true s": 0; tight in 75 cases; min h = 39; r < .47 h always (mine/sbrute.py).
- Independent mpmath evaluation (mine/tailcheck.py): finite sum + allowance = JSON tail up to the upward roundings, e.g. X 5.678287e-4 + 8.2176e-5 against 6.500064e-4; T 1.532708e-3 against 1.614885e-3; Y 1.776977e-4 against 2.598754e-4. Direct sum over 2500 <= k <= 10^6 is at most 2.9e-11 (P), against the allowance 8.2e-5; max mu/h = 0.285 < 0.36.
- The tails equal the Round 6b tails to the last digit, as they must: they depend only on mul, the schedule and the reserves.

### F5. OK — T2 regeneration

`python3 tail8.py X V W T Y` and `... Z P Q R S U` (17 s and 19 s): all eleven r8_*.json byte-identical to the shipped files (`cmp`). `python3 replay8.py` with no arguments: 11 lines "bytes identical". The README says only X and V were replayed after the Cai branch was added; the other nine also replay identically.

### F6. OK — T2 spot check of 40 cells with the NEW multiplier (mine/conv8.py, mine/conv8.log)

Predecessor's method: float, grid 1/40000, exact bin masses of dx/x clipped at theta, FFT convolution, weight (rho-t)[(3/8)A((D-t)/.072)+5/8]/(D-t) at the left end / middle / right end of the possible sum, own delay-equation solver (F(4) = 1.021642, F(5) = 1.001740, F(6) = 1.0001057), minimum over r <= 15, 2r < h, r < rho h and the listed rho. Cells: 6 used by (15,27) T, 5 by (16,21) W, 14 by (17,20)/(18,19)/(18,20) X, 8 by graded Y, 4 by (20,19) V, 3 small-h cells.

| cell | table | my lower | my upper | table/mid - 1 |
|---|---:|---:|---:|---:|
| T j0 h18 | 0.054061481 | 0.053920270 | 0.053946264 | +0.24% |
| T j6 h36 | 0.000018258 | 0.000018164 | 0.000018186 | +0.46% |
| W j0 h19 | 0.030718652 | 0.030621004 | 0.030639111 | +0.29% |
| X j0 h19 | 0.032677731 | 0.032573873 | 0.032593018 | +0.29% |
| X j0 h20 | 0.014716800 | 0.014668949 | 0.014677748 | +0.30% |
| X j10 h41 | 0.000009046 | 0.000009005 | 0.000009016 | +0.39% |
| Y j0 h22 | 0.008432421 | 0.008401247 | 0.008406844 | +0.34% |
| Y j0 h23 | 0.004018142 | 0.004000136 | 0.004003367 | +0.41% |
| V j0 h19 | 0.030034893 | 0.029939413 | 0.029957156 | +0.29% |
| X j0 h5 | 6.744840179 | 6.743650869 | 6.743864361 | +0.02% |

In all 40 cells table >= my upper bracket. Excess 0.01% to 0.47%. New/old cell ratio for X is 0.95 to 1.03: the envelope gain at small t is offset by the lower cut where (D-t)/.072 > 3 for longer.

### F7. OK — T3 solve8.py against v6b/solve6.py

Lines 1-94 identical except the file prefix (line 14). Lines 95-121 are new: `scan` minimises over tables and residues, `report` asserts the Hungarian dual equals the sorted cost and that the margin is positive, the loop finds the smallest K per cap and stops when cap 46 fails at K-1. `cost` uses the sorted assignment; `check` (lines 50-61) asserts the convexity/crossing inequalities for every table.

Margins with my own code (first-principles s_k over all primes <= 59 and the residue vector, scipy linear_sum_assignment on exact integers, objective re-summed in Python ints), units 10^-12:

| row | residues | my margin | claimed |
|---|---|---:|---:|
| (15,27) T | (0,0,0,0) | 2386753476 | 0.002386753476 |
| (16,21) W | (0,6,9,12) | 15537952788 | 0.015537952788 |
| (17,20) X | (4,5,8,12) | 33075109314 | 0.033075109314 |
| (18,19) X | (3,4,7,0) | 10736504393 | 0.010736504393 |
| (18,20) X | (4,5,8,12) | 62239569519 | 0.062239569519 |
| (20,19) V | (3,4,7,0) | 49284809175 | 0.049284809175 |
| graded 213 Y, stated profile | (0,6,10,0) | 3317092091 | 0.003317092091 |

Heads in the JSON: X 132250880654, V 132566851497, Z 140455256170, as claimed.

### F8. OK — T3 frontier, 11 tables x 1485 residue vectors, true assignment (mine/frontier8.py)

Every table row is nonincreasing in h (asserted), so cost is monotone in C and K. Best margin over everything:

| (C,K) | best | passing tables |
|---|---:|---|
| (14,43) | -0.1031 (P) | none |
| (15,26) | -0.00045 (Q) | none |
| (15,27) | +0.00239 (T) | T, Q, P, V |
| (16,20) | -0.0301 (W) | none |
| (16,21) | +0.01554 (W) | W, V, X, R, S, T |
| (17,19) | -0.0294 (V) | none |
| (17,20) | +0.03308 (X) | X, W, V, S, R, Q, T |
| (18,18) | -0.1374 (V) | none |
| (18,19) | +0.01074 (X) | X, W, V, R |
| (46,18) | -0.04196 (P) | none |
| K0 = 18, shifts 3..17 costless and slot-free | -0.04195 (P) | none |

So: cap 15 from K = 27, cap 16 for 21..26, cap 17 at 20, cap 18 at 19, nothing at K0 <= 18. My (46,18) number equals the log's "free test 18" digit for digit. Note (15,26) misses by only 4.5e-4.

### F9. OK — T3 graded total (mine/graded.py, g212a.log, g212b.log, g213.log)

Lagrangian lower bound with the true assignment inside, exact integers: total <= 212 is excluded for all 11 tables x 1485 residue vectors (0 cases open). At 213 only Y stays open (85 residue vectors); the best slack is 3317092091 at (0,6,10,0), equal to the claimed margin, so there is no duality gap. Z, U, X are excluded at 213. I could not beat 213. This is a statement about these tables only (reserve cap 46, r <= 15, grid 1/4000), as the README says.

### F10. OK — T3 "For K>43 the same coarse charge is kept on every shift from 43"

In `scan` K never exceeds 43. For K <= 43 every shift >= 43 is exact and pays the crude tail; (15,27) is of this kind (shifts 27..42 exact from the table, 43+ from the tail). For K > 43 the search gives no credit for tolerance beyond 42 and still charges the exact-shift bound; that is valid because failing omega <= k + c implies failing omega <= k. Consequence: "cap 15 for K >= 27" is proved; "no cap below 15" is only a statement about this table family (cap 14 at K = 43 fails by 0.103).

### F11. OK — T4 semiprime bands (sensitivity8.py lines 3-18, wall-and-bands.md)

Derivation. Put W' = W * 1[s is not an excluded semiprime]. Then W' <= 1[Omega <= 2, not excluded] and W'_+ <= W_+, so the tail envelope is unaffected, and sum_good W' >= sum_good W - sum_all W * 1[excluded]. The price is therefore (weight on the band) x (upper bound for the band count):
- low band, smaller exponent in [.072, x], x <= .092 < .2: type small x large, weight 3/8. Not U/2 as in Round 7, and not 1.
- high band, smaller exponent in [y, 1/2], y >= .48 > 1/3: type large x large, weight 1.
Count: switch to a sieve on 2s+1 (level D, cutoff D/2, F(2) = e^gamma), which gives E*delta/D relative to M; delta = integral of dt/(t(1-t)) over the smaller exponent = log(x(1-.072)/(.072(1-x))) and log((1-y)/y). I rechecked the constant: delta X/(4 log X) * 2/(D log X) against M = X/(2 log^2 X) gives delta/D.
Code line 7: `3*log(x*9280, 720*(10000-x)) + 8*log(10000-y, y)` over 8T, times E/D, upper logs, rounded up. Matches.
Hand check, row (15,27): (3/8)(0.0014957) + 0.0004000 = 0.00096089; times E/D = 2.06213 gives 0.0019815; 0.0023868 - 0.0019815 = 0.000405 (log: 405289128).
README table against my rerun of sensitivity8.py (identical to the shipped log): all seven rows agree, e.g. (17,20): i = 1, j = 38, so x = .0721, y = .4962, margin 633402715; equal width 16, margin 1604841363.
Caveat confirmed: every surviving interval starts at .0721, below Round 7's .096, so the new intervals are not contained in the Round 7 ones. The table is a different statement, not a stronger one. The README says so.

### F12. OK, conservative — T5 walls (oldwall8.py, wall8.py)

Reproduced: old family start 9/10/11 = -0.179654 / -0.052642 / +0.036000; new family -0.137937 / -0.010371 / +0.069045 (bounds on D times the margin). My own float re-implementation of the price/dual step with the author's box bounds returns the same six numbers to six decimals (mine/wall2.py).

What changed at start 10 (+0.0364 in Round 6b, now -0.0526). Only resolution, plus one legitimate replacement:
- cut mesh N 500 -> 2000 (lines 12, 23, 25), level boxes .01 -> .002 (line 31), budget line 67 rescaled accordingly ((N/2-d+4)*5 units of 1/20000 = (1/2 - D_left)/2, correct).
- line 40 uses A at (d-b-1)/(i+1) instead of (d-5-b-1)/(i+1): the lower endpoint of the level box is replaced by the upper one. This is the "stronger endpoint comparison". It is justified: at fixed cuts the relaxed head G_0(D) = B(D/a)/D - (J(D) + I_3/D)/2 is nondecreasing in D (B(v/a)/v nondecreasing, A(v/a)/v = F(v/a)/(2 e^gamma a) nonincreasing including A = 1 below 3, I_3 >= 0), so on a box the positive part of D G is at most D_+ G_0(D_+), and cuts admissible in the box are admissible at D_+. No relaxation was dropped.
- Coverage: a in [i,i+1]/N for i = 64..d/2 (a > .032 by the assert on line 20), b in [b,b+1]/N for b = max(i,500)..d-1, D <= .45 by monotonicity from the single endpoint d = 900 (its bound is negative, so its budget is never used), then 25 boxes to .5. Array indices stay below 16P (max argument 15.6).
- Rounding: upper B at d/i (line 34); lower A; single-mark cell d/((t+1)(d-t)) is a lower value; triple cell uses the largest b, right endpoint, larger denominator; weight 1 for cells ending by b, 2/3 after (line 28). True weight there is 1 or 2/3, and for b > 1/3 the true weight is 1 on [a,1-2b], so the sum is a lower bound in every case. The "2/3" is the corrected Round 6b coefficient.
- Float sanity of the boxes (my A, B, quad): D = .47, .48, .50: sup over a grid of (a,b) = -0.0103, 0.0265, 0.0961, against box bounds 0.0047, 0.0412, 0.1105. Above the true values, as required.

New fixed-weight family (wall-and-bands.md option 2): cuts .072/.2/1/3 fixed, 1/3 < D < 1/2, head at most S - J + K - V_* of proof8 section 3, H4 with (3A+5)/8, H1/H2/H5 as in Round 6b. wall8.py bound(d): upper B, lower A in J with weights 5/8 and 3/8, pair term with enlarged inner interval, upper logs and factor 1/8, triples only in V_*. My float values of D*G_0 (triples only): .47: 0.01341 (box 0.01403); .48: 0.05391 (0.05454); .49: 0.09103 (0.09166); .50: 0.12498 (0.12562); all boxes at D <= .46 negative. Triple penalty: my quadrature 0.36054469 (densities 022: 0.561298, 112: 0.276665, 122: 0.129426) against the certified lower bound 0.36044230. Correct direction everywhere. The Jensen bound D Q >= min_r log(v/y)^r/(h)_r carries over because (3A+5)/8 >= 1.

Scope of "11 <= K0_opt <= 19": correct. Lower end: both families fail at start 10 (and 9, 8, ...; more exact shifts only add charges). Upper end: (18,19) X, which lies in option 2, and independently (20,19) V with margin 0.049. It is a statement about certificates obeying H1-H5 with one of the two heads, conditional on GRH and on G for the upper end. Not a statement about other weights, joint charging or the arithmetic problem. The text says this.

MINOR (improvement, not an error): `loglo` (oldwall8.py lines 13-19, wall8.py lines 39-45) is a 16-term atanh series without range reduction. It is a valid lower log but very weak for large ratios: loglo(1000,1) = 4.67 against 6.91; for h = 10, y = 1/20000 it finds v = .473 where the true condition allows v = .989. With an accurate rounded-down log (same boxes, same prices, float, NOT certified) I get

| start | old family | new family |
|---|---:|---:|
| 9 | -0.4974 | -0.3794 |
| 10 | -0.2260 | -0.1618 |
| 11 | -0.0878 | -0.0464 |
| 12 | -0.0380 | +0.0017 |
| 13 | +0.0264 | +0.0651 |

So start 11 is very probably excluded for both families (12 <= K0_opt for the union), and start 12 for the original family alone. Recommend replacing loglo by the range-reduced `log` of build6 with downward rounding and rerunning. The shipped claim stays true; it is just not the best the method gives.

### F13. OK — T6 sensitivity (sensitivity8.py; rerun identical to logs/sensitivity.txt)

Checked by hand for T: margin/S = 0.002386753/3.898425 = 612 ppm; margin/charges = 0.002386753/0.124390569 = 19187 ppm. The script asserts that the recomputed head equals the JSON G for each row.
The head is a difference of large terms (X: S 3.8976, J 3.4033, K 0.4018, V_* 0.7639, G 0.13225), so the relevant scale is ppm of S and J, not percent of G:

| row | margin | ppm of S | ppm of J | % of charges | reading |
|---|---:|---:|---:|---:|---|
| (15,27) T | 0.00239 | 612 | 700 | 1.9 | thin |
| graded 213 Y | 0.00332 | 850 | 973 | 2.7 | thin |
| (18,19) X | 0.01074 | 2754 | 3154 | 8.8 | moderate |
| (16,21) W | 0.01554 | 3986 | 4565 | 13.3 | fair |
| (17,20) X | 0.03308 | 8486 | 9718 | 33.3 | comfortable |
| (20,19) V | 0.04928 | 12644 | 14482 | 59.2 | robust |
| (18,20) X | 0.06224 | 15968 | 18288 | 88.9 | robust |

Known slack on my side of the ledger: charge tables are 0.25% to 0.47% above my float values (about +0.0004 to +0.0005 on charges of 0.12), tail allowance +0.00008. That roughly adds 20% to the (15,27) margin and nothing more. A relative error of 0.06% in S or J kills (15,27); 0.09% kills graded 213. These two rows should be quoted only together with that warning; the README does say "particularly sensitive". The band rows of F11 use up most of each margin by construction (remaining margins 1.5e-4 to 6.3e-4), so every band row is thin.

### F14. MINOR — wording and hygiene (none affects validity)

- proof8.md section 4 says the second term simplifies "since D/c < 3". Add: for (D-t)/c < 1 the cutoff is lowered to X^(D-t), which needs D - rho > 1/Y (asserted in tail8.py lines 14, 45). The sentence about enlarging the population covers it but does not say why A = 1 persists below 1.
- proof8.md section 4: state explicitly that M is the same mass for both populations because a V_a ~ c V_c. "The avoidance ratios cancel the normalization" is correct but terse; this is the step a reader will doubt first.
- tail8.py line 1 imports `switched` and never uses it; line 31 `assert 0<nn<100` is not used by the argument (as in Round 6b).
- solve8.py lines 93-94: dead inner `cost` inside `solve`. Failure claims rest on the sorted assignment plus `check`; my true-assignment run confirms all of them.
- README: the replay note can be upgraded: all eleven tables replay byte-identically.
- wall-and-bands.md table header: say the entries are upper bounds for D times the margin in units 10^-14 (old) and 10^-16 (new); it does, but the three-line table is easy to misread as margins.

---------------------------------------------------------------------------------------------------

## Files

- /home/claude/reviews/v8tail/work/regen/ — package copy run as shipped; ../tail_a.log, tail_b.log, replay.log, solver.log, sens.log, oldwall.log, wall.log
- /home/claude/reviews/v8tail/work/mine/conv8.py, conv8.log — 40-cell convolution check with the two-cut multiplier (F6)
- /home/claude/reviews/v8tail/work/mine/witness8.py, indep.py — seven margins, true assignment (F7)
- /home/claude/reviews/v8tail/work/mine/frontier8.py — frontier (F8)
- /home/claude/reviews/v8tail/work/mine/graded.py, g212a.log, g212b.log, g213.log — graded total (F9)
- /home/claude/reviews/v8tail/work/mine/sbrute.py, tailcheck.py — forced counts and tails (F4)
- /home/claude/reviews/v8tail/work/mine/wallcheck.py, wall2.py, walldbg.py — wall boxes, reproduction, accurate-log rerun (F12)
