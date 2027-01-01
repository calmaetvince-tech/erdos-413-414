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
