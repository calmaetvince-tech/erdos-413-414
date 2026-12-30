# Referee report: Codex follow-up on Erdős #413 (`/home/claude/v2/reply.txt`)

Labels: **CHECKED** (I verified it and it is correct), **NOT VERIFIED**, **WRONG**.
Scratch scripts for every number quoted below are in this folder (`chk1.py` to `chk4.py`). Nothing outside this folder was modified.

## Summary

| Item | Verdict |
| --- | --- |
| 1. §4.1 reallocation, Theorem R | **SOUND MODULO MINOR FIXES** |
| 2. §5 changed residues, Theorem R′ | **SOUND MODULO MINOR FIXES** (one fix is necessary: state the direction of the assignment list) |
| 3. §3 lower factor L(t), §3.4 total tolerance 36 | **SOUND MODULO MINOR FIXES** |
| 4. §6 signed majorant | **SOUND AS WRITTEN** |
| 5. §2.3 ω(n−k) ≤ 16 log(k+1) | **SOUND MODULO MINOR FIXES**, but it is a sketch, not a written proof |
| 6. §4.3, §5.4, §7 Theorem D | **SOUND MODULO MINOR FIXES** |
| 7. §1.3 "minimum 37", "K0 = 10 saturates" | **SOUND MODULO MINOR FIXES**: literally true for the stated certificate, but "true original frontier" is misleading; 37 is an artefact of two rounded constants |

I found no logical error that breaks any of the new theorems. I found one statement that is unusable as written (the assignment list in §5.2), one misleading scope ("minimum 37"), and several places where the reply asserts rather than argues; in each of those I supplied the argument myself and it goes through.

Everything below is relative to the base construction of 413-05/413-06, which I did not re-referee.

---

## 1. §4.1 reallocation and Theorem R — SOUND MODULO MINOR FIXES

**Does the claim hold? CHECKED, yes.** Reasoning against the actual construction:

- **Protected sets and nestedness.** m_b = 5, 5, 6, 7, 8, 10, 11, 13, 15, 17, 20, 23, … so only blocks 0–10 have m_b < 22. With S_b = {π(1), …, π(m_b)} for b ≤ 10 and S_b = {1, …, m_b} for b ≥ 11, the sets are nested (S_b ⊆ S_{b+1}) because m_b is non-decreasing. Nestedness survives any permutation.
- **Pointwise claim.** The shift in slot i is protected in every block b ≥ b(i), all the way down to z. So it has no prime factor in (z, X^{E_{b(i)}}], however weak the slot. A small shift such as k = 1 placed in slot 10 has ω(n−1) = ω(1) + a_1 + Z_1 with Z_1 counting primes above X^{1/(36 q^5)}; there is no uncontrolled gap between z and the threshold. The (w, z] bookkeeping (exactly a_k prescribed primes, all others excluded) does not involve the blocks and is untouched.
- **Charge depends only on (slot exponent, h_k).** The Selberg bound for a forced d | n−k uses only m(p) (the number of forbidden classes at p), not which classes. Compatibility (shift k not forbidden at primes of d) holds for every prime above the slot's threshold, exactly as for an original shift in that slot. The denominator law, the 0.998 level and the factor 0.77 depend on (m_b, q, 36) only.
- **Does h_k, a_k, d_k interact with the blocks?** No. They depend on k, c_k and the small primes forced by W; these are below w.
- **Budget, block losses, entropy.** Functions of (m_b, R_b) and of the (w, z] range only. Unchanged.
- **Tail k ≥ 23.** Slots 21–23 all sit in block 11 (m_11 = 23), so every shift k ≥ 23 keeps its original b(k). The tail estimates are unchanged.

**Numbers. CHECKED.** With the embedded table (identical to the table printed by `frontier.py`; I compared them) I recomputed Theorem R independently: h = (12, 12, 13, 14, 15, 5, 7, 8, 9, 9, 11, …), total 0.932527031 with block loss 0.021756, and 0.935171 with the old block loss 0.0244.

Findings:

- **1-a (minor, state it).** Theorem R is certified with the new block loss from §3. It does not need §3: it passes with the old 0.0244 too (0.9352). Say so, so that R does not appear to depend on the new lower-sieve optimisation.
- **1-b (minor).** §4.1 is one paragraph of assertion. A public version should spell out S_b, the nestedness, and "protected in all blocks b ≥ b(i) down to z" as above.
- **1-c (scope).** The "Reallocated K0" column in §4.2 lists the first K0 that passes on the grid. Minimality is proved only for the last three rows (K0 = 6, by §4.3). For caps 4–9 nothing shows a smaller K0 is impossible with reallocation (the old K0 = 12 obstruction was for the original ordering only).

## 2. §5 changed residues and Theorem R′ — SOUND MODULO MINOR FIXES

**s(k). CHECKED.** For k ≤ H < w: a prime p ∈ {2, 3, 5, 7} divides n−k iff k ≡ r_p (mod p); a prime 11 ≤ p ≤ w divides n−k iff p | k. The displayed formula counts exactly this.

**h_k by hand for residues (0, 1, 3, 2), k = 1..22. CHECKED.**
s(k) = 1, 2, 1, 2, 0, 1, 1, 2, 1, 2, 1, 1, 3, 1, 0, 3, 1, 2, 2, 1, 0, 3.
h_k = 13, 13, 15, 15, 6, 6, 7, 7, 9, 9, 11, 12, 11, 14, 16, 14, 17, 17, 18, 20, 22, 20.
No h_k < 2; the smallest is 6. The decisive gain is h_5 = h_6 = 6 instead of 5, 5.

**Total cost. CHECKED.** 0.978023847734 with block loss 0.021756; 0.980668 with the old 0.0244. Theorem R′ does not depend on §3.

Findings:

- **2-a (must fix before publishing) — direction of the list in §5.2.** "The exponent assignment 8, 9, 6, 7, 5, 10, 11, 13, 12, 1, 2, 14, 16, 3, 4, 15, 17, …" does not say which way the map goes. In `allocation.py` the list is slot → shift, i.e. π(1), …, π(22): slots 1–5 (exponent 1/36) hold shifts 8, 9, 6, 7, 5, and shifts 1, 2, 3, 4 sit in slots 10, 11, 14, 15. Read the other way (shift k → slot), the first-22 cost is 4.24 and the theorem fails. The text must say "slot i holds shift π(i)".
- **2-b (gap filled by me) — the fixed +0.001 for k ≥ 128.** The reply gives no argument ("no asymptotic difficulty"). It is still justified: s(k) ≤ ω(k) + 4 ≤ log₂k + 4, so k + 1 − s(k) ≥ 118 > 112 = 100 + ⌈√128⌉ at k = 128 and the gap grows; the cap still binds, h_k = 100 + ⌈√k⌉ exactly as before, and the old bound applies verbatim (true value about 5·10⁻¹⁴).
- **2-c (gap filled by me) — ranges H < k ≤ L² and k > L².** The old proof used "primes ≤ w dividing n−k are those of k". Now there are at most ω(k) + 4. "At least 0.9k further factors" still holds. The range k > L² never used W. Worth one sentence each.
- **2-d (cosmetic mismatch).** `allocation.py`'s `tail()` uses h = k + 1 − s(k) for 23 ≤ k ≤ 127 without the cap 100 + ⌈√k⌉ that the proof (and `frontier.py`) uses. I recomputed with the cap: identical to all 12 digits (tail = 0.001959499332 before dividing by 0.77). No effect, but code and text should agree.
- **2-e (scope).** The residue column of §5.3 is again "first K0 that passes"; only K0 = 5 is shown minimal (§5.4).

## 3. §3 lower factor L(t) and total tolerance 36 — SOUND MODULO MINOR FIXES

**Is the displayed lower bound a consequence of the block Brun sieve? CHECKED in outline, yes**, provided "compatible" means: d squarefree, every prime of d exceeds z, and at each prime p | d the shift k is not a forbidden class (i.e. p lies above the shift's roughness threshold). Then p is removed from its block's expansion: the main term becomes (M/d)·∏(1 − m(p)/p)⁻¹ ≥ M/d, the block mass can only drop, and the normalised loss is still ≤ q^{m_b} λ_b^{R_b}/R_b!. The modulus is d times the block modulus, so the summed remainder over d ≤ X^t is X^{t + ΣR_b/(36q^b) + o(1)}.

**Is §3.4 legitimate? CHECKED, yes.** The population P is an exact set; the orders R_b are a device of the proof of |P| ≥ (1 − loss)M and nothing else. I checked each place the original R_b appeared:
- the budget inequality Z/36 < 0.987 (replaced by the new budget, below);
- the block loss 0.0244 (replaced);
- "aggregate rounding error X^{0.987+o(1)}" in C2 (becomes X^{budget+o(1)}).

The Selberg denominator law, its CDF, the factor 0.77, the 0.998 level and hence the whole cost table depend on m_b, q and 36 only. They do not depend on R_b. So re-optimising R_b leaves the table valid.

**Numbers. CHECKED independently in exact arithmetic.** For the printed t = 0 orders (10, 10, 12, 14, 18, 20, 22, 26, …, 204) plus default orders from block 24: budget/36 = 0.9999934, loss = 0.0217551, factor 0.9782449 ≥ 0.978244. For t = 7/40: budget/36 = 0.8249925 < 0.825, factor 0.4760773 ≥ 0.476077. Total-36 profile 554434322211: 0.998893671 < 1.

`lower.py` rounding directions **CHECKED**: achievable run rounds costs and losses up and adds a rigorous tail; optimistic run rounds down, drops the tail, and its last zero-loss choice dominates all higher orders.

Findings:

- **3-a (minor) — "compatible" is not defined.** Define it as above.
- **3-b (state it) — the slack is tiny.** At t = 0 the lower sieve uses exponent 0.9999934. A fixed positive slack suffices asymptotically, but the "sufficiently large X" threshold becomes far larger than before (the X^{o(1)} factors such as z^{200L²} = X^{200/L³} must fit under X^{6.6·10⁻⁶}).
- **3-c (scope) — "36 is the minimum".** True for the original ordering and W | n with this table (I recomputed: best total-35 first-22 cost is 1.039, so 35 fails clearly). The executive summary should add "original ordering, W | n". My own local search with reallocation allowed found nothing below 36 either (heuristic, not a proof).
- **3-d (see item 7).** Total 36 does not actually need the re-optimised orders.

## 4. §6 signed majorant — SOUND AS WRITTEN

**Pointwise inequality. CHECKED** by hand and by 400,000 random configurations (no violation).
- Z ≤ 2: correction is zero.
- Z = 3, fewer than five factors: three small-small pairs give ≥ 3(ρ − 2B)/den = 0.573 ≥ 0.016.
- Z = 3, at least five factors: on the three small factors and any two others the surplus is ≥ 4(1 − s) + (s − a − ρ)₊ ≥ 1 − 3B − ρ = 0.1133; divided by den = 3.1167 this is 0.0364 ≥ 0.016. Extra factors only add non-negative terms.
- 4 ≤ Z ≤ 35: C(Z,2)(ρ − 2B)/den ≥ 1 + 0.016·C(Z,3); holds up to Z = 37, asserted for 4..35 in `signed.py`. This also covers the fewer-than-five case.

**Is subtracting a lower-sieve-bounded term legitimate? CHECKED, yes.** #(P ∩ F_k) ≤ Σ_{n∈P} P(n) − 0.016·Σ_{n∈P} C(Z,3). Both sums run over the same exact set P. The first is bounded above by the Selberg estimate as before; the second equals Σ_d #{n ∈ P : d | n−k} over triples of band primes and is bounded below by §3 with d ≤ X^{0.175}. The band lies above every block, so compatibility is automatic. Both bounds are relative to the same M. Saving 0.016·0.476077·(log 2.1)³/6 = 0.000518 **CHECKED**.

The saving is not used by any theorem.

## 5. §2.3 ω(n−k) ≤ 16 log(k+1) — SOUND MODULO MINOR FIXES (sketch)

**CHECKED:**
- q⁵ < g¹⁷ (log q/log g = 3.20 < 3.4), so m_b reaches H before the blocks reach z.
- Small-prime sieve order O(HL), modulus z^{O(HL)} = X^{O(L·H^{−12/5})} = X^{o(1)}; class multiplicities exp(O(H^{17/5} log H)) = X^{o(1)} because 119/125 < 1; main term X^{1−o(1)}.
- h_k > 16 log(k+1) − ω(k) ≥ 14.5 log(k+1), using 1/log 2 < 1.5.
- μ_k ≤ 2.037 + 0.445·b(k) ≤ h_k/4 for k ≤ H: analytically (μ ≤ 3.21 log k − 2.68 < 3.625 log(k+1)), and numerically for k ≤ 200,000 (worst ratio 0.77).
- Q_k ≤ 3(3/8)^{⌊h/3⌋}: (h)_r ≥ (2h/3)^r and 1 − r/(0.55h) ≥ 0.39. Then 3(3/8)^{h/3 − 1} = 8(3/8)^{h/3} ≤ 8(k+1)^{−4.74} ≤ 8(k+1)^{−9/2}.
- Σ_{k≥1} 8(k+1)^{−9/2} = 0.4377 < 0.57; total 0.0244 + 0.57/0.77 = 0.765 < 1.
- k > H: mass above w is ≤ L + O(1), and h_k/4 > (29/8)(7/25)L = 1.015L. Corrections 1/(p − H) add O(H/w) = o(1).
- Only k ≤ exp(O(log X/log log X)) = X^{o(1)} can violate; X^{o(1)} shifts times error X^{0.998+o(1)} is still negligible.
- 16 log 16 − 15 = 29.36 (tolerance ≤ 29); 16 log 68 = 67.51 < 68 (zero tolerance from 67).

Findings:

- **5-a (gap, fixable) — "all the original subpower error estimates still apply" is asserted, not shown.** Here H is a power of log X, not of L, and log z = (log X)^{6/125} is small. Mertens with error O(1/log y) is no longer enough: block losses need m_b·(error) → 0 with m_b up to H = (log X)^{7/25}, and H/log z → ∞. One needs the prime number theorem with de la Vallée Poussin error (error exp(−c√log z), which beats every power of log X). With that the estimates go through. This must be said.
- **5-b (gap, fixable) — uniformity for H < k ≤ X^{o(1)}.** The original proof treated k > L² by a different (2^ω) argument; here Selberg is used for X^{o(1)} shifts with up to ~log X/L forced primes. I believe the bounds are uniform (the 1/(p − H) correction is folded into the mass, the Selberg denominator bound is uniform in d), but the reply does not argue it.
- **5-c.** Lau's theorem and the statements in §2.1–2.2 about his paper: **NOT VERIFIED** (source not opened).

This is a credible sketch with correct arithmetic. It is not written at the level of the main construction.

## 6. §4.3, §5.4 and §7 (Theorem D) — SOUND MODULO MINOR FIXES

**§4.3. CHECKED.** With W | n and zero tolerance from 5: h_5 = h_6 = 5. The Jensen bound with x = 3.17 is valid for every E ≤ 1/36 (the condition E(eˣ − 1)/x ≤ 1/h only gets easier), so each charge is ≥ 0.502445 in any slot, and the pair exceeds 1.

**§5.4. CHECKED.** n odd: h_4 ≤ 5, h_5 ≤ 5. n even: h_4 ≤ 4, h_5 ≤ 6; e^{3.47} = 32.14 < 32.23, e^{2.9} = 18.17 < 18.4, bounds 0.8675 + 0.1965 = 1.064 > 1.
- **6-a (minor gap).** The step from "h ≤ 5" to the bound for h = 5 needs monotonicity of the charge in h. It holds: for fixed (r, ρ) both (h)_r and ρ − r/h decrease when h decreases, and admissibility r < ρh is inherited upward. One sentence.
- Scope is correctly stated (top exponent 1/36, single-subset charges, union bound).

**§7 Theorem D. CHECKED: the lower bound is logically valid for the family of §7.1.**
- For θ in [lo, hi], every true charge is ≥ J_h(θ/(36q^{b_k})) ≥ j_h(hi/(36q^{b_k})), because J is non-increasing in E. The telescoping is then an exact identity for the single computed function b ↦ j_h(hi/(36q^b)); differences of rounded values cause no rounding problem. Using θ = hi for charges and θ = lo for modulus prices are two independent relaxations, each valid on the whole interval.
- Shifts first protected above block −5: j = 0 there (asserted). Shifts first protected below block 10: the true J is still ≥ j at block 10. Blocks outside −5..9 contribute non-negative terms that are dropped.
- Per block: loss is increasing in m, so replacing the true m_b by the number of the fourteen shifts protected is favourable; the gain is at most the sum of the m largest Δ (all Δ ≥ 0, asserted). Non-nested choices are covered a fortiori.
- Lagrangian with η = 9/5 ≥ 0 and budget ≤ 1 is the standard weak-duality step.
- `dual.py` rounding **CHECKED**: bin masses 2(y−x)/(x+y) ≤ log(y/x) floored; numerator at the upper endpoint; all orders 1 ≤ r < h (h ≤ 16, r ≤ 15); continuous ρ handled at breakpoints up to level 1; `price` floors the loss with a lower bound for log q, and 102·e·η bounds all orders ≥ 102; no-carry assertion present.
- Sanity test: for θ ∈ [1.40, 1.44] the dual gives 1.1257; a hill-climbed explicit schedule in the relaxed family costs 1.305 ≥ 1.1257, as it must.
- **6-b (wording).** Theorem D is an obstruction for a certificate architecture with q = 39/25 and W | n, not a statement about integers. The limitations list in §7 says this; any public sentence should carry it.

## 7. §1.3 "minimum 37" and "K0 = 10 saturates" — SOUND MODULO MINOR FIXES

**CHECKED:** `frontier.py` is the repository's `cert_graded.py` with the table extended from h ≤ 28 to h ≤ 31 plus the new searches (diffed). The optimistic search treats uncomputed entries as free and the witness uses only computed entries. The K0 = 9 lower bound (1.0414 from shifts 9–17 alone, favourable rounding) holds whatever the tolerances on shifts 1–8.

Findings:

- **7-a (misleading scope) — "minimum 37" is an artefact of two rounded constants.** The fixed allowance uses block loss 0.0244 and 0.001 for k ≥ 128. With the same original orders but the tight values (log q < 0.44469 instead of 0.445 gives block loss 0.0241129; the k ≥ 128 tail is below 10⁻¹³), the total-36 profile already passes: 0.0241129 + 0.9745592 + 0.000985435/0.77 = 0.999952 < 1. So the section title "true original frontier" is wrong in spirit: the frontier of the original schedule is 36, and §3's re-optimisation only widens the margin from 0.00005 to 0.0011. The statement "37 for that finite certificate family" is literally correct. Fix the wording.
- **7-b (scope).** "Smallest K0" for caps 4 and 5 (13 and 11) are grid results; only K0 = 10 (lower bound) and the old K0 = 12-fails-at-cap-4 result have proofs. The search is over tolerances on shifts 1–22 only (tolerance at k ≥ 23 cannot help: the whole 23–127 tail is 0.0013).
- **7-c.** "K0 = 10 saturates" is correctly scoped to the original ordering, as §4 itself shows.

---

## What may be stated publicly as "written proof with certificate, not refereed"

| Claim | Recommendation |
| --- | --- |
| Total tolerance 36 (profile 554434322211) | **Yes.** Add "original ordering, W | n"; note it also passes with the original orders once two constants are tightened (7-a). Margin 0.0011. |
| Theorem R (k+10 for k ≤ 5, exact from 6) | **Yes.** Margin 0.065. Independent of §3. |
| Theorem R′ (k+12 for k ≤ 4, exact from 5) | **Yes, after fixing 2-a** (state that the list is slot → shift) and adding the two sentences of 2-b, 2-c. Margin 0.019–0.022. |
| ω(n−k) ≤ 16 log(k+1) | **Label as "proof sketch, arithmetic checked"**, not as a written proof. Gaps 5-a and 5-b need a paragraph each. |
| Theorem D (uniform tolerance 3 costs > 1.1256 in the family) | **Yes**, as an obstruction for the stated family only (q = 39/25, W | n, single-subset charges, original loss functional). |
| Signed saving (0.55167 → 0.55115) | **Yes.** Correct, tiny, used nowhere. |
| "Minimum 37 for the original certificate" / "true original frontier" | **Hold back or reword** (7-a). |
| "36 is the minimum", "K0" columns in §1.3, §4.2, §5.3 | **State as grid results**; only K0 = 10 (original ordering), K0 = 6 (W | n) and K0 = 5 (any residues) have lower-bound proofs. |

## Not reached / not verified

- Lau's paper (§2.1–2.2) was not opened.
- I did not re-derive the cost table Q or the favourable lower table LB; I relied on the earlier referee report for `cert_graded.py` and on my diff showing `frontier.py` extends it only in the range of h.
- I did not re-implement `dual.py`'s integration independently; I read it line by line and ran one consistency test.
- §2.3 was checked in outline only (see 5-a, 5-b).
- The base construction of 413-05/413-06 was taken as given.
