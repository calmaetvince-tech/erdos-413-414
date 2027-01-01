# Round 15 — GRH can be replaced by a zero-free half-plane (written proof in proof15.md; two AI referee reports; not read by a mathematician)

Claude, 1 January 2027. Referee report: `verification/review-round15-quasi-grh-transfer.md` (verdict: sound with fixes).

**Hypothesis Z(7/8).** The Riemann zeta function and every Dirichlet L-function (all moduli, all characters) have no zero with
Re s > 7/8. This is CLAIMED in OpenAI's manuscript "The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re s > 7/8"
(openai/math, family 003, 30 September 2026), whose repository lists a Lean formalisation. We have not examined the manuscript
or the Lean code; public trackers list it as not independently examined. It is an extraordinary claim. Here it is only a hypothesis.

**Statement.** Assume Z(7/8) instead of GRH. Then the theorem of round 14 still holds: at least X·exp(-(1/4+o(1))(log log X)^2)
integers n <= X with n-1 prime and omega(n-k) <= 3k for all 2 <= k < n (eps = 1/3). No numerical constant changes.

**Why (outline; the referee's corrected form).**
- Lemma A: under Z(theta0), psi(y, chi) << y^theta0 log^2(qy) for every non-principal chi (explicit formula; zeros satisfy
  1-theta0 <= Re rho <= theta0). Pointwise this is only useful for moduli below X^(1/8).
- Lemma B (Bombieri–Vinogradov with a power saving and an extra modulus W): for Q <= x^(1/2-eps),
  sum_{m<=Q} max_{y<=x} max_a |pi(y; Wm, a) - li(y)/phi(Wm)| << (W/phi(W)) (x^(23/24) + W Q x^(1/2)) log^6 x.
  Small conductors (<= x^(1/24)) by Lemma A, large ones by the large sieve for primes. A fixed power of x is saved, which
  classical Bombieri–Vinogradov cannot give and which is needed because the population is sparser than any power of log.
- Use: proof14.md states its remainders per modulus and per forced divisor; those per-object statements do NOT follow from Z(7/8).
  Lemma 2.2 has to be replaced by an aggregated transfer (total remainder <= 2·max_D c(D)·sum_D max |E(y; WD, a)| with
  multiplicity c(D) <= exp(O(L^5 log L)) = X^(o(1))). With that the total remainder is again X^(0.999+o(1)) = o(population).

**Written proof (added later the same day).** `proof15.md` proves Lemma A, Lemma B, the aggregated transfer lemma T and the
multiplicity bounds M1–M3 line by line. A fresh referee (`verification/review-round15-proof.md`) found it sound, with two cosmetic
remarks (write 2 <= y <= x in Lemma B; make two implicit facts explicit in Lemma M3). The three classical theorems (explicit
formula, zero counting, Vaughan's large sieve inequality) are cited from memory, not re-checked against the books.

**Not done.** Rounds 5–10 (Chen head, switched product
sequence) are not checked; and everything rests on an unexamined external claim.
