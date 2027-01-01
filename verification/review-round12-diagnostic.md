(A) CORRECT. Formula, normaliser and all ten E=1/36 values reproduced by an independent method; it is a model (Hardy-Littlewood-type) marginal, not a theorem about the certificate's population.
(B) LEGITIMATE BUT CONDITIONAL, AND A LIMIT ON THE METHOD ONLY. Valid floor for charges built from divisor-sum (type I) data on integers; rigorous only under an Elliott-Halberstam-type hypothesis for the Liouville twist at level > 1/2; not known to be attainable; does not bind arguments using Bombieri-Vinogradov for primes/almost-primes (switching).
(D) (i) numbers right, wording overreaches ("not the bottleneck" assumes an unproved attainable floor); (ii) right only with the stated qualifiers (this population, these events, unweighted) - "no union-bound argument whatsoever" must keep them; (iii) plausible, not demonstrated ("should suffice" -> "is not excluded").

# Review of the round-12 diagnostic (truth.py, floor.py)

Work files: /home/claude/reviews/v12/work/chk.py (my recomputation). Nothing in /home/claude/r12 or /home/claude/erdos-413-414 was modified.

## Findings

1. OK - formula (A). #{m <= X, exactly j prime factors, all > X^E} ~ (X/log X) J_j/j! is right: ordered j-tuples divided by j!, the last prime is counted by pi(X/P) ~ X/(P (1-s) log X), and the condition s <= 1-E is exactly "last prime > X^E". Equivalent form: J_j = (mu^{*j})(1) with mu = du/u on [E, inf). The normaliser sum_j J_j/j! = omega(1/E)/E = e^-gamma/E (Buchstab omega(36) = e^-gamma to many digits) is right.

2. OK - independent recomputation. I did not use FFT convolution. I used the recursion t f_j(t) = F_{j-1}(t - E), F_{j-1} = integral of f_{j-1}, f_1 = 1/t on [E, inf) (F_1 exact = log(t/E)), grid aligned to E, two resolutions. Results at E = 1/36:
   - normaliser 20.212541 (theory 20.212541);
   - j=1..10: 0.0495 0.1759 0.2734 0.2508 0.1538 0.0675 0.0222 0.0056 0.0011 0.0002 (claimed 0.0676 at j=6: last-digit rounding only);
   - exact closed form j=2: log(35)/20.2125 = 0.17590;
   - mean 3.6111; P(Z>=3) = 0.7746, P(Z>=4) = 0.5012, P(Z>=5) = 0.2504 (claimed 0.2505);
   - parity is balanced to 1e-9 (even 0.5000, odd 0.5000).
   Blocks 2, 3, 4 normalisers also match e^-gamma * 36 q^b to 7 digits.

3. MINOR - status of (A). It is the standard model: shift k uniform among X^E-rough integers. For the certificate's actual population (many shifts sieved jointly, prescribed small primes, Bonferroni lower-bound weights, sieve budget about 0.986 of the level) the marginal is not a proved asymptotic; it is what Hardy-Littlewood-type uniformity predicts. The scripts say "standard model"; any write-up should keep that word.

4. OK with caveats - (B), what it precisely is. The charge in cert_graded.py is: Jensen/Markov on the sum over ordered r-tuples of large primes dividing n-k with weight (i - s)_+, then each "d | n-k and the population conditions" count bounded by a Selberg upper bound (factor 200/199 / CDF[...]). I confirmed this by re-deriving the table in floating point: it reproduces Q[(0,3)], Q[(0,4)], Q[(0,5)], Q[(0,7)] to 12 digits. So the charge uses only counts of integers in progressions (divisor sums, level < 1) and nonnegativity: it is of the parity-blind type. For such an argument the twisted weights a_n(1 + lambda) and a_n(1 - lambda), lambda = (-1)^{Z(n-k)}, pass the same tests, so the bound must also hold for them; that gives the floor max(2P(Z>=h, even), 2P(Z>=h, odd)).
   - Factor 2 and the even/odd split are correct here because parity is balanced among X^{1/36}-rough integers (finding 2), so the twisted measure has the same total mass. With a much rougher first shift (E near 1/3, say) parity is no longer balanced and the floor must be renormalised: 2P(Z>=h, parity)/(2P(parity)). This matters for the "make the first shifts rougher" route.
   - It is not an unconditional theorem: that the twisted sequence has the same type I data at level above X^{1/2}, on this sparse population, is an Elliott-Halberstam-type statement for the Liouville function. Correct label: "conditional limitation of the method / theorem in the Selberg-Bombieri model". The repo's own README (section 3g) already states this caveat; floor.py says "heuristic", which is acceptable.

5. NEEDS FIX - (B) is a floor for the method, not for the problem. It can be undercut by input that is not divisor-sum data on integers: fix the factorisation type of n-k (prime, or p1 p2 p3 ...) and sieve the OTHER shifts, using Bombieri-Vinogradov for primes/almost-primes in progressions (Chen's switching). With a fundamental-lemma sieve on the other shifts this gives near-asymptotic, two-sided marginals for one shift, with no factor 2 at that shift. Cost: level 1/2 instead of about 1 (the present sieve budget of about 0.986 would not fit), or GRH/EH. The diagnostic should say this explicitly, since it is the obvious alternative to "a better type I weight".

6. MINOR - attainability of the floor is unknown. 1 +- lambda is one witness; other parity-blind witnesses may give a higher floor for events like {Z >= 4}, and the available level is below 1. Treat the floor as a lower limit only. No reason was found that it could be violated by a type-I-only argument (short of failure of the equidistribution in finding 4).

7. OK - table (C). With my distribution and C.Q[(block,h)]/C.U (blocks 0,0,0,0,0,2,3,4 for shifts 1-8, checked against C.block):
   - eps 1/4: 0.257 / 0.366 / 0.579; products 0.744, 0.638
   - eps 2/7: 0.531 / 0.695 / 0.988; 0.484, 0.335
   - eps 1/3: 0.599 / 0.797 / 1.155; 0.450, 0.300 (claimed 0.299: rounding)
   - eps 2/5: 1.054 / 1.302 / 2.080; 0.164, 0.061
   - eps 1/2: 1.381 / 1.710 / 2.618; 0.101, 0.029
   - eps 2/3: 2.412 / 2.833 / 6.242; 0.005, 0.000
   Shift-1 charges 0.5517 (h=5), 0.8948 (h=4), 1.4348 (h=3) confirmed.

8. MINOR - reserves above 28. Table keys are h = 2..28. Only one case occurs in the table: eps = 1/4, shift 8, h = 32. floor.py does NOT set it to 0: it substitutes Q[(4,28)] = 4.1e-11 (a valid upper bound, negligible). truth.py does drop it (nan -> nansum), also negligible. No other (block,h) key is missing, so the `.get(..., 0)` default never fires. Separately: all sums stop at shift 8 and omit the fixed 0.027; shifts >= 9 are negligible for these eps, but "sum of floors < 1" should be read as 0.824 at eps = 1/3 and 0.722 at eps = 2/7.

9. MINOR - ratios in (i). Charge/truth at shift 1: 2.20, 1.79, 1.85 (claim 1.8-2.2: fine). Charge/floor: 1.56 (h=5), 1.38 (h=4), 1.59 (h=3); row sums 1.42-1.60. "About 1.4-1.5" is slightly low; say 1.4-1.6.

10. OK with a caveat - "only about 3% sieve loss at reserve 4". Recomputing the block-0 table with the Selberg denominators removed gives 0.8695 against 0.8948: 2.8%. But this is specific to h = 4: the share is 5.9% at h = 3, 6.8% at h = 5, 22% at h = 7. Also, without denominators the optimum sits at the edge of the truncated range (i = 3018 of 3600), a truncation that the sieve level itself forces, so 2.8% is a lower estimate of the sieve-related part. At h = 4 the charge is literally the first-moment bound (optimal r = 1): P(Z>=4) <= integral (1-u) du/u / 3 = (log 36 - 35/36)/3 = 0.870. That is a crude inequality, which supports "the loss is in the weighted-subset step" for h = 4.

11. NEEDS FIX - conclusion (i) wording. Justified: even a floor-attaining type I charge would pass the union bound up to eps = 1/3 (0.824 with the fixed term), and the current loss is per-shift. Overreach: "the union bound is NOT the bottleneck" presumes charges near the floor exist. At eps = 1/3 one needs charges within about 1.24 x floor on average; current ones are 1.45 x; nothing shows this is reachable. Say: "parity does not forbid a union-bound proof up to eps = 1/3".

12. NEEDS FIX - conclusion (ii) wording. Correct arithmetic: at eps = 2/5 the first two model probabilities alone sum to 0.7746 + 0.2504 = 1.025 > 1. This rules out a union bound over THESE events for the UNIFORM measure on THIS population, whatever the per-shift bound. It does not rule out union-bound arguments in general: (a) a different population (rougher first shifts - the diagnostic says this); (b) a nonnegative reweighting of the same population favouring few large prime factors at shifts 1-2 (effectively a new measure; not mentioned); (c) different failure events. Also "joint two-sided information on several shifts" is the hard case only when two or more shifts need their full factorisation controlled; two-sided information for ONE shift jointly with roughness of the others is classical via finding 5. Keep the qualifiers whenever (ii) is quoted; "no union-bound argument whatsoever" without them is false.

13. MINOR - conclusion (iii). Numbers right: total 1.0150, i.e. the shift-1 charge must fall from 0.8948 to below about 0.880 (1.7%); floor 0.648, truth 0.501. That a better single-shift weight exists is plausible given finding 10, but the repo's own explore.py found no gain at reserve 4 from the adaptive one-prime witness, so "should suffice" is a hope. Say "is not excluded by parity and needs only a 1.7% gain".

14. OK - at eps = 2/3 the floor at shift 1 (h = 2) is exactly 1.000: consistent with the known parity wall there.

No FATAL findings.
