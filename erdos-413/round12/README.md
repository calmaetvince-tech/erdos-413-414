# Round 12 — "compound interest": where the cost of the certificate really comes from

Done by Claude alone, 1 January 2027; refereed by one fresh AI agent (`verification/review-round12-diagnostic.md`,
no fatal finding, wording fixes applied below). **A diagnostic, not a theorem.** Not read by a mathematician.

Question: the certificate adds the failure costs of the shifts (union bound). Would multiplying survival
probabilities ("compound interest") help, and where is the loss?

Three numbers per shift, for the population of the unconditional certificate (first five shifts X^(1/36)-rough):

- **model truth**: P(at least h prime factors) for a uniform X^E-rough integer (`truth.py`; standard model, not a
  proved asymptotic for the actual population). At E = 1/36 the number of prime factors is distributed
  0.0495, 0.1759, 0.2734, 0.2508, 0.1538, 0.0675, 0.0222, 0.0056, … (mean 3.61; reproduced independently by the referee).
- **parity floor**: max(2P(Z>=h, even), 2P(Z>=h, odd)) — no charge built only from divisor-sum (type I) data on integers
  can go below it (Selberg–Bombieri model; rigorous only under an Elliott–Halberstam-type hypothesis for Liouville;
  not known to be attainable; a limit of the METHOD: switching with Bombieri–Vinogradov undercuts it at level 1/2).
- **certified charge** from `cert_graded.py`.

Sums over shifts 1–8 (add 0.027 fixed):

| eps | model truth | parity floor | certified | product of survival (truth) |
| --- | ---: | ---: | ---: | ---: |
| 1/4 | 0.257 | 0.366 | 0.579 | 0.744 |
| 2/7 | 0.531 | 0.695 | 0.988 | 0.484 |
| 1/3 | 0.599 | 0.797 | 1.155 | 0.450 |
| 2/5 | 1.054 | 1.302 | 2.080 | 0.164 |
| 1/2 | 1.381 | 1.710 | 2.618 | 0.101 |
| 2/3 | 2.412 | 2.833 | 6.242 | 0.005 |

Reading:

1. Up to eps = 1/3 parity does not forbid a union-bound proof (floors sum to 0.82 with the fixed term). The present loss
   is per shift: charges are 1.8–2.2 × the model truth and 1.4–1.6 × the floor. At reserve 4 the charge is literally the
   first-moment bound (log 36 − 35/36)/3 = 0.870 plus 2.8% sieve loss. Whether charges near the floor exist is open.
2. eps = 2/7 needs the shift-1 charge to drop from 0.8948 to below about 0.880 (1.7%); floor 0.648. Not excluded; not shown
   (the adaptive witness of round 11 gave no gain at reserve 4).
3. From eps = 2/5 on, the model probabilities of shifts 1 and 2 alone sum to more than 1 (0.775 + 0.250). So a union bound
   over THESE events, for the UNIFORM measure on THIS population, cannot work whatever the per-shift bound. Ways out:
   (a) multiply survival (needs joint information on two shifts); (b) a rougher population at the first shifts;
   (c) a non-negative reweighting favouring few large prime factors at shifts 1–2; (d) fix the factorisation type of
   one shift and sieve the others (Chen/switching, level 1/2 — what the GRH rounds do).
4. At eps = 2/3 the floor at shift 1 is exactly 1: the parity wall, seen again from this side.
