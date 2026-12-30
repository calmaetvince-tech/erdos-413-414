# Referee report: Erdős #413 proofs and certificates

Reviewed read-only: `/home/claude/repo`. Scratch files are in this folder (`scratch_graded.py`, `probe2.py` to `probe5.py`, `tables.pkl`).
Three labels are used throughout: **CHECKED** (I verified it and it is correct), **NOT VERIFIED** (I could not verify it), **WRONG**.

## Summary

| Part | Verdict |
| --- | --- |
| A. Upper bound (`erdos-413/UPPER-BOUND.md`) | **SOUND AS WRITTEN** |
| B. Graded theorems G, G′ (413-06 §3–7, relying on 413-05) | **SOUND MODULO MINOR FIXES** for the theorems themselves (no logical error found; several standard steps are only sketched). The side claims "43 is the minimum total tolerance" and "K0 = 13 is optimal" are **WRONG as stated**. |
| C. Certificates | **SOUND AS WRITTEN** as arithmetic: all three run and pass, rounding directions are correct. They prove less than the READMEs suggest in the places listed. |
| D. READMEs | **SOUND MODULO MINOR FIXES**: claims 1–4 are stated as the proofs support them; one "limits of the method" sentence is false, and some caveats are missing. |

The most important finding is B-1 / D-1: with the repository's own certified cost table, a profile of total tolerance 37 passes, and so does a profile of total 42. The stated minimum of 43 holds only if every tolerance is capped at 4.

---

## A. `UPPER-BOUND.md` — verdict: SOUND AS WRITTEN

I believe the theorem B(X) ≤ X exp(−L²/4 + O(L log L)) is proved as written. Every step below was checked by hand.

1. **Step 1, indicator inequality — CHECKED.** If W_k ≤ k for all k, each factor t_k^{W_k−k} ≥ 1 because 0 < t_k ≤ 1; otherwise the left side is 0 and the right side is positive. For n > K every shift k ≤ K satisfies k < n, so W_k(n) ≤ ω(n−k) ≤ k applies. Extending the sum to all n ≤ X only adds non-negative terms.
2. **Step 2, identity ∏_k t_k^{W_k} = ∏_p (1 − u_p(n)) — CHECKED.** For p > K at most one of the K consecutive integers n−1,…,n−K is divisible by p (this also holds when one of them is 0 or negative), so the p-factor is t_{k0} = 1 − (1 − t_{k0}) or 1.
3. **CRT count — CHECKED.** Each tuple of shifts fixes one residue class mod p_1⋯p_j, containing X/(p_1⋯p_j) + θ integers with |θ| ≤ 1; the coefficients sum to A^j. The error is at most A^j with constant 1.
4. **Step 3, Bonferroni for real u_p ∈ [0,1] at even level R — CHECKED.** The difference Σ_{j≤R}(−1)^j e_j(u) − ∏(1−u_p) is affine in each variable, so its minimum over the cube is at a vertex; at a vertex with m ones it equals C(m−1, R) ≥ 0 for even R (and 0 for m = 0). The argument in the "Notes" is correct.
5. **Error sum — CHECKED.** At most z^j/j! prime j-sets, so the error is ≤ (R+1)(Az)^R = (R+1) A^R X^{1/4}, and A^R ≤ L^R = exp(O(L² log L)) = X^{o(1)}. Hence ≤ X^{1/3}.
6. **Tail of the truncated Euler product — CHECKED.** The tail is ≤ Σ_{j>R}(Aμ)^j/j!; with Aμ ≤ 2L² (valid for any weights since A ≤ K ≤ L) and R ≥ 20L² it is ≤ Σ_{j>R}(e/10)^j ≤ e^{−26L²}, stronger than the stated e^{−10L²}.
7. **Mertens — CHECKED.** log log z = L − log(4R) = L − O(log L), log log K = log log L, so μ = L + O(log L).
8. **Euler product ≤ e^{−Aμ} — CHECKED.** Needs each factor 1 − A/p ≥ 0, true since A < K < p.
9. **Step 4 — CHECKED.** t_k = k/L ∈ (0,1] for k ≤ K. A = K − K(K+1)/(2L) = L/2 − 1/2 + O(1/L). Σ_{k≤K} k log(L/k) = L²/4 + O(L log L) (via Σ k log k = (K²/2) log K − K²/4 + O(K log K)). Final error terms X e^{−9.75L²}, X^{1/3+o(1)} and K are negligible.
10. **n ≤ K — CHECKED.** Discarded at cost K; the third "Note" is correct.
11. **Remark on relaxed barriers — CHECKED.** The extra prefactor is exp(c Σ_{k≤K} log(L/k)) = exp(c(K log(L/K) + K + O(log K))) = exp(O(cL)). The bound is in fact uniform in c up to this factor.

Minor points, none affecting correctness:

- A-1. The letter A is used both for Σ(1 − t_k) and for the exponent in "for every fixed A > 0". Rename one.
- A-2. The header cites "Ford, *Sieve Methods* lecture notes, Theorem 1.7" and "jartox11's write-up of 23 December 2026". **NOT VERIFIED** (I did not open these sources).
- A-3. The proof text is in Codex's first person ("I checked the live Erdős #413 page"); cosmetic.

---

## B. Theorems G and G′ — verdict: SOUND MODULO MINOR FIXES (theorems); side claims WRONG as stated

### Findings, by severity

**B-1. WRONG as stated — "minimum total tolerance 43" and "no profile of total ≤ 42 passes".**
Location: 413-06 §1 table rows "Minimum total tolerance … 43", §5.2 ("Every profile with total tolerance at most 42 fails this grid certificate, even allowing nonmonotone profiles"), §18; `cert_graded.py` lines 306–339.
The dynamic program only tries tolerances c_k ∈ {0,…,4} (`range((last if monotone else 4)+1)`). Using the certificate's own table `Q` and its own fixed allowance (0.0244 + 0.001985/0.77), allowing c_k = 5 or 6 gives:

| Profile (shifts 1–22) | Total tolerance | First-22 cost | Total cost | Passes |
| --- | --- | --- | --- | --- |
| 5554343222110000000000 | 37 | 0.909865051887 | 0.93684 | yes |
| 5554333322110000000000 (monotone) | 37 | 0.947511849732 | 0.97449 | yes |
| 6654343323120000000000 | 42 | 0.635440795405 | 0.66242 | yes |
| best with total 36 | 36 | 0.974559183776 | 1.0015 | no |

So on this grid the minimum is 37, not 43. Fix: either state the claim as "among profiles with every c_k ≤ 4", or replace 43 by 37 and Theorem G by the total-37 profile (which also has a much larger margin, 0.063 instead of 0.0064). Theorem G itself is unaffected.

**B-2. WRONG as stated — "K0 = 13 is optimal within this architecture".**
Location: 413-06 §6, §18; `cert_graded.py` lines 265–273.
The lower-bound computation fixes tolerance 4 on shifts 1–11. With the same table: tolerance 5 on shifts 1–10 and 0 from shift 11 has total cost 0.7569; tolerance 6 on shifts 1–9 and 0 from shift 10 has total cost 0.8805. Both pass. Fix: say "optimal for the profile with tolerance exactly 4 before K0". (These two profiles would be further theorems of the same kind, incomparable with G′; I checked only that the certified table gives cost < 1, under the same proof.)

**B-3. Minor gap — the proof is a sketch in several standard places.** No error found, but a referee would ask for these to be written out:
- (a) 413-05 C2: the lower bound for the coefficient extraction (restricting assigned primes to p > L⁶ and the collision estimate). I re-derived it: with N = O(L²) assigned primes the collision probability is O(N² · L^{−8}) = o(1), and the lost mass costs exp(O(L log L)). **CHECKED in outline.**
- (b) 413-05 C3: the Selberg error term. The claim "coefficients are X^{o(1)}" is correct (|λ_e| ≤ 1; the residue-class count per modulus is ≤ H^{L⁵} = X^{o(1)}). **CHECKED in outline.**
- (c) 413-05 C4: convergence of the Bernoulli sum to the compound Poisson law while the number of blocks and m_b grow with X. The split into finitely many large-jump bins (Poisson limit) plus small jumps handled by Cantelli with pre-limit moments is valid; capping m_b at H and cutting at z only help. **CHECKED in outline.**
- (d) Passage from prime sums to integrals, uniform in k ≤ H. Standard by Mertens with error O(L⁵/log X) per bin. **CHECKED in outline.**
- (e) 413-06 never restates that unassigned primes in (w, z] are sieved out; it relies on 413-05 C2. Add one sentence in §3.1.

**B-4. Caveat to state — the result is purely asymptotic.** §3.1 needs H < w, i.e. 10L < L^{3/2}, i.e. L > 100, i.e. X > exp(exp(100)). No explicit integer is exhibited. Not an error, but should be said.

**B-5. NOT VERIFIED — literature.** Lau's Theorem 1.3, Uyar, Mian–Siddique, Lewulis are quoted; I did not open them.

### Answers to the eight specific questions

1. **Is the population lower bound really proved? — CHECKED, yes.** It is a genuine lower bound, not a heuristic density.
   - The count is a sum over assignments (disjoint sets P_k of a_k primes in (w,z]); different assignments give disjoint sets of n because a prime > w > H divides at most one n−k with k ≤ H.
   - For each assignment the pointwise inequality I_s ∏I_b ≥ U_s ∏U_b − (U_s − L_s)∏U_b − Σ_b (U_b − L_b) U_s ∏_{a≠b} U_a holds (telescoping; needs U ≥ I ≥ 0 and I ≥ L, all true for even/odd Bonferroni truncations).
   - Moduli: W = exp(O(L^{3/2})); assigned primes ≤ z^{10L²} = X^{10/L³}; small sieve ≤ z^{200L²}; blocks ≤ X^{ΣR_b/(36q^b)} < X^{0.987} (certified: 35.5126/36 = 0.98646). Class multiplicities are H^{O(L log L)} = X^{o(1)}. Total error X^{0.987+o(1)}, negligible against M = X^{1−o(1)}.
   - No fundamental lemma is used. The small-prime part is pure Brun with level 200L² against mass ≈ 10L² (relative truncation error ≈ e^{−389L²}), affordable because z = X^{1/L⁵}. The block part is pure Brun with a fixed relative loss Σ_b q^{m_b}(0.445 m_b)^{R_b}/R_b! < 0.0244 rather than o(1). Both are valid with growing dimension.
   - Main term: I re-derived log(M/X) = −Hμ + Σ_k(a_k log μ − log a_k!) + o(L²) = −L²/4 + o(L²).
2. **Pointwise violation claim — CHECKED.** ω(n−k) = ω(k) + a_k + Z_k, where Z_k counts primes above X^{E_k}: primes ≤ w are those of k (W | n, k ≤ H < w); primes in (w,z] are exactly the a_k assigned ones (others are sieved out); primes in (z, X^{E_k}] are excluded by blocks b ≥ b(k) (m_b is non-decreasing and reaches H before the blocks reach z since g⁵ > q). Violation ⇔ Z_k ≥ d_k − a_k ≥ h_k.
3. **Weighted r-subset majorant (§4.4) — CHECKED.** Σ_{|J|=r}(ρ − Σ_J u_i)_+ ≥ C(h,r)ρ − C(h−1,r−1)Σu_i ≥ C(h,r)(ρ − r/h) using Σu_i ≤ 1. Summing over all r-subsets of large prime factors keeps it a majorant (terms ≥ 0). Dividing by r! and applying the Selberg bound gives exactly the displayed integral.
4. **Lower sieve for the population combined with upper sieves for violations — CHECKED, legitimate.** The population P is an exact set. The lower sieve is used only to bound |P| from below. For |P ∩ F_k| the proof uses the pointwise bound 1_P ≤ (assignment indicator)·U_s·Λ² with U_s ≥ 0 and Λ² ≥ 0, times the non-negative subset majorant for 1_{F_k}. No negative weight is ever multiplied by an upper bound. The identity V·G(R) = Pr(∏p^{B_p} ≤ R) is correct (V·h(e) is the probability that exactly the primes of e succeed). Removing primes dividing d from the sieve only increases the probability; the local correction is 1 + o(1).
5. **Ranges H < k ≤ L² and k > L² — CHECKED.** At most ω(k) primes ≤ w; at most H inherited assigned primes (none if k < w); so ≥ 0.9k further primes, giving Σ_{k>10L}(1.1L/0.6k)^{⌊0.3k⌋}·O(1) = o(1). The correction for forced primes in (w,z] must be folded into the mass as 1/(p−H) (the text does this); treating it as a separate 1 + o(1) factor would be wrong for 0.3L² forced primes. For k > L², Σ_{m≤X}2^{ω(m)} ≪ X log X gives a loss ≪ X exp(L − (log 2)L²) = o(M).
6. **"Cost < 1 ⇒ positive proportion" and normalisation — CHECKED.** |P| ≥ (1 − 0.0244 − o(1))M′ with M′ ≥ M (M′ uses the truncated means), and |P ∩ F_k| ≤ (Q_k + o(1))M, both relative to the same M. So #good ≥ (1 − 0.0244 − ΣQ_k − o(1))M. The block loss is counted once, additively. The division by 0.77 applies only to the tail charges that were computed without the Selberg denominator.
7. **Equivalence in §8 — CHECKED.** With N = n + c and k = j + c: N − k = n − j and 1 ≤ j < n ⇔ c+1 ≤ k < N.
8. **§9 corrected Jensen obstruction — CHECKED.** Mean of u under du/(xu) on [E, Ee^x] is E(e^x − 1)/x; with mean ≤ 1/h, Jensen gives Q ≥ x^r/(h)_r for every admissible (r, ρ). For h = 5, E = 1/36, x = 3.17: e^{3.17} = 23.807 < 23.824, bounds 0.634, 0.502445, 0.5309, 0.8415, so Q_1 + Q_2 ≥ 1.00489. The scope stated (fixed cutoff X^{1/36}, one subset inequality per shift, union bound) is right. §9.4 (ΣE_k ≤ 1/2) is marked OPEN by the author; I checked only the inequality e^{R/2}(R/2)^R/R! > 1.

Parts of B not reached: none of the requested items. I did not review 413-06 §10–17 (heuristics on joint survival) or 413-05 sections A, D (withdrawn), F, G.

---

## C. Certificates — verdict: SOUND AS WRITTEN (as arithmetic)

All three scripts were run unmodified with `python3 -I` from another directory: all pass (1 s, 13 s, 85 s). The code in the repository is identical to the code printed in the two reply files.

Independent cross-checks I ran:
- Monte Carlo of the compound Poisson variable (400,000 samples): F(8.064) ≈ 0.842 against the certified lower bound 0.8205; the certified bound lies below the simulated value at every point tested.
- Monte Carlo of two cost integrals: shift 1 (h=6, r=3) ≈ 0.250 against certified upper 0.2539 and "favourable" lower 0.2465; shift 13 with c=0 ≈ 0.0405 against certified 0.0416.
- The base-2^192 packed product equals a direct convolution on test inputs.
- Every log bound used for bin masses has the right direction (0 violations over all bins).

### `cert_first_two_shifts.py`
- L9: e^{3.17} < 1 + 7.2·3.17 (Taylor to degree 30 plus geometric remainder). Rigorous upper bound. **CHECKED.**
- L16: min_r x^r/(5)_r = 100489/200000 exactly. **CHECKED.**
- L17: twice that exceeds 1. **CHECKED.**

### `cert_tolerance4.py`
- L46: log(39/25) < 0.445 (series plus remainder, upper). **CHECKED.**
- L47: g⁵ > q, so m_b reaches H before the blocks reach z. **CHECKED.**
- L54–55: Z = ΣR_b/q^b < 35.513 with rigorous geometric tail; Z/36 < 0.987. **CHECKED.**
- L56: old c=6 budget 35.513/83.1 + 0.564 < 0.992. Not used for claims 2–4.
- L65–67: m_20 ≥ 80 and 1.56·(2/3)^{1.822} < 3/4, giving block-loss tail ≤ 4(3/4)^{80}. **CHECKED.**
- L70: block loss < 0.0244 (actual 0.024321). **CHECKED.**
- L78: log(Aρ) − 1 + 1/(Aρ) < 2.87 (old) and < 2.037 (A=36, ρ=0.55). **CHECKED.**
- L96–104: factored tail sums over k ≤ 127: c=6 from k=1 < 0.760; c=4 from k=13 < 0.016; c=5 from k=13 < 0.007. Exact rationals. **CHECKED.**
- L118–121: small-jump mean < 0.178, variance < 0.000364, Cantelli ratio < 0.03. The constant 23 equals m_11 (I confirmed). **CHECKED.**
- L153–154: f_1548 > 0.79 and 0.97·f_1548 > 0.77. λ_j and P_0 rounded down, recurrence rounded down. **CHECKED.** (The text says 0.7969; the assert checks only 0.79, which suffices.)
- L164, L199: guards r < ρh and a valid positive CDF index. The index formula equals ⌊200(s − 0.30)⌋ with s = 18(0.998 − (i+r)/600). **CHECKED.**
- L214–215: first-twelve simplex costs < 0.801 (c=4) and < 0.359 (c=5); masses and convolution rounded up, denominator rounded down. **CHECKED.**
- L217–218: totals < 0.848 and < 0.394. **CHECKED.**
- L244–246: arithmetic for the withdrawn obstruction. True as arithmetic, serves no surviving claim (README says so).

### `cert_graded.py`
- L49: same budget inequality. **CHECKED.**
- L59: block loss < 0.0244. The (3/4)^{m} tail bound and log q < 0.445 are asserted only in `cert_tolerance4.py`; this file depends on it silently.
- L73–75: small-jump mean < 0.05859, variance < 0.0000238, Cantelli ratio < 1/200 for threshold 0.13. Upper bounds on both moments give an upper bound on the ratio. The hard-coded 40 equals m_15 (I confirmed; not asserted in the code). **CHECKED.**
- L134: f_7934 > 0.8245 (lower CDF). **CHECKED.** Informational; the costs use the CDF directly.
- L135: upper CDF at 8064 < 0.857. **CHECKED.** Informational.
- Poisson rounding (L78–129): lower mode rounds jumps up to bin j, truncates the log series (lower λ), floors P_0 and the recurrence; upper mode rounds jumps down to j−1, adds the remainder 3v¹³/13 (valid since v ≤ 0.219 ≤ 1/3 on all bins, I checked) and adds 1 after each floor. Non-negative recurrence, so directions propagate. **CHECKED.**
- L192: sum(p)·sum(a) < 2^192, hence no carry between packed fields. Sufficient. **CHECKED.**
- L214–215: index 17834 − 5(i+r) = ⌊1000·18(0.998 − (i+r)/3600)⌋ − 130, exactly the formula F(s) ≥ 0.995·f_{⌊1000s⌋−130}; factor 200/199 = 1/0.995. **CHECKED.**
- L212: index 18000 − 5(i−r) = 1000·18(1 − i′/3600) with i′ = i − r the sum of lower bin indices, level 1 instead of 0.998; numerator evaluated at the upper endpoint (i = i′ + r). Correct direction for a lower bound on the cost. **CHECKED.**
- Cost formula (L224–245): num/den = U·Σ_{i′<C}(C − i′)f_{i′} / ((H)_r·(CH − Nr)), which equals the upper Riemann sum of 𝒬(h,E;r,ρ) with ρ = C/3600. Minimising over a subset of (r, ρ) keeps it an upper bound. **CHECKED.**
- L261–263: first-22 costs of three profiles equal the quoted integers. **CHECKED.**
- L272–273: favourable lower cost for (4×11, then 0) over shifts 1–17 is 1.04499 > 1. **CHECKED** as arithmetic; scope limited as in B-2.
- L295: Σ_{k=23}^{127} of factored charges (c=0) = 0.000985435171, rounded up per term. **CHECKED.**
- L301–302: totals < 0.947 (G′) and < 0.994 (G). **CHECKED.**
- L333–339: DP minima over profiles with c_k ≤ 4. **CHECKED** as arithmetic; does not prove the claim in the text (B-1).

### Where the code proves less than the text says
- C-1. The DP restricts c_k ≤ 4 (see B-1).
- C-2. The K0 = 12 lower bound fixes tolerance 4 before shift 12 (see B-2).
- C-3. The tail k ≥ 128 ("< 0.001") is not computed by any script; it rests on the hand argument. I checked that argument: the sum is below 10^{−13}.
- C-4. `cert_graded.py` uses 0.77 for the tail denominator without deriving it; it is derived in `cert_tolerance4.py` L154, and the new CDF gives the stronger 0.8204.
- C-5. The scripts certify finite inequalities for the limiting quantities only. The passage from integers to these limits (Mertens, Poisson convergence, Selberg error terms) is in the prose, not in the code.

---

## D. READMEs — verdict: SOUND MODULO MINOR FIXES

Claims 1–4 as stated (both READMEs):
- **Claim 1** — supported. The O_c version for B_c is supported by the Remark.
- **Claim 2** — supported if 413-05 is correct; "log(X/B_c) ∼ L²/4 for every fixed c ≥ 4" follows since B_c ≥ B_4.
- **Claim 3 (G′)** and **Claim 4 (G)** — supported if the proof is correct; the "in words" paraphrase of claim 3 in the top README is accurate. The small margin of G (0.0064) is disclosed.

Findings:

- **D-1. WRONG — `erdos-413/README.md` line 64:** "no profile of total tolerance 42 passes on the parameter grid used". False: 6654343323120000000000 (total 42) passes with cost 0.662, and total 37 passes (B-1). Add "with every tolerance at most 4", or drop the sentence. The same line's "zero tolerance from shift 12 does not pass" is true only with tolerance 4 on shifts 1–11 (B-2).
- **D-2. Overstatement risk — "machine-checkable certificate".** The top README calls each theorem "a claim with a written proof and a machine-checkable certificate". The certificate checks only the final numerical inequalities (C-5). Say so explicitly.
- **D-3. Missing caveat — purely asymptotic.** Claims 2–4 hold for X beyond roughly exp(exp(100)) and exhibit no example (B-4). Worth one sentence.
- **D-4. Prior work for claims 3–4.** The qualitative form of G′ (tolerance 0 from some shift K0 on, bounded tolerance before) already follows from Lau's theorem as quoted in 413-04 (ω(N−j) ≤ C log j, translate by 1; C log(k+1) ≤ k for large k). The README credits Lau only under claim 2. What is new in claims 3–4 is the explicit numbers and the count. (Lau's statement itself: NOT VERIFIED by me.)
- **D-5. Imprecise — `erdos-413/README.md` §4:** "The first shift requires n−1 to be a prime power, which is a parity-barrier problem". There are infinitely many n with n−1 a prime power; the parity obstruction concerns the first two shifts jointly (n−1 a prime power and ω(n−2) ≤ 2).
- **D-6. Broken reference.** The top README links `verification/RERUN.md` and a `verification/` folder; neither exists in `/home/claude/repo` at the time of review.
- **D-7. Trivial.** `erdos-413/README.md` says counts start at n = 3, while `UPPER-BOUND.md` counts all n ≥ 1. The difference is 2.
- **D-8. "About 1 minute in total"** for the certificates: about 100 s here.

Caveats that are adequate as written: "not refereed", "AI checking an AI is not peer review", the withdrawal of the tolerance-3 obstruction, the note on the three leftover assertions, and the attribution to jartox11 and Lau.
