# Round 11 — the second question of #413 (barriers for eps·omega)

Done by Claude alone (no Codex), 1 January 2027; refereed by one fresh AI agent
(`verification/review-round11-eps-quarter.md`). Not read by a mathematician.

**Question.** Is there eps > 0 with infinitely many n such that m + eps·omega(m) <= n for all m < n,
i.e. omega(n-k) <= k/eps for all 1 <= k < n? erdosproblems.com/413 credits Lau (arXiv:2604.15042) with a
positive answer; as far as we could see (abstract, problem page, a summarising fetch of the PDF — not a
line-by-line read) no numerical eps, constant C or count is stated there.

## What survives

1. **eps = 1/4, unconditionally — a corollary of Theorems G/G′, same caveats** (asymptotic, no explicit n,
   AI-written, AI-reviewed). Two profiles certify it with the round-1 table:
   - `certificates/eps_unconditional.py`: c_k = min(cap, 3k), cost 0.6059;
   - `certificates/eps_quarter_low.py`: c = 3, 5, 5, …, 5 on shifts 1–12, then 0; cost 0.9156; uses reserves <= 16 only.
   Count: at least X·exp(-(1/4+o(1))(log log X)^2) such n <= X. (eps = 1/5 needs nothing new: G′ gives k+4 <= 5k.)
   The referee recomputed all 324 table entries independently in floating point (certificate >= his value everywhere).
2. **C = 5** in "m + omega(m) <= n for all m <= n - C" is the translation of Theorem R′ (round 2; not re-audited here).
3. **Where parity enters** (elementary): eps <= 1/2 needs no primality at all (omega(n-1) <= 2 is allowed);
   1/2 < eps <= 2/3 needs n-1 prime and omega(n-2) <= 3 (Chen-type information suffices); eps > 2/3 needs
   omega(n-2) <= 2, which is the parity wall of the first question.

## What does not work (with the existing table)

M = 1/eps = 7/2: total 1.0150 (shift 1: 0.8948, shift 2: 0.0919, fixed 0.0270) — 1.5% over. M = 3: 1.18. M = 2: 2.64.
Every M in [3,4) gives reserve 4 at shift 1. "Fails" means "fails with this table", not an impossibility.

## Exploration (heuristic, floating point — NOT results)

- `explore.py`: an adaptive one-prime-at-a-time witness (the round-9 idea transplanted) gives no gain at reserve 4
  and 0.4–17% at reserves 5–9; eps = 2/7 stays just above 1 in the existing architecture.
- `wall_eps.py`: a Jensen-type necessary condition with freely chosen roughness exponents (sum <= 1/2): not binding
  for M >= 2 (0.16 at M = 2, ~0 for M >= 3), but 1.82 > 1 at M = 3/2. So eps = 2/3 looks out of reach for this
  architecture, while 1/3 … 1/2 is not excluded by this test.
- `scout.py`: crude model of a redesigned schedule that puts more roughness on the first shifts (first level 0.06
  instead of 1/36). Estimated totals: M = 7/2: 0.88 (would pass), M = 3: 1.23, M = 5/2: 2.9, M = 2: 3.6.
  Reading: eps = 2/7 is probably reachable with a new certificate; eps = 1/3 probably not by this route.

## Open

A certified eps = 2/7; any route to eps = 1/3 or 1/2 (needs a different idea at shifts 1–2, e.g. Chen-type weights
there, as in the GRH rounds); eps in (1/2, 2/3] under GRH.
