# Referee report: round 5 (GRH-conditional), sieve architecture and certificate

Scope: sections 2, 3, 5, 6 of `/home/claude/v5/round5-proof.md` and `/home/claude/v5/round5.py`.
Taken as given (other referee): section 1 (GRH distribution for primes and triple products) and section 4 (Chen normalisation, J, I, the switch).
Scratch code: `chk.py`, `head.py` in this folder. Nothing else was modified.

## Summary

No error found that breaks the claim. Six of the eight items check out as written; two need small repairs to the write-up (items 3 and 5), neither of which changes a certified number beyond the 8th decimal. The margin is real but thin, and it depends on two constants (8.62 and 2.76) whose slack I quantify in item 7.

| Item | Verdict |
|---|---|
| 1 Pointwise logic | CORRECT (checked) |
| 2 Mass exponent 1/4 | CORRECT (checked) |
| 3 Bonferroni + linear sieve | MINOR FIX (Delta should be Delta*E in the lower multiplier) |
| 4 Modulus budget, multiplicity | CORRECT (checked) |
| 5 Large-shift convention | MINOR FIX (argument is right, write-up too terse; full version below) |
| 6 Violation bound, 3 <= k <= H | CORRECT (checked) |
| 7 round5.py | CORRECT (checked, recomputed independently) |
| 8 Overall and o(1) bookkeeping | CORRECT (checked), subject to sections 1 and 4 |

## 1. Pointwise logic (section 2) -- CORRECT

- **s_k.** For l <= w, l != 7: l | n-k iff l | k (for l = 2 this only needs n even; 4 | n is used for s odd). For l = 7: 7 | n-k iff k = 5 mod 7. So the count is omega(k) - 1_{7|k} + 1_{k=5 mod 7}, exact once w >= H and w >= 7 (then every prime of k <= H is <= w). Needs L^{3/2} > 10L + 1, i.e. L > about 101: an "eventually" not stated in the proof, harmless.
- **Primes in (w, z].** Assigned to k: exactly a_k. Assigned to j != k: would give l | k-j with |k-j| < H < w < l, impossible. Unassigned: residues 2..H forbidden. Correct.
- **Primes in (z, y_{b(k)}].** Blocks b >= b(k) have m_b >= k (m_b nondecreasing), and their union is exactly (z, y_{b(k)}] provided y_{b(H)} > z, i.e. 11500 * 2^{b(H)} < L^5. Since 2^{b(H)} <= 2 (H/7)^{1.71}, this holds for L > about 26. Truncated blocks (y_{b+1} < z) just end at z. Correct.
- **No violation implies the bound.** omega(n-k) <= s_k + a_k + (h_k - 1) <= T_k since a_k <= T_k + 1 - s_k - h_k and a_k >= 0. When a_k = floor(L) the bound is only better. h_k >= 23 for every 3 <= k < 2500 in both profiles (computed), so no degenerate shift.
- **k > H.** Small primes <= omega(k) + 1 <= 1 + log2 k; primes above w <= floor(k/2) - 1. Total <= log2 k + floor(k/2) <= k because log2 k <= ceil(k/2) for all k >= 1. For k > log2 X trivial. Correct.
- **Shifts 1, 2.** p = n-1 is the sieved prime variable. s = (n-2)/2 is odd (4 | n), a unit mod every odd l <= w (n-2 = -2, and 3 mod 7), free of primes in (w, y_0] (j = 2 is in every forbidden set; assigned primes divide n-k with k >= 3, so not n-2), and free of primes in (y_0, X^a) by the linear sieve. Omega(s) <= 2 from Chen gives omega(n-2) <= 3. Head residues on both variables are units as stated.

## 2. Mass (section 2) -- CORRECT

- int_0^1 (1 - u + u log u) du = 1 - 1/2 - 1/4 = 1/4 (also numerically).
- Avoidance on (w, z]: -(H-1)(L - 5 log L - log log w) + O(H^2/w) = -(H-1)L + O(L log L). Blocks above z: O(log L) blocks, each O(H). log W = O(L^{3/2}). Prime density: -L. All o(L^2).
- Weight of an assigned prime relative to "unassigned": 1/(l-H). Verified.
- a_k differs from min(k, floor L) by at most C + 41 + sqrt(H) + log2 H = O(sqrt L), so a_k/L = min(k/L, 1) + o(1) uniformly. a_k = 0 for small k (up to about 47) is harmless.
- Sum check: k <= L gives L^2 int_0^1 (u - u log u) du = (3/4) L^2. Each of the 9L shifts with L < k <= H gives L log L - log(L!) = L + O(log L), i.e. net O(log L) against its -L avoidance cost. Total -10 + 9 + 3/4 = -1/4. Confirmed.
- Only the lower bound on M is needed, and the successive-choice argument gives it.

## 3. Block polynomials with a linear sieve (section 3) -- MINOR FIX

- U_i = 1 if Z_i = 0, else C(Z_i - 1, R_i) >= 0 (R_i even). So 0 <= I_i <= U_i and U_i - I_i <= C(Z_i, R_i) = D_i. Correct.
- Upper: I * I_0 <= U * U_0'. Correct (all factors >= 0).
- Lower: U L_0' <= U I_0 (U >= 0, L_0' <= I_0, also when L_0' < 0); (U - I) I_0 <= (U - I) U_0'; U - I <= D_* by telescoping with I_j <= U_j. Hence I I_0 >= U L_0' - D_* U_0'. Correct, no sign problem.
- Factorisation of main terms: block supports and the linear range are disjoint and phi is multiplicative, so the main term is an expectation under a genuine product measure. Correct.
- **Fix.** E D_* <= Delta * E U <= Delta * E * V, so the lower multiplier is f(u) - Delta*E*F(u), not f(u) - Delta*F(u). Effect on G: about 3e-8 (head 0.05952084 becomes 0.05952081; nets lose 3 units in the 8th decimal). Alternatively keep the formula and note the true Delta is 1.3e-7, not 1e-4.
- Block loss: lambda_b = (m_b - 1)(log 2 + o(1/H)) <= 0.7 m_b; V_b^{-1} = exp(lambda_b + O(H^2/z)) <= 2^{m_b}(1+o(1)) <= 3^{m_b}; (0.7 e m /(4m+6))^{4m+6} < 2^{-(4m+6)}; so loss <= 2^{-6}(3/16)^{m_b}. m_b >= 7 + 3b holds exactly for floor(7 (3/2)^b) (Bernoulli) and eventually for the cap H. Sum = 1.28e-7 < 1e-4. Correct.
- First block: lambda_* <= HL, loss <= (e/100)^{200HL} e^{4HL} -> 0. Correct.
- Normalisation: upper multiplier E A(u)/(u c), lower (B(u) - Delta A(u))/D at u = D/a. Verified.

## 4. Modulus budget and multiplicity (section 3) -- CORRECT

- beta: sum_b (28 (3/2)^b + 6)/(11500 * 2^b) = (112 + 12)/11500 = 124/11500 = 0.0107826. D + beta = 0.4996826 < 0.4997. First block z^{R_*} = X^{O(L^{-3})}; P <= X^{O(L^{-3})}; W = X^{o(1)}.
- With a forced divisor X^t the linear level is X^{D-t}; total exponent unchanged. D - rho = 0.0089 > 1/11500, so the linear range is never empty.
- Multiplicity: bounded role-marking per prime costs C^{omega(q)} = X^{O(1/L)}; O(HL) primes carry a label among <= H residues, cost exp(O(L^2 log L)); O(log L) telescoping indices; O(log X) shifts. All X^{o(1)}. The assignment is determined by the marked, labelled modulus. Nothing else is unbounded. Total remainder X^{0.9997+o(1)} + X^{0.895+o(1)} = o(M).

## 5. Large-shift convention (section 3) -- MINOR FIX (write-up)

The conclusion is right. The text ("conditional on previously required inclusions", "the subset is unique") is too compressed to referee as written. A complete version:

For k > H and a forced prime l in (w, z], let j(l) be the unique j in [2, H] with j = k mod l, if any.
- No such j: l must be unassigned; factor 1/(l - H) relative to that assignment.
- j(l) = 2, or j(l) >= 3 and l unassigned: contribution zero.
- j(l) >= 3 and l assigned to j(l): no extra condition.

So the set T of forced primes that must be assigned (with labels) is determined by d_0 and k. Let t_j be the number with label j. Writing g(l) = 1/(l - H):

- Numerator <= prod_{forced, not in T} g * sum over assignments containing T = prod_{all forced <= z} g * sum over reduced assignments A'' (sizes a_j - t_j, avoiding T).
- Denominator (all assignments) >= sum over A'' of weight(A'') * (L - o(L))^{|T|} / prod_j (a_j)_{t_j}, by completing A'' with ordered distinct unused primes; each full assignment arises in at most prod_j (a_j)_{t_j} ways.
- Ratio <= prod_{forced <= z} g(l) * (floor(L)/(L - o(L)))^{|T|}.

Only A'' and T (O(L^2) primes, total weight O(L^{1/2})) need to be avoided by the completion, so the o(L) is uniform regardless of r. This gives the factor 1.1/(l - 1 - H) per forced prime with room to spare. Forced primes above z need no convention.

Rest of the item: assigned primes do count among the "primes above w" and that is consistent. mu_k = 1.1 (L - log log w + log rho + o(1)) <= 1.2 L; h >= 5L; mu_k <= h/4; (h)_r >= (2h/3)^r; 2.76/(1 - 1/(3 rho)) = 9.03 < 10; six shifts share each value of floor(h/3), so the sum over k > H is O((3/8)^{5L/3}) = o(1). Correct.

## 6. Violation bound for 3 <= k <= H (section 5) -- CORRECT

- Subset inequality: sum over r-subsets of (rho - sum e_i) = C(h,r) rho - C(h-1,r-1) sum e_i >= C(h,r)(rho - r/h). Correct.
- Forced upper bound: with c = min(a, D - t), u = max(1, (D-t)/a), normalised multiplier E A(u)/(D - t); A nondecreasing and u <= D/a, so <= E A(D/a)/(D - t). (rho - t)/(D - t) <= 1 since rho < D. Dividing by C(h,r) rho (1 - r/(rho h)) gives the 1/rho. E A(D/a)/rho = 2.73773 < 2.76.
- mu_k: sum over (y_b, X^rho] of 1/l = log(5520) + b log 2 + o(1) = 8.61613 + 0.69315 b. Correct. Primes in blocks b' < b(k) are above the cutoff and are counted as violation primes with density 1/(l - 1 - nu_l) <= 1/(l - 1 - H). Consistent.
- Forced primes are deleted from every sieve; the forced class n = k is never a forbidden class at such a prime (k > m_{b'}; the linear sieve's class is j = 2). Sieving s on the subsequence d_0 | n-k is legitimate.
- r = 0 costs 2.76 > 1; it is never the minimiser. Harmless.
- Final subtraction: (lower bound for members of S with Omega(s) <= 2) minus (members of S with a violation at some k) is a valid union bound. The Chen weight is <= the indicator on S (checked case by case: s has all prime factors >= X^a).

## 7. round5.py -- CORRECT

What each piece establishes, rounding direction verified:
- `AL/AU/BL/BU`: enclosures of A, B on mesh 1/50000, floor for lower, ceiling for upper, using monotonicity. `A(s)` rounds the argument up (upper), `B(s)` down (lower). Correct.
- `logup`: upper bound for log x via 2 atanh, valid for 1 <= x <= 2. Arguments used are <= 1.685.
- J, I: per-subinterval sup with each factor at its maximising endpoint, ceiling. Correct upper bounds.
- `assert D+beta < .4997`, `D-rho > 1/11500`: item 4.
- `loss < 1e-4`, `E > 1/(1-1e-4) >= e^Delta`: item 3.
- `head > 0.059`: G (see the 3e-8 remark in item 3).
- `E*A(D/a)/rho < 2.76`: item 6.
- `explow(8.62) > 5520`, `explow(.694) > 2`: mu constants. `explow(6) > 2500/7`, log(3/2) > 2/5, `8.62 + .694*16 < 89/4`, `.694*2.5 < 50/8`: together give mu_k < (39 + sqrt k)/4 <= h_k/4 for k >= 2500 (value at 2500 plus derivative comparison 1.735/k < 1/(8 sqrt k)). Reconstructed, correct.
- Tail: floor(sqrt k) = 50+3i..52+3i gives floor(h/3) = 30+i and 309+18i shifts; 10 (3/8)^{30+i}(309+18i) <= 30 (3/8)^30 (105+6i)(3/8)^i. Sum = 8.7e-10 < 1e-8. Correct.
- `term`: b, s, h match the proof; `range(ceil(rho*h))` gives r < rho*h strictly, so 1 - r/(rho h) > 0. Each term rounded up.
- Float cross-check of the head: B/D = 2.662124, A = 1.312797, J = 4.252104, I = 0.462388, true G about 0.06032 (certified 0.05952).

Independent recomputation (exact fractions, own code): finite cost 0.0536124254 for (20,28) and 0.0516293167 for (21,27). Both match. s_k was also checked against a direct residue count for all k < 2500.

Ten largest charges, (20,28):

| k | b | h | r | charge |
|---|---|---|---|---|
| 3 | 0 | 23 | 9 | 0.013235 |
| 28 | 4 | 28 | 11 | 0.007467 |
| 30 | 4 | 28 | 11 | 0.007467 |
| 4 | 0 | 24 | 10 | 0.006657 |
| 5 | 0 | 24 | 10 | 0.006657 |
| 29 | 4 | 29 | 12 | 0.003862 |
| 6 | 0 | 25 | 10 | 0.003162 |
| 31 | 4 | 31 | 13 | 0.000930 |
| 33 | 4 | 31 | 13 | 0.000930 |
| 8 | 1 | 28 | 12 | 0.000753 |

Ten largest charges, (21,27):

| k | b | h | r | charge |
|---|---|---|---|---|
| 27 | 4 | 27 | 10 | 0.014583 |
| 28 | 4 | 28 | 11 | 0.007467 |
| 30 | 4 | 28 | 11 | 0.007467 |
| 3 | 0 | 24 | 10 | 0.006657 |
| 29 | 4 | 29 | 12 | 0.003862 |
| 4 | 0 | 25 | 10 | 0.003162 |
| 5 | 0 | 25 | 10 | 0.003162 |
| 6 | 0 | 26 | 11 | 0.001473 |
| 31 | 4 | 31 | 13 | 0.000930 |
| 33 | 4 | 31 | 13 | 0.000930 |

Shifts k >= 100 contribute 2e-7 in total; everything is decided by k in {3..6} and {27..33}.

Special shifts: s_4 = s_8 = s_9 = 1, s_49 = 0, s_7 = 0, s_14 = s_21 = s_28 = 1, s_5 = 2, s_12 = 3, s_19 = 2, s_26 = 3. All correct.

Sensitivity of the net margin (head 0.05952084):

| Change | (20,28) net | (21,27) net |
|---|---|---|
| as certified | 0.00591 | 0.00789 |
| mu_0 + 0.01 | 0.00533 | 0.00736 |
| mu_0 + 0.02 | 0.00474 | 0.00683 |
| mu_0 + 0.05 | 0.00295 | 0.00519 |
| mu_0 + 0.10 | -0.00015 | 0.00235 |
| constant 2.90 | 0.00319 | 0.00527 |
| constant 3.00 | 0.00125 | 0.00340 |
| constant 3.10 | -0.00070 | 0.00153 |
| sharp constants (8.6162, 0.69315, 2.7378) | 0.00663 | 0.00862 |

So (20,28) survives an error of up to about 0.09 in mu_0 or about 12% in the constant; (21,27) is more robust. Neighbouring profiles fail in this certificate: (19,28) -0.027, (20,27) -0.009, (21,26) -0.078. The two stated profiles are close to the edge of what this method certifies.

## 8. Overall -- CORRECT, conditional on sections 1 and 4

- Survivors >= (G - finite cost - 1e-8 - o(1)) M >= (0.005 + o(1)) M follows.
- All o(1) terms are either relative errors absorbed by strict slack (2.7377 vs 2.76; 8.6161 vs 8.62; 0.69315 vs 0.694; 1.3e-7 vs 1e-4) or additive remainders of size X^{0.9997+o(1)} = o(M). Because the per-shift errors are multiplicative, summing over H -> infinity shifts is safe.
- "Eventually" thresholds are very large (L > about 100, i.e. X > exp(exp(100))) and are not made explicit. Fine for an asymptotic statement; the theorem says nothing for any concrete X.

## Not checked by me

- Sections 1 and 4 (other referee).
- The exact text of the cited Heath-Brown and Li (7)-(9); I used the standard linear-sieve statement (one-sided product condition, F(s) = 2e^gamma/s on 0 < s <= 3, f = 0 on s <= 2).
- No formal verification.

## Recommendation

Yes to publication under the label "conditional on GRH, written proof with certificate, reviewed by AI only, not refereed", provided the other referee clears sections 1 and 4, and with two edits:
1. Section 3: replace f(u) - Delta F(u) by f(u) - Delta E F(u) (or state the true Delta), and re-run the certificate.
2. Section 3, large-shift convention: replace the paragraph by the explicit multi-prime argument in item 5 above.
Also worth stating: the thresholds in "eventually" and that s_k is exact only once w >= H.
