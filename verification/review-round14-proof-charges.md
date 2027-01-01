VERDICT (scope: sections 4, 5, the hand checks of section 7, and the two certificate scripts): SOUND. No error found; only cosmetic fixes.
MOST SERIOUS ISSUE: none that affects a number. The weakest point was that ~20 inequalities were certified by hand only and no script had been run by the author; both are now closed (script rerun: output identical; `check_extra.py`: 79/79 exact assertions pass).

Referee v14b, 1 Jan 2027. File reviewed: `/home/claude/r14/proof14.md` (line numbers below are that file's). Scripts: `/home/claude/erdos-413-414/erdos-413/certificates/cert_eps_grh.py`, `cert_graded.py` (read and imported read-only; nothing modified).
My files: `/home/claude/reviews/v14b/check_extra.py` (+ `check_extra_out.txt`), `float_shift2.py`, `dump.py`, `run_cert.txt`.

## A. What was run

1. **Rerun of the certificate** (`cd .../certificates && python3 cert_eps_grh.py`, 21 s, all assertions of `cert_graded.py` pass on import). Line for M=3:
   `shifts 2..6 charges 0.7174 0.1580 0.0133 0.0008 0.0001 | sum(2..23) 0.889541 tail 0.000000 fixed 0.025699 TOTAL 0.915239 PASS`
   Exact values: sum(2..23) = 889540548719/10^12; tail2(3) = 105/10^12; fixed = 0.0256987014...; TOTAL = 0.9152392501...
   Every entry of the proof's VERIFIED table (l.33-42) is confirmed: budget 35.51254 < 35.513; loss 0.024321 < 0.0244; mean 0.0585889 < 0.05859; var 2.3797e-5 < 2.38e-5; Cantelli ratio 0.004645 < 1/200; CDF[7934]/S = 0.824576 > 0.8245; first four charges 0.717387, 0.157999, 0.013301, 0.000759.
   (The copy `/home/claude/r14/cert_eps_grh.py` differs from the repository one only in the `sys.path` line.)
2. **`check_extra.py`** - exact integers/Fractions, rigorous rational enclosures of exp for the e/log comparisons. 79 checks, 79 pass. List in section C.
3. **Independent float recomputation of the shift-2 charge** (`float_shift2.py`, does not import the certificate): limiting compound-Poisson law with Levy measure m_b dv/v (all blocks, no Cantelli split, FFT on grids 1/1000 and 1/4000), then the formula of Prop. 4.4 with h=6, E=1/36:
   r=1: **0.7107** at rho = 0.773 (r=2: 1.123). Times 200/199 this is 0.7143 = the earlier referee's number. The certified 0.717387 (r=1, C=2760, rho=0.7667) is 0.94% above the true limit, which is what the Cantelli factor (0.5%), the 0.13 shift and the directed rounding should cost. Consistent; the certified value is an upper bound, as required.

## B. Findings

1. **OK - Lemma 4.1 (l.200-204).** The identity sum_J (rho - sum_{i in J} u_i) = C(h,r) rho - C(h-1,r-1) sum u_i and C(h-1,r-1)/C(h,r) = r/h are right; sum u_i <= 2 because the unit is Y = X^(1/2) and prod l_i <= n-k <= X. Constant exactly 2, and it is sharp (equal exponents 2/h give equality; checked). Admissibility rho*h > 2r is exactly script l.31 (`i*H <= 2*N*r: continue`). Brute-force exact test on 300 random instances passes.
2. **MINOR - Lemma 4.1 wording (l.200).** (a) Write "at least h distinct prime factors > Y^E; pick any h of them" - (4.1) gives ">= h_k". (b) The strict "> 0" needs r <= h; add "rho <= 2" (then rho*h > 2r forces r < h). All uses have rho <= 0.8384.
3. **OK - Prop. 4.2 (l.212-233).** Checked: the pointwise majorant (chi vanish on Pi_a, U_* >= I_* and U_* >= 0); disjointness of the four prime sets; the class k-1 is a unit mod every l | d; densities m(l)/(l-1) in the unit model; diagonalisation, Q = 1/G(R), |lambda_a| <= 1; identity (4.3) and the monotonicity P' subset P; R = Y^((0.998-t)/2) <=> S_X <= 18(0.998-t); V'/V_{>z} <= exp(2 omega(d) H/(z-1)); level z^(N+R_*) d R^2 = X^(0.499+o(1)); mass X^(o(1)) Y^(0.998-t). The case "a prime of d in a block b >= b(k)" is correctly disposed of by (P3), and for b < b(k) the class k-1 exceeds m_b. No gap.
4. **OK - Prop. 4.3 (l.239-257).** Small-jump moments: the proof's bracket equals `moment(j)` exactly (geometric series, checked as an identity); q^-16 < 1/1000 < q^-15 and M(15) = 40 hold; m_b <= 5g^b also for capped blocks. Cantelli is applied in the right direction (ratio increasing in mean and variance; script inequality strict, so the o(1) is absorbed). Large part: rounding each jump UP to j/1000, Le Cam + Poisson-Poisson TV, Panjer. Code: `x,y` are the cell ends times 1000*39^(b+1) (correct for both block ends); `lam` is a truncated artanh series (lower bound for m_b log(y/x)); `p0` uses the exact product (x/y)^m rounded down; the recurrence has non-negative coefficients and floors. So CDF[i]/S <= true CDF: the direction is right. Index floor(1000 s) - 130 and the factor 199/200 are right.
5. **OK - index 17834 - 5(i+r) (l.272, script l.26).** 1000*18*(0.998 - (I+r)/3600) - 130 = 17834 - 5(I+r) exactly for all I+r <= 3036 (checked); smallest index used is 2654 >= 0, where CDF/S = 0.00257 > 0, so 1/F_X <= (1+o(1)) 200 S/(199 CDF[J]) is uniform.
6. **OK - Prop. 4.4 and `table2` (l.263-281, script l.17-36).** Read line by line:
   - grid 1/3600 in Y-exponent; cell i is (i/N, (i+1)/N]; numerator bounded at the lower end ((C-I)/N), F_X at the upper end ((I+r)/N): both directions correct;
   - cut-off of block b: `coefficients(b,..)` has x = max(i/N, 1/(36 q^b)) = E_k exactly (verified against an independent rational formula for all 3024 cells of block 0 and sample cells of blocks 0..11), a[i] = ceil(T (y^2-x^2)/(2xy)) >= T log(y/x);
   - packing: no-carry assertion is sufficient; truncation at 3024 harmless. A naive un-packed convolution for block 0, r <= 3 reproduces Q2[(0,6)] and Q2[(0,9)] to the last digit and is >= Q2 for h = 12, 15, 17;
   - `if i%6: continue` comes after `total`/`first` are updated, so it only restricts C to multiples of 6 (fewer choices, still a valid bound);
   - `den` = T (Ch - 2Nr) prod_{z<r}(h-z), and C(h,r) r! = h prod_{z<r}(h-z) (checked for all h <= 64, r <= 13); l.31 forces h > 2r (checked exhaustively), so `den` > 0;
   - r in 1..13, h in 2..64, truncation h = min(h_k, 64) is a weaker event: fine;
   - block for shift k is `C.block(k-1)` = b(k): matches (P3) (shift k forbidden in block b iff m_b >= k-1).
   The lists h_k and b(k) at l.283 are correct (asserted).
7. **OK - Lemma 5.0 and `tail2` (l.292-302, script l.43-51).** rho = 0.55 <=> `40*r >= 11*H: break`; `a` = mu^r/(h)_r; `best` = min over r of a/(1 - 40r/(11h)); `mu` = 2.037 + 0.445 b(k) with `C.block(j)` = b(k) for k = j+1; shifts 24..128. Exact value: each of the 105 terms is below 10^-12 and is rounded up to 1, so tail2(3) = 105 (1.05e-10); the un-rounded sum is 3.83e-17 (matches the quoted 3.8e-17). The start value `best=F(1)` is never active (asserted). The hand bound (omega <= 3, h_k >= 70, mu <= 12.72, r = 10, < 5e-5) passes exactly.
8. **OK - Prop. 5.2, repaired tail (l.304-312).** Exact for 129 <= k <= 10^6: h_k = 101 + floor(sqrt(k-2)) >= 112; mu_k <= h_k/4 with the true block index; r = floor(h/4) admissible with 1 - 40r/(11h) >= 1/11; sum of 11*3^-floor(h_k/4) = 8.367e-11 < 1e-10 (the actual Lemma 5.0 sum with this r is 3.9e-21). Rigorous majorant for all k >= 129: sum_{s>=11} 11(2s+1) 3^-floor((101+s)/4) <= 8.672e-11 < 8.8e-11 (groups exact, geometric ratio <= 232/600); part beyond 10^6 < 1e-120. The analytic ingredients for k > 10^6 (3.21*(4/e)*5^(-1/4) < 3.16; discriminant < 0; sqrt k - sqrt(k-2) < 0.09; 24.97) all pass. The old r = floor(h/3) is indeed inadmissible.
9. **OK - fixed term (l.314, script l.56).** `best` does not contain the Selberg probability; Lemma 5.0 carries the factor 1/0.77 (F_X > 0.77 for t < 0.55, from 0.995*0.8245 = 0.8204). So dividing (tail2/U + 1/1000) by 0.77 is right, and 1/1000 generously covers the 1e-10 of Prop. 5.2. The 0.0244 is relative to M and is correctly not divided.
10. **MINOR - VERIFIED table, l.41.** "`tail2(3)`/U = 0.000000" - say: "= 105/10^12 (pure rounding-up of 105 terms; un-rounded 3.8e-17)".
11. **MINOR - l.350.** "0.025699 + 0.889541 = 0.915239": the rounded figures add to 0.915240; exact TOTAL = 0.91523925. Write "TOTAL = 0.915239 (exact 0.9152392...)".
12. **MINOR - Prop. 4.3, l.252.** The Le Cam term is O(40^2 Y^(-1/36000)) (blocks <= 15 have m_b <= 40), not H^2; harmless either way.
13. **MINOR - recommendation.** Ship `check_extra.py` (or its h1-h6, T, P, Q groups) with the certificate: the term 4(3/4)^80 on `cert_graded.py` l.58 and the constants 2.037, 0.445, 40, 3.21 are otherwise asserted nowhere.

## C. Hand checks of section 7 now asserted exactly (all PASS)

h1 (0.445e/1.822 = 0.663905 < 2/3; q(2/3)^1.822 in (0.7452, 0.7453) < 3/4; 5g^20 in (80.4, 80.5), M(20) = 80, floor(5g^b) strictly increasing from b = 20); h2 (log q in (0.444685, 0.444687)); h3 (2.036187 < 2.037); h4 (log g in (0.138891, 0.138893); 0.445/log g < 3.21; kappa in (3.2016, 3.2018); g^5 > q); h5 (q^-16 < 0.001 < q^-15; M(15) = 40); h6 (M(11) = 23, block(22) = 11; 5g^24 = 140 > 127); sums of Props. 5.1 and 5.2; Cor. 4.3'; the index identity; 0.0244 + 0.001/0.77 = 0.0256987; TOTAL < 1 and 1 - TOTAL > 0.084.

## D. Not checked

- Sections 1-3 and 6 (other referee), except the numeric items above that section 7 lists.
- Imported theorems: GRH prime counts (Lemma 2.1), Mertens with remainder, Le Cam, Cantelli, Panjer.
- `budget` and `loss` beyond "the assertion passes" and h1.
- Naive recomputation of Q2 only for block 0 with r <= 3; blocks 1..11 and r >= 4 rest on reading the (shared) code plus the coefficient spot checks. Float sanity check done for shift 2 only.
- No explicit X_0; all o(1) steps were checked for uniformity only, not made effective.
