# Erdős problem #413 — a short note on AI-assisted partial results (1 January 2027)

Everything below was produced with AI systems (Claude, Codex) directed by a non-mathematician, and checked only by other AI
instances and by exact-arithmetic scripts. **No mathematician has read it.** It is offered as material to be checked, not as a
claim of priority. Repository: https://github.com/calmaetvince-tech/erdos-413-414

**Problem.** n is a barrier for omega if m + omega(m) <= n for all m < n. Second question: is there eps > 0 with infinitely
many n such that m + eps·omega(m) <= n for all m < n? The problem page credits Lau (arXiv:2604.15042) with a positive answer;
we did not find an explicit eps or a count there (we read the abstract and summaries, not the paper line by line).

**1. Unconditional: eps = 1/4.** At least X·exp(-(1/4+o(1))(log log X)^2) integers n <= X satisfy omega(n-k) <= 4k for all
1 <= k < n. Block sieve lower bound for a sparse population plus Selberg upper-bound charges for each shift; an exact-arithmetic
certificate (total 0.606 < 1). Files: `erdos-413/round11`, `erdos-413/certificates/eps_unconditional.py`.

**2. Conditional: eps = 1/3.** Assume GRH for Dirichlet L-functions. Then at least X·exp(-(1/4+o(1))(log log X)^2) integers
n <= X have n-1 prime and omega(n-k) <= 3k for all 2 <= k < n. Certificate total 0.915 < 1; written proof
`erdos-413/round14/proof14.md`. The proof uses GRH only through summed remainders, and goes through if GRH is replaced by a
zero-free half-plane Re s > theta0 < 1 for all Dirichlet L-functions (`erdos-413/round15/proof15.md`); such a half-plane with
theta0 = 7/8 is claimed in a 2026 OpenAI manuscript that we have not examined.

**3. First question: where it stops (no result).** Conditional on GRH the repository has n-1 prime, Omega((n-2)/2) <= 2, and
omega(n-k) <= k + 16 for 3 <= k < 19, exact from k = 19 (rounds 5–10, by Codex). Exactness at n-2 is a Sophie Germain-type
statement on a sparse set. A heuristic linear-programming model suggests that cancellation of lambda((p-1)/(2d)) over primes
p ≡ 1 (mod 2d), for d up to about X^(1/4), would suffice on that population (`erdos-413/code/explorations/parity_level_lp.py`).
This is a model, not a theorem.

**Known weak points.** All proofs are asymptotic with no explicit threshold. Referee reports are by AI instances
(`verification/`, 28 reports; one earlier round was found fatally wrong by them and withdrawn). Three classical theorems in
round 15 are cited from memory. Sections labelled "model", "diagnostic" or "scouting" are not refereed at all.

Corrections are welcome as GitHub issues.
