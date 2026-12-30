# Referee report, round 5, analytic side (sections 1 and 4)

Inputs read (not modified): `/home/claude/v5/round5-proof.md`, `round5.py`, `reply.txt` (3(a),(b),(e), 4.1); background `review-round4-chen.md`.
Scratch here: `num.py` (independent floating point for F, f, J, I, G), `trip.py`, `trip2.py` (numerical sanity experiment on the triple-product sequence).

## Bottom line

I found no error in sections 1 and 4. Every step I was asked to check holds; all factors of 2 in the switched term are right. Two cosmetic fixes (below), neither affects the result. The certified Chen margin G >= 0.05952 is conservative: my independent value is G = 0.06032.

Not checked by me (out of scope or not accessible): the multiplicity claim X^{o(1)}, the composition of block polynomials with the linear sieve, the tail costs of section 5 (other referee); the literal text of Heath-Brown–Li (7)–(9).

## Item verdicts

### 1. GRH lemma for primes — CORRECT (checked)
Standard: under GRH, pi(x;q,a) = li(x)/phi(q) + O(sqrt(x) log x) for q <= x. The proof normalises by the unrestricted mass pi(X-1) - pi(X/2); primes dividing q number at most omega(q), so the correction O(omega(q)/phi(q)) is right and trivially negligible.

### 2. Triple products s = ruv — CORRECT (checked), one wording fix
(i) CORRECT, MINOR FIX to wording. L(s,chi) = s * int_1^inf S(u) u^{-s-1} du with |S(u)| <= q gives |L(s,chi)| <= |s| q / sigma for sigma > 0, for every non-principal chi, primitive or not. On the disc centre 2+it, radius 3/2 - 1/(4 log X) (reaches Re = 1/2 + 1/(4 log X)), with q <= X and |t| <= 3X^5 + 2, this is Re log L <= O(log X). That is a one-sided (upper) bound, which is exactly what Borel–Carathéodory needs; the text says "the real part is O(log X)", it should say "at most O(log X)". log L is analytic there under GRH (imprimitive Euler factors vanish only on Re s = 0). Centre value <= log zeta(2). Borel–Carathéodory on radius 3/2 - 1/(2 log X): |log L| << log^2 X. Cauchy with radius 1/(2 log X): |L'/L| << log^3 X for sigma >= 1/2 + 1/log X. Polylogarithmic, as claimed.
(ii) CORRECT. Perron at floor(U)+1/2, height X^5, line 1+1/log X: cutoff error O(X log^2 X / X^5). No pole (chi non-principal, L entire). Arguments of L'/L have |Im| <= X^5 + X^4 <= 3X^5. Horizontal sides O(X polylog / X^5); vertical side sqrt(U) polylog. Uniform in |tau| <= X^4. Prime powers cost O(sqrt U); removing the log weight by partial summation keeps sqrt(U) polylog.
(iii) CORRECT. With T(u) = sum_{p<=u} chi(p) p^{-it} << sqrt(u) polylog (uniform in t because the twist sits inside (ii), not in the partial summation), int_I u^{-1/2} dT(u) = boundary terms + (1/2) int T(u) u^{-3/2} du << polylog * log X. Genuinely polylog, no power loss. The same gives polylog for every Re z >= 1/2.
(iv) CORRECT. r in [X^a, X^{1/3}], u, v in (X^{1/3}, X] are separate interval constraints; the only coupled constraint is the two endpoints for ruv, so Perron on the product is all that is needed. Coefficients c_m <= 2 (only u,v can swap; the proof's 6 is safe). Sum of c_m m^{-c} <= (log log X + O(1))^3. Cutoff error at a half-integer, height X^4: O(X log^3 X / X^4). The product is a finite Dirichlet polynomial, hence entire; shifting to Re z = 1/2 crosses no pole. "Valid throughout the strip" is needed for the horizontal sides and is true by (iii). Vertical side: sqrt(Y) * polylog * int_{|t|<=X^4} dt/|1/2+it| = sqrt(X) polylog.
(v) CORRECT. (phi(q)-1)/phi(q) times sqrt(X) polylog per class.
(vi) CORRECT. A lost triple has one of r,u,v dividing q, a prime >= X^a; at most 3 X^{1-a} triples per such prime and at most omega(q) (in fact <= 9) such primes. Sum of omega(q)/phi(q) over q <= X is O(log^2 X); with multiplicity X^{o(1)} the total is X^{0.895+o(1)} = o(M).
Also checked: all classes that occur on the s variable are reduced classes (s is odd, s = 2 mod 3, s = 5 mod 7; roots (j-2)/2 with 3 <= j <= H and -1/2 are units for l > w > H), so orthogonality applies.
Numerical sanity (not a proof), X = 4*10^7, q in {101, 1009, 10007, 100003, 15015, 1024}: largest deviation of a reduced class from (coprime mass)/phi(q) was between 0.002 and 0.017 times sqrt(X).

### 3. Error budget — CORRECT (checked), asymptotic only
beta = (112 + 12)/11500 = 0.010783, D + beta = 0.499683 < 0.4997. Extra exponents: W gives O(L^{3/2}/log X); prescribed primes and the first block give O(L^{-3}); multiplicity exp(O(log X / L) + O(L^2 log L)) = X^{O(1/L)}. Total error X^{0.9997 + O(1/L)} plus X^{0.895+o(1)}; M = X^{1 - O(L^2/log X)}. Ratio X^{-0.0003 + O(1/L)} -> 0. Correct.
Remark: the O(1/L) term must drop below 0.0003, so "eventually" means log log X of order 10^4 or more. The theorem is purely asymptotic. This is not an error.

### 4. Chen subtraction and normalisation — CORRECT (re-derived), one MINOR FIX
Weight inequality: for s squarefree with all primes >= X^a and Omega >= 3, at most two primes exceed X^{1/3}; two or more small ones give weight <= 0, exactly one forces Omega = 3 and s in N. Non-squarefree: O(X^{1-a}). Correct.
- S/M >= (f - Delta F)(D/a)/(2 e^gamma a) = [B - Delta A]/D. Correct (u = 4.656 >= 2).
- S_l: forced prime l = X^t in [X^a, X^{1/3}], outside the sieve range, density 1/(l-1), level X^{D-t}, u = (D-t)/a >= 1.48. S_l/M <= E A((D-t)/a)/((l-1)(D-t)); Mertens gives E J. Correct.
- N: inner integral over 1/3 < z < (1-t)/2 equals log(2-3t)/(1-t) (by hand and numerically: closed form 0.4623884099, double integral 0.4623884099, half of the ordered region 0.4623884099). Unordered triples in the s-interval (length X/4) ~ X I/(4 log X); prime mass ~ X/(2 log X); ratio I/2. phi(W) = 2 prod(l-1), phi(W/2) = prod(l-1), ratio 2, so after progressions the ratio is I. Sieve of 2s+1 to X^{D/2} at level X^D: F(2) = e^gamma, V_{D/2}/V_a ~ 2a/D; divided by 2 e^gamma a gives E I/D. Correct.
- Local factors agree exactly. In terms of p = 2s+1 = n-1: the prime side forbids p in {1,...,H-1} among units p != 0; the switched side forbids p in {0, 2,...,H-1} among units s != 0, i.e. p != 1. Both give (l-H)/(l-1) (or (l-m_b)/(l-1) in block b). The s-sequence lives on units (l does not divide s for l < X^a), so the density of 2s+1 = 0 is 1/(l-1), not 1/l, as the proof uses. s = 0 mod l needs no sieve on the switched side; primes of 2s+1 in (y_0, X^{D/2}) are handled by the linear sieve, and the difference between V_{D/2} and V_a is exactly the factor 2a/D. For l in [X^a, X^{D/2}) the density 1/(l-1) holds up to the correction of 2(vi). Assigned primes: one unit class on each side, 1/phi(P).
- MINOR FIX (section 3, used in section 4): E[D_*]/V = (E[D_*]/E[U]) (E[U]/V) <= Delta E, so the lower multiplier is f - Delta E F, not f - Delta F. Effect on G: 2.7e-7. Also the script's own bound gives Delta about 1.3e-7, far below the 1e-4 used.

Independent numerics (`num.py`, trapezoid on the delay equations, step 1e-4, validated against B(3) = log 2 and the closed form for A(4)):

| quantity | mine | certificate |
|---|---|---|
| B(D/a)/D | 2.662124 | >= 2.66210215 |
| A(D/a) | 1.312797 | <= 1.31280672 |
| J | 4.252104 | <= 4.25326347 |
| I | 0.462388 | <= 0.46257894 |
| G | 0.060318 | >= 0.05952084 |

Consistent in every direction. Same formulas at D = 1/2, a = 1/10 give 0.1724, the classical Chen margin, so no stray factor of 2. I reran `round5.py` unmodified: exit 0, output identical to reply.txt.

### 5. Plausibility — nothing in sections 1 and 4 can eat 0.006
- E = 1.001 and Delta = 1e-4 are already inside G; true values are about 1 + 1.3e-7 and 1.3e-7.
- V_c/V_a ~ a/c is used only for c in [0.0089, 0.2445], a compact range far above 1/11500; uniform by Mertens.
- F(2) = e^gamma and f(4.656) come with the usual o(1) of the linear sieve; O(X^{1-a}) terms and GRH remainders are power-saving against M.
- The certificate overestimates J and I (coarse upper Riemann sums), so the real head margin is 0.0603, about 0.0008 more than claimed. Net margins would be about 0.0067 and 0.0087 instead of 0.0059 and 0.0079.
- The thin part of the argument is therefore section 5 (tail costs 0.052–0.054), not sections 1 and 4. The constant 2.76 there is consistent with section 4: E A(D/a)/rho = 2.738.

## Overall judgement of sections 1 and 4

Sound. Section 1 is a correct and complete sketch of a standard GRH argument using Dirichlet L-functions only. Section 4 has the right Chen inequality, the right normalisation and correct constants. Suggested edits: (a) "the real part is at most O(log X)"; (b) replace Delta by Delta*E in the lower multiplier (or note Delta is really 1.3e-7); (c) say explicitly that the theorem is asymptotic with no usable threshold. None of these blocks publication as "conditional on GRH, exact-arithmetic certificate, not formally verified".
