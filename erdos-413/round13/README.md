# Round 13 (scouting only) — eps = 1/2: change the population, not the bookkeeping

Claude alone, 1 January 2027. **Heuristic model computation, not refereed, not a result.**

eps = 1/2 means omega(n-k) <= 2k: reserves 3, 4, 6, 8, 10 at shifts 1..5. Round 12 showed that in the present
population (first shifts X^(1/36)-rough) the model failure probabilities of shifts 1 and 2 alone exceed 1.

`rough.py`: same model, but the roughness exponents E_k of the first five shifts are free subject to sum E_k <= 1/2
(the block-budget constraint stated in Codex reply 413-06, sec. 9.4). Best sums over five shifts:

| eps | model truth | parity floor (renormalised) | at 1/E_k |
| --- | ---: | ---: | --- |
| 1/2 | 0.140 | 0.257 | 4, 6, 20, 48, 64 / 3.5, 8, 20, 48, 64 |
| 2/5 | 0.036 | 0.068 | 3.5, 8, 20, 48, 64 |
| 1/3 | 0.000 | 0.000 | 4, 7, 16, 36, 48 |

Reading: if a population with n-1 free of primes below about X^(1/4) and n-2 below about X^(1/6..1/8) can be given a
positive lower bound, failures become rare and a plain union bound would do; "compounding" is then not needed.
The whole difficulty moves to the LOWER-BOUND sieve for that population (dimension 1 on (X^(1/6), X^(1/4)], dimension 2
below, ...). The present block sieve is far too lossy for this (round11/scout.py estimated 3.6 for eps = 1/2).
Open: does such a lower bound exist unconditionally, and with what constant.

## Second pass (same night): can eps = 1/2 actually be certified? — No, not with what we have

All heuristic / floating point, not refereed.

1. **Expected count.** Heuristically the number of n <= X with omega(n-k) <= k/eps for all k is
   X·exp(-(eps/4 + o(1))(log log X)^2) (product over k <= eps·L of the Poisson tail P(omega <= k/eps), L = log log X;
   eps = 1 gives the known 1/4). So the set is inherently sparse: any proof needs moduli far beyond (log X)^A.
   This is why a route through primes (n-1 prime) needs GRH, as in rounds 5–10.
2. **Unconditional route (integers).** Making n-1 rough enough that omega(n-1) <= 2 is automatic needs roughness above
   X^(1/3) at shift 1 and a genuine two-dimensional lower-bound sieve for shifts 1–2. With the elementary product
   inequality (f1·F2 + F1·f2 − F1·F2, linear sieve functions) the lower bound is already negative at
   (1/3, 1/12) and only 0.2 at (1/4.5, 1/8), before any other shift is paid for. Not certifiable this way.
3. **GRH route without Chen weight** (n-1 prime, shift 2 only charged: omega(n-2) <= 4). `grh.py`: the model sums
   depend entirely on the roughness budget B left for shifts 2..6 at level 1/2:
   B = 1/4: truth 0.08, floor 0.15; B = 1/8: 0.38 / 0.58; B = 1/16: 0.80 / 1.04.
   The round-1 block sieve, transplanted to level 1/2, has B around 0.1. So eps = 1/2 under GRH is borderline,
   eps = 2/5 and 1/3 under GRH look comfortable. None of this is certified.
   (The existing GRH tables of rounds 8–10 only give eps = 3/16 because they pay for a Chen weight at n-2, which
   eps <= 1/2 does not need.)
4. **Are better positive weights available?** `lp.py`: linear programme for the cheapest non-negative divisor weight
   (single primes, pairs, triples) for {Z >= h} at E = 1/36 with an ideal sieve. Result: 1.16–1.21 (h = 3),
   0.82–0.85 (h = 4), 0.47–0.51 (h = 5), 0.29 (h = 6); the gain over what the certificate already uses is a few
   percent and shrinks as the grid is refined. So positive weights are essentially exhausted; the gap to the parity
   floor (0.65 at h = 4, 0.35 at h = 5) can only be closed with SIGNED weights, i.e. lower-bound information.

**Bottom line.** eps = 1/2 was not obtained. The most promising certified targets are, in order:
(a) GRH + primes at n-1 + block sieve + charges (no Chen weight): eps = 1/3 or 2/5;
(b) unconditional eps = 2/7 via a signed (Bonferroni-type) correction at shift 1.
