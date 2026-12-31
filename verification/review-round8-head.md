VERDICT: SOUND (proof8.md sections 1-3 and 5 as far as they concern the head G = S - J + K_pair - V_*; head8.py, types8.py, classical8.py, weights8.py). No FATAL and no NEEDS-FIX finding; six MINOR remarks.
Nothing is wrong, so no corrected G is needed: certified G_X = 0.132250880654 and G_V = 0.132566851497 stand; my independent values are 0.13334-0.13345 (X) and 0.13365-0.13377 (V), i.e. the certificates are true lower bounds with slack about 0.0011.
All 62 factorisation types were enumerated independently and equal types-pair.csv exactly; all 27 types with Omega >= 3 and positive raw weight are charged; the pointwise inequality W <= 1[Omega <= 2] holds for every squarefree rough s (for every X, not only eventually).
K_pair is a genuine lower bound with the right coefficient (1/8 on the ordered integral) and the right sieve factor; S, J, K_pair, V_* all reproduce and each certified number lies on the safe side of my value.
As far as the head is concerned all seven rows survive: (15,27) T, (16,21) W, (17,20) X, (18,19) X, graded-213 Y, regression (18,20) X, regression (20,19) V. The tail charges (section 4, tail8.py, solve8.py) were NOT re-refereed here.

Scope: proof8.md normalisation, pointwise inequality and coefficient audit, evaluation of S, J, K, V_*, switched lemma for up to 13 primes, directed enclosures of the head; transfer8.md only for "does anything external enter the numbers". Conditional on GRH, asymptotic, no effective onset (as the author states).
Working files: `/home/claude/reviews/v8head/work/` - `indep.py` (own delay-equation solver for A, B), `main.py` (own type enumeration, density brackets by FFT convolution, S, J, K, V_*), `chk2.py` (CSV comparison, closed forms, classical value), `chk3.py` (type-by-type density comparison, G for T, W, X, Y, V), `brute.py` (exhaustive integer test), `regen/` (untouched copies of the author's scripts, rerun). Nothing under /home/claude/v8, /home/claude/v6b, /home/claude/erdos-413-414 was modified. Assertions on.

---

## 1. OK - the pointwise inequality (proof8.md section 2; head8.py `switched`, lines 81-97)

Setting: s squarefree, every prime factor >= X^a, X/4 - 1 < s <= X/2; a = .072, c = .2, b = 1/3; i, j, l = numbers of primes with exponent in [a,c), [c,b), [b,1]. R = 1 - (5/8)i - (3/8)j + (1/4)C(i,2), v = 8R = 8 - 5i - 3j + i(i-1). Final weight W = R - R_+ on every type with i+j+l >= 3, W = R otherwise.

**Existence rule.** A type can occur only if its lower exponent sum is < 1 (exact, for every X: otherwise the product is >= X > s). It has positive limiting density only if its upper sum is > 1. head8.py keeps a type iff lower sum < 1 and upper sum >= 1 (line 87), i.e. it keeps the zero-volume faces too. My own enumeration with the same rule (`main.types`, exact fractions) gives **62 types, identical as a set and in raw weight to types-pair.csv**. Loop bound: j <= 3000 // 216 = 13 = floor(1/a); 14 * .072 = 1.008 > 1, so 13 is the true maximum.

**Omega <= 2.** Types present: large (v = 8), small x large (3), middle x large (5), large x large (8). Small x small (product < X^.4), small x middle (< X^.534), middle x middle (< X^.667), and a lone small or middle prime cannot equal s > X/4 - 1 once X is large. Even if they occurred, R <= 1 for every (i,j) with i + j <= 2 (maximum is R = 1 at i = j = 0), so W <= 1 regardless. No hypothesis on X is needed here.

**Omega >= 3.** W = min(R, 0) <= 0 on every listed type, by construction. So the only way to fail is a type that occurs but is not listed. A non-listed type has lower sum >= 1 (cannot occur, exact) or upper sum < 1 (can occur only for small X). For the second kind with R > 0 and Omega >= 3 one needs i = 0 and j <= 2, or i = 1 and j = 0, or i >= 5. With i = 0 or 1 and upper sum < 1 there is no large prime, so Omega <= 2. With i >= 5 the upper sum is >= 5 * .2 = 1, so the type is listed. **Hence the inequality holds for every X; no positive type is missed.**

Positive types with Omega >= 3 (27 of them, all charged; `chk2.py` finds none with an empty density):

| type (i,j,l) | v = 8R | exists | note |
|---|---:|---|---|
| (1,0,2) | 3 | yes | largest cost |
| (0,1,2) | 5 | yes | |
| (0,2,1) | 2 | yes | |
| (0,0,3) | 8 | **no** | product >= X exactly; correctly skipped |
| (0,2,2), (1,0,3), (0,1,3) | - | no | lower sum >= 1 |
| (1,1,1), (2,0,1), (2,0,2), (1,1,2) | 0 | yes | nothing to subtract |
| (5,0,0) | 3 | zero-volume face | still charged (1 ppm enclosure) |
| (5,0,1) | 3 | yes | fourth largest cost |
| (6,0,0), (6,0,1), (6,1,0), (6,1,1), (6,2,0) | 8, 8, 5, 5, 2 | yes | |
| (7,0,0), (7,0,1), (7,1,0), (7,2,0) | 15, 15, 12, 9 | yes | |
| (8,0,0), (8,0,1), (8,1,0), (8,2,0) | 24, 24, 21, 18 | yes | |
| (9,0,0), (9,0,1), (9,1,0) | 35, 35, 32 | yes | |
| (10,0,0), (10,1,0), (11,0,0), (11,1,0), (12,0,0), (13,0,0) | 48, 45, 63, 60, 80, 99 | yes | |

(5,1,0) and (5,1,1) have v = 0; (5,2,0) has v = -3.

Non-squarefree s: O(X^{1-a}) = o(M) with bounded weights, as stated.

**Exhaustive integer test** (`brute.py`, all squarefree s in (10^7, 2*10^7] with P^-(s) >= Y^a, Y = 4*10^7; 3,039,612 inputs, 27 types up to Omega = 6): 0 violations; no type outside the listed 62.

## 2. OK - the positive pair term K_pair (proof8.md section 3; head8.py `pair`, lines 52-67, and line 106)

**Identity.** For squarefree rough s, C(i(s),2) = number of pairs r < r' of small primes with r r' | s. Summing over the preliminary population, sum_s C(i,2) = sum_{r<r'} #{population: r r' | s}. The right side is S(A_{rr'}, X^a): the cofactor s/(rr') has no prime below X^a but may have further small primes. That is exactly what the identity requires (an s with i small primes is counted C(i,2) times). Used correctly.

**Lower bound for each pair.** Same sifted set as S and J (roughness cutoff X^a, same blocks, same assignment sum). r, r' >= X^a lie above the linear range and above all block cutoffs, so nothing is deleted from the sieve; local densities 1/(r-1), 1/(r'-1). Level X^{D-t-u}; lower multiplier f(u) - Delta*E*F(u) with u = (D-t-u)/a, from round5 section 3 (U L_0' - D_* U_0'). Normalised: f(u)/(2 e^gamma a) = B(u)/(D-t-u), so the pair contributes P_a(D-t-u)/(tu) with P_a(v) = (B(v/a) - Delta E A(v/a))/v. This is the same form as S (the case t = u = 0), as it must be. f vanishes for (D-t-u)/a <= 2, so the region is t + u < D - 2a = .342; where the bracket is negative the count is still >= 0, so the positive part is legitimate. Dropping pairs outside the region only lowers a term that adds. Reducing the level on a mesh box is legitimate for a lower sieve.

**Coefficient.** (1/4) * (unordered pairs) = (1/8) * (ordered integral over [a,c]^2). Code: H = {(0,0): 2}, K = 2 * pair / (1 + 1) / 8 = pair/8 where `pair` is the ordered integral. Correct.

**Direction of rounding** (must be a lower bound). Per s-cell [i, i+1]/N: inner t-range shrunk to the part valid for every s in the cell; 1/s >= N/(i+1); log((s-x)/(s-y)) is decreasing in s, evaluated at i+1; log series truncated below; B at the smallest residual level (BL, floor index), A at the largest (AU, ceiling index); 1/(D-s) >= N/(d-i); partial cells dropped; floor division. All correct.

**Remainders.** Modulus r r' d <= X^D times the block modulus, same budget as S; multiplicity X^{o(1)}.

**Independent numbers** (own A, B; scipy quadrature; one-dimensional form in s and a direct two-dimensional integral agree to 1e-8):

| schedule X (D = .486, Delta = 871/2500000) | mine | certified | direction |
|---|---:|---:|---|
| S | 3.897623 | 3.897588276766 | certified lower, OK |
| J (5/8 on [a,c), 3/8 on [c,1/3)) | 3.402883 | 3.403275968218 | certified higher, OK |
| unweighted single integrals | 4.000390, 2.407038 | - | |
| K_pair | 0.401943 | 0.401797680798 | certified lower, OK |

A wrong factor 2 in K would give 0.80 or 0.20; excluded.

## 3. OK - V_* (proof8.md sections 2, 3, 5; head8.py `density`, `switched`)

**Rule.** Class of unordered density delta subtracted with weight w costs w * delta * E / D. Re-derived in the 6b review (interval halves, totient ratio 2, avoidance ratio 2a/D, F(2) = e^gamma, divide by 2 e^gamma a); unchanged here, and independent of a after normalisation. The classical check in finding 5 tests it numerically.

**Densities.** delta = (g_0^{*i} * g_1^{*j} * g_2^{*l})(1) / (i! j! l!) with g_h(t) = 1/t on bin h. I computed brackets with exact cell masses and FFT convolution at mesh 1/60000 (`main.dens_bracket`), plus closed forms for the triples and a different identity (integrate q(sigma)/(1 - sigma) against the convolution of the small primes) for (5,0,1) and (6,1,0).

| type | w | my delta | author's enclosure | w delta E/D (mine) |
|---|---:|---:|---:|---:|
| (1,0,2) | 3/8 | 0.561298431 (closed form and direct 2-D quadrature) | 0.561362 | 0.433252 |
| (0,1,2) | 5/8 | 0.129426326 | 0.129452 | 0.166501 |
| (0,2,1) | 2/8 | 0.276665308 | 0.276703 | 0.142367 |
| (5,0,1) | 3/8 | 0.015643184 | 0.015927 | 0.012075 |
| (6,1,0) | 5/8 | 0.003222171 | 0.003299 | 0.004146 |
| (7,0,0) | 15/8 | 0.000419 | 0.000431 | 0.001618 |
| (6,0,1) | 1 | 0.000748 | 0.000772 | 0.001539 |

Closed forms: d(1,0,2) = int_a^c log(2-3t)/(t(1-t)) dt, d(0,1,2) = the same on [c,1/3], d(0,2,1) = (1/2) int int_{[c,1/3]^2} dt du/(t u (1-t-u)) (the large prime is automatically >= 1/3). The first three are 97.2% of V_*.

Sum of w * delta: mine in [0.370801, 0.370857]; author 0.371106. **V_* (X): mine in [0.763232, 0.763346]; certified 0.763859108693 (higher, OK).** Every one of the 27 author densities is >= my lower bracket (`chk3.py`).

**types8.py and bandcheck.py** (rerun; outputs and all four CSVs byte-identical to the shipped ones). They test bookkeeping only: that the per-integer weight formula agrees with the combination evaluator, that the two orderings give the same coefficient, and that unordered counts are roughly delta * (number of primes). They do not test the sieve factor E/D, the totient factor 2, or the interval halving. At Y = 4*10^6 the roughness cutoff is Y^.072 = 2.98, so "rough" just means odd, and observed/limit is 0.542/0.742. The README says as much. The real normalisation test is finding 5.

## 4. OK - switched distribution lemma for up to 13 primes (proof8.md section 3)

- Each prime polynomial with a nonprincipal character is polylogarithmic on Re z = 1/2, |Im z| <= X^4 (round5 section 1), and by partial summation throughout the strip. A product of m <= 13 of them is polylogarithmic with a larger exponent. Perron at height X^4 with at most m! representations per integer: fine. Result: O_m(sqrt(X) log^{O_m(1)} X) per nonprincipal character. No GRH beyond Dirichlet L-functions is used.
- Principal-character correction: a lost product has a prime factor >= X^a dividing q; at most 13 * omega(q) X^{1-a} of them. Summed over moduli with multiplicity X^{o(1)}: X^{1-a+o(1)} = X^{.928+o(1)} = o(M).
- Ordered-product multiplicity: a squarefree product of type (n_h) appears prod n_h! times in the ordered list for a fixed bin string; dividing by prod n_h! and keeping diagonals is an upper bound. This matches the 1/(i! j! l!) in the density.
- Main term: last prime by PNT, the others by reciprocal sums over boxes; boundary layers O(epsilon). Zero-volume faces such as (5,0,0) therefore cost o(M), and the certificate charges them a positive enclosure anyway.
- Level: the switched sieve acts on 2s+1 at level D with the same block modulus; cert6.schedule asserts D + beta < .49999 (X: .486 + .0139793 = .4999793). Total error X^{1/2 + .4999793 + o(1)} = o(M). The lower (pair) and upper (switch) sieves are separate estimates, each within this budget.

## 5. OK - classical normalisation (proof8.md section 1; classical8.py)

Conversion: S(A, N^a) >= f(D/a) * (N/log N) * V(z) with V(z) = 2 C(N) e^{-gamma}/(a log N), against S = M f(D/a)/(2 e^gamma a). So M = 4 C(N) N/log^2 N, where C(N) N/log^2 N is the quantity that carries Chen's .67 (the conjectured count is twice that). Hence coefficient 4G for Goldbach and 2G for twins. Correct.

My own value at D = 1/2, a = .1, b = 1/3, no block loss, weight 1/2: S = 2.802361, J = 4.277974, I = 0.490995, G = 0.172379, **4G = 0.689517**. This is inside the author's bracket [.687543, .689808] and reproduces the Halberstam-Richert .689 to three digits (Chen's .67 is a cruder evaluation of the same expression). In classical units the three pieces are 11.2094 - 8.5559 - 1.9640. A factor-2 error in the switched term would move the answer by about 1.96, so this is a real test of the "w delta E / D" rule. For (.096, .303): 4G = 0.764408, inside [.762299, .764761]. classical8.py output is byte-identical to logs/classical.txt.

## 6. OK - nothing external enters the certificate (weights8.py, transfer8.md)

weights8.py imports head8, runs a combinatorial test and a 5 x 5 grid of single-prime weights, and prints. It writes no file. tail8.py takes the head only from `report(72, 200, 'pair', D, L)`; the 'wu' and 'cai' branches are reached only from head8's printout and types8.py. r8_X.json holds G = 132250880654, the 'pair' line. For all seven rows tail + margin equals the JSON G exactly (T 126777322161, W 132159365652, X 132250880654, Y 125901643621, V 132566851497). No number from Wu, Cai, Lichtman, Pascadi or Li enters. I did not check that the 21-term list in weights8.py is a faithful transcription of Wu's Lemma 4.2; it does not matter for G.

## 7. OK - G for every schedule used in the frontier (`chk3.py`)

| schedule | D | Delta | my G | certified | slack (at least) |
|---|---:|---:|---:|---:|---:|
| T | .485 | .0001317 | [0.127870, 0.127985] | 0.126777322161 | 0.001093 |
| W | .486 | .000359 | [0.133245, 0.133359] | 0.132159365652 | 0.001085 |
| X | .486 | .0003484 | [0.133336, 0.133450] | 0.132250880654 | 0.001085 |
| Y | .485 | .0002331 | [0.126994, 0.127109] | 0.125901643621 | 0.001093 |
| V | .486 | .0003118 | [0.133652, 0.133766] | 0.132566851497 | 0.001085 |

head8.py output is byte-identical to logs/head.txt.

## MINOR remarks

M1. proof8.md section 1, "Goldbach convention has model mass 2C(N)N/log^2 N ... 4G in the Goldbach convention": 4G is the coefficient of C(N)N/log^2 N (the literature's unit, half the conjectured count). Relative to the stated model mass the coefficient is 2G. The numbers are right; the sentence should name the unit.

M2. Section 2, "the excluded one- and two-factor types cannot occur eventually": true, but not needed. R <= 1 whenever i + j <= 2, so the inequality holds for all X (finding 1). Worth saying, because it removes an "eventually" from the pointwise step.

M3. The enclosures for types with four or more factors use mesh 1/3000 and over-estimate those densities by 2-4% (for example .015927 against .015643). Harmless direction; it costs about 5e-4 of head, roughly half the total slack. A finer mesh would add margin to the two tight rows (15,27) and graded-213.

M4. types8.py at Y = 4*10^6 has a vacuous roughness cutoff (2.98). It cannot detect a normalisation error. It should not be cited as support for V_* beyond bookkeeping.

M5. D + beta = .4999793 against .49999: the power saving is X^{-1.07e-5}, which must beat exp((1/4)(loglog X)^2) and the X^{o(1)} multiplicities. Fine asymptotically, hopeless numerically. The author says there is no effective onset; keep that visible next to every row.

M6. Section 3 states the pair region as [a,c]^2 while the bins are half-open; measure zero, no effect.

## Not checked

Section 4 (two-cut tail envelope and regenerated charges), tail8.py, solve8.py, the semiprime refinement, wall-and-bands.md, the inherited block-loss Delta and beta (taken from the Round 6b reviews, verdict SOUND), and the transcription of Wu's lemma. I did read the tail envelope W_+ <= (3/8) 1[P^- >= X^a] + (5/8) 1[P^- >= X^c] and it is correct pointwise on the four Omega <= 2 types, but its use in the charges needs its own referee.
