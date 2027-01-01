# Round 14 — eps = 1/3 conditional on GRH (full written proof in proof14.md; three AI referee reports; not read by a mathematician)

Claude alone, 1 January 2027. Status: **certificate computed exactly; the proof is a transplant of Theorems G/G′
to the sequence p+1 that is described here but not written out line by line.** Treat as a claim awaiting review.

**Claim (conditional on Dirichlet GRH).** There are at least X·exp(-(1/4+o(1))(log log X)^2) integers n <= X with
n-1 prime and omega(n-k) <= 3k for every 2 <= k < n. In particular m + omega(m)/3 <= n for all m < n (eps = 1/3).

**Construction.** Same as the unconditional graded theorem (codex-replies 413-05, 413-06; certificate
`cert_graded.py`), with the integers n replaced by n = p+1, p prime:
- W | n, so p is a unit modulo W and the primes <= w dividing n-k are those of k;
- shift 1 (= p) is neither sieved nor charged; slot j of the old construction is shift k = j+1
  (block b forbids p ≡ k-1 for the shifts k = 2..m_b+1 at primes of that block);
- level of distribution: under GRH primes in reduced classes have error O(X^(1/2) log^2 X) per modulus, so level
  X^0.499 = (X^0.998)^(1/2). Measured in "level units" (a prime X^u costs 2u) the block sieve, its loss 0.0244,
  the Selberg denominators and the divisor measure du/u are exactly those of `cert_graded.py`;
- the only change is the pigeonhole step of the charge: the h smallest large prime factors of n-k <= X have
  exponents summing to at most 1, i.e. 2 level units, so (rho - r/h) becomes (rho - 2r/h).

**Certificate** `certificates/cert_eps_grh.py` (exact integers, 24 s): reserves h_k = floor(3k)+1-omega(k);
charges: shift 2 (h = 6) 0.7174, shift 3 (h = 9) 0.1580, shift 4 (h = 12) 0.0133, shift 5: 0.0008, …;
sum over shifts 2..23: 0.889541; tail ~0; fixed 0.025699; **total 0.915239 < 1**.
Also: eps = 2/7: 0.5958, eps = 1/4: 0.3170 (pass); eps = 2/5: 1.62, eps = 1/2: 2.83 (fail).
Any M < 3 gives reserve <= 5 at shift 2 (table entry 1.0119; the exact functional is 1.0000 to four decimals) and shift 3 adds
at least 0.15, so the first two charges exceed 1: 1/3 is the limit of this architecture.

**What is not done.** The far-range parts of the proof (shifts beyond 10·log log X) and the uniformity in the huge
modulus W·(assigned primes) are taken from the unconditional proof and from the GRH transfer of round 5
(`CONDITIONAL-ROUND5-REVISED.md`, sec. 1–2) without being rewritten. No human has read any of this.

## Referee (verification/review-round14-eps-third-grh.md): sound as a conditional claim, modulo the unwritten transfer

- Unit: Y = X^(1/2), level Y^0.998 = X^0.499; the pigeonhole constant is exactly 2 (with 2.01 the total rises by 0.007).
- Sieve dimension unchanged (classes 1..m_b are distinct non-zero residues; density m_b/(l-1)); GRH remainders
  X^(0.9935) (block sieve) and X^(0.999) (Selberg). Bombieri–Vinogradov cannot replace GRH: W exceeds every power of log X.
- Independent floating-point charges: 0.7143 / 0.1515 / 0.0127 / 0.0007 (certified 0.7174 / 0.1580 / 0.0133 / 0.0008).
- Fix 1 (tail, shifts >= 129): the old recipe r = floor(h/3), rho = 0.55 is not admissible with the factor 2; use r = floor(h/4):
  Q_k <= 11·3^(-floor(h_k/4)), h_k >= 111, sum below 1e-9, so the 1/1000 allowance in the script holds.
- Fix 2 (assigned primes a_k): with the a_k of Theorem G the count exponent is 1/4 (as claimed). With
  a_k = min(floor L, 3k+1-omega(k)-h_k) the same construction gives exponent 1/12, equal to the heuristic eps/4.
  We claim 1/4; 1/12 is noted, not certified separately.
- Far range: H < k <= L^2 with r = floor(0.3k); k > L^2 by the trivial bound X log X · 8^(-k).

To become a theorem it needs a written proof: population of round 5 sec. 1–2 without the Chen head, C2/C3 restated with phi,
Lemma 1 with sum u <= 2, the repaired tail, the far range, explicit a_k.

## Written proof (added later on 1 January 2027)

`proof14.md` — complete line-by-line proof (written by an AI agent): GRH transfer lemma and remainders, population lower bound,
entropy count (exponent 1/4, explicit a_k), pointwise inequality with constant 2, Selberg bound with forced divisor, charge table,
tails, far range. Refereed by two further AI agents: `verification/review-round14-proof-analytic.md` (sections 1–3, 6, 7) and
`verification/review-round14-proof-charges.md` (sections 4–5, scripts). Neither found a mathematical error; editorial fixes are listed
in the note at the top of proof14.md. `certificates/check_extra_round14.py` asserts 79 small inequalities exactly.
Reproduce: `cd erdos-413/certificates && python3 cert_eps_grh.py && python3 check_extra_round14.py`.
