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

## Moment equations and views in several dimensions (31 December 2026)

`mom.py`: in the preliminary population (s with no prime factor below X^0.096; unit = the normalising mass) Hardy-Littlewood/Buchstab predicts masses 0.5000, 1.1213, 0.9006, 0.3356, 0.0614, 0.0053, 0.0002 for s with 1, 2, ..., 7 prime factors (total 2.9244). The "moment equations" sum_j k^j N_j (weights tau_k) take the values 2.924, 20.387, 82.28, 251.1, 642.3, 1451 for k = 1..6; the parity twin (weights 1 + lambda) agrees with them to relative 1e-6, 2e-7, 3e-5, 3e-4, 4e-4, 1e-3. With the first K equations known exactly and only N_j >= 0 assumed, a linear programme allows prime mass in [0, 2.92], [0, 2.91], [0, 1.43], [0, 1.37], [0, 1.00] for K = 1..5 and forces it positive ([0.34, 0.95]) only at K = 6. (Floating-point LP; K = 7 is too ill-conditioned to report.)

`dims.py`: 400 primes s and 400 products s = r*u (r, u > 100), all with s = 3 mod 8, 2s+1 prime, 10^6 < s < 3*10^6.

| View | s prime | s = r*u |
| --- | --- | --- |
| 2D, points on the circle x^2+y^2 = s (`angles.py`, s = 1 mod 4) | always one representation | never one: none or two; same mean |
| 3D, points on the sphere x^2+y^2+z^2 = s, divided by 24 (= class number h(-s)) | odd in 400 of 400 | even in 400 of 400; mean h/sqrt(s) 0.3623 against 0.3649, same spread 0.110 |
| 4D, points on x^2+y^2+z^2+w^2 = s, divided by 8 (= sigma(s)) | exactly s+1 in 400 of 400 | never s+1; relative excess (r+u)/s: mean 0.0025, max 0.0100 |

Reading: every dimension separates the two classes exactly on individual integers (genus theory in 3D, Jacobi's formula in 4D), but in the quantities one can average the separation is either absent (2D mean, 3D size) or of relative size about 1/r (4D, like the Hooley-type condition).

`dims7.py` (same 400 + 400 integers, exact counts r_k(s) of lattice points on the sphere in k dimensions, from Jacobi-type divisor formulas for r_4, r_6, r_8 and r_5 = sum r_4(s - x^2), r_7 = sum r_6(s - x^2)):

| k | s prime | s = r*u |
| --- | --- | --- |
| 5 | 2^4 exactly divides r_5(s), 400 of 400; r_5/s^1.5 mean 14.866 | 2^5 divides r_5(s), 400 of 400 (exact power 5: 220, 6: 79, 7: 48, higher: 53); mean 14.823 |
| 6 | r_6(s)/s^2 = 20.00000 (spread 0) | 20.00000, spread 3.6e-4 |
| 7 | 2^3 exactly divides r_7(s), 400 of 400; r_7/s^2.5 mean 18.802 | 2^4 divides r_7(s), 400 of 400 (exact power 4: 220, 5: 79, 6: 50, higher: 51); mean 18.788 |
| 8 | r_8(s)/16 = s^3 + 1 exactly | relative excess mean 4.6e-8, max 9.7e-7 |

Pattern over k = 2..8: in odd dimensions the classes are separated exactly by a 2-adic property of the count (parity of the class number for k = 3, one more factor 2 for k = 5, 7) while the sizes agree; in even dimensions the counts themselves differ, by a relative amount of order 1/r, 1/r^2, 1/r^3 for k = 4, 6, 8.

## The second question of #413: barriers for eps*omega (31 December 2026, not reviewed)

erdosproblems.com/413 also asks for an eps > 0 with infinitely many n such that m + eps*omega(m) <= n for all m < n, i.e. omega(n-k) <= k/eps for all k. The page credits Lau (2026) with a positive answer, and with "m + omega(m) <= n for all m <= n - C" for some constant C. Two readings of our existing certificates give explicit values; both are new readings by Claude and have not been through review.

- `../../certificates/eps_unconditional.py`: the unconditional table of `cert_graded.py`, with tolerances floor(4k) - k capped by the table (3, 6, 9, 12, 15, 18, 21, 20, 19, ...), has cost 0.606 < 1. If the high-tolerance entries of that table are right, this gives infinitely many barriers for omega/4 (eps = 1/4), with the same count X exp(-(1/4+o(1))(log log X)^2). eps = 2/7 just fails (cost 1.015), eps = 1/3 costs 1.18, eps = 1/2 costs 2.64.
- `../../certificates/round9/eps9.py`: the GRH tables of round 9 (which also force n-1 prime) only reach eps = 3/16; they are tuned for small caps, not for this question.
- Theorem R' (exact from shift 5, unconditional) is an explicit instance of Lau's second statement with C = 5.

Where parity enters: for eps <= 1/2 no primality is required (omega(n-1) <= 2 is allowed); for 1/2 < eps <= 2/3 one needs n-1 prime and omega(n-2) <= 3, which a Chen-type argument can give; for eps > 2/3 one needs omega(n-2) <= 2, which is the parity barrier. So eps = 2/3 is the natural limit of sieve methods for this question, and eps = 1/2 the natural limit without any Chen-type input.

## Are failures at different shifts independent? (1 January 2027, measurement)

`indep_om.c` (writes `om.bin`) and `indep_an.py`: the 2,000,535 integers n = 60060 m <= 6.006*10^11 with n-1 prime; omega(n-k) for k = 2..22 (sieve, spot-checked against direct factoring). "Failure" at shift k is the proxy event omega(n-k) >= t_k with t_k the smallest threshold of frequency at most the target. At this height the real failure events of the theorems never occur, so this only tests the dependence structure.

| regime | sum of the 20 risks | union bound 1 - sum | product of (1 - p_k) | actual frequency of "no failure" | pairwise ratio P(both)/(p_j p_k), mean [min, max] |
| --- | ---: | ---: | ---: | ---: | --- |
| rare | 0.128 | 0.872 | 0.8794 | 0.8772 | 0.69 [0.27, 2.83] |
| common | 1.496 | -0.496 | 0.2109 | 0.1839 | 0.91 [0.85, 1.46] |

With the extra condition omega(n-2) <= 3 the numbers are 0.132 / 0.868 / 0.8763 / 0.8739 and 1.519 / -0.519 / 0.2058 / 0.1788. Reading: the events are close to independent with a mild negative association (joint failures 10-30% rarer than the product), so the survival frequency is about 87% of the product when the union bound is already negative. All certificates in this repository use the union bound.

## Parity along shifted primes (1 January 2027) — `chowla_shifted_primes.py`

S(x) = sum over odd primes p <= x of lambda((p-1)/2), lambda = (-1)^Omega. Measured: S = 20, -131, 159, 568, 3373 at
x = 1e4, 1e5, 1e6, 1e7, 5e7 (S / sqrt(pi(x)) = 0.57, -1.34, 0.57, 0.70, 1.95): square-root cancellation, like a fair coin.
The statement S(x) = o(pi(x)), with uniformity in residue classes, is the "second, summable equation" that the sieve
lacks at n-2 (a Chowla-type statement for shifted primes). Measurement only. Literature (checked 1 Jan 2027, abstracts/summaries only): for lambda(p+1) the statement is called a folklore
conjecture (Wang–Yi, arXiv:2609.14492); Lü–Wang–Wu (arXiv:2610.20242, preprint, Nov 2026) announce an unconditional proof of
sum_{p<=x} mu(p+2) = o(pi(x)). That is qualitative (no uniformity in residue classes), so it does not give what the sieve at n-2
would need (the same cancellation for p ≡ 1 mod d, uniformly for d up to a power of x), but it is the first crack in this wall.

## How much parity information would be enough? (1 January 2027) — `parity_level_lp.py`

A "partial identification" linear programme (heuristic model, not a theorem). Unknown: a non-negative measure on the
factorisation types of s = (n-2)/2 (all prime factors >= X^0.1, exponents on a grid). Known exactly: the ordinary divisor
statistics for d <= X^0.5 (what GRH gives) and, as the hypothetical new input, the parity-twisted statistics
sum lambda(s)·[d | s] for d <= X^theta, both set to their Hardy–Littlewood values. Output: the largest composite mass compatible
with the data, relative to the truth (the certificate of round 7 needs a ratio <= 1.119), and the least possible prime mass (truth 0.5).

| parity level theta | none | 0 (global only) | 0.10 | 0.20 | 0.24 | 0.26 | 0.30 | 0.40 | 0.50 |
|---|---|---|---|---|---|---|---|---|---|
| ratio, grid 50 | 1.201 | 1.201 | 1.201 | 1.129 | 1.106 | 1.091 | 1.064 | 1.019 | 1.002 |
| ratio, grid 60 | 1.219 | 1.219 | 1.219 | 1.141 | 1.124 | 1.114 | 1.078 | 1.032 | 1.015 |
| min prime mass (grid 60) | 0 | 0 | 0 | 0.188 | 0.236 | 0.263 | 0.353 | 0.469 | 0.500 |

Reading: without parity data the model reproduces the parity witness (1.20 = 2.73/2.27). A global parity statement alone
(theta = 0) changes nothing, and nothing happens below theta = 0.1 (no divisors exist there because s is rough). From
theta ≈ 0.2 primes are forced; the 1.119 needed by round 7 is reached at theta ≈ 0.22–0.26. So the measurable target is:
**cancellation of lambda((p-1)/(2d)) over primes p ≡ 1 (mod 2d), on the population, for d up to about X^(1/4)**,
with errors small compared with the population. Idealisations: exact equalities, exact roughness, coarse grid.

## Where does the "tolerance 16" of the GRH rounds come from? (1 January 2027) — `middle_shift_diagnostic.py`

Round 10, schedule W, cap 16, exact from shift 19 (the script reproduces the certificate's own accounting: sum of certified charges
0.0386 + tail against the head 0.0488 of the population mass 2.749; minimal passing cap 16). Model truth: shift in slot s is
X^(1/(4129·1.9^s))-rough, number of large prime factors = Poisson(log(1/(36E))) + model law at X^(1/36). Heuristic.

- Mean number of large prime factors of a neighbour in slots 0..3: 8.35, 9.0, 9.64, 10.28. The population is barely cleaned,
  because the Chen head uses almost the whole level (0.486 of 0.5).
- Certified charges are 16–23 times the model failure probabilities at the reserves actually used (deep tail).
- Yet the minimal cap would be: 16 (certified) → 12 (model-true charges, same head) → 11 (and the true prime share 0.171 instead
  of the certified head 0.0488) → 10 (and product instead of sum).
Reading: neither the union bound (1 step) nor the head (1 step) nor even the factor-20 loss in the charges (4 steps) is the main
cause. About 10 of the 16 are forced by the population itself: with roughness X^(1/4129) a neighbour typically has 8–10 large prime
factors. Lowering the tolerance substantially needs a rougher population at the middle shifts, i.e. more sieve level than the
Chen head leaves — a budget problem, not a bookkeeping problem.

## Can the Chen head give up level to clean the middle neighbours? (1 January 2027) — `head_vs_level.py`, `head_vs_cleaning_tradeoff.py`

Head constant of the round-8/9 two-band Chen weight (a = 0.072, c = 0.2), recomputed with the repository's own `head8.report`
at smaller levels D (total level 0.5): D = 0.486: 0.132; 0.480: 0.087; 0.470: 0.002; 0.460: negative. So the head needs at
least 94% of the level just to stay positive, and the other neighbours can get at most about 6% (today 2.8%).
Along that short range the roughness only moves from X^(1/4129) to X^(1/1992) (mean number of large prime factors 8.35 → 7.6)
while the head shrinks from 0.132 to 0.011; the best-case cap (model-true charges) goes 12, 12, 12, 13, 14. No gain.
(The band parameters were not re-optimised for each D; heads at D < 0.486 are for the fixed weight.)
Reading: with a Chen-type head at level 1/2 the tolerance of the middle neighbours cannot be removed by re-splitting the level.
It needs level beyond 1/2, or a head that does not cost a linear sieve on n-2.

## Many partial XORs, embedded and fed to learners (1 January 2027) — `partial_xor_learning.py`

40,000 primes s and 40,000 products s = ab of two primes (a, b > 1000), all with 2s+1 prime, s in [10^12, 2·10^12].
Features: the 41 bits of s, and 150 "partial XORs" = Legendre symbols (s/l) for the first 150 odd primes l (each is the parity of
the number of prime factors of s that are non-residues mod l). Learners: logistic regression, gradient-boosted trees, a 2×128
neural net. Test accuracy on 20,000 held-out numbers (chance 50%, one s.d. 0.35%): between 49.0% and 50.1% in all nine runs,
while the net memorises the training set (up to 99.8%). Control: the same net learns a visible XOR of three symbols to 100%.
A first run had 60% for the trees: a leak (factors a below the feature primes give symbol 0, i.e. divisibility); fixed by a > 1000.
Reading: periodic partial parities carry no information about the total parity on rough numbers, as the theory predicts.

## Sign triplets around n ("structure invariants") (1 January 2027) — `sign_triplets.py`

1,270,582 primes p < 2·10^7. Target: lambda((p-1)/2). Partners: lambda at p+1, (p+1)/2, p±2, p±3, p±4, p-6, 2p±1, 2p+3.
298 products of the target with one, two or three partner signs: largest |z| = 3.25, median 0.70 (chance: about 3.3 and 0.67).
On the sifted set ((p-1)/2 with no prime factor <= 50): 56,025 primes against 56,031-ish decoys (55,031 products of two primes);
298 tests whether a sign or a product of two or three signs differs between the two classes: largest |z| = 2.94, median 0.82.
Nothing. Unlike crystallography, where atomicity makes sign triplets biased, no coupling between the hidden sign and
neighbouring signs is visible; this is what Chowla-type independence predicts.

## The symbol between the two factors of a decoy, and two-square angles (1 January 2027) — `redei_symbol_and_angles.py`

150,000 decoys s = ab (a < b primes > 1000, s near 10^12) with 2ab+1 prime, and 150,000 control products without that condition.
Legendre symbol (a/b): mean +0.0007 (z = 0.27) for decoys, -0.0009 (z = -0.35) for the control; no tilt, also not within a mod 4.
For a, b ≡ 1 (mod 4) (37,551 pairs): angles of the vectors (x,y), (u,v) with a = x²+y², b = u²+v², angle differences and sums,
their products with (a/b), and the cross-term symbol ((xv-yu)/b) of Burde's quartic law: 19 tests, median |z| 0.65.
Two apparent signals, cos(4·angle a) and cos(8·angle a) at z = -4 and -5, appear identically in the control (-3.7, -6.4): an
artefact of the sampling (the smaller factor is drawn log-uniformly, so small primes a repeat many times and the z-scores of
functions of a alone are inflated). Nothing distinguishes decoys with 2ab+1 prime from arbitrary products.

## What single extra feature covers the gap? (1 January 2027) — `what_covers_the_gap.py`

Same two classes (20,000 each). The 191 blind features give 49.5%. Adding one feature at a time (logistic regression):
Euler's criterion on p = 2s+1: 49.5%; one modular squaring: 49.5%; 20 squarings: 49.5%; 39 of about 40 squarings
(low bit of 2^((s-1)/2) mod s): 49.3%; the complete Fermat test 2^(s-1) ≡ 1 (mod s): 100.0%.
All or nothing: the information appears only when the whole modular exponentiation is carried out and compared exactly.

## The tolerance ladder (1 January 2027) — `tolerance_ladder.py`

n with omega(n-k) <= k + c for all k. Counts up to 10^8: c = 0: 200,202; c = 1: 11,327,992; c = 2: 53,107,075; c = 3: 87,444,101;
c = 4: 98,347,136. Share with n-1 prime: 1.000 (c = 0), 0.169 (c = 1). At this size almost every n passes for c = 4; the theorems
are asymptotic, where the typical omega tends to infinity and all these sets become sparse.
Status: c = 4 is proved unconditionally (tolerance-4 theorem, round 1); c = 1, 2, 3 are open but need no primality at n-2
(for c = 1: omega(n-1) <= 2 and omega(n-2) <= 3, which Chen-type information allows), so they are not parity problems;
c = 0 is Erdős's question and is. A "shifted barrier on average over h" is NOT a useful intermediate: the rule itself pins the
constraint omega(n-2) <= 2 at distance 2, so moving the "2 × prime" elsewhere does not produce a barrier-like object.
