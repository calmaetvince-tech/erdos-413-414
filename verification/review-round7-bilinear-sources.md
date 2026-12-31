(1) BI sufficiency: CORRECT as a deduction (GRH + BI => >= 0.0235 M [X] / 0.0105 M [V] primes s with the full graded tail), but BI is a restatement of the conclusion, not a Type II hypothesis; R needs a sharper definition.
(1c) BI vs expected truth: CONSISTENT (BI is true if Hardy-Littlewood holds on this population). Expected C_*/M = 2.2673; allowed 79/32 + .07 = 2.5388; margin 0.2715. Full composite mass 2.4243, primes 0.5000, total S = 2.9243 (certified S in [2.9189, 2.9296]).
(2) Hypotheses comparison (GRH; GRH+EH; GEH; fixed-form HL; uniform two-form HL + GRH): all five assessments CORRECT; the Polymath8b description is accurate and suitably hedged. One point is understated (finding 9).
(3) Sources: all nine external citations exist and are described correctly; two MINOR bibliographic slips (Bourgain is paper "II"; Xylouris/Maynard dates are arXiv vs journal). No wrong citation.
(4) full-barriers.md: deduction CORRECT in outline; hypothesis explicit, does not assume the conclusion, but is very strong (about 10 loglog X simultaneous primes, constant-factor upper bounds to modulus X^(1/2)). Upper bound is the repository's own UPPER-BOUND.md, not new.
(5) Task C: counts REPRODUCED exactly (46,741 / 24,132 / 12,586 / 14,003); singular-series independence of a CONFIRMED; the O(sqrt X log^2 X) bound is correct (in fact O(sqrt X)).

# Referee report: v7 bilinear.md, full-barriers.md, sources.md

Working files: /home/claude/reviews/v7bilinear/work/buch.py (Buchstab solver, expected values), countc.py (independent counts). Nothing under /home/claude/v7 was modified; author scripts were rerun in a copy (work/v7copy).

Units: everything below is in units of M (round7.md Setup). One unit of "X/log X-type density" for s corresponds to M/2, because M carries the factor 2 e^gamma eta.

## Numbers behind (1c)

Own solver for (u w(u))' = w(u-1), w = 1/u on [1,2], step 1e-4, cross-checked by direct quadrature and by a separate recursion for each delta_j.

| quantity | expected under HL | what the note uses |
|---|---:|---:|
| primes s (delta_1/2) | 0.5000 | to be bounded below |
| composites, least factor in [X^.096, X^.100] | 0.1170 | U(.100) = 0.1229 (sieve bound) |
| composites, least factor in (X^.100, X^.480) = C_* | 2.2673 | BI allows 2.5388 |
| composites, least factor >= X^.480 | 0.0400 | V(.480) = 0.1648 (switched sieve, loses 2/D = 4.1) |
| total | 2.9243 = 1/(2 e^gamma eta) | S_- = 2.9189, S_+ = 2.9296 |

Formula: C_*/M = (1/2) * integral over alpha in [.1,.48] of w(1/alpha - 1) d alpha / alpha^2 = (1/2) [t w(t)] from 1/.48 to 10 = (1/2)(5.61459 - 1.08004) = 2.26728. Proportion of S that is prime: eta / w(1/eta) = eta e^gamma = 0.17098, so primes = 0.17098 * 2.9243 = 0.5000. Primes + composites = S closes to 1e-9.

By number of prime factors j, in-range part of C_*: j=2: 1.0586, j=3: 0.8529, j=4: 0.3013, j=5: 0.0507, j=6: 0.0038, j>=7: 0.0001. Even j total 1.3636, odd j total 0.9037.

Full-simplex check of the benchmark: (1/2) sum_{j=2..10} delta_j(.096) = (w(u) u - 1)/2 at u = 1/.096 = 2.42427 (recursion: 2.42436), below 79/32 = 2.46875. delta_2 = log(.904/.096) = 2.2425, delta_3 = 1.8011 (inside regression.py's bracket 1.7986 to 1.8041).

## Findings

1. OK. Final inequality and logic direction. Good primes >= S - (tail failures on S) - (composites in S), and composites <= U(.100) + V(.480) + C_*. An UPPER bound on C_* is what is needed. Recomputed: X: 2.918874 - 0.068987 - 0.122915 - 0.164754 - 2.46875 = 0.093468; V: 2.918982 - 0.082047 - 0.122910 - 0.164748 - 2.46875 = 0.080527. These equal check.py's `low - bad - l - h - 79/32` (rerun: 93468128611, 80526629159). After the .07 allowance: 0.0235 (X), 0.0105 (V). V clears the claimed .010 by only 0.0005.

2. OK. Least-prime-factor decomposition. Every composite s in S is uniquely m*v with m = P^-(s), v > 1, P^-(v) >= m; "v >= m" is there only to exclude v = 1 and is implied otherwise. Squares cannot occur (s = 5 mod 6 is 2 mod 3). For m >= X^.480 the cofactor is a single prime (three factors would exceed X^1.44), so V(.48) covers it; m in [X^.096, X^.100] is covered by U. Boundary exponents are covered by the closed ranges of U and V. Repeated factors inside C_* only enlarge an upper bound.

3. NEEDS FIX. Definition of R. (a) S is a sum over assignments; BI must say R(s) is the number of assignments for which the conditions hold (or state that the assignment is unique for each n). (b) BI is two hypotheses, one per schedule; say so. (c) Exponents .100/.480 are relative to X, not s; harmless but unstated. (d) The paragraph beginning "Equivalently sum dyadic boxes ... up to constant factors" is not an equivalence: a hypothesis with a sharp constant cannot be restated up to constant factors. Keep C_* as the definition and mark the box discussion as commentary.

4. OK. Benchmark derivation (paragraph "PROVED (benchmark bound)"). D_j'(u) = D_{j-1}(u-1)/(u-1) reproduces my independent values; w = sum D_j/u is Buchstab's function; max of w on [2, infinity) is 0.56714 at u = 2.763 < .57; the tangent argument (log(1/.57) = 0.5621 < .57) and the propagation by (u w)' = w(u-1) <= .57 for u >= 3 are right. 79/32 = (.57/.096 - 1)/2 holds exactly.

5. OK, key result (1c). Expected C_*/M = 2.2673 < 2.5388. BI is on the true side with margin 0.27; the conditional theorem is not vacuous. Under the expected values the bound would give primes >= 0.295 (X) against the true 0.5.

6. NEEDS FIX (presentation, not validity). BI is the conclusion in other words. S is known to within 0.011, so "C_* <= 2.5388" is the same as "primes + two end bands >= 0.385". It is implied by "primes >= 0.385 M" and implies "primes >= 0.02 M". The note half-admits this ("close in content to prime detection"); the README line "sufficient bilinear ranges" oversells it. Moreover the bands add nothing: the hypothesis "all composites of S number at most 2.84 M" (truth 2.4243) is logically weaker than BI (BI plus the proved U, V gives 2.827) and suffices by the same line. Recommend stating that version and dropping the Type II vocabulary.

7. OK/NEEDS FIX. Can current technology reach BI? No.
   - Parity witness, quantified: weights 1 + lambda(s) (even number of prime factors doubled, odd removed) give C_* = 2 * 1.3636 = 2.727 > 2.5388 and zero primes. Any argument blind to parity (all Type I data, at any level, including EH) cannot prove BI.
   - Sieve upper bounds: the only available bound is the trivial C_* <= S_+ = 2.93. Switching (sieve 2mv+1 with mv known) loses 2/theta: factor 4.1 at level .486, factor 2 even at level 1; forced-prime sieving of v to X^alpha gives 1/(alpha(D - alpha)) density, integrating to about 11. BI needs 1.12 times the truth; no upper-bound sieve gets within a factor 2.
   - Type II: for A = {s : 2s+1 prime} no bilinear range is known at all. Cauchy-Schwarz in v leads to counting v with 2 m1 v + 1 and 2 m2 v + 1 both prime, itself a binary problem. Dispersion results (Fouvry; Bombieri-Friedlander-Iwaniec, level 4/7 for fixed residue with well-factorable weights) need a smooth inner variable; they raise the Type I level and would shrink U, V and T, not touch parity. For m > X^(1/3) the sum is literally #{p1 p2 : 2 p1 p2 + 1 prime}, the configuration Chen's theorem cannot separate.
   - A one-sided bound is not usefully weaker than an asymptotic here: on a set of known total size an upper bound for composites is a lower bound for primes.
   The note should say plainly: BI is as strong as a positive-proportion Sophie Germain statement on this population.

8. MINOR. Sparsity. M = X exp(-(1/4+o(1)) L^2) is below X/(log X)^A for every A. The "expected truth" of BI therefore needs HL with relative accuracy exp(-L^2/4) uniformly over the CRT/assignment moduli (X^o(1)) and block expansions. The note's remark that fixed log-power errors "fail a direct comparison with M/X" is correct and important; it should be attached to BI's plausibility too.

9. OK. Named hypotheses. GRH: gives Type I and the switched estimate, not BI (correct). GRH + EH: longer prime AP range, still parity-blind, and classical EH saves only log powers (correct). GEH: distributes alpha*beta in progressions, i.e. a level for the product sequence mv; primality of 2mv+1 remains (correct). Polymath8b: the paper's abstract and introduction say that Selberg's parity argument is adapted to show H_1 <= 6 is the limit of purely sieve-theoretic reasoning, a statement about a class of arguments and not about what GEH implies; EH[theta] is its Claim 2.2 and GEH[theta] its Claim 2.6, with the Siegel-Walfisz condition (7) on beta, ranges x^eps << N, M << x^(1-eps), error x log^-A x. The author's wording ("not a proof of independence from GEH") matches. Section 8's text itself was beyond the portion of the PDF I could read; the section number and role are confirmed from the introduction only. Fixed-form HL: error o(X/log^2 X) dwarfs M, so insufficient (correct). Uniform two-form HL + GRH: deduction checked (local factors, M/2 by Mertens, (1 - Delta E)/2 - T > 0 since T <= 0.083); it proves the graded conclusion only. Understated: this hypothesis is a Sophie Germain asymptotic in progressions with exp(-L^2/4) relative accuracy, strictly stronger than infinitude of Sophie Germain primes.

10. Sources (all verified by fetching arXiv pages or search listings).
   - Friedlander-Iwaniec, "The polynomial X^2+Y^4 captures its primes", Ann. of Math. 148 (1998) 945-1040, arXiv math/9811185. OK. Obstacle (x = 1 slice not available): valid.
   - Heath-Brown, "Primes represented by x^3+2y^3", Acta Math. 186 (2001). OK. Obstacle valid.
   - Fouvry-Iwaniec, "Gaussian primes", Acta Arith. 79 (1997) 249-287. OK. Obstacle valid (needs fixed second coordinate; only relevant to j = 2).
   - Heath-Brown and Xiannan Li, arXiv:1504.00533, "Almost prime triples and Chen's theorem": Theorem 1 gives >> x/log^3 x primes p <= x with p+2 = P_2, p+6 = P_76. OK as cited. (The "a^2+p^4" paper is a different one and is not what is cited.) Section 3.1 (7)-(9) are the linear sieve formulas and Proposition 1 is the vector sieve, as described.
   - Maynard, "Primes with restricted digits", arXiv:1604.01041 (2016; v2 Oct 2019). OK. Obstacle valid.
   - Bourgain, arXiv:1307.0398 (July 2013): the title is "Prescribing the binary digits of primes, II"; r < cn prescribed digits, asymptotic. MINOR: add "II". Obstacle valid (fixes v_2(p-1) only).
   - Xylouris, "On Linnik's constant", arXiv:0906.2749 (2009): L = 5.2. OK. Obstacle valid.
   - Runbo Li, arXiv:2508.18285, "An average Brun-Titchmarsh theorem and shifted primes with a large prime factor" (Aug 2025, v3 Oct 2025): P^+(p-1) > p^0.679 for infinitely many p. OK. Obstacle valid (cofactor < p^.321, not a power of 2).
   - Ford-Maynard, "On the theory of prime producing sieves", arXiv:2407.14368 (July 2024). OK. Their abstract states that a substantial Type II range is necessary for any non-trivial lower bound, which supports finding 7 and could be quoted in bilinear.md.
   - Polymath, arXiv:1407.4897 (2014). OK, see finding 9.
   Links: [FI](https://arxiv.org/abs/math/9811185), [HB](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6604-11511_2006_Article_BF02392715.pdf), [Fouvry-Iwaniec](https://geodesic.mathdoc.fr/articles/10.4064/aa-79-3-249-287), [HB-Li](https://arxiv.org/abs/1504.00533), [Maynard](https://arxiv.org/abs/1604.01041), [Bourgain](https://arxiv.org/abs/1307.0398), [Xylouris](https://arxiv.org/abs/0906.2749), [R. Li](https://arxiv.org/abs/2508.18285), [Ford-Maynard](https://arxiv.org/abs/2407.14368), [Polymath](https://arxiv.org/abs/1407.4897).

11. OK. full-barriers.md, lower bound. Checked: F_i integral (i | W_*, exponent strictly larger than v_l(i)); no roots at l <= w; one root at an assigned prime; H distinct roots otherwise; g(l) = (1 - 1/l)/(l - H); empty mass X exp(-HL + o(L^2)); assignment sum gives -10 L^2 + 9.75 L^2 = -L^2/4; recoverability; violation at k > H needs floor(k/2) primes above w; the Markov step (at least 1/3 of r-subsets have product <= sqrt X); refinement mass with compulsory assignments T and the 1.1^|T| refill bound (|T| <= sum r_i = O(L^2), so the fresh-prime mass stays L - o(L)); ratio 1.2 L/(h - r + 1) <= 0.36; geometric sum o(J_0). Result (1/2 - o(1)) J_0 barriers.

12. NEEDS FIX (framing). Strength of the F hypothesis. It asks for (a) a lower bound J/2 for about 10 loglog X simultaneous prime values on every base progression and (b) upper bounds 2J for every refinement up to modulus X^(1/2+o(1)). It does not smuggle in the conclusion: the exponent 1/4 comes from the counting. But (b) with constant 2 is itself beyond sieves (an H-dimensional upper sieve loses about 2^H H! = exp(10 L log L), far more than the exp(-1.5 L) saving available), and (a) contains Sophie Germain-type statements. Say explicitly that only the aggregate forms are needed and that (b) is not a sieve bound. Compared with the repository: the earlier reply 413-01 section E ("PT413") assumes one prime K-tuple below the primorial P_{K+2} and gets only infinitely many barriers; F is quantitative and gives the sharp count. The repository README has no prior conditional count, so F is an addition, not a duplicate.

13. MINOR. F upper bound. Correct, and identical in method to /home/claude/erdos-413-414/erdos-413/UPPER-BOUND.md (weights t_i = i/L, Bonferroni at even order, mu = L^2/2, sum i log(L/i) = L^2/4). Label it as the existing result rather than "PROVED" afresh. Parameters differ harmlessly (Z = X^(L^-4), R >= 100 L^2; R log Z = 100 log X / L^2 = o(log X)).

14. OK. Task C. Independent recount of primes p in (2*10^7, 4*10^7] with odd part of p - 1 prime: a=1: 46,741; a=2: 24,132; a=3: 12,586; a>=4: 14,003 (a=4: 6,542; a=5: 3,505; ...). The a=1 count equals paired.py's n = 0 mod 12 count because s > 3 and 2s+1 prime force s = 5 mod 6. For every odd prime l the pair (q, 2^a q + 1) excludes q = 0 and q = -2^(-a), two distinct classes for every a (l = 3 included: the second class alternates between 1 and 2 but the count stays 2), so the singular series is independent of a. Observed shares .4796/.2476/.1291/.1437 against .5/.25/.125/.125: the drift is the factor 1/log(X/2^a) (predicted a=2/a=1 ratio 0.522, observed 0.516; a=3/a=1 0.273, observed 0.269). Powers: candidates 2^a q^j <= X with j >= 2 number O(sqrt X) (sum over a of sqrt(X/2^a)), so O(sqrt X log^2 X) is correct and not sharp; actual prime count in this window: 47.

15. MINOR. Finite checks are not evidence for (1c). paired.py rerun: 46,741 pairs; semiprimes 103,067 / 26,458 / 9,061; ratio 2.2051 against 2.2425. My finite analogue of C_* at the same height: 167,807, ratio 3.59 to prime pairs against the asymptotic 4.53 and BI's 5.08; but the all-rough-composite ratio is 5.08 against asymptotic 4.85, because X^.096 is about 5 here. The README already says these are smoke tests; keep it that way.
