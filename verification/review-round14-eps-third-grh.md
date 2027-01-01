VERDICT: SOUND AS A CONDITIONAL CLAIM MODULO UNWRITTEN TRANSFER (no mathematical break found; three write-up repairs needed, none changes a number).
NUMBERS: CONFIRMED. Script reruns identically (22 s, total 0.915239); my independent floating-point values are all below the certified ones (0.7143 / 0.1515 / 0.0127 vs 0.7174 / 0.1580 / 0.0133; sum over shifts 2..23: 0.8793 vs 0.889541).
COUNT: exponent 1/4 is JUSTIFIED as a lower bound (with the old assignment numbers a_k); the construction actually supports 1/12 if a_k is re-tuned, which equals the heuristic, so 1/4 is valid but not sharp.

# Referee report, round 14 (eps = 1/3 conditional on GRH)

Scratch code: `/home/claude/reviews/v14/work/indep.py`, `indep2.py` (own float code, nothing imported from the certificates), `rerun.txt` (output of the unmodified script). Nothing outside `/home/claude/reviews/v14/` was modified.

## What I read and what I assumed

Read in full: `round14/README.md`, `cert_eps_grh.py`, `cert_graded.py`, all of `413-06` (sections 1-9), and from `413-05` Lemma 1, C1, C2, C3, C6, C7. Read from round 5: sections 1-2 and the start of section 3 of `CONDITIONAL-ROUND5-REVISED.md`, and the summaries plus item list of `review-round5-analytic.md` and the summary of `review-round5-sieve.md`.

Assumed, not re-derived: the proof of C4 of 413-05 (Poisson limit and the Cantelli step, I read only its statement); C5; the block-loss inequality 0.0244 as a statement about the independent-residue model; the GRH estimate of round 5 section 1 (accepted by the earlier analytic referee); `review-proofs.md` (not opened). No line-by-line proof of the transplant exists, so every "OK" below means "I checked that the step of the source proof goes through for primes", not "I checked a written proof".

## Findings

1. **OK (main question). Level-unit scaling is correct, with unit Y = X^(1/2).** The source proof is not written in "level units" but in X-units with level 0.998 of a unit. The right dictionary is: unit Y = X^(1/2), level Y^0.998 = X^0.499. I went through each ingredient:
   - Block lower bound (C2). It uses only (a) a multiplicative local density, (b) the number of Bonferroni terms, at most the largest modulus Y^0.987, times the error per term. For integers the error per class is O(1); for primes under GRH it is X^(1/2) log^2 X. Total X^(0.4935 + 0.5 + o(1)) = X^(0.9935+o(1)), against a main term X^(1-o(1)). Fine.
   - Sieve dimension. Block b forbids p in the classes k-1 for k = 2..m_b+1, i.e. the m_b classes 1..m_b. They are distinct non-zero residues because m_b <= H < w < l. So m_b forbidden classes among the l-1 unit classes: density m_b/(l-1) instead of m_b/l. Dimension unchanged. The fact that p avoids class 0 costs nothing: it is built into the normalisation by phi.
   - Selberg lemma (C3). The diagonalisation uses only the multiplicative function g(l) = m(l)/(l-1), and the identity V G(R) = Pr(prod l^(B_l) <= R) holds verbatim with Bernoulli probabilities m(l)/(l-1). With d = Y^t and R = Y^((0.998-t)/2) the argument of F is 36(0.998-t)/2 = 18(0.998-t), the same number. Remainder: X^(o(1)) * sum over d of (Y^0.998/d) * X^(1/2) = X^(0.999+o(1)). The multiplicity of classes per modulus is at most (3H)^(L^5) = X^(o(1)), as in the source. No hidden factor from "primes are a sieved set": primality of p is never sieved, the prime count in a class is the input, exactly as in round 5.
   - Divisor measure. Sum of 1/(l-1) over Y^a < l <= Y^b is log(b/a) + o(1). Scale-free, so du/u and the cut-offs 1/(36 q^b) carry over in Y-units.
   - Limit law F (C4). It depends only on g and on the block schedule in units of Y^(1/36). Unchanged. The difference between m/l and m/(l-1) is o(1) because l > z.
   - Constants 3024/3600, 0.998, rho = 11/20, 0.77: all are statements about the forced divisor against the level, none uses "n-k <= X". I checked the index arithmetic: 17834 = 18*998 - 130, and 17834 - 5(3023+13) > 0.
   - The only places where "n-k <= X" enters are the pigeonhole (finding 2), the far range C7 (finding 5) and the 2^omega bound (finding 5).

2. **OK. Pigeonhole: the constant is exactly 2.** With u_i = log l_i / log Y and h distinct primes whose product is at most X = Y^2, the sum of the u_i is at most exactly 2. Lemma 1 then gives sum over r-subsets of (rho - sum u)_+ >= C(h,r)(rho - 2r/h), admissible when rho*h > 2r. This is what the script codes (`i*H - 2*N*r`; I checked the cancellation of H against (h)_r and the cell end-points). It is not 2.004: the 0.998 sits in the Selberg support (F argument), not in the unit. That is consistent only because the unit is X^(1/2) and the level X^0.499; GRH gives any level X^(1/2-delta), so this is legitimate. Robustness: with 2.004 in place of 2 my charges move to 0.7154 / 0.1530 / 0.0128, total about +0.003; with 2.01 about +0.007. The margin 0.085 survives either.

3. **OK. Slots and small primes.** W | n and k <= H < w give omega_{<=w}(n-k) = omega(k), so the reserve floor(3k)+1-omega(k) is right. Shift 2: n-2 = p-1 is even, omega(2) = 1 is counted, h = 6; W is squarefree so nothing is imposed mod 4 and nothing is needed (omega counts distinct primes). Forbidden and assigned classes p = k-1 (mod l) are non-zero for k >= 2, l > w. Shift k is forbidden in block b exactly when m_b >= k-1, so `block(k-1)` is right. The cap 100+isqrt(k-2)+1 is smaller than the old one, which is harmless. Truncating h to 64 is valid (fewer required primes is a weaker event).

4. **NEEDS FIX (write-up only). Tail for shifts >= 129.** The script adds the old allowance 1/1000 without an argument. The old argument (r = floor(h/3), rho = 0.55) is NOT admissible with the factor 2: 1 - 2r/(rho*h) = 1 - 40/33 < 0. Repair: r = floor(h/4) gives 1 - 2r/(0.55h) >= 1/11 and, with mu_k <= h_k/4 (still true, large slack), Q_k <= 11 * 3^(-floor(h_k/4)), h_k >= 111; the sum is below 10^-9. My numerical optimum of the same crude bound over shifts 129..200000 is 1.9e-22; shifts 24..128 give 3.8e-17 (script: "0.000000"). So the 1/1000 allowance is true with enormous room, but the sentence justifying it must be replaced.

5. **OK, with one thing to state. Far range.** (Verified by reading C7 and redoing the arithmetic.)
   - H < k <= L^2: a violation now needs at least 3k+1-omega(k)-H >= 2.8k further primes. With r = floor(0.3k), rho = 0.55 in Y-units: 1 - 2r/(rho*h) >= 1 - 0.6/(0.55*2.8) = 0.61 > 0, and the bound is (1.1L/(2.5k))^(0.3k), better than before. The reciprocal weights become 1/(l-1-H).
   - k > L^2: the number of n with omega(n-k) > 3k is at most X log X * 8^(-k), summed over all integers (a superset, no primes needed). log 8 > 1/4. Fine.
   - Modulus: W = exp(O(L^1.5)), assigned primes z^(O(L^2)) = X^(O(1/L^3)), all X^(o(1)), and GRH is uniform for every modulus <= X. This is the population accepted in round 5 sections 1-2 (minus the Chen head). Note that Bombieri-Vinogradov would not replace GRH here, because W is larger than any power of log X.

6. **NEEDS FIX (statement). The numbers a_k are not specified, and the exponent depends on them.** The README never says how many primes in (w, z] are assigned to shift k. Two consistent choices:
   - old a_k (about min(k, L)): a violation still needs at least h_k further primes, because 3k+1-omega(k)-a_k is larger than before. Count exponent 1/4. This justifies the claim as stated.
   - a_k = min(floor L, 3k+1-omega(k)-h_k), about min(3k, L): exponent L^2 * integral_0^(1/3) I(3u) du = 1/12.
   So 1/4 is correct as a lower bound; 1/12 is what the construction gives and it equals the heuristic count. The README should fix a_k and say which exponent it claims.

7. **OK. Numbers.** Rerun: output identical to the README (M=3: 0.7174, 0.1580, 0.0133, 0.0008; sum 0.889541; fixed 0.025699; total 0.915239; 2/7: 0.5958; 1/4: 0.3170; 2/5: 1.62; 1/2: 2.83). The two copies of the script differ only in the import path. fixed = 0.0244 + 0.001/0.77 = 0.025699, correct. My own F (Panjer recursion on a 1/4000 lattice, jumps below half a step replaced by their mean): F(8.064) = 0.8422, inside the certified bracket [0.8205, 0.857]. Charges with multiplier (200/199)/F, rho on multiples of 1/600 up to 0.84:

   | shift | h | mine | certified | r, rho |
   |---|---|---|---|---|
   | 2 | 6 | 0.71432 | 0.7174 | 1, 0.773 |
   | 3 | 9 | 0.15150 | 0.1580 | 3, 0.802 |
   | 4 | 12 | 0.01268 | 0.0133 | 4, 0.783 |
   | 5 | 15 | 0.00072 | 0.0008 | 5, 0.767 |

   Certified >= mine in every case, as it must be. Letting rho go up to 0.99 does not lower any of them. Sanity of my code on the unconditional certificate: 0.2509 (cert 0.25390), 0.0899 (0.09191), 0.0406 (0.04164).

8. **MINOR. "M < 3 fails because the shift-2 charge is 1.0119".** 1.0119 is an upper-bound table entry, so it shows that this table fails, not that the method fails. My value of the exact functional at h = 5 is 1.0000 to four decimals (1.00021, 1.00007, 1.00000 at three resolutions), i.e. I cannot tell on which side of 1 it lies. Since shift 3 adds at least 0.15 more, "1/3 is the limit of this architecture" is still true, but the README should say "the first two charges exceed 1", not "the charge alone".

9. **OK. Consistency.** Nothing contradicts known results: all bounds are omega <= 6 or more on shifts of a prime, far from the parity barrier, and the density is sub-polynomially small. Heuristic count for eps = 1/3 is X exp(-(1/12+o(1))L^2); a lower bound with exponent 1/4 is smaller, so compatible. k = 1 is trivial (omega(p) = 1 <= 3).

10. **MINOR.** README: "a prime X^u costs 2u ... exactly those of cert_graded.py" is true but the phrase "level units" is misleading (the unit is X^(1/2), the level is 0.998 of it); say so, because that is what makes the constant exactly 2. The block-loss bound uses q^(m_b) for the inverse avoidance probability; with m/(l-1) this holds up to 1+o(1), covered by the slack 0.02411 < 0.0244.

## What would make this a theorem

A written proof with: the population of round 5 sections 1-2 without the Chen head; C2, C3 restated with phi and the remainder X^(0.999+o(1)); Lemma 1 with sum u <= 2; the repaired tail (finding 4); the far range with the new constants (finding 5); an explicit a_k (finding 6).
