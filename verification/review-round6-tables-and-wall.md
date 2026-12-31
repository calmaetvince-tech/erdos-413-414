A (Jensen obstruction, K0 <= 9 impossible in the family): SOUND WITH FIXES — every step checks out and the box scripts are conservative; the family must be written out as an explicit list, and its upper end "18" is no longer supported (see F1).
B (minimum middle total 200; frontier (15,22),(16,20),(17,19),(23,18),(25,18)): WRONG as existence results (the head G in tables A–I is overstated by about 0.153, see F1); SOUND only as a finite optimisation statement about the shipped integer tables.
C (reproduction): SOUND — all 12 tables regenerate byte-identically; solve6, sensitivity6, effects6, wall6plus logs reproduce exactly (wall6.py output is not in the shipped log).
D (round5-revised §3 mass comparison, factor 1.1^{|T|}): SOUND — correct and uniform; three small wording fixes.
EXTRA (not in the brief, but decisive): FATAL error in the Chen head of round 6 (§2 formula I_3 and cert6.py line 37). Only table `old` (b = 1/3) survives as shipped.

Work directory: /home/claude/reviews/v6wall/work (regen/ = untouched copies run as shipped; mine/ = my own checks). Nothing under /home/claude/v6 or /home/claude/erdos-413-414 was modified. All scripts were run with assertions on.

---------------------------------------------------------------------------------------------------

## Findings

### F1. FATAL — all-large triples are subtracted with weight 1/2 instead of 1 (round6-proof.md §2 line 35; cert6.py line 37; build6.py line 37)

Location. round6-proof.md line 35: `I_3 = ∫_a^b P_b + (1/3) ∫_b^{1-2b} P_b`. cert6.py:37: `... //(i*(M-i-1)*(1 if i<v else 3))`.

The text itself (line 42) says: ordered density for the two remaining large exponents is 2 P_b(t); "for all-large triples divide by 3! and multiply by two because the Chen subtraction there has weight one". That gives 2 P_b * 2 / 6 = (2/3) P_b. The displayed formula and the code use 1/3.

Why 2/3 is right. G subtracts (E/2)(I_3+I_4)/D, so a term enters I_3 with coefficient 1 when it is an unordered count taken with weight 1/2 (this is how the one-small triples enter, and it matches round 5's I). Zero-small triples p1 p2 p3 (all > X^b) have no prime in [X^a, X^b], so nothing else is subtracted for them and they need weight 1 (the text says "all the zero-small triples"). Their unordered density is (1/6) * 2 P_b = (1/3) P_b; weight 1 against the outer 1/2 means coefficient 2/3.

Independent count (mine/i3check2.py, s in (Y/2, Y], Y = 4*10^7, a = .105, b = .25, all primes of s >= Y^a):
- one-small triples: 782,206; zero-small triples: 130,410; ratio 0.16672.
- predicted ratio of unordered densities (1/3 ∫_b^{1-2b} P_b) / (∫_a^b P_b) = 0.14722/0.87737 = 0.16780.
So the count densities are 1 : 1/3 as I say; the required weights are 1/2 : 1; the coefficient must be 2/3. The code charges a zero-small triple the same 1/2 as a one-small triple.

Size. ∫_b^{1-2b} P_b = 0.441662 at b = 1/4. Missing amount in G = E/(2D) * (1/3) * 0.441662 = 0.1534 at D = .48. Exact recomputation with the one-line patch (mine/cert6fix.py, same directed arithmetic), units 10^-12:

| table | shipped G | corrected G at shipped b=1/4 |
|---|---:|---:|
| A | 134699986239 | -18734463489 |
| B | 136178905032 | -17212013379 |
| C | 135227113480 | -18191820492 |
| D | 135153082261 | -18268030787 |
| E | 135596195500 | -17811874707 |
| F | 134650448525 | -18785459323 |
| G (D=.477) | 115226223880 | -39146290965 |
| H | 135335549779 | -18080192419 |
| I | 135572217183 | -17836558815 |
| B475 | 101886101365 | -53119458292 |
| B485 | 168870007204 | +17060438467 (charges are ~164.8e9: fails) |
| old (b=1/3) | 59834755671 | unchanged (no all-large range) |

Consequence. Every round-6 row that uses b = 1/4 has a negative or hopeless head: (15,22) E, (16,20) F, (17,19) E, (23,18) D, (25,18) I and "minimum total 200" (C, H) are not proved. The author's own sensitivity log confirms this: the largest tolerated increase of I_3+I_4 is 0.0175 (row F 16/20, "I increase 17518412484"), while the needed correction to I_3 is 0.1472.

What survives as shipped: table `old` (b = 1/3, D = .4889, new residues at 11, 13 and new reserve). From frontier6.txt, reproduced: caps (18,25), (19,23), (20,22), (22,21); minimum middle total 299. These still improve on round 5's (20,28), (21,27), provided the rest of round 6 §1 and §3 is accepted.

Indicative salvage (my own exploratory run, NOT a certificate, mine/gfix.py + mine/solvefix.py). With the corrected coefficient the best cut is near b = 0.29, not 1/4: corrected G at D=.48 is about 0.033–0.034 (b=.29), at D=.485 about 0.0727 (b=.29, schedule B485). Feeding these heads into the shipped charge tables gives for B485/b=.29: (16,25), (17,23), (18,21), (20,20), (22,19), minimum total 285; for C/b=.29: minimum total 243. A proper re-optimisation over (D, b, schedule) is needed; K0 = 18 and total 200 are out of reach on these tables.

effects6.txt lines `G d a b` for b = 3/10 and 1/4 are also wrong for the same reason.

### F2. OK — Claim A(i): necessary condition R_j > 2 λ_j and the budget chain

- Loss criterion e^λ λ^R / R! < 1. If R <= 2λ then loss >= e^{R/2}(R/2)^R/R! >= (sqrt(e) R/(R+1))^R, using R! <= ((R+1)/2)^R (AM–GM). sqrt(e) R/(R+1) > 1 iff R > 1.54, so for even R >= 2 the loss exceeds 1. R = 0 gives e^λ > 1. Correct. (R = 1 would escape, but the upper Bonferroni truncation needs even order; say so.)
- R_j d_j > 2 m_j d_j log(d_j/d_{j+1}) >= 2 m_j (d_j - d_{j+1}) by log x >= 1 - 1/x. Correct.
- Σ_j m_j (d_j - d_{j+1}) = Σ over excluded units of the total exponent length on which that unit is excluded = Σ_slots θ_slot (+ head unit), because a slot with cutoff θ is excluded on every block below θ down to exponent 0. Dropping the head and all slots except those carrying shifts 9..25 only weakens it. Indices are right: wall6plus sums k = start..25, wall6 sums k = start..24.
- Sanity test against real schedules (mine/acheck.py): for all 12 shipped schedules 2 Σ_{k=3..42} θ_k is between 0.0017 and 0.0074 while 1/2 - D is 0.011–0.025. No real schedule contradicts the chain; real schedules use only 15–35% of what the necessary condition allows, so the wall is a loose relaxation.
- The limit statement is fine: finer or X-dependent blocks only cost more (each block needs R >= 2).

### F3. OK — Claim A(ii): Jensen lower bound D·Q_k >= min_{0<=r<h/2} log(v/y)^r/(h)_r

- E >= 1, A >= 1, 1/(D-t) >= 1/D for 0 <= t < ρ < D: all used in the lowering direction.
- Restricting the non-negative integrand to [y,v]^r with y >= θ is legitimate for a lower bound.
- On [y,v] with probability measure dx/(x log(v/y)) the mean is (v-y)/log(v/y) <= 1/h, so E[t] <= r/h; t -> (ρ-t)_+ is convex, so E[(ρ-t)_+] >= ρ - r/h > 0. The prefactor 1/(ρ - r/h) cancels. Valid also when v > ρ.
- Range of r: the certificate needs r < ρh with ρ < D < 1/2, so r < h/2; the code uses r = 0..floor((h-1)/2), which is exactly r < h/2, plus r = 0 (value 1) which only weakens.
- Smaller reserves h' < h: fewer admissible r, (h')_r <= (h)_r, mean bound 1/h <= 1/h'. Correct.
- h <= k+1-[2|k]-[3|k] is forced (n ≡ 0 mod 4 and mod 3 are necessary for p and (p-1)/2).
- The crude bound dominates the exact integral, so it is covered.
- Numerical test (mine/acheck.py): over every cell of `exact`, `fixed`, `crude` in all 12 tables, D·Q / P_h(θ) >= 1.29. The inequality is never violated.

### F4. OK — Claim A(iii): wall6.py / wall6plus.py

Units: N = 500 is the mesh for exponents (step 0.002). `d` = upper end of the D-box in units 1/500, box [(d-5)/500, d/500], d = 130..250 step 5, so D covers [0.25, 0.50] (all of b < D < 1/2 with b >= 1/4). `i` = lower end of the a-box [i/500,(i+1)/500], i = 16..floor(d/2), covering 0.032 <= a <= D/2. Loop variable `b` is both the lower end of the b-box [b/500,(b+1)/500] (b = 125..d-1 used for the max) and the running cell index of the J integral. P = 4000 is the mesh of the delay equations (arrays to u = 16; largest index used 62500 < 64000). T = 10^14 fixed point. wall6: θ in units 1/1000; wall6plus: θ in units 1/20000 (cells up to 700 = 0.035), prices j/10.

- a > 0.032: G <= (1 - log(b/a)/2)/(2 e^γ a) because f <= 1 and A(max(1,(D-t)/a))/(D-t) >= 1/(2e^γ a) in both regimes. So log(b/a) < 2, a > b e^{-2} >= 0.0338. The assert loglo(125,16) > 2 covers the cut at 0.032. Correct.
- Head: U,V are upward enclosures of A,B, L,W downward; B(D/a) <= V[ceil(P d/i)]. J cells t = i+1..b-1 lie inside [a,b] for every point of the box; the cell bound d/((t+1)(d-t)) is a true lower bound of ∫ D/(t'(D-t')) dt' (D/(D-t') decreases in D). Omitting partial boundary cells only drops non-negative mass from a subtracted term, so it cannot lose a maximum. I_3 cells use the smallest log (b+1, t+1), the largest denominator, positive part, weight 1 only for cells entirely below b. For b > 1/3 the sum is still a lower bound. The I_3 rule for b > 1/3 in the text is mathematically right (no zero-small triple, no quadruple).
- With F1 the true coefficient on t >= b is 2/3; the script's 1/3 is still a valid lower bound, so the obstruction is unaffected. Patched rigorous run (mine/wall6plus_fix.py): start 9 gives -0.0894, start 10 +0.0364 (still inconclusive).
- Charges: loglo is a lower log (truncated atanh series, all floors); the binary-search predicate (c-y) h <= loglo(c,y) guarantees the mean condition whatever the search path; z^r//(T^(r-1) perm(h,r)) floors. Dual trick: Σ P(θ_k) >= Σ_k min_cells [P(cell top) + λ·cell bottom] - λ(1/2 - D_low)/2; both price terms are exact integers here (i·j·5·10^8 and j(255-d)·10^10), so no rounding issue. Cells cover θ in (0, 0.035]; boxes with d <= 215 are skipped because their head bound is negative (verified in the log).
- Independent float recomputation (mine/wallfloat.py, finer grids, exact v): head sup per D-box is 0.1115 on [.48,.49] and 0.1428 on [.49,.50] versus the script's 0.1691 and 0.1989; total bound for start 9 is about -0.26 versus the script's -0.0545. The script is conservative in the right direction everywhere I looked. (Non-rigorous: my float run suggests starts 10 and 11 are also excluded, about -0.13 and -0.03.)

Conclusion for A: "K0 <= 9 impossible" is justified for all continuous parameters of the family, not only scanned ones.

### F5. NEEDS FIX — the family in §5 is not yet stated as a theorem

It is defined by reference ("the charges of §3 … including the crude relaxations", "free choices of …"). To be a theorem, list explicitly: (a) blocks with exponents d_j, unit counts m_j, even orders R_j, pass condition e^{λ_j} λ_j^{R_j}/R_j! summed < 1 and Σ R_j d_j <= 1/2 - D; (b) head G(D,a,b) with the corrected I_3 and the b > 1/3 rule; (c) charge Q(h,θ;r,ρ) with 1 <= r < ρh, ρ < D, h <= k+1-s_k; (d) pass means G - ΣQ > 0. Also state that only E >= 1 is used.

### F6. NEEDS FIX — "optimum lies between 10 and 18" (round6-proof.md line 104)

The upper end 18 comes from tables D and I, which fall with F1. With shipped valid data the upper end is 21 (table `old`); my indicative corrected run gives 19. The lower end 10 stands.

### F7. MINOR — wall6-results.txt contains only wall6plus.py output

The text cites wall6.py ("excludes start 8"). My run of wall6.py: start 8 = -230885677178 (i.e. -0.0023), start 9 = +0.0816. Correct, but the log is not shipped.

### F8. OK — Claim B, solve6.py logic (as a statement about the tables)

- `base(r)`: h = k+1 - [2|k] - [3|k] - Σ_{p=5,7,11,13}[k ≡ r_p mod p] - Σ_{p=17..41}[p|k]. This is exactly k+1-s_k of round6-proof §1 for k <= 42: n ≡ 0 mod every prime <= w except the four varied ones, so a prime 17..41 divides n-k iff it divides k. I recomputed it from the definition (primes up to 47) and got identical margins.
- Residues [0, 3..p-1]: 3·5·9·11 = 1485. Correct (1 would kill p, 2 would put p into s).
- `check`: rows non-increasing and convex from the first feasible column; first feasible column non-decreasing in the slot; consecutive-row differences ordered on t >= low_i. These are what the sorting exchange needs (chain over consecutive rows is valid because low is non-decreasing), and convexity is what the heap greedy needs. The lower-bound direction of the greedy needs no sortedness; the assertion H == sorted(H) gives attainability.
- `match` is a standard potentials Hungarian with dual feasibility and primal = dual asserted in integers.
- `col` at 46: harmless (witnessing fewer primes is valid; starting values are <= 43).
- "Fails" for caps 0–14 is a statement about these 12 tables only. The text says so.

### F9. OK — Claim B, independent verification on the shipped tables (mine/bcheck.py, totcheck.py, totexact.py)

True min-cost matching (no Monge or sortedness assumption), all 12 tables × 1485 residues:
- Witness margins (10^-12): E 15/22 15843748481; F 16/20 18266612951; E 17/19 17431165067; D 23/18 1948610895; I 25/18 8579198433; C total 200 2084687381. All equal the shipped values.
- Preceding endpoints all fail: cap 14, all shifts relaxed: best -0.0404 (B); (15,21): -0.0124 (F); (16,19): -0.0319 (E); (22,18): -0.0033 (D); (46,17): -0.0811 (B475).
- Total <= 199: excluded for every table and every residue vector by a Lagrangian bound with priced tolerance (17,820 cases); the tightest cases re-checked with the exact-integer Hungarian.

So "minimum 200" and the frontier are correct descriptions of the shipped tables. They are not theorems because of F1.

### F10. OK — Claim C, reproduction

- cert6.py for old, A, B, C, D, E, F, G, H, I, B475, B485: all 12 JSON files byte-identical to the shipped ones (about one minute each; old/A/B also match although they were shipped from build6.py).
- solve6.py: 228 lines, identical as a sorted set to frontier6.txt. sensitivity6.py: identical. effects6.py: identical. wall6plus.py: identical to wall6-results.txt. round5_revised.py runs and reproduces the round-5 table.

### F11. OK — Claim D, round5-revised §3 large-shift convention

- Assignment weight relative to the empty assignment is exactly ∏ 1/(ℓ-H). Case split of a forced prime in (w,z] (label 2: empty; label j >= 3: must be assigned to j; no label: unassigned, costs g(ℓ)) is complete because ℓ > w > H makes labels distinct mod ℓ.
- Mass comparison: extending a reduced assignment by |T| ordered insertions gives mass >= Z'(L - o(L))^{|T|}; each full assignment arises at most ∏ (a_j)_{t_j} <= floor(L)^{|T|} times with its own weight; so Z'/Z <= (floor(L)/(L-o(L)))^{|T|} <= 1.1^{|T|}.
- Uniformity: Σ_{w<ℓ<=z} g(ℓ) = L - O(log L); unavailable primes number at most Σ a_j + |T| <= 2HL, each of weight <= 1/(w-H), total O(L^{1/2}). The o(L) does not depend on k, d_0 or |T|.
- MINOR wording: say explicitly (1) Z >= mass of assignments avoiding T; (2) |T| <= Σ a_j, otherwise the term is zero; (3) o(L) = O(L^2/w + log L).
- The finite and infinite tails that use it (μ_k <= 1.2L, h >= 5L-1, r = floor(h/3)) follow; round 6's constant 11(.48)^{floor(h/3)} is consistent (3/(1-1/(3·.47)) = 10.3).

---------------------------------------------------------------------------------------------------

## Files

- /home/claude/reviews/v6wall/work/mine/i3check2.py — direct count behind F1
- /home/claude/reviews/v6wall/work/mine/cert6fix.py, gfix.py, solvefix.py — corrected head and indicative frontier
- /home/claude/reviews/v6wall/work/mine/acheck.py, wallfloat.py, wall6plus_fix.py — claim A checks
- /home/claude/reviews/v6wall/work/mine/bcheck.py, totcheck.py, totexact.py — claim B checks
- /home/claude/reviews/v6wall/work/regen/ — regenerated tables and logs
