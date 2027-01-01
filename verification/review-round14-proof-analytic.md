VERDICT (scope: sections 1, 2, 3, 6, 7 of /home/claude/r14/proof14.md): SOUND WITH FIXES — no mathematical error or gap found in scope; every fix below is editorial.
MOST SERIOUS ISSUE: none that touches the theorem. The largest is that the file's own status note is out of date: it says no script was run and that the hand checks h1–h6 are unverified, and the Remark asserts "the same proof gives 1/12" without a hedge. I ran the script and the hand checks; all reproduce (finding 1).

Referee: v14a, 1 Jan 2027. Read the whole file (370 lines); checked sections 1, 2, 3, 6, 7 line by line. Line numbers refer to proof14.md.

## What I ran

- `python3 -B` on a copy of `/home/claude/r14/cert_eps_grh.py` (copy in this folder, imports `cert_graded.py` read-only). Output for M=3: charges 0.7174 0.1580 0.0133 0.0008 0.0001, sum(2..23) 0.889541, tail 0.000000, fixed 0.025699, TOTAL 0.915239 PASS; "All certificate assertions passed". Log: `run.log`.
- `chk.py` (this folder), independent exact-rational recomputation: budget over 400 blocks = 35.512539 (< 35.513, margin 0.00046; /36 = 0.986459 < 0.9865); loss over b<20 = 0.0243212, with 4(3/4)^80 = 0.0243212 (< 0.0244); true contribution of blocks 20..44 is 8e-13; R_b >= 1.822 m_b for all b<200; M(b) strictly increasing for 20<=b<300; M(20)=80, M(15)=40, M(11)=23, M(24)=140; 0.445e/1.822 = 0.66391; q(2/3)^1.822 = 0.74522; log q = 0.444686; log q / log g = 3.20167; 200(1-log 20) = -399.15.
- Entropy exponent, computed from the actual a_k (with omega(k), h_k): -log(M/X)/L^2 main part = 0.412 (L=1e3), 0.270 (L=1e4), 0.253 (L=1e5), tending to 1/4. With the Remark's a_k': 0.164, 0.093, 0.0846, tending to 1/12.
- Brute-force check of (3.1) for R=2,4,6, Z<30: holds.

## Findings

1. **NEEDS FIX (editorial) — header caveats 2 and "Honest list" items 1, 2, 6 (l.6, l.356–369).** They state that no script was executed and that h1–h6 are calculator-level. Correction: replace by "Script executed by referee v14a on 1 Jan 2027: output identical (0.889541 / 0.025699 / 0.915239). h1, h2, h4, h5, h6 and the budget and loss constants recomputed in exact rationals, all confirmed." Also the path `round14/README.md` (l.6) should read `erdos-413/round14/README.md`. I did not recheck h3 or the hand sums of Props. 5.1, 5.2 (other referee's scope).

2. **OK — Section 1, parameters (l.55–63).** H < w, L^2 < w^2, W = X^{o(1)}, B = O(log L) all hold. Coverage: floor(5g^{b-1}) < k-1 gives g^{b(k)} < gk/5, kappa = 3.2017 < 3.21, so 36 q^{b(k)} = O(L^{3.21}) < L^5/2. The cap m_b = min(H-1, .) keeps m_b non-decreasing and leaves b(k) unchanged for k <= H.

3. **OK — Section 1, classes (l.74–79).** (P1) class k-1, (P2) classes 1..H-1, (P3) classes 1..m_b: all lie in [1, H-1] and H-1 < w < l, so they are non-zero, pairwise distinct and units. The class -1 mod W is a unit. An assigned prime in A_k automatically avoids the other H-2 classes, which is what Lemma 1.1(i) needs.

4. **OK — Lemma 1.1 and disjointness (l.81–85).** (i)–(iv) correct; Pi is a disjoint union because A_k is recovered from n. Number of assignments <= z^{10L^2} = X^{10/L^3}. Nothing circular: a_k, h_k depend only on k and L.

5. **OK — (1.1), (1.2) (l.66–69).** a_k + h_k <= max(h_k, k+1-omega(k)) <= 3k+1-omega(k). a_k = min(k,L) + O(sqrt L) uniformly on 2 <= k <= H (a_k = 0 only for k = O(1)).

6. **OK — Lemma 2.1 (l.94).** Matches Montgomery–Vaughan Cor. 13.8 (pi(x;q,a) = li(x)/phi(q) + O(x^{1/2} log x), q <= x, under GRH); the stated form with log^{C_0} is weaker. Cited from memory, not re-derived.

7. **OK — Lemma 2.2 (l.100–103).** One class mod W·D_j by CRT (D_j squarefree, primes > w); Q <= X^{0.4996} <= X/2-1; non-unit classes contain no prime of the range. No "X/q + O(1)" count of integers is used anywhere: every count of p in a class goes through this lemma.

8. **OK — Remainder table and exponents (l.107–114).** Block sieve: level and mass <= X^{o(1)} Y^{0.9865}, remainder X^{0.99325+o(1)} per assignment, X^{o(1)} assignments. Selberg: modulus = W · z^{N+R_*} · d · R^2 = X^{0.499+o(1)}; mass X^{o(1)} Y^{0.998}/d; summed over d, shifts, assignments: X^{0.999+o(1)}. Class multiplicities are counted: H^{sum R_b} = exp(O(L log^2 L)), H^{R_*} = exp(O(L^2 log L)), H^{2L^5} in the Selberg square, all X^{o(1)} because log X = e^L. Main term M = X^{1-o(1)}, so every remainder is o(M).

9. **MINOR — l.114 wording.** "at most L^5 + O(L^2) primes > z in any modulus" should read "at most L^5 primes > z (since z^{L^5} = X) and at most N + R_* = O(L^2) primes <= z". No effect.

10. **OK — Bonferroni tools (3.1)–(3.3) (l.122–127).** Identity sum_{j<=R}(-1)^j C(Z,j) = C(Z-1,R) for Z >= 1, R even; U - I <= D; telescoping (3.2) needs only 0 <= I_j <= U_j. R_b >= 2 always.

11. **OK — Local estimates (l.133–148).** lambda_b <= 0.445 m_b and V_b^{-1} <= (1+o(1)) e^{lambda_b} uniformly; (3.4) is exactly the script's summand (cert_graded.py l.51–56). Uncapped blocks b >= 20 bounded by 4(3/4)^80; capped blocks contribute O(log L)(3/4)^{H-1} = o(1). (3.6): exponent -399.15 L^2. (3.7): capping only lowers R_b.

12. **MINOR — (3.6) (l.144).** The power is written as 200L^2 while R_* = 2 ceil(100L^2) >= 200L^2. Correction: add "since e·10L^2/R_* <= e/20 < 1 and R_* >= 200L^2".

13. **OK — Prop. 3.1 (l.152–166).** Pointwise lower bound, level, mass (B+2 terms, subsets and classes counted), and E f_a >= mu(a)(1 - sum delta_i) are all correct. Result: |Pi| >= (0.9756 - o(1)) M - X^{0.99325+o(1)}.

14. **OK — Prop. 3.2 (l.170–188).** g(l) = 1/(l-H) identity, the factor 1/prod a_k!, steps (a)–(e), Stirling, and the Riemann sum are correct; integral of 1-u+u log u on [0,1] is 1/4. Confirmed numerically (see above).

15. **MINOR — l.187.** -HL = -L(H-1) - L, so the display drops a term -L. Correction: note it is absorbed in O(L^{3/2}).

16. **OK — Prop. 6.1, counting (l.322–326).** Primes <= w: at most omega(k) <= log_2 k. Assigned primes: none if k < w; if w <= k <= L^2, k-j < w^2 has at most one prime factor > w, so at most H-1. h' >= 2.8k in both cases for large X (second case needs L^{1/2} > about 50).

17. **OK — Prop. 6.1, sieve bound for the prime sequence (l.328–338).** Lemma 4.1 applies to any h' chosen prime factors. In (6.1) the class k-1 mod l can now be 0 or forbidden (k-1 may exceed l); both cases are treated and give count 0. Otherwise the Prop. 4.2 argument applies with the primes of d removed from Q_* and P; local factors are exactly 1/(l-H) for l <= z and at most that above z; density is 1/(l-1) throughout. Constants: 0.55 - 0.6/2.8 = 0.3357; 1 - 0.6/(0.55·2.8) = 0.6104; 1/(0.77·0.61) = 2.129 <= 1.3/0.6. Sum over primes in (w, Y^{0.55}] of 1/(l-H) <= L. (h')_r >= (2.5k)^r, so the sum over k > 10L is O(25^{-3L}) = o(1). Remainder X^{0.999+o(1)}.

18. **MINOR — l.325.** Second case subtracts H where H-1 suffices. Harmless (weaker event).

19. **OK — Prop. 6.2 (l.340–342).** Uses all integers n <= X, legitimately, as an upper bound for a subset; sum_{m<=X} 2^{omega(m)} <= X(1+log X). Result X exp(-(log 8)L^2 + L + O(1)) = o(M).

20. **OK — Section 7 (l.348–350).** Shifts are fully covered: 2..23, 24..128, 129..H, (H, L^2], > L^2. |G| >= (1 - 0.915239 - o(1)) M - X^{0.999+o(1)} >= 0.084 M. The o(1) terms are uniform and multiply quantities <= 1, and the margin 0.0848 is fixed, so a positive proportion of M survives. The count claimed is the one proved: distinct p give distinct n in (X/2, X], n-1 prime, omega(n-k) <= 3k for 2 <= k < n. Corollary with k=1 is correct.

21. **MINOR — Remark on 1/12 (l.352).** It is clearly separated (after the end-of-proof mark, labelled "not part of the theorem"). Correction: change "So the same proof gives" to "So the same proof would give (not refereed)". For information: I checked a_k' >= 0, (1.1) with equality, N <= 10L^2, and the entropy sum numerically (0.0846 at L = 1e5, limit 1/12); I found no obstruction, but this was a quick check, not a referee pass.

22. **OK — shifted primes vs all integers.** No step in scope counts integers in a class as X/q + O(1). Densities are 1/(l-1) on unit classes everywhere; the only all-integer step is Prop. 6.2, used as an upper bound.

## Not checked

- Sections 4 and 5 (Lemma 4.1 proof details, Props. 4.2–4.4, 5.0–5.2), the charge tables, and the internal logic of `table2`, `tail2`, `poisson`: other referee. I used Cor. 4.3' (F_X > 0.77 for t <= 0.55) and (4.3) as given when checking section 6.
- h3 and the hand sums in Props. 5.1, 5.2.
- Montgomery–Vaughan Cor. 13.8 was not looked up; the self-contained derivation cited in (I1) was not read.
- No explicit threshold X_0; all statements are asymptotic.
- Side observation: `erdos-413/certificates/__pycache__/cert_eps_grh.cpython-313.pyc` has a timestamp of 15:46 today. My runs used `-B` and a differently named copy, so this was written by another process, not by me.
