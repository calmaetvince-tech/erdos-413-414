# Audit of the v2 certificate scripts (Erdős #413 reply) — code vs. text

Scope: `/home/claude/v2/{frontier,lower,allocation,signed,dual}.py` against `/home/claude/v2/reply.txt`.
All work done on copies in `/home/claude/reviews/v2code/` with `python3 -I` (Python 3.13.18; Codex reports 3.14.4).
Bottom line: **I found no numerical claim that the code fails to support.** All discrepancies are about wording, missing
small asserts, and fidelity of one formula (zero numerical effect). The analytic arguments around the numbers were not audited.

## 1. Claim table

| claim (reply.txt) | script | my independent value | verdict |
|---|---|---|---|
| 5 scripts run, exit 0 | all | exit 0 for all five (signed 5s, lower 11s, allocation 19s, dual 21s, frontier 26s) | OK |
| outputs = `out_*.txt` | all | byte-identical | OK |
| outputs = Codex's reported outputs | frontier, allocation | identical after stripping CRLF; alloc file is only the first 33 lines, which match | OK |
| `--rebuild` cross-check (text: "not separately executed") | allocation | I ran it: passes (A == frontier.Q). Plain `python3 -I allocation.py --rebuild` fails with ModuleNotFoundError (isolated mode drops the script dir); needs the dir on sys.path | OK, note |
| table A (12 blocks x H=2..31) | frontier | own float64 re-derivation (own Poisson recursion + convolutions): agrees to <=3e-7 relative on large entries, script value always >= mine | REPRODUCED (float) |
| reviewer profiles 0.756942047932 / 0.880468403995 / 0.936843539123 | frontier | same 12 digits from table A with my own tail code | OK |
| original frontier: min total 43 (C=4), 37 (C>=5), monotone 37; K0 = 13, 11, 10, 10, ... | frontier | own DP: identical | OK |
| tail lower bounds 1.414746720967, 1.041376845014, 0.744144654929, 0.446912464844 | frontier (LB table) | float: 1.414746862, 1.041376949, 0.744144729, 0.446912510 (script slightly lower = correct direction) | REPRODUCED (float) |
| L(t) achievable: .978244 .966397 .908262 .842308 .784298 .712876 .616779 .476077 | lower | exact rational evaluation of each printed vector with my own log q enclosure: .978244893 .966397657 .908262487 .842308731 .784298300 .712876182 .616779483 .476077277; budgets all strictly below 36(1-t) | OK |
| L(t) upper bounds .978294 ... .489121, zero for t>=0.2 | lower | own dense-array DP (no pruning, no early break): 978293.9, 966667.4, 909495.4, 843017.5, 787925.4, 713743.7, 617649.0, 489120.6, then 0. Float Lagrangian bound at t=0.2: min loss >= 1.088 > 1 | OK |
| total-36 profile 554434322211: first-22 cost 0.974559183776, total < 0.998893672 | allocation | 974559183776; total 998893671012 | OK |
| min sum 36 unrestricted / 37 monotone with new allowance; 43/43 at cap 4 | allocation | own DP reproduces all 32 `sum` lines | OK |
| Table 4.2 (reallocated K0 and costs, caps 4..12) | allocation | exact transport DP + scipy: every `permute` line reproduced to the last digit | OK |
| Theorem R: tol 10 for k<=5, cost 0.932527032 | allocation | 932527031453 | OK |
| Theorem R': tol 12 for k<=4, residues (0,1,3,2), cost 0.978023847734 | allocation | 978023847734 (first-22 952424342108, tail sum 1959499332) | OK |
| Table 5.3 (K0 with residues) | allocation | own search over all 210 classes, K=1..14: same K0 in every row | OK |
| Jensen: Q>=0.502445, Q5+Q6>=1.00489; h=4,x=3.47 and h=6,x=2.90 sum >1 | allocation | 100489/200000; 1.00489; 0.8675+0.196467=1.063967; e^x bounds hold | OK |
| h=5 base charge 0.551670401372 | signed | script recomputation is the same formula as the table entry A[0][3] at (r=2, i=2562); my float: 0.551670241 | OK (exact value by script, float by me) |
| saving 0.000518498640, new charge 0.551151902732 | signed | 0.000518498646644 (true log 2.1) -> floor matches; 0.551151902725 | OK |
| Section 6 pointwise cases | signed | asserts match text; 3e5 random configurations: min margin 0 (tight case five factors of 0.2) | OK |
| Section 2.3: 8(k+1)^(-9/2), sum < 0.57, zero tolerance from 67, additive <= 29 | signed | sum = 0.43766 (bound .561224); 16 log 16 - 15 = 29.361; 16 log 68 = 67.512; 16 log 67 = 67.275; last k with floor(16 log(k+1)) > k is 66; max excess 29 | OK |
| dual bounds, 14 intervals, min 1.125691069465 > 1.1256 | dual | own float re-implementation agrees with all 14 values to 1.5e-11 | OK |

## 2. Per-task findings

**Task 1.** Assert statements (AST count): frontier 23 (cert_graded has 22), lower 6, allocation 8, signed 23, dual 4.
All checks are bare `assert`; under `python3 -O` they vanish and every script would still print its numbers.

**Task 2 (frontier.py).** `diff` against `cert_graded.py`: one changed line (`range(2,29)` -> `range(2,32)` for H in the upper table)
plus 28 appended lines (`solve` with `relax`, `check`, the per-cap loop, `tail LB`, `first costs`, JSON dump). Nothing else changed.
The embedded A equals frontier's Q (rebuild path run; also equal to the JSON line of my frontier run).
Treating H>31 as cost 0 is a valid relaxation for a minimum claim (costs are >= 0, so the relaxed minimum is <= the true one), and
the witness is asserted to use only H<=31. In fact H>31 never occurs in any printed witness. For "any C>=11" the K0=10 / 37 entries
are a relaxed lower bound (cap=43 run) matched by the cap<=10 witnesses; that is sound.

**Task 3 (allocation.py).**
(a) `match`: 0 mismatches against brute force (400 cases, n<=7) and scipy (300 cases, n<=30). Its asserts (permutation, u_i+v_j<=a_ij
for all i,j, cost = sum u + sum v) certify optimality by weak duality whatever the algorithm did.
(b) All 27 `original/permute/residues` lines reproduced with my own cost matrix and an exact transport DP.
(c) `tail` and `total` match the text formula, rounded upward. One fidelity gap: `tail` uses H = k+1-s(k) without the cap
min(., 100+ceil(sqrt k)) that frontier's `h` applies (relevant for k >= ~113). Effect: exactly 0 for all 210 residue classes.
(d) Headlines reproduced (table above).
(e) The printed list is slot -> shift (entry i = shift placed in exponent slot i), consistent with the text's pi(i). Read the other
way round, the Theorem R' list costs 4.26 (fails). The text calls it only "exponent assignment".
(f) `cost>=978244000000` is exactly "first-22 cost + 0.021756 >= 1", so it can only skip failing cases. `max(H)>31` never fires:
over cap 4..12, K 5..14 and all 210 classes H ranges 2..25.
(g) H<2 never occurs in the script's search space (min H = 2), so the 10*U sentinel is never used. It would matter only for K<5,
which the script does not search; the text covers K0=4 by the Jensen argument instead.
(h) `jensen(h,x)` proves e^x < 1+36x/h by a rational Taylor bound and returns min_{0<=r<h} x^r/(h)_r. The two asserts are
2*J(5,3.17)>1 (text 4.3 and the odd case of 5.4) and J(4,3.47)+J(6,2.90)>1 (even case of 5.4). Matches the text.

**Task 4 (lower.py).** State = (budget used, loss) per block, Pareto-pruned. Feasible pass: costs and losses rounded up, log q upper
bound, tail for blocks >= 24 (default orders; budget bound 0.022593, loss bound 1.3e-17; my direct values 0.022505 and 2.6e-21).
Optimistic pass: rounded down, log q lower bound, no tail. The `break` is valid (choices ordered by increasing cost), pruning is
valid (later feasibility depends only on the two coordinates), stopping at the first order with loss*U<1 is valid (it has rounded
loss 0 and the smallest cost among larger orders), dropping orders with loss >= 1 is valid. The final test is strict (`w < limit`)
in both passes, which is the right direction for each.
Note: the optimized vectors use almost the whole budget, e.g. t=0: 35.99985 of 36 (the original certificate used 35.513).

**Task 5 (signed.py).** Base charge and section-6 asserts match the text; log 2.1 is bounded below. The 13 comparison asserts cover:
q^5<g^17; 119/125<1; 203/200>1; log 2>2/3 (so h_k >= 14.5 log(k+1)); (29/6)log(8/3)>9/2; the integral bound <0.57 (uses sqrt2>=7/5);
0.57/0.77+0.0244<1; the three statements about 16 log; mu_0<=2.037; 0.445<3.21 log g. Together with steps I checked numerically
(mu_k <= h_k/4 for all blocks b<140; Q_k <= 8(k+1)^(-9/2) for k<=20000) they support the four numerical claims of 2.3.

**Task 6 (dual.py).** It computes, per phase interval [lo,hi]:
sum_k j_{h_k}(hi/(36 q^10)) - 9/5 + sum_{b=-5..9} min_{0<=m<=14} [ price(m, lo/(36 q^b)) - (sum of the m largest gains at block b) ].
`lower(E)` is a lower bound for J_h(E): lower reciprocal masses, floor at every convolution step, upper endpoints for the sum,
all r<h, breakpoint minimisation (valid: the bound is piecewise linear in rho). `sum(p)*sum(a) < 2**192` is sufficient for no carry.
`price` is a lower bound for min over even R: loglo is the right direction, and 102*e*9/5 bounds every R>=102 from below.
`hi` for charges and `lo` for prices are the right endpoints. `assert max(a[-5].values())==0` ensures no shift can gain anything
above block -5, so truncating the telescoping there loses nothing. As far as the code goes, each printed number is a valid lower
bound for the expression in 7.3.

## 3. Discrepancies and suggested corrections

1. **Text, line 28**: "--rebuild cross-check was not separately executed". It has now been run and passes; update the sentence.
2. **allocation.py `tail`**: add `H=min(H,100+isqrt(k-1)+1)` so it implements the text's h_k. No number changes.
3. **Text 5.2**: label the list as "slot i -> shift pi(i)"; the opposite reading fails.
4. **signed.py**: the case "Z=3 and fewer than five factors" (3(rho-2B)/den >= alpha, value 0.5727) is not asserted; add it.
   `assert 5*(1-1/q)/(1-g/q)<7` has no stated use in the text; explain or remove.
5. **Text 2.3**: "max of 16 log(k+1)-k at k=15" is the real maximum; the integer excess 29 is attained for k=12..18. Harmless.
6. **Text 3.1/3.4**: state the budget actually used (35.99985/36 at t=0). The proof needs only a fixed slack, but it is 4e-6 in the
   exponent rather than the original 1.35e-2.
7. **Text 5.2**: the printed residue class is the first one found, not the best. (0,1,4,3) gives 0.917700668897 for the same
   theorem (exact DP), a much wider margin than 0.978.
8. **All scripts**: add a guard against `-O` (e.g. `if not __debug__: raise SystemExit`), and add the script directory to
   sys.path in the rebuild branch.
9. **Text 4.3**: 0.502445 is exact (100489/200000) but the code asserts only 2J>1; fine, could assert the value.

## 4. Executive summary and final audit: status of each number

| item | status |
|---|---|
| 43 -> 37 (original certificate) | REPRODUCED BY ME (given table A; table itself reproduced in float) |
| 36 (optimized lower sieve) | REPRODUCED BY ME |
| earliest exact shift 13 -> 10 (original schedule) | REPRODUCED BY ME (upper side exact from table; LB side in float) |
| 6 (reallocated) | REPRODUCED BY ME |
| 5 (reallocated + residues) | REPRODUCED BY ME |
| positive lower factor through t=0.175 | REPRODUCED BY ME |
| 0.551670402 -> 0.551151903 | saving REPRODUCED BY ME; base charge exact value BY SCRIPT ONLY (my float agrees to 3e-7) |
| cost > 1.1256 | REPRODUCED BY ME (float re-implementation, agreement 1.5e-11) |
| three reviewer profiles pass | REPRODUCED BY ME |
| zero lower factor at t>=0.20 | REPRODUCED BY ME (dense DP; float Lagrangian at t=0.2) |
| constant-16 comparison (numerical parts) | REPRODUCED BY ME |
| "Section 3 applies to every bounded profile", Lau statements, validity of permuting slots, changed residues, signed-moment transfer, corrected Jensen inequality, modelling behind the dual | NOT CHECKED (analytic, outside the code) |

## 5. How I computed things

- `check_alloc.py`: table parsed from the script text; own block/omega/residue code; exact DP over block capacities for the
  assignment; scipy `linear_sum_assignment` for the 210-class sweep; own DP for the `sum` lines; `match` extracted by AST and fuzzed.
- `check_lower.py`, `check_lower_lagr.py`: exact Fractions for the printed vectors with a log q enclosure from mpmath;
  dense numpy DP on the same cost grid; float Lagrangian bound.
- `check_signed.py`, `check_lb.py`: own float64 compound-Poisson recursion and convolutions for the upper table and the LB sums;
  mpmath for the logarithms; random test of the pointwise majorant.
- `check_dual.py`: own numpy version of `lower`, `price`, `dual`.
- `check_extra.py`, `run_rebuild.py`: alternative witnesses, permutation direction, rebuild path.
- Outputs: `res_*.txt`, `my_*.txt` in the same folder.

Limits: my table and dual reproductions are float64 with the same formulas as the scripts (independent code, not interval
arithmetic), so they confirm the numbers to about 1e-7 and 1e-11 respectively, not the last integer digit. The exact Poisson CDF
integers were not independently reproduced. No analytic argument was verified.
