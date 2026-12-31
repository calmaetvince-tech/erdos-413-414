T1 head (H): SOUND. T2 reproduction: SOUND (19/19 logs, 11 f9 + 11 d9 JSON, 2 CSV byte-identical). T3 solver/frontier (F): SOUND (all 8 margins exact; frontier and "191 / 192 minimal" confirmed with a true min-cost assignment, also on the un-repaired tables).
T4 walls (W): SOUND as written in the package; the claim relayed to me misquotes one number (fixed-weight start 13 is +0.065140, not +0.049436, which is the ORIGINAL family's start-14 value). Separation number is a genuine lower bound. No FATAL and no NEEDS-FIX-for-validity finding; 8 MINOR.
PROVED-as-certified GIVEN the charge tables d9/f9 'exact' are valid upper bounds: (17,19) V 0.056896788704; (16,20) W 0.055829464526; (46,18) P 0.032007982711; (15,21) V 0.027413171684; (16,19) W 0.022448640024; (21,18) Q 0.008705501616 (moderate; passes with every head, incl. the Round 8 head: 0.006598).
THIN (pass in exact arithmetic, should not be relied on alone): (20,18) Q 0.001697431296 (435 ppm of S, 1.35% of charges; FAILS with the old pair weight, -0.000097741, so it needs the new head AND the new charges); graded 191 Y 0.000151337562 (38 ppm of S, 0.12% of charges; fails with three185); adaptive-only graded 192 Y 0.003588486218 (thin, same class as Round 8's 213).
FAILED: none. K0 = 18 does not rest on a thin row: (21,18) Q and (46,18) P carry it. K0 <= 17 fails on these tables (cap 46: -0.042875873329; even with shifts 3..16 costless and slot-free: -0.042861506949).
Everything is conditional on GRH, on the inherited Round 5/6b/8 lemmas, and on the recursive charge (charge9.py, other referee). My independent head values exceed every certified G by 0.00077 to 0.00087.

Work directory: /home/claude/reviews/v9head/work (regen/ = untouched copy of the package, run as shipped; out/ = my reruns of every README command; mine/ = my own code and logs). Nothing under /home/claude/v9, /home/claude/v8, /home/claude/erdos-413-414 was modified. python3, assertions on, never -O.

---------------------------------------------------------------------------------------------------

## Findings

### F1. OK - T1(a) pointwise inequality, all types (mine/typeschk.py, mine/brute9.py; head9.py/bands9.py `switched` lines 83-99, `weight` 76-81)

Bins 0 = [.072,c), 1 = [c,d), 2 = [d,1/3), 3 = [1/3,1]; i,j,k,l the counts. split160: v = 8-5(i+j)-3k+i(i-1)+2ij. three185: v = 8-5i-4j-3k+i(i-1)+ij. Final weight v/8 if Omega <= 2, min(v,0)/8 if Omega >= 3.

- Own enumeration (exact fractions, lower exponent sum < 1): split160 186 types, of which 151 have upper sum >= 1; three185 159 / 129. The 151 and 129 are **identical as sets and in raw numerator to types-split160.csv and types-three185.csv**.
- Omega <= 2, every combination including impossible ones: split160 {0:3, 1:3, 2:5, 3:8, 00:0, 01:0, 02:0, 03:3, 11:-2, 12:0, 13:3, 22:2, 23:5, 33:8}; three185 the same except 1:4, 11:0, 12:1, 13:4. Maximum 8, so weight <= 1 for every X.
- Two-factor types that exist (exponents sum to 1, so the larger factor is >= 1/2, in bin 3): 03, 13, 23, 33 with weights 3/8, 3/8, 5/8, 1 (three185: 3/8, 4/8, 5/8, 1). No other two-factor type can occur once X/4 - 1 > X^(2/3). Confirmed in the integer test below (only 3, 03, 13, 23, 33 seen).
- Omega >= 3: weight is min(v,0) <= 0 on every listed type by construction (assert line 95). Positive-v types with Omega >= 3: 62 (split160), 46 (three185); **all are charged** (CSV density column non-empty for every one). One is a zero-volume face (000001, split160), still charged.
- MINOR M1: positive-v types with Omega >= 3 that are NOT listed because their upper exponent sum is < 1: split160 00000 (v=3, upper .80), 00001 (v=3, .84), 00011 (v=1, .88), 000000 (v=8, .96); three185 00000 (v=3, .925). They cannot occur once X^(1-upper) > 4, i.e. X > 4^25 ~ 1.1e15 for 000000. bands-and-wall9.md says this ("for sufficiently large X since there are finitely many types"). In Round 8 the inequality held for every X; now it is only eventual. Harmless for an asymptotic theorem, but the sentence "This proves the indicator inequality for every type" should carry the threshold.
- Exhaustive integer test: all squarefree s in (10^7, 2*10^7] with P^-(s) >= X^.072, X = 4*10^7: 3,039,612 inputs, 58 / 56 types, Omega up to 6: **0 violations of the weight inequality, 0 violations of the tail envelope**, both variants.

### F2. OK - T1(b) the two positive terms (head9.py `pair` lines 52-67, `spec` 70-71, line 108)

Derivation. For squarefree rough s: i(i-1)/8 = (1/4) #{unordered pairs of bin-0 primes dividing s}; 2ij/8 = (1/4) #{(r,r'): r in bin 0, r' in bin 1, rr' | s}. Summing over the population turns each into a sum over pairs of S(A_{rr'}, X^.072), which needs a LOWER sieve with two forced primes at level X^(D-t-u): P_a(D-t-u)/(tu), P_a(w) = (B(w/a) - Delta E A(w/a))/w, zero for (D-t-u)/a <= 2, positive part allowed (the count is >= 0).
- low-low: unordered pairs x 1/4 = ordered integral over [.072,c)^2 x 1/8. Code: H[(0,0)] = 2, `w*pair/(1+(i==j))/8` = pair/8. Correct.
- low-middle: the rectangle [.072,c) x [c,d) is traversed once (bins are disjoint, no symmetry factor), weight 1/4 (split160) or 1/8 (three185). Code: H[(0,1)] = 2 or 1, divided by 8 only. Correct.
- `pair(l,r,v,w,...)`: t-range max(l,i+1-w)..min(r,i-v) is the part valid for every s in the cell; 1/s >= N/(i+1); log((s-x)/(s-y)) evaluated at s = i+1 (decreasing); floor series; BL at floor index of the smallest level, AU at ceiling of the largest; 1/(D-s) >= N/(d-i); upper limit min(r+w, d-2a) so BL index >= 2P. Every rounding is downward. Correct for a rectangle as well as for the square.

Own numbers (own delay-equation solver, scipy; 1-D form in s and direct 2-D quadrature agree to 1e-8), schedule X (D=.486):

| term | mine | certified | direction |
|---|---:|---:|---|
| split160 low-low (1/8 ordered) | 0.288350857 | - | |
| split160 low-middle (1/4) | 0.112917156 | - | |
| split160 K total | 0.401268013 | 0.401081878320 | certified lower, OK |
| three185 low-low | 0.369026939 | - | |
| three185 low-middle (1/8) | 0.027921260 | - | |
| three185 K total | 0.396948199 | 0.396789911588 | certified lower, OK |

A factor 2 on the low-middle term would move K by 0.056 or 0.113; excluded.

### F3. OK - T1(c) S, J, V_* and G (mine/head9chk.py, head9chk.log, denschk.py)

J rates (5,5,3)/8 resp. (5,4,3)/8 on the three lower bins; S unchanged (only B(D/.072)); V_* = (E/D) sum (v/8) delta. Densities by the deletion identity with exact cell masses and FFT at mesh 1/60000 (bracket), all 62 + 46 types. **Every shipped density is >= my lower bracket** (0 violations). Leading types, split160: 033 [0.458120, 0.458162] (shipped 0.458197), 233 0.12941-0.12944 (0.129452), 223 0.27665-0.27668 (0.276703), 133 0.10315-0.10317 (0.103179); these four are 97.5% of the sum. 033 + 133 = 0.56127 = Round 8's (1,0,2), as it must be.

| schedule, weight | cert S | my S | cert J | my J | cert V | my V (upper) | cert G | my G (lower) | slack |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| X pair (finer mesh) | 3.897588 | 3.897623 | 3.403276 | 3.402883 | 0.763548 | 0.763346 | 0.132562395591 | 0.133336 | 0.00077 |
| X split160 | 3.897588 | 3.897623 | 3.403276 | 3.402883 | 0.761124 | 0.760878 | 0.134270548651 | 0.135130 | 0.00086 |
| X three185 | 3.897588 | 3.897623 | 3.400867 | 3.400474 | 0.759418 | 0.759217 | 0.134093404377 | 0.134880 | 0.00079 |
| V split160 | 3.897731 | 3.897765 | 3.403151 | 3.402759 | 0.761096 | 0.760850 | 0.134586155531 | 0.135445 | 0.00086 |
| W split160 | 3.897547 | 3.897581 | 3.403312 | 3.402919 | 0.761132 | 0.760886 | 0.134179139064 | 0.135038 | 0.00086 |
| Q split160 | 3.897962 | 3.898003 | 3.406660 | 3.406267 | 0.762618 | 0.762372 | 0.127859524933 | 0.128726 | 0.00087 |
| P split160 | 3.897804 | 3.897844 | 3.406799 | 3.406405 | 0.762649 | 0.762403 | 0.127508364184 | 0.128374 | 0.00087 |
| Y split160 | 3.898030 | 3.898071 | 3.406601 | 3.406208 | 0.762605 | 0.762359 | 0.128008781162 | 0.128875 | 0.00087 |

All 18 (schedule, weight) combinations I computed (X, V, W, Q, P, Y x pair, split160, three185) have each certified component on the safe side. The four head numbers of claim (H) are reproduced: 0.132250880654 (head8.py rerun), 0.132562395591, 0.134093404377, 0.134270548651 (head9.py / final9.py reruns, byte-identical logs). The gain of split160 over pair is real: mine +0.00179, certified +0.00171.

### F4. OK - T1(d) tail envelope and how the charge tables consume it (charge9.py lines 25, 29-31; final9.py line 5)

- Pointwise: W_+ <= (3 S_.072 + 2 S_.200 + 3 S_{1/3})/8. Prime: 8/8 = 1 (tight). 03: only S_.072, 3/8 (tight). 13 (lowmid x large): 3/8 (tight). 23: 5/8 (tight). 33: 1 (tight). Impossible two-factor types and single small primes also satisfy it (table in typeschk.py output), Omega >= 3 has W_+ = 0. three185: (3 S_.072 + S_.185 + S_.215 + 3 S_{1/3})/8, tight on 3, 03, 13 (4/8), 23, 33.
- "All higher cutoffs exceed D/3": .185, .2, .215, 1/3 > .487/3 = .1623, so (D-t)/c < 3 and A = 1; for (D-t)/c < 1 the cutoff is lowered to X^(D-t), legitimate because D - t >= .001 > 1/Y (charge9.py line 27 `assert D-rho>=Q(1,1000)`). final9.py line 5 asserts D < 3*.185 and D < 3*.2.
- Consumption: charge9.py `stop(i) = up(Z*E*u*sum(w*A(u/a))/u)` with cuts [(.072, 3/8), (.2, 5/8)] = Z * E * [(3/8) A((D-t)/.072) + 5/8], stored as (D-t) F_stop. This is **(E/(D-t))[(3/8)A((D-t)/.072) + 5/8], unchanged from Round 8**, and it is the integrated multiplier of both new envelopes as well. The 'tail' field (k >= 43) is the Round 8 number (package9.py asserts old tail == d9 tail == f9 tail), valid because the multiplier is unchanged. f9 'exact' == d9 'exact' (asserted, and I re-checked after regenerating d9).

### F5. OK - T1(e) classical regression (classical9.py; mine/classical.py)

Own value at D = 1/2, a = .1, b = 1/3, basic weight: S = 2.802361, J = 4.277974, I = 0.490995, G = 0.172379, **4G = 0.689517**, inside [0.687542823999, 0.689684739564]. classical9.py rerun identical to logs/classical.txt; the upper end uses lower A, lower logs, mesh 900000 (line 14-16), correct direction.

### F6. OK - T2 reproduction

Ran, in a copy, every README command: sensitivity8, head8, classical8, classical9, joint9, solve9 (11 tables), head9, bands9, types9, final9, front9 (11 tables), sensitivity9, oldwall9, wall9, sharpwall9, separate9, audit9 (32 s), charge9 X P W V T Y (10 s), charge9 Q R S U Z (7 s), package9. **All 19 outputs are byte-identical to logs/** (regression, regHead, regClassical, classical, joint, solverA, head, bands, types, final, solver, sensitivity, oldwall, wall, sharpwall, separation, audit, adaptive1, adaptive2). Regenerated d9_*.json (11) and f9_*.json (11, both before and after regenerating d9) and both CSVs: byte-identical. No stderr output anywhere. Not rerun: grid9.py, pilot9.py (exploratory, not certificate inputs); logs/cap14.txt has no script in the README (I reproduced its number independently, F8).

### F7. OK - T3 the majorant and the validity of passing rows (solve9.py lines 13-25, front9.py lines 13-25)

- Diff solve8 -> solve9: only `read` (file prefix d9 and the new loop), the report file name, the break threshold (K <= 18) and the two regression rows. front9.py = solve9.py with prefix f9 and four report rows.
- Where the majorant lives: **only in memory, inside `read`**, applied to d9 (solve9) and to f9 (front9). It is not stored: d9 and f9 hold raw costs. a9_P/V/X.json are NOT this majorant; no script reads them (MINOR M3).
- What it does: for h = 45 down to 1 while row[h] < z, slope = max(slope, row[h] - a[h+1], slope of the previous slot row), a[h] = a[h+1] + slope. Line 23 asserts a[h] >= row[h]. My own re-implementation: cells changed per table 16 to 25, **all at h = 30, 31, 32, every change strictly upward**, largest single lift 0.0011 (P slot 8, h = 32). Cause: raw rows are min(old, adaptive) for h <= 32 and the old charge for h >= 33, so raw rows jump UP at 32 -> 33 (X slot 0: 6467 -> 54264 units 1e-12); 7 to 11 such cells per table.
- Validity does not need the solver logic. A passing row needs one assignment with total cost < G - tail; any bijection shift -> slot position is admissible, and raw <= majorant. I recomputed every margin from the JSON alone: h_k = k+1-s_k (+cap for k < K0) from first principles (all primes <= 59, residue vector), the slot permutation printed in logs/solver.txt, no optimisation:

| row | residues (5,7,11,13) | margin, author's majorant | claimed | margin, raw table | raw + running min |
|---|---|---:|---:|---:|---:|
| (15,21) V | (0,6,9,0) | 27413171684 | 27413171684 | 27878449913 | 27931578738 |
| (16,19) W | (0,4,7,0) | 22448640024 | 22448640024 | 22668687454 | 22830271840 |
| (20,18) Q | (0,3,6,4) | 1697431296 | 1697431296 | 1984111418 | 2073853528 |
| (21,18) Q | (0,3,6,12) | 8705501616 | 8705501616 | 8881893207 | 9016506372 |
| (17,19) V | (3,4,7,0) | 56896788704 | 56896788704 | 57209189063 | 57315446713 |
| (16,20) W | (4,5,7,0) | 55829464526 | 55829464526 | 56331486774 | 56439209698 |
| (46,18) P | (0,3,6,3) | 32007982711 | 32007982711 | 32039132657 | 32092157567 |
| graded 191 Y | (0,6,10,0) | 151337562 | 151337562 | 266095059 | 295940932 |
| adaptive-only graded 192 Y (d9) | (0,6,10,0) | 3588486218 | 3588486218 | - | 3733089588 |

  ("running min" = replace row[h] by min over h' <= h; valid because failing with >= h extra factors implies failing with >= h'. The author's repair goes the conservative way instead.) For each row the listed assignment is also the true optimum for that residue vector (scipy linear_sum_assignment, exact integer re-sum).
- Saturated test (46,18) P: shifts 3..17 are NOT free. Each gets column 46 of a slot row and occupies a slot position: shift 3 pays 0.000000359051 (slot 7), shifts 4..17 pay 0.000001026170 each (slot 8); total **0.000014725431**. "It still pays their residual charges" is accurate.

### F8. OK - T3 frontier with a true min-cost assignment, 11 tables x 1485 residue vectors (mine/frontier9.py)

Best margin over all tables and residues (units 1e-12), on the author's majorant tables and, in brackets, on raw + running-min tables:

| (cap, K0) | best | passing tables |
|---|---:|---|
| (14,43) | -2670156144 (P) [-2539871106] | none |
| (15,43) | +70466329380 (P) | P Q T V W X R S |
| (14,21) | -73703495862 (V) | none |
| (15,21) | +27413171684 (V) | V W X T R Q S |
| (15,20) | -6249156812 (W) [-5625228152] | none |
| (16,20) | +55829464526 (W) | W V X R S T Q |
| (15,19) | -43768771081 (W) | none |
| (16,19) | +22448640024 (W) | W V X R S T Q |
| (17,19) | +56896788704 (V) | V W X R T Q S |
| (16,18), (17,18), (18,18) | -0.0875, -0.0453, -0.0198 | none |
| (19,18) | -7266510513 (V) [-6891832135] | none |
| (20,18) | +1697431296 (Q) | Q, V |
| (21,18) | +8705501616 (Q) | Q V T W |
| (46,18) | +32007982711 (P) | P Q T V W R |
| (46,17) | -42875873329 (P) [-42741652455] | none |
| (46,16) | -205279058751 (P) | none |
| K0 = 17, shifts 3..16 costless AND slot-free | -42861506949 (P) | none |

So: smallest cap 20 at K0 = 18, 16 at 19, 16 at 20, 15 from 21 on, nothing at K0 <= 17; cap 14 fails even at K0 = 43 (my number equals logs/cap14.txt). **Claim (F) confirmed exactly**, and the un-repaired tables do not move any frontier entry. All rows nonincreasing in h after either treatment, so monotonicity in cap and K0 holds.
"None for K0 <= 17" and "no cap below 15" are statements about these eleven tables only (README says "only a finite table result").

### F9. OK - T3 graded totals (mine/graded9.py, g190maj.log, g190rmin*.log, g191_d9.log)

Lagrangian lower bound with the true assignment inside, exact integers. Final tables (f9): **total <= 190 is excluded for all 11 tables x 1485 residue vectors, on the raw + running-min tables** (hence also on the author's majorant); 191 is attained on Y with margin 151337562 (majorant) / 295940932 (raw + running min). Adaptive-only tables (d9, Round 8 head): total <= 191 excluded for all 11 tables on raw + running-min; 192 attained on Y, 3588486218. **I could not beat 191 or 192.** As before this is a statement about these tables (reserve cap 46, grid, r <= 3 recursion, h <= 32).

### F10. OK - T4 walls (oldwall9.py, wall9.py, sharpwall9.py; mine/wall9chk.py)

- Diff against Round 8: only `loglo` (now range-reduced: halve until x <= 2y, 16-term odd series with floors, k * series(2,1)) and the assert moved from start 9 to start 11; sharpwall9.py = wall9.py with boxes range(225,251,1) and budget `(N//2-d+1)*20`.
- Direction of the logarithm. Every operation in `series` is a floor of a nonnegative quantity and the series is truncated, so loglo <= log. It is used (i) in the mean test `(c-y)*h*T <= scale*loglo(c,y)`: a smaller log can only reject admissible c, the binary search keeps the invariant "lo satisfies the computed test", hence the true test; (ii) in z = loglo(lo,y) for the price min_r z^r/(h)_r: smaller; (iii) oldwall9 line 33, triple sum that is SUBTRACTED from the head. All three want a lower log. A too-large value is impossible here. wall9.py `bound` uses the UPPER `b.log` only in the pair term K, which is ADDED: correct.
- Coverage of the finer boxes: D in [(d-1)/500, d/500], d = 225..250, i.e. [.448, .5]; budget uses the left endpoint (1/2 - D_left)/2 (most favourable to a certificate); D <= .45 is rejected by bound(225) = -0.0783 < 0 and monotonicity. My float D*G_0(D) (own solver, triples only, E = 1): .45: -0.07889 (box -0.07829); .46: -0.03076 (-0.03015); .468: 0.00487 (0.00549); .48: 0.05391 (0.05454); .49: 0.09103 (0.09166); .50: 0.12498 (0.12562). Every box bound is above the float value; D*G_0 is nondecreasing on a grid of [.40,.50]; triple penalty 0.3605447 against the certified lower 0.3604423. The whole fixed-weight family (cuts fixed, 1/3 < D < 1/2) is covered.
- The nine numbers, my float re-implementation of the price/dual step with an accurate log on the certified boxes:

| start | original family | fixed weight, .01 boxes | fixed weight, .002 boxes |
|---|---:|---:|---:|
| 11 | -0.087850 | -0.046389 | -0.078515 |
| 12 | -0.038024 | +0.001707 | -0.025466 |
| 13 | +0.026352 | **+0.065140** | +0.041378 |

  These equal the shipped integers (-8784978876780, -3802385791281, 2635156363604; -463887055692588, 17068912541388, 651396429245514; -785152731483281, -254655123307922, 413781963213323) and the float prediction of the Round 8 referee. **MINOR M2: the claim as relayed to me says +0.049436 for fixed-weight start 13. That number is not in the package for that cell; it is the ORIGINAL family's value at start 14 (4943571657280e-14). The package and my rerun give +0.065140.** Both are positive, hence inconclusive, so nothing changes.
- Scope. "13 <= K0_opt <= 19 within each old family" is correct: start 12 fails for the original family (-0.038) and, with the finer boxes, for the fixed-weight family (-0.025); more exact shifts only add charges. Upper ends: Round 6b rows at 19 (original family) and Round 8 (18,19) X / (20,19) V (fixed weight), not re-refereed here. The statement is about certificates obeying H1-H5 with one of those two heads and the one-stage charge. It says nothing about (a) the recursive charge, (b) split160/three185 with the OLD charge (outside H3), (c) the arithmetic problem. bands-and-wall9.md and the README say (a) and (c) explicitly; (b) is implied by "The changed head is outside the earlier H3 choices". No wall is claimed for the recursive family: correct, and the start-17 failure is only a table result.

### F11. OK - T4 separation (separate9.py, logs/separation.txt; mine/sep.py)

Claim: at X slot 0 (theta = 1/4341), D = .486, h = 20, every old one-stage charge is >= 0.01374777636828; new table entry 0.007309353791.
- The old charge is E/((h)_r (rho - r/h)) * integral (rho - u)_+ AF(D-u)/(D-u) prod dx/x. Dropping E >= 1 and AF >= 1 lowers it. r/h < rho <= D forces r <= 9; the script covers r = 1..9 and every rho-cell [b,b+1]/2000 up to D with (b+1)/N > r/h, so no admissible (r, rho) is skipped (the old tables' extra rules 2r < h, r <= 15, rho <= D - 1/Y are inside this).
- Directions: lower log masses (floor series, first bin clipped at theta); the sum is placed at RIGHT endpoints and (rho-u)_+/(D-u) is decreasing in u; numerator at the left end b of the rho-cell, denominator (b+1)/N - r/h at the right end; truncation of mass beyond D only lowers; floors throughout; 160-bit packing with the no-carry assert. The mesh factor appears once (v*h/((h)_r((b+1)h - rN))), I re-derived it.
- Own float evaluation, grid 1/20000, minimum over r and rho: bare kernel (E = AF = 1) **0.0138956 <= true min <= 0.0139101** (r = 8, rho ~ .482); with E and AF: 0.014673, against the Round 8 table entry 0.014716800. So 0.013747776 < 0.013896: **yes, it is a true lower bound over all admissible (r, rho)**, about 1% below the true infimum of the bare kernel and 6% below the actual old charge.
- 0.007309353791 = f9_X exact[0][20] (a charge-table value, taken as given). Ratio 1.88. The separation is for requirement h = 20 exactly and the linear Markov kernel; that is how the text scopes it.

### F12. T5 - which rows to rely on

Margins against the scale of the head components (logs/sensitivity.txt, rerun identical; S ~ 3.898, charges ~ 0.08-0.13):

| row | margin | ppm of S | % of charges | pair head (finer) | three185 head | reading |
|---|---:|---:|---:|---:|---:|---|
| (17,19) V | 0.05690 | 14597 | 73 | passes | 0.05672 | robust |
| (16,20) W | 0.05583 | 14324 | 71 | passes | 0.05565 | robust |
| (46,18) P | 0.03201 | 8211 | 34 | passes | 0.03176 | comfortable (cap 46 only) |
| (15,21) V | 0.02741 | 7033 | 26 | 0.02571 | 0.02724 | comfortable |
| (16,19) W | 0.02245 | 5759 | 20 | 0.02074 | 0.02227 | fair |
| (21,18) Q | 0.00871 | 2233 | 7.3 | 0.00691 | 0.00846 | moderate; the row to quote for K0 = 18 |
| (20,18) Q | 0.00170 | 435 | 1.35 | **-0.00010 (fails)** | 0.00145 | thin |
| graded 191 Y | 0.00015 | 38 | 0.12 | fails | **-0.00010 (fails)** | extremely thin |
| adaptive-only 192 Y | 0.00359 | ~920 | 2.9 | - | - | thin |

- Do not rely on graded 191 or on (20,18) alone. A relative error of 4e-5 in S, or 0.12% in the charge tables, kills 191; 0.04% in S or 1.35% in the charges kills (20,18). My independent head leaves about 0.00086 of unclaimed slack on Y and Q, which is 5.7 times the 191 margin and half the (20,18) margin, so both are very probably true, but as certificates they are thin and both depend on the new head and on the correctness of the recursive tables to about 1%.
- K0 = 18 itself is not thin on the head side: (21,18) Q passes with the Round 8 coarse head too (0.006598, README "Adaptive only"). It stands or falls with charge9.py: with the Round 8 tables the same profile is at -0.0808.
- Frontier statement to publish safely: cap 21 at K0 = 18; cap 16 at 19-20; cap 15 from 21. "Cap 20 at 18" and "total 191" only with the thin-row warning.

### MINOR remarks (none affects validity)

M1. (F1) The pointwise inequality is now eventual (X > ~1e15 for the worst unlisted type), not for every X as in Round 8. State the threshold next to "for every type".
M2. (F10) Relayed claim: fixed-weight start 13 is +0.065140, not +0.049436.
M3. a9_P.json, a9_V.json, a9_X.json are shipped, differ from d9 in 271 to 341 cells (some lower, some higher), and are read by no script; package9.py does not mention them and the README names only r8, d9, f9. Remove them or say what they are. A reader may take them for the "adaptive" tables.
M4. head9.py is in the README command list but its 'three' weight has the lower cut hard-wired to .180 (line 70), and it prints lines `cert X 133800918594` etc. for three@(.180,.215). Those are not certificate heads; the certificate heads come from final9.py via bands9.py (three185 = 0.134093404377, split160 = 0.134270548651). Rename the print or drop the 'cert' label. head9.py and bands9.py are otherwise duplicates (only `spec` differs).
M5. The d9 files keep 'G' = the Round 8 coarse head (X: 132250880654), so solve9.py / logs/solverA.txt ("adaptive only", graded 192) mix new charges with the old head. That is what the README column says, but the JSON does not say it; the majorant in solve9 also depends on that G through the break test `row[h] >= z`.
M6. The convexity repair is needed only for the solver's sorted-assignment optimality argument. A simpler and tighter fix is the running minimum over h' <= h (valid, F7), which also makes rows monotone; it would add 0.0001 to 0.0006 to each margin (graded 191: 0.000151 -> 0.000296). It does not restore convexity, so the Hungarian dual check would then have to carry the optimality claim alone (it does: my LSA run agrees).
M7. README: logs/cap14.txt has no producing command in the list (the number -0.002670156144 is right, F8). types9.py at Y = 4e6 has roughness cutoff 2.98 and tests bookkeeping only (the README says so); observed/limit 542076/739555 is no test of E/D.
M8. `density` (line 47) slices `v[max(0,l):r+1]`; for r+1 < 0 Python would read this as an index from the end and over-count. I found no type where it matters (all shipped densities are within +0.01% to +2% of my brackets, always above), and the error could only go upward (safe side). Clip r+1 at 0.

### Not checked (out of scope here)

charge9.py / grid9.py / audit9.py and proof9.md sections 1-4 (recursive charge, joint correction; other referee). I only checked how the tables are consumed, that d9 = min(r8, adaptive) cell by cell reproduces, and that f9 exact = d9 exact. Inherited: block losses Delta and beta, Round 5/6b lemmas, the k >= 43 tail, the Round 6b rows that give the upper end 19 for the original family, joint9.py (its 1e-28 saving is not used in any margin).

---------------------------------------------------------------------------------------------------

## Files

- /home/claude/reviews/v9head/work/runall.sh, out/*.txt, out/STATUS - reruns of every README command (all rc = 0)
- /home/claude/reviews/v9head/work/mine/indep.py - own delay-equation solver for A, B
- mine/typeschk.py, brute9.py - type enumeration against the CSVs, envelope, exhaustive integer test (F1, F4)
- mine/head9chk.py, head9chk.log, denschk.py, rows_*.pkl - S, J, K, V_*, G for pair / split160 / three185 (F2, F3)
- mine/classical.py - classical 4G (F5)
- mine/f9.py, witness9.py - first-principles reserves, majorant re-implementation, eight margins (F7)
- mine/frontier9.py, frontier_maj.log, frontier_rmin.log - frontier (F8)
- mine/graded9.py, g190maj.log, g190rmin.log, g190rmin_b.log, g191_d9.log - graded totals (F9)
- mine/wall9chk.py - walls and box sanity (F10); mine/sep.py - separation (F11)
