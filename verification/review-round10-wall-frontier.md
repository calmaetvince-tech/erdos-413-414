WALL (W): SOUND WITH FIXES (wording/scope only; no mathematical or numerical error found). Correct scope: "no certificate with first exact shift K0 <= 10 has positive margin among certificates that (i) obey Round 6b H1/H2 (CRT, continuous slot coverage, block loss test, D + sum R_j d_j <= 1/2, 1/3 < D < 1/2), (ii) use the Round 8 pair head or split160 with cuts .072/.160/.200/1/3, (iii) pay for every exact shift k in [K0,25] the integral of a NONNEGATIVE kernel tree on marked factors only, with terminal multiplier >= 1/D, whose pointwise inequality (witness >= 1) holds on every sub-tuple of H_k (hence of h_k) marks above the slot cutoff with total exponent <= 1, and (iv) sum the charges with no signed/joint rebate". This family CONTAINS everything dp10.py optimises over (orders 1-3, hinges, stops, quota steps) and in fact any order/depth/kernel, so "K0_opt >= 11" needs no restriction relative to Round 10; it does NOT cover three185, joint/forest rebates, signed kernels, or witnesses that exploit "exponents sum to exactly 1" or information on unmarked factors.
Wall numbers reproduced: start 10: -0.0297539811594075 (this is D x margin; binding box D in [.472,.474]); start 11: +0.0275192165862816 (inconclusive). Reality check: 4902 certified cells, 0 below the wall; adversarial LP toy over ALL nonnegative kernels: 400 instances, 0 counterexamples, bound attained (ratio 1.000).
FRONTIER (F): SOUND. All 8 listed margins reproduced to the unit with a true min-cost assignment on the RAW tables (11 schedules x 1485 residues, reserves from first principles). Minimum caps 14 (K0 29-43), 15 (20-28), 16 (19), 20 (18) confirmed; K0 <= 17 fails (cap 46: -0.036768053171; K0 = 16: -0.194999690067); total <= 189 excluded on all 11 x 1485; 190 attained on Y. All five scripts rerun byte-identical to logs/.
PROVED-as-certified (given the charge tables): (16,19) W 0.028188075740; (15,21) V 0.032513853300; (21,18) Q 0.013580507945; (20,18) Q 0.007122765157 (moderate); old-191 Y 0.006412185067. THIN: (14,29) P 0.000227790358 (needs the N=8000 table; fails at N=4000 by 0.0000162); (15,20) W 0.000335571078 (needs N=4000; base fails by 0.000676); graded 190 Y 0.001073770951 (base 0.000172). FAILED: none.
Recommended main row: (16,19) W (passes on base tables too: 0.027339929129, and already passed with Round 9 charges). For K0 = 18 quote (21,18) Q. Everything is conditional on GRH, the inherited lemmas and dp10.py (other referee).

Work directory: /home/claude/reviews/v10wall/work (regen/ and regen2/ = untouched copies run as shipped; out/ = reruns; mine/ = my code and logs). Nothing under /home/claude/v10, /home/claude/v9, /home/claude/erdos-413-414 was modified. python3, assertions on.

---------------------------------------------------------------------------------------------------

## Findings

### 1. OK - the wall inequality (wall10.md paragraph 2) is correct, every direction checked

Chain: D*C >= sum_j I_j >= min_j(mu^j/(H)_j) * sum_j (H)_j I_j / mu^j = min_j(...) * E[Q] >= min_j(...) * Pr(sum x_i <= 1).

- D*C >= sum_j I_j: the terminal multiplier is E*A_*(D-t)/(D-t) with E >= 1, A_* = (3A+5)/8 >= 1, D-t <= D, so it is >= 1/D (the constant is exactly 1/D; at small reserve the certified D*cost is 1.334 = E*A_*(D), wall 0.9996, see finding 6). Kernels are nonnegative, and I_j integrates only over the box [y,v]^j inside the slot domain x >= theta (y >= theta), so restricting can only lower.
- E[Q] = sum_j (H)_j I_j / mu^j: a tree witness evaluated on H coordinates is sum over ordered injections of a kernel of the marked list (the policy is a deterministic function of the marks, so each ordered j-tuple occurs under exactly one batch structure; r > 1 batches of distinct factors concatenate to injections). With iid density dx/(mu x) each injection integrates to I_j/mu^j. Lists longer than H contribute cost but nothing to Q; stops at depth j < H are terminals of length j; the root stop is j = 0 (I_0 = 1).
- E[Q] >= Pr(sum <= 1): Q >= 0 everywhere and Q >= 1 on failing tuples. The measure is NOT supported on failing tuples only; the factor Pr accounts for that. Correct.
- "All terminal depths simultaneously": the min over j replaces the fixed order r of the earlier walls; argmin at j = max(0, H - floor(mu)) is right (ratio of consecutive terms mu/(H-j)).
- Cantelli: per-coordinate mean (v-y)/mu, second moment (v^2-y^2)/(2mu); g = mu - H(v-y), V = H((v^2-y^2)mu/2 - (v-y)^2) are the gap and variance of mu*sum. P(sum <= 1) >= g^2/(g^2+V). Correct.
- Using H_k = k+1-[2|k]-[3|k] in place of the actual reserve h_k <= H_k is legitimate: a witness that is >= 1 on every h-sub-tuple with total <= 1 is >= 1 on every H-tuple with total <= 1 (nonnegative terms), and the expansion over H coordinates uses the same I_j.
- Budget 2*sum theta <= 1/2 - D: e^lam lam^R/R! < 1 forces R > 2 lam for even R >= 2 (R! <= ((R+1)/2)^R, sqrt(e) R/(R+1) > 1); log(d/d') >= 1 - d'/d; each slot is covered down to 0. Unchanged from Round 6b section 5. Actual schedules: 2*sum of all 40 slot cutoffs = 0.0038 to 0.0052 against 1/2 - D = 0.013 to 0.015 (consistent).
- Head: the loss-free pair head with triple-only switched cost dominates split160: v_pair - v_split = j(j-1) >= 0 (j = number of factors in [.16,.2)); S identical; single rates (5,5,3) = (5,3); K_split = K_pair minus the nonnegative middle-middle part; for triples v_pair > 0 forces j <= 1 (j >= 2 gives -3, 0, -1), so positive triple subtractions coincide and V_split >= V_pair(triples). Checked numerically: D*G of all 11 certified split160 heads is 0.0618 to 0.0693 against the wall box value 0.0772 (0.0845 for Z).

### 2. NEEDS FIX (wording, wall10.md paragraph 1 and README "PROVED The wider positive recursive family") - what the family is

(a) The definition is one dense paragraph but it is complete enough to check: heads, block rules, level, nonnegative mark-only kernels, terminal multiplier >= 1/D, no rebates. Three things should be said explicitly.
- The pointwise rule "at least one on any H marks above the slot cutoff with total at most one" is a SUB-TUPLE rule: Q restricted to those H coordinates must already be >= 1. Real integers n-k have exponents above the cutoff summing to 1 - o(1), so an H-tuple with total < 1 is only part of a real configuration; a witness that is valid on real configurations but uses the remaining factors (or the exact total) is not covered by the proof. The dp10 certificates do satisfy the rule (proof10.md: "Require on every h-tuple ... with total at most 1-t"), so nothing shipped is affected. State it as a hypothesis, not as a consequence of validity.
- The rule should be stated for the actual reserve h_k (any h_k marks); the H_k version follows (finding 1).
- three185 is outside (wall10.md names only pair and split160). Not used by any Round 10 row.
(b) Family versus dp10.py: the wall family is WIDER than the dp10 menu. Orders 1-3, grid hinges, early stops, the r = 1 quota step 1[x <= b] with c = (h-l+1)/h, the old one-stage charge of any order r, and any continuous optimum of the Bellman recursion are all nonnegative mark-kernel trees. So "K0_opt >= 11" does not have to be restricted to less than what Round 10 optimises. It must not be read as covering the Round 9 section 4 forest rebate, signed joint charges (the author says so), another head, or a different level split.
(c) "Normalized margin -0.0297539811594075" is D times the margin (wall10.md says so; the relayed claim does not). At the binding box (D <= .474) the margin itself is <= -0.0628.

### 3. OK - wall10.py computes what the proof says (lines 54-88)

- diff sharpwall9.py -> wall10.py: `bound`, `triples`, boxes, budget and dual are unchanged (refereed in Rounds 8 and 9); only `lower` is new, plus the dropped sign assert.
- `lower(h,y)`: z = loglo(v,y) (floor series, <= log); g = scale*z - h*(v-y)*T uses the lower log (smaller g, smaller g^2/(g^2+V): safe); var = h*T*((v^2-y^2)*logup - 2(v-y)^2*T) uses the upper log b.log (larger V: safe), and equals 2*T^2*scale^2*V, matching 2*g*g in the ratio; r = max(0, h - z//T) is the argmin for the z-sequence, and z^r/(h)_r <= mu^j/(h)_j for every j because z <= mu, so a wrong floor cannot hurt; final floor division. Any candidate v is valid, so the coarse list v = .05..(.0125)...45 and the early `break` only lose strength.
- Slot cells: theta in [i/s,(i+1)/s], s = 20000, i < 800: cost at y = (i+1)/s >= theta, price at the left end i/s. Budget (251-d)/1000 = (1/2 - (d-1)/500)/2 at the left level endpoint, at most .017 on positive boxes, so 800 cells suffice. Head at the right endpoint d/500 by monotonicity of G_0; D <= .448 rejected by bound(225) < 0 (asserted, line 55).
- Parameter coverage: only D varies in this family (a = .072 and the cuts are fixed); boxes d = 225..250 cover [.448,.5]. G_max is the pair loss-free envelope of finding 1, which dominates the split160 head 0.1343 (wall value at D = .486: 0.0772/.486 = 0.1588).
- Reproduction: shipped run byte-identical (11 s). Own float re-implementation (mine/wallchk.py): start 10 -0.0297539811594094, start 11 +0.0275192165862800; binding boxes d = 237 (lower charge bound 0.060408 against head 0.030654) and d = 242. Finer v-grid (step .005, v from .01 to .8) and 750 prices: -0.029796 / +0.027484, i.e. the result is stable and start 11 stays open with this test measure.

### 4. MINOR - wall10.py details

- `if mx<=0:continue` (line 84): boxes with non-positive head are skipped, so the printed "worst" is not the supremum over all D for starts 7-9. Including them: start 7 -0.4610 (printed -0.6512), start 8 -0.2624 (-0.3457), start 9 -0.1188 (-0.1242). Start 10 and 11 are unchanged (binding box has positive head). Signs unaffected.
- Line 87: `j*y*T//(10*scale)` floors a subtracted term and `dual` (line 79) floors inside the min: direction error of at most 1 unit of 1e-16. Irrelevant at -0.0297.
- The Round 9 `assert worst<0` was removed; add `assert worst<0` at start 10.
- Line 38 `assert all(x<0 for d,x in bounds if d<=220)` is vacuous (no d <= 220 in the list); the real check is `assert bounds[0][1]<0` (line 55).
- The slot grid 1/20000 is coarse against real cutoffs (all real slots have theta*20000 <= 6.8, i.e. the first 7 cells). This weakens the wall, not its validity.

### 5. OK - toy10.py, and my own attempt at a counterexample

- What the 90 trials test: H in 3..6 labelled coordinates with values in {1,2,7} or all 2, random r = 1 hinge cutoffs with random early stops; (i) witness >= 1 on every tuple with sum <= M (the Bellman pointwise principle), (ii) cost >= min_k mu^k/(H)_k * E[witness], (iii) the one-sided variance bound. Instrumented copy (mine/toy_inst.py): all 90 roots are non-stop; cost/(z*E W) has minimum exactly 1.0 and median 1.33, so the inequality is exercised up to equality. Not tested there: orders 2-3, quota steps, the terminal multiplier, the budget/dual step.
- mine/lptoy.py: for 400 random finite instances (H = 2..4, 2-4 point values, non-uniform masses) I minimise the cost by linear programming over ALL nonnegative kernels of every length (the whole wall family, not a sampled policy) subject to witness >= 1 on failing H-tuples. Minimum of LP optimum / wall bound = 1.0000 (attained in several instances), never below. No counterexample; the bound cannot be improved in general without using more structure.

### 6. OK - the wall is consistent with the certified charges (mine/reality.py, reality.log)

For every schedule, slot j and reserve h = 1..46 of cost_*.json, plus every cell changed in fine_*/extra_*.json (4902 cells), I computed the wall bound with y = theta exactly and the ACTUAL h (stronger than the wall's H), maximised over 120 values of v: 0 cells with D*certified < wall. Smallest ratio 1.334 (stop cells, D*cost = E*A_*(D)). Sample (D*certified / wall / ratio): X slot 0: h=10 1.203 / 0.452 / 2.7; h=15 0.1619 / 0.0184 / 8.8; h=20 3.408e-3 / 1.121e-4 / 30; h=25 1.833e-5 / 1.578e-7 / 116. Q slot 5: h=20 0.2200 / 0.0400 / 5.5; h=25 0.01139 / 9.51e-4 / 12. P slot 0 h=20: 1.870e-3 / 4.59e-5 / 41. Replacing Cantelli by the exact probability (FFT) on 12 cells: ratios 2.2 to 219 (X0 h=20: 16.2; W2 h=20: 9.4; P8 h=26: 5.1). The wall is 5 to 40 times below the certificates at the reserves that matter, which is why start 11-17 stays open.

### 7. OK - solver10.py / front10.py / deficit10.py

- Diffs: front10.py = solver10.py with the base reader (cost_ only) and without the cap-13 line; deficit10.py = same `table` with the feasibility threshold raised by 0.2 and only the two saturated tests. Against front9.py: the upward convex majorant is gone; `table` returns raw R and a lower table L.
- Passing rows: every README row is printed by `report`, which runs the integer Hungarian `match` on the RAW table with primal = dual asserted and `assert m>0`. Genuine upper bounds on cost. Confirmed independently below.
- Exclusions: L <= R entrywise (asserted); L differs from R in 271 to 694 cells per table by at most 2 units of 1e-12 (rounding-level non-convexity at reserves 41-45). Entries >= z cannot occur in a passing assignment, so a sorted-assignment minimum on L that is >= z excludes every assignment. I did not rely on this: my exclusions are true assignments on the raw tables.
- MINOR: the per-schedule lines "total T margin m" in logs/sol10.txt are values on L, not certified margins (Y: 1073770978 on L, 1073770951 raw). On the raw tables the same profiles give margins 11 to 27 units smaller, all positive, so each per-schedule total is attained. Label them.
- deficit10.py asserts 0 < v < 0.2; the K0 = 16 deficit is 0.19500, only 0.005 under that threshold.

### 8. OK - frontier recomputed (mine/t10.py, rows10.py, frontier10.py; raw tables, scipy LSA with exact integer re-sum)

Listed rows, margin x 1e12, under the three table tiers:

| row | residues | base (N=2000) | +fine (4000) | +extra (8000) = claimed |
|---|---|---:|---:|---:|
| (14,29) P | (0,0,0,0) | -693678993 | -16211803 | 227790358 |
| (15,20) W | (0,5,8,0) | -675734865 | 106416265 | 335571078 |
| (16,19) W | (0,4,7,0) | 27339929129 | 28002471944 | 28188075740 |
| (20,18) Q | (0,3,6,4) | 6496321593 | 7122765157 | 7122765157 |
| (21,18) Q | (0,3,6,12) | 13007823193 | 13580507945 | 13580507945 |
| (15,21) V | (0,6,9,0) | 31913403529 | 32513853300 | 32513853300 |
| graded 190 Y | (0,6,10,0) | 171885704 | 1073770951 | 1073770951 |
| old 191 Y | (0,6,10,0) | 5541601798 | 6412185067 | 6412185067 |

Best over 11 tables x 1485 residues, final tier: (13,43) -151952069761; (14,43) +2450018697 (P only); (14,29) +227790358 (P only); (14,28) -2003772335; (15,28) +70165783426; (15,20) +335571078 (W only); (15,19) -35922329580; (16,19) +28188075740 (W V X R S T Q); (16,18) -79386302216; (19,18) -1855699488; (20,18) +7122765157 (Q V W T); (21,18) +13580507945 (Q T V P W X); (46,18) +35678540743 (P); (46,17) -36768053171; (46,16) -194999690067; K0 = 17 with shifts 3..16 costless and slot-free: -36768018521. Raw rows are nonincreasing in h in all 11 tables, so margins are monotone in cap and K0 and these boundary tests give the whole frontier: 14 for 29-43, 15 for 20-28, 16 for 19, 20 for 18, nothing at K0 <= 17. The exact raw optima at cap 46 equal the author's upper endpoints (his interval [..160, ..171] is correct).
Tier frontiers: base 14@31 (14,30: -39602612), 15@21 (15,20: -675734865); fine 14@30 (+637864578), 15@20. As the README states.
Which rows depend on refined tables: (14,29) on extra_P (N=8000, slot 0, h <= 21); (15,20) on fine_W (exists at N=4000 with 0.000106, raised to 0.000336 by extra_W); graded 190 passes on base but with 0.000172. (16,19), (20,18), (21,18), (15,21), old-191 pass on base tables alone. recheck10.py covers base and N=4000 only; I regenerated extra_P.json / extra_W.json with extra10.py (13 s): byte-identical.

### 9. OK - graded totals (mine/graded10.py)

Lagrangian bound with a true assignment inside, exact integers, raw final tables: total <= 189 is excluded for all 11 tables x 1485 residue vectors (0 residues left undecided). 190 on Y with the stated tolerances: 1073770951. Statement about these tables only (reserve cap 46, grids 2000/4000/8000).

### 10. OK - reruns

wall10.py (11 s), toy10.py, front10.py (13 s), solver10.py (16 s), deficit10.py: stdout byte-identical to logs/wall10.txt, toy10.txt, front10.txt, sol10.txt, def10.txt; no stderr; no input file changed. extra10.py: log and both JSON byte-identical. Not rerun: dp10.py, fine10.py, recheck10.py, compare10.py, test10.py (charge side, other referee).

### 11. Which rows to rely on

| row | margin | ppm of S | % of charges | remark |
|---|---:|---:|---:|---|
| (15,21) V | 0.032514 | 8341 | 32 | robust |
| (16,19) W | 0.028188 | 7232 | 27 | robust; base tables suffice; passed already in Round 9 (0.02245). Main row. |
| (21,18) Q | 0.013581 | 3484 | 12 | fair; quote for K0 = 18 |
| (20,18) Q | 0.007123 | 1827 | 5.9 | moderate; 76% of it comes from the new charges (Round 9: 0.001697) |
| old 191 Y | 0.006412 | 1644 | 5.3 | moderate |
| graded 190 Y | 0.001074 | 275 | 0.85 | thin |
| (15,20) W | 0.000336 | 86 | 0.25 | thin; needs N=4000 |
| (14,29) P | 0.000228 | 58 | 0.18 | very thin; needs N=8000; one schedule, one residue vector |

The two thin cap rows pass in exact arithmetic and the head has about 0.00086 of unclaimed slack (Round 9 referee's independent head), so they are probably true, but a 0.2% error in the charge tables or 6e-5 relative in S removes them. Publish the frontier as: cap 16 at K0 = 19, cap 15 from 21, cap 21 (or 20) at K0 = 18; "cap 15 from 20", "cap 14 from 29" and "total 190" only with the thin-row warning. K0 = 18 does not rest on a thin row.

### Not checked

dp10.py and the charge tables themselves (taken as given), proof10.md Bellman sections beyond what the wall uses, inherited analytic lemmas, the head code (`bound`, `triples`: unchanged since Round 8/9 and refereed there), the k >= 43 tail.

## Files

- /home/claude/reviews/v10wall/work/out/*.txt, STATUS - reruns
- mine/reality.py, reality.log - wall versus certified cells (finding 6)
- mine/lptoy.py - LP counterexample search (finding 5); mine/toy_inst.py - instrumented toy10
- mine/wallchk.py - float reproduction of the wall numbers (findings 3, 4)
- mine/t10.py, rows10.py, frontier10.py, frontier_{extra,fine,base}.log - margins and frontier (finding 8)
- mine/graded10.py, g189_a.log, g189_b.log, g190.log - graded totals (finding 9)
