VERDICT eps = 1/4: PROVED-AS-CERTIFIED, given the accepted round-1 proof (413-05 + 413-06 §3–4). No new gap found; the population is literally the one of Theorem G′ and only the 22 violation events change. Same standing as G/G′: asymptotic only, AI-written, AI-reviewed, no human referee.
VERDICT table entries: VALID as far as a numerical check can say. All 324 entries Q[(b,H)], b = 0..11, H = 2..28, are >= my independent floating-point values (smallest ratio 1.006); Q[(0,5)] = 0.551670 vs mine 0.545908; Q[(0,8)] = 0.027216 vs mine 0.026040. Nothing in the derivation or the loop restricts H.
VERDICT C = 5: CORRECT translation, no off-by-one (k >= 5 <=> m <= n-5; the problem page states Lau's result as "for all 1 <= m <= n - C"). It rests on Theorem R′ (round 2), which I did not re-audit.
SCOPE: my recomputation is floating point, not a proof; I did not re-derive the analytic lemmas of 413-05 (C2–C4), I relied on their earlier acceptance. Repository not modified; all my files are in /home/claude/reviews/v11eps/work/.

# Review of the "eps = 1/4" reading of cert_graded.py

Reviewer: adversarial review agent, 1 January 2027. Files read in full: `codex-replies/413-06-…txt`, `413-05-tolerance-4.txt`, `certificates/cert_graded.py`, `certificates/eps_unconditional.py`; parts of `verification/review-proofs.md`, `review-numbers.md`, `erdos-413/README.md` §3b, `code/explorations/README.md`.

## Findings

**1. OK — the proof covers this profile; no hidden bound on the tolerances.**
413-06 §3.1 is stated for any fixed sequence 0 <= c_k <= C, explicitly without monotonicity. I looked for every place where the size of c_k could enter:

- *Population.* It depends on the profile only through a_k = min(floor L, d_k − h_k), d_k = k + c_k + 1 − omega(k), h_k = min(d_k, 100 + ceil sqrt k). For the claimed profile d_k <= 28 for k <= 22, so h_k = d_k and a_k = 0; for k >= 23 the tolerance is 0. Hence every a_k equals its value in Theorem G′. **The constructed population, its entropy (exponent 1/4), the block loss 0.0244 and the whole tail k >= 23 are identical to those of G′.** The §3.2 entropy argument is not even needed again. The constant C only appears in an O_C(·) term, irrelevant here.
- *Violation events, k <= 22.* On the population, n − k has no prime in (w, X^{E_k}] (a_k = 0; block sieve up to E_k = 1/(36 q^{b(k)})) and its primes <= w are those of k (W | n). So omega(n−k) >= k + c_k + 1 holds iff n − k has at least h_k primes above X^{E_k}. Pointwise and exact, for any h_k.
- *Charge.* Lemma 1 of 413-05 (weighted subset inequality) holds for any h and any integer 1 <= r < rho·h; the Selberg lemma C3 concerns a forced divisor d and never sees h. So Q(h, E; r, rho) of 413-06 §4.4 is a valid bound for every h >= 2. h = 28 at E = 1/36 is not vacuous or ill-posed (up to 35 primes above X^{1/36} are possible).
- *Ranges (13, H], (H, L^2], k > L^2.* Written for zero tolerance; the profile has zero tolerance from 23. "Stronger than needed" is the right reading.
- *Cap 100 + isqrt(k−1) + 1* equals 100 + ceil sqrt k and never binds for k <= 22.
- *`tail` and `fixed`* are the G′ values (985435171e-12; fixed = 0.0269785), legitimately reused.

**2. OK — table entries, derivation.** I re-derived the loop of `table(False)` from §4.4: bin width 1/3600 of log p / log X; lower cutoff i·36·39^b >= 3600·25^b, i.e. u >= E; cell mass rounded up by log(y/x) <= (y²−x²)/(2xy); numerator (I − i)/3600 at the lower index sum; denominator F evaluated at the upper end, index 17834 − 5(i + r) = 1000·18(0.998 − (i+r)/3600) − 130, times 199/200; `den = (iH − 3600 r)·prod_{z<r}(H − z)` is exactly (H)_r (rho − r/H)·3600/H. H enters only in that last line and in the admissibility test `i*H > N*r`. No restriction on H anywhere; every key (b, H), b <= 11, 2 <= H <= 28, exists (asserted in my `dump.py`).

**3. OK — table entries, independent numbers.** Own code (`work/indep.py`, numpy): F by the compound-Poisson recursion on a grid 1/4000 with mass- and mean-preserving splitting, all blocks b < 200 (cross-checked by a 400,000-sample Monte Carlo that does not use the recursion: F(8.064) = 0.8427 ± 0.0006 vs 0.8426; certificate's lower bound 0.8205); charge by FFT convolution of du/u on a grid 1/18000 with midpoint evaluation and an upper/lower bracket; minimised over r <= 13 and the same rho grid as the certificate.

| entry (used by) | certificate | mine (bracket) | best (r, 3600·rho) | Codex's own lower table `LB` |
| --- | ---: | ---: | --- | ---: |
| (0,5) shift 1 | 0.551670401372 | 0.545908 (0.545794–0.546021) | (2, 2580) | 0.542796 |
| (0,8) shift 2 | 0.027216122386 | 0.026040 (0.025995–0.026086) | (5, 2664) | 0.025023 |
| (0,12) shift 3 | 2.9107e-5 | 2.6742e-5 | (8, 2628) | 2.4694e-5 |
| (2,23) shift 6 | 1.9e-11 | 1.772e-11 | (13, 2256) | – |
| (0,4) (M < 4) | 0.894785752075 | 0.888665 | (1, 2580) | – |
| (0,7) | 0.091910254275 | 0.089395 | (4, 2628) | 0.087337 |
| (0,3) | 1.434773777613 | 1.421382 | (1, 2784) | – |

All 324 entries: certificate >= mine, smallest ratio 1.0061 at (1,5) (`work/cmp.py`). (0,5) with r = 2 and (0,4) with r = 1 also agree with a direct scipy `quad` of the one-dimensional integral (0.5459076, 0.8886655; `work/sanity.py`). Continuous minimisation over rho changes the 6th digit only.

**4. OK — arithmetic of the deduction.** Profile for M = 4: 3, 6, 9, 12, 15, 18, 21, 20, 19, 19, 17, 17, 15, 15, 14, 12, 11, 11, 9, 9, 8, 7 (reproduced). c_k <= 3k for every k <= 22 (asserted), and for k >= 23, k <= 4k. Reserves: 5, 8, 12, 16, 20, 23, then 28 for k = 7..22; blocks 0,0,0,0,0,2,3,4,5,5,6,7,7,8,8,9,9,10,10,10,11,11. Costs: shift 1 0.551670; shift 2 0.027216; shift 3 2.9e-5; all later below 1e-6; fixed 0.026978; total 0.6058969642. `eps_unconditional.py` rerun unchanged from /tmp: "eps = 1/4 passes: cost 0.6058969641640649", exit 0. "omega(n−k) <= 4k for all 1 <= k < n" is exactly "m + omega(m)/4 <= n for all m < n". Margin 0.394: shift 1 could be 70% more expensive and it would still pass.

**5. MINOR (strengthens the claim) — the high-tolerance entries are not needed.** The profile 3, 5, 5, …, 5 on shifts 1–12 and 0 from shift 13 also satisfies k + c_k <= 4k and costs 0.915556 < 1 with the same table. It uses reserves h <= 16 only, i.e. the range already exercised by the profiles the round-1 reviewers accepted (tolerances up to 6). So the caveat in the file header ("entries for tolerances above 6 have not been audited") and in the explorations README ("if the high-tolerance entries are right") can be removed either by citing finding 3 or by switching to this profile. Also: eps = 1/5 needs nothing new at all, since Theorem G′ gives omega(n−k) <= k + 4 <= 5k.

**6. OK with a wording fix (MINOR) — side claims.** Totals with this table: M = 7/2: 1.014978653; M = 3: 1.182478521; M = 2: 2.644792178. Confirmed. Q[(0,4)] = 0.894786. Confirmed.
"For M < 4 essentially all the cost is shift 1" is only roughly right. M = 7/2: shift 1 0.8948, shift 2 (reserve 7) 0.0919, fixed 0.0270; shift 1 plus fixed is 0.9218 < 1, so it is shift 2 that pushes it over. M = 3: 0.8948 + 0.2539 (shift 2). M = 2: 1.4348 + 0.8948 + 0.2539. Better: "for 3 <= M < 4 the first shift has reserve 4 and costs 0.895; with shift 2 and the fixed terms the total exceeds 1".
"Fails" means "fails with this table". For M = 7/2 the overshoot is 1.5%; with my (non-rigorous) continuous values 0.8887 + 0.0894 + fixed it is still 1.005, i.e. 0.5%. This is not an impossibility statement and should not be read as one (a tighter block loss or F bound might change it). Every M in [3, 4) has the same c_1 = 2, so the threshold "4" is the integer jump of floor(M) at shift 1.

**7. NEEDS FIX (statement, not mathematics) — what "unconditionally" carries with it.** The deduction is as sound as Theorems G/G′: no explicit n (needs roughly X > exp(exp(100)), review-proofs B-4), several standard steps only sketched (B-3), proof and all reviews by AI. State it as "a corollary of the construction of Theorems G/G′, same caveats". Do not present an explicit eps as settling a priority question: the problem page says Lau already answered the second question positively (some eps > 0); what is added here is a numerical value and the count.

**8. MINOR — the script.** It proves nothing unless asserts are on (`python3 -O` skips them). The cap `cm[k]` is found by catching `KeyError`, which would silently shorten the profile if the table were changed; an explicit `assert all(k + c <= 4*k …)` and a printed profile would make the file self-explanatory. No error.

**9. OK — C = 5.** Theorem R′: omega(n−k) <= k for all 5 <= k < n. With m = n − k this is m + omega(m) <= n for all 1 <= m <= n − 5. erdosproblems.com/413 (fetched; stored copy) words Lau's statement as "for all 1 <= m <= n − C", so C = 5 is the matching constant; under a strict "m < n − C" convention it would read C = 4. Both are for omega. It depends on round 2 (one adversarial AI read, one code audit), not on anything checked here; from round 1 alone (G′) the same translation gives C = 13.

**10. Literature (abstract and problem page fetched; PDF v3 only through a summarising fetch tool, not read line by line by me).** C. F. Lau, "On the Number of Prime Factors of Consecutive Integers", arXiv:2604.15042 (v1 16 April 2026, v3 13 October 2026). Abstract: infinitely many n with omega(n+k) << log k for all k >= 2, improving Tao–Teräväinen's O(k). According to the fetch of the PDF: Theorem 1.3 gives omega(n−k) <= Omega(n−k) <= C log k for 1 < k < n with an unspecified positive constant C; a remark gives C log(k+2) for 0 <= k < n by translation; Corollary 1.5 gives an unspecified k_0 >= 2 with omega(n−k) <= k for k_0 <= k < n. No numerical C, k_0 or eps is reported, the expression m + eps·omega(m) does not appear, and no count up to X is given. An eps follows from Theorem 1.3 (C log(k+2) <= k/eps) but only with the unspecified C. I cannot certify that no explicit value exists elsewhere.

## Not checked

- The analytic lemmas of 413-05 (population lower bound C2, Selberg lemma C3, Poisson limit C4) beyond reading them for hidden dependence on the tolerance; their acceptance is that of `review-proofs.md`.
- Rigorous (interval) confirmation of the table: my values are floats with an estimated accuracy of about 1e-4 relative for the large entries; the certificate exceeds them by 0.6% to 5% for the entries that matter.
- Theorem R′ itself.

## Files

`work/dump.py`, `dump.out` (profiles, per-shift costs, totals for M = 4, 7/2, 3, 2); `work/indep.py`, `indep_4000_5.json` (independent table); `work/cmp.py` (comparison); `work/sanity.py` (direct quadrature, Monte Carlo of F, low-tolerance profiles); `work/Q.json`, `LB.json` (the certificate's tables).
