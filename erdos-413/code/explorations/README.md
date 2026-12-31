# Exploratory measurements (31 December 2026)

Measurements only, not theorems. Each was prompted by an analogy with another field and was run to see whether the analogy says anything testable about barriers. `barriers_all.txt` is a plain list of the barriers up to 10^9, one per line (not shipped; regenerate with the sieve in `../b.c`-style code).

| File | Question | Outcome |
| --- | --- | --- |
| `sf.py`, `sf2.py` | Diffraction: structure factor of 466,189 barriers in (4·10^8, 8·10^8], against Bernoulli models that only know the residue preferences | Bragg peaks at every prime (peak/N: 0.246 at 5, 0.129 at 7, 0.071 at 11, 0.049 at 13, 0.024 at 17, …), flat background. A model with residue biases for primes up to 199 reproduces the background level (0.905 vs 0.909) and variance (1.49 vs 1.58). Long-wavelength band slightly lower for real barriers (0.886±0.010 vs 0.915–0.921): about 2.5σ, not claimed. |
| `shape.c`, `an.py` | Large deviations: distribution of ω(n−k) for 1,088,389 barriers against 3·10^6 random multiples of 6, truncated at the constraint | n−1 prime and n−2 = 2^a·prime always; n−3 at its cap in 75% and n−4 in 48% of barriers; unconstrained from shift 6 on. Neighbours 3,4,5 and n itself carry **more** prime factors than the independent truncated prediction (means 2.75/3.36/2.95/4.81 against 2.70/3.18/2.51/4.36): the small primes excluded from n−1 and n−2 land there (5 divides n in 49% of barriers, n−4 in 34%, n−3 in 17%). Density among multiples of 6: 0.73% against 1.14% for independence. |
| `par.c` | Statistical queries: can residue counts separate odd from even Ω of (n−2)/2, for n ≤ 4·10^8 with n−1 prime and (n−2)/2 free of primes below 100 (882,133 odd, 815,704 even)? | After removing the trivial class q \| (n−2)/2: χ² = 21.5 on 24 degrees of freedom for q ≤ 13 and 18,652 on 20,266 for the 70 primes 101–499. No signal (slightly under-dispersed). |
| `dump.c`, `walsh.py` | Circuits: do low-degree functions of the binary digits see that parity (1,092,707 integers, stratified by size)? | Walsh degree 1, 2, 3 (1,350 tests): largest \|z\| 1.8, 2.7, 3.4, all below the chance maximum; mean z² 0.79, 1.01, 1.00. Majority, "contains 111", decimal digit-sum parity: \|z\| < 2. |

Also checked: the Legendre symbols between p = n−1 and the odd prime q in n−2 = 2^a·q are rigid (p is a square mod q always; (q/p) = (−1/p)(2/p)^a, 0 exceptions in 30,000 barriers). In that sample a = 1 in 49%, 2 in 25%, 3 in 12%, ≥4 in 14%.

## Asymmetric counters (31 December 2026, afternoon)

Same population as `par.c` (n-1 = p prime, s = (n-2)/2 free of primes below 100, n <= 4*10^8; `pop.bin` is written by `dump.c`). Question: is there any computable quantity that weighs "s prime" differently from "s = r*u"? Measurements, not theorems.

| File | Counter | s prime | s = r*u |
| --- | --- | --- | --- |
| `third.py` | Fermat test 2^(s-1) = 1 mod s (150,000 each) | 150,000 pass | 12 pass |
| `third.py` | a is a primitive root mod p, a = 2, 5, 7, 11, 13 | 0.4996, 0.6652, 0.3991, 0.4454, 0.5441 | 0.4980, 0.6635, 0.4004, 0.4438, 0.5439 |
| `third.py` | index of a mod p divisible by an odd prime (Hooley/Artin-type condition) | 0 (impossible) | 366 to 403 per base (prediction 381); 2,263 with six bases |
| `hooley.py` | the same, by size of the smaller factor r, with 1 / 6 / 50 bases (60,000 decoys) | - | r in 100-200: 0.82% / 4.6% / 30.6%; 400-800: 0.25% / 1.1% / 8.5%; 1600-3200: 0.04% / 0.2% / 2.2%; 6400-12800: 0.02% / 0.1% / 0.7% (law: about k/r) |
| `angles.py` | number of ways to write s as a sum of two squares, s = 1 mod 4 (3,000 each) | always 1 | 0 in 1,476 and 2 in 1,524 cases (mean 1.016, mean square 2.03) |

Reading: one-sided and two-sided asymmetries exist outside the sieve family, but the ones that can be summed fade exactly on products of two large primes (the Hooley-type condition detects a proportion about k/r with k bases), and the one that does not fade (the Fermat test) has no known summation. The two-squares counter has the same mean on both classes and differs only in its second moment, which is the divisor-function weight 2^omega in disguise; on rough s that weight is not computable to the required level (for unrestricted s it is the Titchmarsh divisor problem).
