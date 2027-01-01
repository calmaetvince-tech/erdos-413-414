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
