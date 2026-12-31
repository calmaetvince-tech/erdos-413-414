# Referee report: round6-proof.md, sections 1-4 (Chen cut moved to b = 1/4)

**VERDICT: WRONG as written (one FATAL coefficient error); the method is repairable, but no Round 6 frontier row survives.**
The all-large-triple term in I_3 has coefficient 1/3 where 2/3 is required. Corrected, G for schedule B falls from 0.136179 to about -0.0167 (negative), and every schedule at D <= 0.48 has G < 0.
Everything else checked (case table, I_4, J, quadrature direction, quadruple distribution lemma, level budget) is sound.
Re-optimising b with the corrected formula gives G of about 0.035 at D = 0.48, a = 0.105, b = 0.29, far below the 0.135 the frontier tables assume.

Working files: `/home/claude/reviews/v6chen/work/` (`indep.py`, `scan.py`, `scan2.py`, `corr.py`, `emp.py`).

---

## 1. FATAL - coefficient of the all-large triples in I_3 (section 2 display, and cert6.py line 37)

**Place.** Section 2: `I_3 = int_a^b P_b + (1/3) int_b^{1-2b} P_b`; cert6.py/build6.py line 37, `(1 if i<v else 3)`; wall6plus description "one third thereafter".

**Normalisation.** In round 5 the term is `-(E/2) * I/D`, where `I` is the density of the class counted once per integer (count of s <= Y is ~ Y*I/log X) and the leading 1/2 is the Chen weight. So in round 6 the bracket must satisfy

    I_3 + I_4 >= d(1,2) + d(1,3) + 2*d(0,3)

where d(j,m) is the once-per-integer density of s with j primes in [X^a, X^b] and m primes above X^b, and the factor 2 converts the outer 1/2 into weight 1 for the zero-small triples.

**My derivation.** Exponents t_i = log p_i / log X, density prod dt_i/t_i for all but the last prime and 1/(1 - sum) for the last.

- d(1,2): t in [a,b], large z < 1-t-z, z > b.
  `int_b^{(1-t)/2} dz/(z(1-t-z)) = log((1-b-t)/b)/(1-t)`, so d(1,2) = int_a^b P_b. Agrees with the paper (and with round 5 at b = 1/3).
- d(0,3): b < t_1 < t_2 < t_3. By symmetry this is 1/6 of the full region.
  `int_b^{1-b-t} dz/(z(1-t-z)) = 2 log((1-b-t)/b)/(1-t)`, so the ordered density is 2 P_b(t) and
  **d(0,3) = (2/6) int_b^{1-2b} P_b = (1/3) int_b^{1-2b} P_b.**
  Required contribution: 2*d(0,3) = **(2/3) int_b^{1-2b} P_b**.

The paper's own prose says exactly this ("divide by 3! and multiply by two because the Chen subtraction there has weight one": 2P_b * 2/6 = (2/3)P_b), but the displayed formula and the code use 1/3. As written, zero-small triples are subtracted with weight 1/2, leaving weight 1 - 1/2 = +1/2 on integers with Omega(s) = 3. The inequality "weight <= 0 when Omega >= 3" fails, so the lower bound is unproved.

**Numbers (D = 0.48, a = 0.105, b = 1/4).**

| quantity | value |
|---|---:|
| int_a^b P_b = d(1,2) | 0.877375 |
| (1/3) int_b^{1/2} P_b = d(0,3) | 0.147221 |
| I_3 as in paper | 1.024596 |
| I_3 corrected | **1.171816** |
| I_4 = d(1,3) | 0.026522 |

d(0,3) was confirmed three ways: closed form, direct 2-D quadrature over the ordered region t_1 < t_2 < t_3, and an empirical count of integers <= x with exactly three prime factors all > x^{1/4} (count*log x/x = 0.107, 0.117, 0.123 at x = 10^10, 10^12, 10^14, rising towards 0.147; incompatible with 0.0736).

**Effect on G.** Delta G = -(E/2) * 0.14722/D = -0.1534 at D = 0.48.

| schedule | D | G (paper) | G (corrected, same enclosures) |
|---|---:|---:|---:|
| B | 0.48 | 0.136179 | **-0.017212** (true value -0.01673) |
| A | 0.48 | 0.134700 | -0.018734 |
| C, D, E, F, H, I | 0.48 | 0.1347-0.1356 | -0.0178 to -0.0188 |
| G | 0.477 | 0.115226 | -0.039146 |
| B475 | 0.475 | 0.101886 | -0.053119 |
| B485 | 0.485 | 0.168870 | +0.017060 |

The largest margin anywhere in frontier6.txt is about 0.083; the deficit is 0.153. **Every row of the ROUND6.md table is void.** (ROUND6.md itself states the break-even increase of I_3+I_4 is 2D*margin/E, at most about 0.08; the needed increase is 0.147.)

**Repair options (my computation, corrected formula, a = 0.105, Delta of schedule B).**

| b | G at D=0.48 | G at D=0.485 | G at D=0.4889 |
|---|---:|---:|---:|
| 0.25 | -0.0167 | 0.0176 | 0.0432 |
| 0.28 | 0.0334 | 0.0704 | 0.0981 |
| 0.29 | **0.0348** | **0.0732** | **0.1018** |
| 0.30 | 0.0306 | 0.0705 | 0.1003 |
| 0.31 | 0.0218 | 0.0634 | 0.0944 |
| 1/3 | -0.0184 | 0.0282 | 0.0629 |

So moving the cut does help (b about 0.29 is optimal, not 1/4), but the gain is about +0.04 to +0.05 over b = 1/3, not +0.15. Lowering a to 0.095 gives G about 0.054 at D = 0.48, b = 0.30, at the price of larger tail charges. All tables and the frontier must be regenerated.

## 2. OK - combinatorial weight inequality (section 2, first paragraph)

Population facts used: s = (p-1)/2 < X/2, and all prime factors of s are >= X^a (round 5 section 2). Let j = number of prime factors in [X^a, X^b], m = number > X^b. Weight W = 1 - j/2 - (1/2)[type (1,2)] - (1/2)[type (1,3)] - [type (0,3)]. For squarefree s:

| j | m | fits? | W | needed |
|---|---|---|---|---|
| 0 | 0,1,2 | yes | 1 | <= 1 OK |
| 1 | 0,1 | yes | 1/2 | <= 1 OK |
| 2 | 0 | yes (Omega = 2) | 0 | <= 1 OK (lossy, harmless) |
| >= 2 | any, j+m >= 3 | yes | <= 0 | OK |
| 1 | 2 | yes | 1/2 - 1/2 = 0 | OK |
| 1 | 3 | yes iff a+3b < 1 (0.855) | 1/2 - 1/2 = 0 | OK |
| 1 | >= 4 | no: product > X^{a+4b} > X | - | - |
| 0 | 3 | yes iff b < 1/3 | 1 - 1 = 0 | OK |
| 0 | >= 4 | no: four primes strictly > X^{1/4} have product > X > s | - | - |

The table is complete: (2,2), (3,1), (2,3), 5+ factors (up to 9 are possible since 9a < 1) all have j >= 2, except the excluded m >= 4 cases. "Four factors strictly larger than X^{1/4} do not fit" is true, with strict inequality doing the work at the boundary; a prime equal to X^b is classed as small, consistently. The three subtracted classes are disjoint, and each such s has a unique unordered representation, so dividing ordered counts by 2!, 3!, 3! is exact. Non-squarefree s: at most sum_{l >= X^a} X/l^2 = O(X^{1-a}) = o(M), each with weight <= 1; diagonals in the ordered sums only increase what is subtracted. No gap.

The weights are right in the prose. The error of finding 1 is purely in converting weight 1 into the integral.

## 3. OK - I_4 (one-small quadruples)

d(1,3) = int_a^b dt/t * (1/3!) * int over v_1,v_2,v_3 > b of dv_1 dv_2/(v_1 v_2 v_3). Inner pair gives 2 log((1-b-t-v)/b)/(1-t-v). With s = t+v: t runs over [a, min(b, s-b)] = [a, s-b] because s-b <= 1-3b <= b for b >= 1/4, and `int_a^{s-b} dt/(t(s-t)) = (1/s) log((s-a)(s-b)/(ab))`. Range of s: [a+b, 1-2b]. Result: (2/6) = 1/3 times the stated integrand, weight 1/2 supplied by the outer E/2. **Coefficient 1/3 correct.** Direct 3-D quadrature over the ordered region gives 0.0265217, identical to the 1-D formula.

## 4. OK - J and the sieve factors

J = int_a^b A((D-t)/a)/(t(D-t)) dt is the round 5 expression with upper limit b; (D-t)/a >= 2.19 on the range so the max(1, .) is inactive. Switched sequences: ratio of counts I/2, phi(W)/phi(W/2) = 2, V_{D/2}/V_a ~ 2a/D, F(2) = e^gamma, giving N_c/M <= E*d_c/D for each class, exactly as in round 5. Using one upper sieve per class is legitimate (separate terms, same level D).

## 5. OK - numerical comparison and direction of the enclosures (cert6.py `parts`)

Independent mpmath values versus `parts(0.48, 0.105, 1/4)`:

| | mine | cert6 | direction |
|---|---:|---:|---|
| B(D/a)/D | 2.6593772 | 2.6593551 | lower, OK |
| A(D/a) | 1.2902628 | 1.2902770 | upper, OK |
| J | 2.8551848 | 2.8556630 | upper, OK |
| I_3 (as written) | 1.0245956 | 1.0247652 | upper, OK |
| I_4 | 0.0265217 | 0.0265401 | upper, OK |
| G (as written) | 0.1366359 | 0.1361789 | lower, OK |

Cell-by-cell check on [i/M, (i+1)/M]: J uses A at the left endpoint (A nondecreasing, argument decreasing in t), 1/t <= M/i, 1/(D-t) <= M/(d-i-1). I uses log((M-v-i)/v) at the left endpoint (decreasing), denominators i and M-i-1. K uses the first log at the left endpoint and the second at the right endpoint `log((i+1-l)/v) + log((i+1-v)/l)` (increasing); both arguments are >= 1 because i >= l+v; `range(l+v, M-2*v)` is exactly [a+b, 1-2b]. `lg` adds a valid geometric remainder (2/(33*(8/9)) < 1). The delay-equation tables bound each step with the correct endpoints. The code faithfully over-estimates the integrals **as written**; the only defect is the factor 3 that should be 3/2 (i.e. weight 2/3).

## 6. OK - quadruple products in the GRH distribution lemma; level

Round 5 section 1 bounds each finite prime polynomial at Re = 1/2 + 1/log X by log^{O(1)} X; the product of four is still log^{O(1)} X, the only coupled condition is the product interval (handled by Perron), multiplicity <= 4!, and a product not coprime to q contains a prime >= X^a dividing q. Error per character O(X^{1/2} log^{O(1)} X) as before. Three classes add three error terms of the same size. No higher-degree GRH needed.

Level: for B, beta <= 0.0199569, D + beta = 0.4999569 < 0.49999; the code asserts this for every schedule, and the tail sum 4n(g/q)^t/(1-g/q) correctly dominates R_j = 4m_j. Loss bound: (0.96e/4)^4 * 3 = 0.543 < 16/27, first tail count >= 45 asserted. Upper applications have D - t >= 0.23 (head) and D - rho >= 0.001 > 1/Y (tail).

## 7. OK - sections 1 and 3 spot checks

- 1485 = 3*5*9*11 classes and the formula for s_k are right; slot rule "first j with m_j >= k-1" matches m_j counting the head unit.
- Q(h, theta; r, rho): from sum over r-subsets >= C(h,r)(rho - r/h); unordered prime sets give 1/r!, so the prefactor E/((h)_r (rho - r/h)) is right. Left-endpoint weights are valid because (rho-t)/(D-t) and A((D-t)/a) both decrease in t, and bin-index convolution places mass at the smallest possible sum.
- Tail: s_k <= 6 + floor(log_17 k); 8.62 + 0.96(1 + 3 log 625) = 28.12 < 28.48; 3/(1 - 1/(3*0.47)) = 10.3 <= 11; grouped sum coefficient 105 >= 103. All fine.

## 8. MINOR - consequences outside sections 1-4

- Section 5 / wall6plus.py also uses weight 1/3 after the cut. There it under-subtracts in an *upper* bound for G, so the obstruction statement stays valid but is weaker than it could be.
- ROUND6.md, effects6.py, sensitivity6.py, all r6_*.json `G` fields and frontier6.txt inherit the wrong G.
- Section 2 should state explicitly that the bracket is d(1,2) + d(1,3) + 2 d(0,3); the present prose and display contradict each other.
