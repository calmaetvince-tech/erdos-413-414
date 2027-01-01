# Reading note: Lü–Wang–Wu, "On the Hardy–Littlewood–Chowla conjecture" (arXiv:2610.20242, Nov 2026)

Read on 1 January 2027 through a summarising fetch tool in three chunks (not line by line; sections 4.1–4.4 only in outline).
Preprint; its key inputs include two 2026 OpenAI preprints ("Prime Predecessors with an Even Number of Prime Factors",
"The Poisson–Dirichlet law for prime predecessors") and the acknowledgements mention ChatGPT-assisted verification.

**Claim.** Unconditionally sum_{p<=x} mu(p+2) = o(pi(x)); mu(p+2) = +1 and -1 each for half of the primes with p+2 squarefree.
Remarks: likely extends to lambda (not done); error likely O(pi(x)/(log log x)^A) (not done); arithmetic progressions not addressed.

**Method as we understood it.** Vaughan's identity on the PRIME side (U = V = x^(1/5)); Type I by a Bombieri–Vinogradov
bound for mu; Type II by Cauchy–Schwarz, reduction to counting solutions of bmn - ars = 2(a - b), a major-arc term, and for
the rest a high-moment operator bound on a prime-divisibility graph (Helfgott–Radziwiłł "Expansion, divisibility and parity",
Pilatte). An auxiliary multiplicative weight built from prime factors of p+2 of size about exp(L^0.2) is inserted and later
removed by averaging over b disjoint prime families and letting b -> infinity (source of the non-quantitative o(1)).

**Relevance to the n-2 wall of #413.**
1. The engine uses SMALL prime factors of p+2 (edges n -> n ± p of the graph). Our wall concerns (n-2)/2 with NO small prime
   factors (prime versus product of two large primes). The result is about typical shifted primes, not about the sifted ones.
2. Route that is not excluded: a sieve on p-1 is a combination of sums over p ≡ 1 (mod d) of mu((p-1)/d), and (p-1)/d is again a
   typical integer. If the method gave this with uniformity in d up to some power of x, it would be Type II information of the
   kind Harman's sieve uses. Our gap is quantitative (composite mass bounded by 2.73, needed below 2.54, about 7%), so partial
   information might already matter. Nothing of this is established; arithmetic progressions are not treated in the paper.
3. The shift p-1 itself is the subject of the cited OpenAI preprint (infinitely many p with mu(p-1) = 1). Not read yet.

# Reading note 2: OpenAI, "Prime Predecessors with an Even Number of Prime Factors" (17 Sept 2026, openai/math)

Read on 1 January 2027 from the PDF text: introduction, sections 5 (weights), statements of Theorems 6.1 and 7.1, section 8.4–8.5
(extraction). Sections 3–4 and the companion paper "Weighted dilation graphs…" (its source of structural inputs) were not read.
Status on public trackers: unreviewed.

**Claim.** Infinitely many primes p with p-1 squarefree and Omega(p-1) even.

**Mechanism.** Write p = 2u+1. A non-negative weight A(u) is built on odd u that are products of primes taken from prescribed
bands (r0 primes in each of O(log log x) dyadic-in-log bands, plus "group" primes with log p in [L^(1/10), L^(1/5)] and
[L^(3/10), L^(2/5)] used as graph marks); A(u) > 0 forces Omega(u) odd. Two distribution results for the sequence 2u+1 weighted by A:
congruences to moduli x^theta, theta < 1/2 (Thm 7.1), and a genuine Type II estimate sum_{mn = 2u+1} alpha_m beta_n A(u) << x L^(-D)
for x^b <= m, n <= x^(1-b) (Thm 6.1). Extraction is a Friedlander–Iwaniec-style sieve on N_u = 2u+1: unbalanced composites are
removed by the sieve, and **balanced semiprimes N_u = mn are bounded above by C_bal·kappa·X_A/L using the Type II estimate**
(Lemma 8.9), which leaves positive prime mass.

**Why this matters for #413.** Lemma 8.9 is exactly the kind of statement our "hypothesis BI" asks for (an upper bound for a
semiprime mass that a parity-blind sieve cannot give). It is available there because the weighted variable u carries many small
prime factors (marks); the Type II sum comes from dilating u by those primes.

**Why it does not transfer.** In #413 the pair is (s, 2s+1) with BOTH required to be prime (s = (n-2)/2, 2s+1 = n-1). Neither
carries marks. The only marked variable nearby is t = n/W, and the wall then reads: two affine forms of t prime simultaneously —
a Sophie Germain / twin-prime type statement. Indeed infinitely many barriers for omega would give infinitely many prime powers P
with omega(P-1) <= 2.

**What "below 2.54" means precisely** (units of M, rows (18,20)/(20,19) of round 7): population 2.92 = primes 0.50 + composites 2.42
(2.27 in the range X^0.100 < least prime factor < X^0.480). Needed: an upper bound 2.54 for that composite mass, i.e. within 12% of
the predicted 2.27. The parity witness has 2.73 there, so any proof must be parity-sensitive: a Type II estimate for primes of the
form 2mv+1 with m, v prime on our population. No such estimate is known for unmarked variables.
