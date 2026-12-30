# Referee report: "Chen with a divided third shift" (round 4)

Inputs reviewed (read only): `/home/claude/v4/chen-divided-proof.md`, `chen4.py`, `out_chen4.txt`, `reply.txt` (sections 2, 3).
Scratch in this folder: `chen4_copy.py` (unmodified copy, rerun), `num.py` (independent floating point), `brute.py` (elementary checks).

## Bottom line

I found no error. Every step I could check by hand or by computer is correct, including all factors of 2 in the normalisation. What I could NOT check is the inside of the cited paper: the proof rests on Heath-Brown–Li Proposition 1 and Lemma 2 used as black boxes, and one hypothesis of Proposition 1 is, read literally, violated (the paper states h in (0,1]; here, and in the paper's own application, h takes the value 0). The proof's patch for this is sound only if the constants of Proposition 1 are uniform, which I could not confirm.

Recommendation: publish as "written proof with exact-arithmetic certificate, adapting Heath-Brown–Li; not refereed", with one explicit caveat line (see end). No reason to withhold.

## Access to the paper (limits of this review)

Direct download of arXiv:1504.00533 was blocked. I could only query it through a fetch tool that returns a model-written summary of a stored copy, not the raw text. So the statements below about Proposition 1, (7), (12), Lemma 2 and the structure of the Theorem 1 proof are second-hand. I did not read the proof of Proposition 1. Items 3 and 4 depend on this.

What the summary reported:
- Proposition 1: W a finite subset of N^2; h multiplicative, stated range (0,1]; h(p,1), h(1,p) <= C1/p, h(p,p) <= C1/p^2, h(p,1)+h(1,p)-1 < h(p,p) <= h(p,1)+h(1,p); (7) is the one-dimensional product condition for h1, h2; log z1 ≍ log z2; D = z1^s1 z2^s2. Upper bound X V(z0,h*) V1 V2 F(s1)F(s2)(1+o(1)) for s_i >= 1; lower bound with f(s1)F(s2)+f(s2)F(s1)-F(s1)F(s2), s_i >= 2; error sum over d1d2 < D^(1+eps) with weight tau(d1d2)^4.
- Lemma 2: products p1...pr with p_i in [z_i, y_i] (y_i may be infinite), counted with multiplicity, product <= x; sum over q < x^(1/2)(log x)^(-B) of tau(q)^k max over reduced classes; constants depend only on r, k, A.
- Their Theorem 1 proof: same Chen combination S - (1/2) sum S_p - (1/2) N0 with N0 = triples xi1 <= p1 <= x^(1/3) < p2 < p3; forced prime p handled with first-coordinate level D/p; N0 handled by dropping the ordering and applying Lemma 2 (they use Selberg's sieve there and remark the vector sieve would also work but is weaker). In their Section 4.1, h(p,p) = 0 for p >= 5 and h(2,.) = 0, with no comment on the (0,1] range.

## Item verdicts

**1. Elementary/local facts — CORRECT (checked).**
23, 35 are exactly the classes mod 36 with s = (p-1)/2 and v = (p-2)/3 integral and coprime to 6; s = 11, 17 mod 18; 2 of 12 reduced classes, mass pi(X)/6. For l >= 5: l | s iff p = 1 mod l, l | v iff p = 2 mod l, never both, density 1/(l-1) each. On the switched variable: v = (2s-1)/3, roots -1/2 and 1/2, distinct and nonzero, and automatically coprime to s. Two of six reduced classes mod 18. n-2 = 2s with s odd, n-3 = 3v with 3 not dividing v, so omega <= 3 and <= 15. Brute force on primes < 200000 confirms (`brute.py`).

**2. Chen weight inequality — CORRECT (checked).**
Squarefree s <= X/2, all prime factors >= X^a. At most two factors exceed X^(1/3). Omega <= 2: weight <= 1. Omega >= 3: at least Omega-2 >= 1 factors are <= X^b; if two or more, weight <= 0; if exactly one, then Omega = 3 with r <= X^b < u < w, which is exactly what N counts, weight 1 - 1/2 - 1/2 = 0. Omega >= 4 with one small factor is impossible. Non-squarefree s or v cost O(X/y), weight <= 1 each. Random test of 2 million exponent configurations: no violation.

**3. Use of the vector sieve — CORRECT conditional on the paper; MINOR FIX to wording; uniformity COULD NOT CHECK.**
- The lower-bound form f F + F f - F F and the upper form F(s1)F(s2) match Proposition 1 as reported. Parameters are admissible: s1 = D/a = 4.656 >= 2, s2 = V = 5.5 >= 2; upper bounds have s1 = (D-t)/c in [1, 4.66], s2 = 5.5; z2 = X^0.002 < z1 = X^c with c >= 0.0089, so the logs are comparable. F(5.5) - f(5.5) is about 0.0009, so the loss from the second coordinate is tiny.
- Zero densities: the stated range (0,1] literally excludes h(l,l) = 0 and h(2,.) = h(3,.) = 0. The paper's own application has the same zeros, so this is almost certainly a looseness in the paper's statement, not an obstruction. The proof's "eta-mixing" repair is a genuine argument, not hand-waving: mixing gives strictly positive multiplicative h_eta satisfying (7) and (12) with the same C1 and L; the remainders change by X times sum tau^4 |h - h_eta| over a finite set, which tends to 0 for fixed X; main terms are continuous in eta. It is valid PROVIDED the implied constants in Proposition 1 depend only on C1, L, eps and the bounds on s_i. That is standard for such sieve theorems but I could not confirm it from the paper. The paragraph should say this explicitly.
- W is defined as a set; the switched count uses ordered triples (multiplicity 2). Sieve inequalities are linear so multisets are harmless, and the paper's Lemma 2 itself counts with multiplicity. The "auxiliary primes" remark works but is unnecessary.

**4. Level of distribution — CORRECT (checked), Lemma 2 fit conditional on the paper.**
Modulus is 36 d d1 d2 with d1 d2 < (X^(D-t) X^(delta V))^(1+eps); exponent t + (D - t + 0.011)(1.0001) = 0.49994999 - 0.0001 t < 1/2. The forced divisor is correctly counted in the modulus and the first-coordinate level is correctly reduced to X^(D-t); this is the same bookkeeping the paper uses (level D/p). Each modulus arises in a bounded-divisor-power number of ways, so Bombieri–Vinogradov with tau^k weights applies. Switched sum: moduli 18 d1 d2 <= X^0.49995 against x = (X-1)/2; the sequence r in [X^a, X^b], u, w > X^b, ruw <= Y, unordered, with multiplicity is exactly the shape of Lemma 2 as reported and of the paper's own W0. Classes are automatically coprime to the modulus (l | 2s±1 implies l does not divide s); the coprime-versus-all correction in the main term is O(X^(1-a) log^C), as the proof says.

**5. Normalisations — CORRECT (checked, re-derived).**
With M = (pi(X)/6) W(a) 2e^gamma a F(V):
- S/M >= [f(D/a) - F(D/a)(1 - f(V)/F(V))]/(2e^gamma a) = f_0. Correct.
- S_l/M <= (a/c)F((D-t)/c)/(phi(l) 2e^gamma a) = A((D-t)/a)/(phi(l)(D-t)) with c = a on [a, 1/3]; summing over primes gives J. Correct.
- N <= (1/2)(T/3) W(D/2) F(2) F(V), T = ordered triple count ~ X I / log X (inner integral over b < z < 1-b-t equals 2 log(2-3t)/(1-t); I checked the closed form numerically against the double integral). With W(D/2)/W(a) = 2a/D and F(2) = e^gamma: N/M <= I/D. The half-length Y = X/2 and the density 1/3 versus 1/6 cancel as claimed. Correct.
- Independent validation of all constants at once: the same three formulas with one sieve dimension, D = 1/2, a = 1/10 give margin 0.172, i.e. a count >= 0.69 C_2 x/log^2 x, which reproduces the classical Chen constant (0.67). A stray factor of 2 anywhere would not survive this test.

**6. Exclusion of Omega(v) >= 15 — CORRECT (checked).**
Subset inequality: sum over 6-subsets of (rho - sum) >= C(15,6) rho - C(14,5) = C(15,6)(rho - 6/15), positive since rho = 0.48 > 0.4; random test, no violation. Forced d | v of size X^t: level X^(D-t), cutoff X^min(a, D-t) (enlarging the set, legitimate for an upper bound), multiplier A(max(1,(D-t)/a))/(phi(d)(D-t)) in M-units; I re-derived this. D - t >= 0.0089 > delta keeps the parameters admissible. (15)_6 = 6! C(15,6) correctly accounts for ordered tuples. Subtracting the bad count over all of S from the Chen lower bound is valid (superset). Non-squarefree v are removed in the O(X/y) term before this step.

**7. chen4.py — CORRECT (checked); rigorous in every stated direction.**
- Recursion: A' = B(u-1)/(u-1), B' = A(u-1)/(u-1) are the right equations ((sF)' = f(s-1), (sf)' = F(s-1)). Index arithmetic is right: lower uses value at left endpoint over right-endpoint denominator (floor), upper the reverse (ceil); denominators j-1 >= N > 0. Grid covers up to 6, enough for 5.5 and 4.656.
- A() returns the upper enclosure at the next grid point, B() the lower at the previous; f_0 uses B lower, A upper, and B(V)/A(V) lower, which is the needed direction.
- J and I: integrands are bounded factor by factor on each cell (A decreasing in t, 1/t at left, 1/(D-t) and 1/(1-t) at right, log at left with a valid series upper bound). Upper sums are valid.
- Convolution: bins 1/6000, z[i] >= integral of du/u over the bin, starts at 12/6000 = delta; truncation at 2880 = rho drops only terms with (rho - t)_+ = 0; no-carry assertion holds; cost uses (rho - t) at the low end, A at the low end, 1/(D-t) at t + 6/6000, and (C+6)/G < D is asserted. Final division by (15)_6 (rho - 6/15) is right.
- Rerun of an unmodified copy reproduces `out_chen4.txt` exactly.
- Independent floating point (`num.py`): f_0 = 2.659743 (certified >= 2.659686), J = 4.252104 (<= 4.253263), I = 0.462388 (<= 0.462579), C = 0.041860 by fine convolution and 0.041862 ± 0.000022 by Monte Carlo (<= 0.042283). Net 0.0189 (certified >= 0.01769). All consistent with the certified directions.
- Scope note: the script certifies the numerical inequalities only, not the analytic reductions.

**8. Plausibility — no red flag.**
Integers with no prime factor below X^0.002 have roughly Poisson(log 500 = 6.2) many prime factors, so about 0.2% have 15 or more. The proof's bound is C/2.67 = 1.6% of the sifted set, a factor of about 8 above truth, which is a normal loss for an upper-bound sieve plus a Markov-type weight. The Chen part leaves 0.060/2.67 = 2.2%, so 1.6% fits. Heath-Brown–Li's 76 comes from a deliberately crude final step (their r <= 1/theta + 1/lambda); the reply says Cai later reached P_14 for p+6, the same number as here. I could confirm only that an Acta Arithmetica 179 paper with this title exists, not its statement. The margin is thin (0.0177 of 2.66), so the result is sensitive to constants, but the constants passed the classical-Chen cross-check in item 5.

## Overall recommendation

Publish as: "written proof with exact-arithmetic certificate, adapting Heath-Brown–Li (arXiv:1504.00533) Proposition 1 and Lemma 2; checked by one AI referee; not refereed by a specialist."

Add this caveat: "Proposition 1 is stated in the source with h in (0,1]; here (as in the source's own application) some local densities are zero. The limiting argument given assumes the constants of Proposition 1 depend only on C1, L, eps and the bounds for s1, s2. This and the proof of Proposition 1 were not independently verified."

Suggested edits (none affect correctness):
1. State the uniformity assumption in the eta-mixing paragraph.
2. Say plainly that sieve inequalities hold for multisets; drop the auxiliary-primes remark.
3. Mention that classes in the switched sieve are automatically coprime to the modulus.
4. Cite Cai's paper precisely once its statement has been checked by someone with access.
