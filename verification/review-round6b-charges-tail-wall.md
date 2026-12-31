VERDICT: SOUND AS CERTIFIED for round6-proof.md sections 3, 4, 5 and all shipped scripts/tables; no FATAL and no NEEDS-FIX-for-validity finding. Everything below is conditional on the head G of section 2 (checked by the other referee; my float cross-check of the formula as written agrees, F12).
PROVED-as-certified (margins reproduced exactly with my own true min-cost assignment): (16,22) W, (17,21) W, (18,20) X, (20,19) V, (21,19) V, (22+,19) V.
CERTIFIED BUT THIN (pass in exact arithmetic, but die if G is overstated by the margin): (19,19) V margin 0.00093526 (1.0% of charges); graded total 222 on Y margin 0.00046195 (0.53%). (16,22) at 0.0057 is moderately thin. K0 = 19 itself does not depend on the thin row: (20,19) has 0.0131.
FAIL: none. New tail treatment (mul 3.3, s formula, r = floor(2h/5), k >= 2500 allowance) is a valid upper bound for every schedule and all 1485 residue vectors. Frontier, "caps 0..15 fail", "K0 = 18 fails in every table", "minimum total 222 in these tables", and "10 <= K0_opt <= 19" all confirmed.
Reproduction: 12/12 JSON tables byte-identical; all 7 logs identical; solve6.py differs from v6 only in the tested cap list (line 96).

Work directory: /home/claude/reviews/v6bwall/work (regen/ = untouched copies of the scripts run as shipped; mine/ = my own code). Nothing under /home/claude/v6b, /home/claude/v6 or /home/claude/erdos-413-414 was modified. All runs with assertions on.

---------------------------------------------------------------------------------------------------

## Findings

### F1. OK — tail (a): multiplier mul = 3.3 (cert6.py lines 77-78, 90)

Derivation from round5-revised section 5. For r < rho*h, with h distinct witnessing primes above the cutoff and exponents summing to at most 1:
sum over r-subsets of (rho - t)_+ >= C(h,r)(rho - r/h). Forced mass for d0 = X^t is (E+o(1)) A(max(1,(D-t)/a))/(D-t) times prod 1/(l-1-H). Using (rho-t)/(D-t) <= 1, A nondecreasing, dropping distinctness (r! cancels against the binomial):

    charge <= [E A(D/a)/rho] * mu^r / ((h)_r (1 - r/(rho h))),  mu = sum_{y_j < l <= X^rho} 1/(l-1-H) -> log(rho Y q^j).

So any constant strictly above E*A(D/a)/rho is valid; line 78 asserts exactly that. My own values (independent delay-equation solver): V 3.0292, W 3.0294, X 3.0293, Y 3.0229, Z 3.0351, P 3.0862 (all < 3.3); old 2.7353 < 3. The strict slack absorbs the o(1). `mu(j)` (lines 79-81) is an upper log plus one unit of 10^-16: correct direction. Line 78 also asserts D - rho > 1/Y (needed so the sieve range is non-empty at t = rho): holds (0.015 to 0.017 against 1/Y < 0.0004).

### F2. OK — tail (b): forced count s for 43 <= k < 2500 (cert6.py lines 84-87)

True count: s_k = [2|k] + [3|k] + sum_{l=5,7,11,13} [k = r_l mod l] + #{primes l >= 17, l | k} (n = 0 mod 4 and mod 3, r_l at the four varied primes, 0 at every other prime <= w).
Code: s = 6 + floor(log_17 k); for V..Z minus [2 does not divide k] minus [3 does not divide k].
Brute force (mine/sbrute.py), every k in [43, 2500) x all 1485 residue vectors: violations of "code s >= true s": 0. The V..Z bound is attained (tight) for 75 values of k, so it cannot be lowered further without residue information. Minimum h in this range is 39; r = floor(2h/5) >= 15 and r < 0.47 h for every k (asserted in my script; 2/5 < 47/100 gives it in general), likewise floor(h/3).
Using a reserve smaller than the true h_k is legitimate (a violation supplies at least h_k >= h_code primes; pick h_code of them). No monotonicity in h is needed.

### F3. OK — tail (b): slot(k) beyond the prefix and consistency with `schedule` (cert6.py lines 59-67 against 30, 48-55)

Line 63 uses the explicit prefix for k-1 <= ns[-1]; line 65 continues with floor(n g^j), n = ns[-1]/g^(len-1), g = 7/5, i.e. m_j = floor(ns[-1] * 1.4^(j-len+1)). The same n, g enter the modulus budget (line 49, tail 4 n (g/q)^t/(1-g/q), floor and cap dropped = upper bound) and the loss tail (line 48 asserts the first tail count >= 45; line 55). Capping m_j at H-1 does not change the first index with m_j >= k-1 for k <= H. For `old` the convention "m_b >= k" of round 5 is kept (line 65, the `-(name=='old')` term).
Independent re-implementation of m_j and the cutoff index (mine/tailcheck.py, mpmath 40 digits, true mu = log(rho Y q^j)):

| schedule | my sum 43..2499 | + allowance | JSON tail |
|---|---:|---:|---:|
| V | 5.280829e-4 | 6.102587e-4 | 6.102604e-4 |
| W | 5.383664e-4 | 6.205422e-4 | 6.205440e-4 |
| X | 5.678287e-4 | 6.500045e-4 | 6.500064e-4 |
| Y | 1.776977e-4 | 2.598735e-4 | 2.598754e-4 |
| Z | 2.084233e-4 | 2.905991e-4 | 2.906009e-4 |
| old | 2.366809e-4 | 3.188567e-4 | 3.188586e-4 |
| P | 4.009922e-3 | 4.092098e-3 | 4.092099e-3 |
(Q, R, S, T, U likewise.) The JSON value exceeds mine by about 2e-9 in every case = the 2457 upward roundings. Correct direction.

### F4. OK — tail (c): k >= 2500 (cert6.py lines 91-101)

Chain: (1) h = 40 + floor(sqrt k) because k+1-s_k is far larger. (2) cutoff index j < 1 + log(k/n0)/log g <= 1 + 3 log(k/n0); line 92 asserts g^3 > e via a partial sum plus remainder. Line 98 asserts the prefix ends below 2400, so every k >= 2500 is in the geometric regime. (3) mu <= mu(1) + 3 log q * log(k/n0); at k = 2500 line 98 asserts this < 0.36*89 <= 0.36 h; derivative 3 log q / k < 0.18/sqrt k for k >= 2500 because 3 log q <= 3 log 2.6 = 2.867 < 9 (line 95 asserts q <= 13/5). (4) r = floor(h/3): (h)_r >= (2h/3)^r, so mu^r/(h)_r <= 0.54^r; 1 - r/(rho h) >= 1 - 1/(3 rho); line 100 asserts mul/(1 - 1/(3 rho)) < 12 (11.35 new, 9.82 old). (5) Grouping floor(sqrt k) = 50+3i, 51+3i, 52+3i: 309 + 18 i shifts with r = 30 + i, total <= 12 x^30 sum (309+18i) x^i = 36 x^30 (103/(1-x) + 6x/(1-x)^2); the code uses 105. Valid, = 8.2176e-5.
Direct evaluation (mine/tailcheck.py, actual slots, k = 2500 .. 10^6):

| schedule | true sum k>=2500 | max mu/h (at k) |
|---|---:|---:|
| V / W / X | 4.4e-13 / 4.6e-13 / 4.9e-13 | 0.248 / 0.248 / 0.249 (2500) |
| Y / Z | 5.7e-13 / 6.9e-13 | 0.250 / 0.252 (2500) |
| old | 3.2e-15 | 0.211 |
| P / Q / R | 2.9e-11 / 1.1e-11 / 1.8e-12 | 0.285 / 0.277 (k=2553) / 0.260 |
| S / T / U | 5.0e-13 / 1.8e-12 / 1.6e-12 | 0.249 / 0.258 (k=2836) / 0.260 |

Every per-shift term is below 12*0.54^r (asserted). The allowance 8.2e-5 is conservative by seven orders of magnitude. Beyond 10^6 the terms are below 12*0.54^346 and mu/h keeps falling. k > H (h = floor(k/2), mu <= 1.2L) is o(1) as in round 5.

### F5. OK — claimed margins, recomputed independently (mine/indep.py, mine/witness.py)

Own code: s_k from first principles (all primes <= 59 with the residue vector), h = min(46, k+1+c_k-s_k), true 40x40 min-cost assignment (scipy LSA on exact integers < 2^53, objective re-summed in Python ints), no Monge/sortedness assumption. Units 10^-12.

| row | my margin | claimed |
|---|---:|---:|
| (16,22) W (0,0,10,0) | 5702943405 | 0.00570294 |
| (17,21) W (0,6,9,0) | 28299312560 | 0.02829931 |
| (18,20) X (4,5,8,12) | 25959311036 | 0.02595931 |
| (19,19) V (3,4,7,0) | 935268262 | 0.00093526 |
| (20,19) V (3,4,7,0) | 13110667610 | 0.01311066 |
| (21,19) V (3,4,7,5) | 21768471896 | 0.02176847 |
| (22,19) V (3,4,7,5) | 25951865110 | 0.02595186 |
| graded 222, Y (0,6,10,0), stated profile | 461956901 | 0.00046195 |

All exact. The true optimum never beats the author's sorted assignment.

### F6. OK — frontier over 12 tables x 1485 residues (mine/indep1.log, indep2.log, indepV.log)

Every row of every table is non-increasing in h over the whole range 0..46 (asserted), so the minimum cost is monotone in C and K.
- Cap 15 with K = 43 (all 40 shifts tolerant): best margin negative in all 12 tables; least negative P -0.0187, then Q -0.0290, T -0.0294, V -0.0329. Hence caps 0..15 fail.
- Cap 16: smallest K is 22 (V, W, X); K = 21 fails everywhere (W -0.0200, V -0.0209, X -0.0214; the other tables already fail at a larger K). Cap 17: 21 (V, W, X, Q, R, S, T); K = 20 fails everywhere (closest X -0.0027, W -0.0045, V -0.0054). Cap 18: 20; K = 19 fails everywhere (closest X -0.0248). Cap 19: 19 (V 0.00094, W 0.00055); cap 20, 21, 22, 50: 19.
- K0 = 18 with shifts 3..17 completely free (rectangular assignment of 25 shifts to 40 slots, zero cost for the rest): fails in all 12 tables; least negative P -0.0766, Q -0.0953, T -0.0959, V -0.1041. My numbers equal the `free18` lines of logs/sensitivity6.txt digit for digit, so the author's shortcut (sorted greedy on the first 25 rows, sensitivity6.py line 26) does give the true minimum.
- Table old: caps 16, 17 fail; (18,25), (19,23), (20,22), (22,21) as before.

### F7. OK — "minimum total 222" (mine/graded.py)

Lagrangian bound with the true assignment inside: for lambda >= 0, phi(lambda) = min over assignments and profiles of [cost + lambda * total] - 221 lambda is a lower bound for the cost of any profile of total <= 221; exact integers, bisection on lambda. Result: for all 12 tables and all 1485 residue vectors (17,820 cases) the bound is >= available budget, so total <= 221 is impossible. At 222 the bound leaves exactly six vectors open on Y, the best being (0,6,10,0) with slack 461956901 = the claimed margin (no duality gap there); Z has none at 222 (its minimum is 223, as logged). I could not beat 222. The statement is about these tables only (reserve cap 46, first 40 shifts, r <= 15, grid 1/4000), as the text says.

### F8. OK — convolution tables `exact` (mine/conv.py, mine/conv.log)

Independent method: floating point, grid 1/40000 (ten times finer), exact bin masses of dx/x clipped at theta, FFT convolution, weight (rho-t) A(max(1,(D-t)/a))/(D-t) evaluated at the left end (upper), middle, and right end (lower) of the possible sum; A from my own solver of the delay equations (adaptive quadrature; F(4) = 1.021642, F(5) = 1.001740). Minimum over r = 1..15 (2r < h, r < rho h) and the listed rho. 34 cells checked, including 11 cells used by the (19,19) V witness, 6 by (18,20) X, 8 by graded Y:

| cell | table | my lower | my upper | table/mid - 1 |
|---|---:|---:|---:|---:|
| V j0 h19 | 0.029579543 | 0.029483245 | 0.029501141 | +0.30% |
| V j0 h21 | 0.006082479 | 0.006058229 | 0.006062736 | +0.36% |
| V j3 h27 | 0.000656723 | 0.000653222 | 0.000653887 | +0.48% |
| V j8 h41 | 0.000001671 | 0.000001662 | 0.000001664 | +0.48% |
| X j0 h20 | 0.014489372 | 0.014441023 | 0.014449911 | +0.30% |
| X j10 h41 | 0.000008914 | 0.000008872 | 0.000008883 | +0.40% |
| Y j0 h23 | 0.003959979 | 0.003941990 | 0.003945216 | +0.42% |
| Y j6 h41 | 0.000002090 | 0.000002079 | 0.000002081 | +0.47% |
| old j0 h25 | 0.000909301 | 0.000904710 | 0.000905534 | +0.46% |
| U j6 h12 | 3.771124821 | 3.770279135 | 3.770479471 | +0.02% |
| V j0 h5 | 6.921830461 | 6.919870578 | 6.920225022 | +0.03% |

In all 34 cells the table value is >= my upper bracket for an admissible (r, rho), so each is a valid upper bound; the excess is 0.02% to 0.6% (coarser grid plus upward rounding). Code reading agrees: left-endpoint weights with a decreasing weight function (line 113), upper log masses with clipping at theta (line 120), no-carry assertion (line 123), truncation at M bins only drops sums >= max rho (line 124), ceilings in lines 125 and 137, prefactor algebra in lines 135-136 is E h rho_den w /(T^2 (h)_r (rho_num h - r rho_den)) = E w/(T^2 (h)_r (rho - r/h)).

### F9. OK — obstruction section 5 (wall6.py, wall6plus.py)

H1-H5 are now an explicit numbered list and match the scripts:
- H1 (h <= k+1-[2|k]-[3|k]): wall6.py line 59, wall6plus.py line 63 (`hh`).
- H2 (budget sum R_j d_j + D <= 1/2, each block loss < 1, slot covered down to exponent 0): gives 2 sum_{k=9..25} theta_k <= 1/2 - D; used as `y=(N//2-d+5)*20` in units 1/20000, cells up to 700/20000 = 0.035 >= 0.025.
- H3 (head <= G with Delta >= 0, E >= 1, corrected I_3 = L_1 + 2L_0/3, rule for b > 1/3): both scripts line 28 now read `z if t<b else 2*z//3`. With the positive part of the logarithm this is a lower sum for I_3 for every b in the box, including b > 1/3. Box cover D in [0.25, 0.5], a in [0.032, D/2], a <= b < D is complete; a < 0.032 excluded by `assert loglo(125,16)>2*T`.
- H4 (charge >= Q for some h <= k+1-s_k, 1 <= r < rho h, rho < D): Jensen bound D*Q >= log(v/y)^r/(h)_r with r < h/2, `lower()`; price/dual step uses cell top for the value and cell bottom for the price: correct directions.
- H5: positive G minus sum of charges.
Rerun: wall6.py start 8 = -0.0430, start 9 = +0.0468; wall6plus.py start 9 = -0.08940287712861, start 10 = +0.03638904233618 (bounds on D times the margin). Identical to the logs and to the claim.
"10 <= K0_opt <= 19": lower end from the obstruction, upper end from schedule V. Correctly stated, with two remarks: the upper end is conditional on the head G, and it is supported by (20,19) with margin 0.0131, not only by the thin (19,19) row. Start 10 is inconclusive, not excluded.

### F10. OK — reproduction

- `python3 cert6.py V W X Y Z old` and `... P Q R S T U`: all 12 JSON files byte-identical to the shipped ones (`cmp`).
- solve6.py (order Q R U T S P old V W X Y Z): identical to logs/frontier.txt (204 lines). sensitivity6.py, regression.py, effects6.py, wall6.py, wall6plus.py, count_types.py: each identical to its log. generation log identical as a set of lines. round5_revised.py runs. No Traceback anywhere.

### F11. OK — solve6.py against /home/claude/v6/solve6.py

One line differs, line 96: tested caps `[14,...,26,27,28,30,46]` became `[14,...,26,30,50]`. Nothing else (base, col, check, match, dual, solve logic unchanged). Cap 50 is harmless because `col` clips at 46.

### F12. OK (outside my brief, for information) — head G as written

Float evaluation of the section 2 formula with my own A, B (mine/headfloat.py): V 0.095695 (table 0.095157), W 0.095423 (0.094886), X 0.095484 (0.094947), Y 0.088901 (0.088358), Z 0.103300 (0.102754), P 0.089766 (0.089193). The tables are lower by about 5.4e-4 in each case, i.e. rounded in the safe direction. I_4 = 0 at b = 0.303 because a + 3b >= 1. This checks the arithmetic, not the 2/3 normalisation.

### F13. MINOR — how thin the two thin rows really are

(19,19) V: margin 0.000935; graded 222 Y: 0.000462. Known slack on top, from my own numbers: head enclosure about +5.4e-4 (F12), middle charges about +0.4% of 0.094 = +3.7e-4 (F8), tail allowance +8.2e-5 (F4). So the "true" margins are roughly 0.0019 and 0.0014. They survive any error below about 1% (resp. 0.5%) of G, and nothing else. The README sensitivity columns (0.9926%, 0.5255%) are correct. Recommend the text say plainly that K0 = 19 rests on (20,19).

### F14. MINOR — wording / code hygiene (none affects validity)

- Section 3 says "1 <= r <= 15 with r < rho h"; the code also requires 2r < h (line 131). Harmless restriction; say so.
- cert6.py line 95 `assert 0<nn<100` is not used by the argument (the derivative comparison does not depend on n0); the comment on line 91 should say j < 1 + 3 log(k/n0) needs k-1 > ns[-1] (it is asserted on line 98).
- Section 3 writes the allowance as "12(.54)^floor(h/3) per shift"; add the one-line count 309 + 18 i per group so the factor 36 and the 105 are visible.
- solve6.py `cost(c,K)` (line 94) and sensitivity6.py line 26 use the sorted assignment and rely on `check`; only winners get the Hungarian test. My true-assignment run confirms every "prev"/fail number, so the result stands, but the failure claims would be cleaner if computed with `match`.
- r <= 15 is binding for h >= 35 (my optimum sits at r = 15 there); raising the order limit would lower those charges slightly. Not an error.

---------------------------------------------------------------------------------------------------

## Files

- /home/claude/reviews/v6bwall/work/mine/sbrute.py — forced-count brute force (F2)
- /home/claude/reviews/v6bwall/work/mine/tailcheck.py — independent tail and k >= 2500 evaluation (F3, F4)
- /home/claude/reviews/v6bwall/work/mine/indep.py, witness.py, indep1.log, indep2.log, indepV.log — margins and frontier (F5, F6)
- /home/claude/reviews/v6bwall/work/mine/graded.py, graded1.log, graded2.log, graded222.log — total 221 excluded (F7)
- /home/claude/reviews/v6bwall/work/mine/conv.py, conv.log — convolution spot checks (F8)
- /home/claude/reviews/v6bwall/work/mine/headfloat.py — head and multiplier cross-check (F1, F12)
- /home/claude/reviews/v6bwall/work/regen/ — regenerated tables and rerun logs (F10)
