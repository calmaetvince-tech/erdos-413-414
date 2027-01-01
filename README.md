# Erdős problems #413 and #414: an AI-assisted exploration

**Author:** Alexios Tsakalis (direction, questions, and several of the ideas that led to results).
**Mathematics, code and cross-checks:** Claude (Anthropic) and Codex (OpenAI), each checking the other.
**Dates:** 29–31 December 2026. First public version of this repository: 30 December 2026 (afternoon). Second round (claims 6–8 below) added the same evening.

> **Read this first.** Neither problem is solved here. Nothing in this repository has been refereed by a mathematician. The proofs were written by one AI system (Codex) and read by another (Claude, including an adversarial read by separate review agents on the day of publication; their reports are in `verification/`). The certificates are exact-arithmetic scripts that check only the **final numerical inequalities** of each proof, not the analytic reductions that lead to them. All counts and certificates were re-run and are reproducible from the code here. The results on #413 are asymptotic existence statements (they are proved only for astronomically large $X$, with $\log\log X$ above 100) and exhibit no explicit example. One data claim for #414 was reproduced independently by a third party (see below). Treat every "theorem" below as a **claim with a written proof and a machine-checkable certificate for its final inequalities, awaiting human review**.

The two problems (see [erdosproblems.com/413](https://www.erdosproblems.com/413) and [erdosproblems.com/414](https://www.erdosproblems.com/414)):

- **#413.** Call $n$ a *barrier* for $\omega$ if $\omega(n-k)\le k$ for every $1\le k<n$ ($\omega$ = number of distinct prime factors). Are there infinitely many barriers? Open.
- **#414.** Let $h(n)=n+\tau(n)$ ($\tau$ = number of divisors). Do any two orbits of $h$ eventually meet? Open.

## What is in here

| Folder | Contents |
| --- | --- |
| [`erdos-413/`](erdos-413/) | Statements, the upper-bound proof, certificates for the relaxed and graded barrier claims, counting code, tables of counts |
| [`erdos-414/`](erdos-414/) | Exhaustive data on Li's hypothesis H1, the "hit law" for H2, code |
| [`codex-replies/`](codex-replies/) | Codex's replies, verbatim, as the record of the proofs (17 files) |
| [`verification/`](verification/) | Log of the re-run of every count and certificate on the day of publication, and the reports of the independent review agents |

## Summary of claims

Write $L=\log\log X$. $B(X)$ counts barriers up to $X$; $B_c(X)$ counts *$c$-relaxed* barriers, i.e. $n$ with $\omega(n-k)\le k+c$ for every $1\le k<n$.

### #413

| # | Claim | Status | Where |
| --- | --- | --- | --- |
| 1 | $B(X)\le X\exp(-\tfrac14L^2+O(L\log L))$ | Written proof, read line by line; elementary (Brun sieve with shift-dependent weights) | [`erdos-413/UPPER-BOUND.md`](erdos-413/UPPER-BOUND.md) |
| 2 | There are infinitely many 4-relaxed barriers, and $B_4(X)\ge X\exp(-(\tfrac14+o(1))L^2)$. If claims 1 and 2 are both correct, $\log(X/B_c(X))\sim\tfrac14L^2$ for every fixed $c\ge4$ | Written proof plus exact-arithmetic certificate (re-run, passes) | `codex-replies/413-05-tolerance-4.txt`, [`erdos-413/certificates/`](erdos-413/certificates/) |
| 3 | **Theorem G′.** Infinitely many $n$ with $\omega(n-k)\le k+4$ for $1\le k\le12$ and $\omega(n-k)\le k$ for **every** $13\le k<n$; at least $X\exp(-(\tfrac14+o(1))L^2)$ of them up to $X$ | Written proof plus exact-arithmetic certificate (re-run, passes) | `codex-replies/413-06-graded-barriers-and-joint-survival.txt`, certificates |
| 4 | **Theorem G.** The same with tolerances $4$ ($k\le7$), $3$ ($k=8,9,10$), $2$ ($k=11,12$), $1$ ($k=13,14$), $0$ ($k\ge15$): total tolerance 43 | As for 3; the certificate margin is small (cost $<0.994$ against a budget of 1) | as for 3 |
| 5 | **Stronger profiles from the same certificate table** (found by a review agent, not by Codex): tolerance 5 for $k\le10$ and 0 for every $k\ge11$ (cost $<0.757$); and the profile $5,5,5,4,3,4,3,2,2,2,1,1$ then 0 from $k=13$, total tolerance 37 (cost $<0.937$) | Same proof as 3–4 (it allows any bounded profile); arithmetic in `cert_profiles_extra.py` | [`erdos-413/README.md`](erdos-413/README.md) |
| 6 | **Theorem R′ (round 2).** Infinitely many $n$ with $\omega(n-k)\le k+12$ for $1\le k\le4$ and $\omega(n-k)\le k$ for **every** $5\le k<n$; at least $X\exp(-(\tfrac14+o(1))L^2)$ of them. Also **Theorem R**: tolerance 10 for $k\le5$, exact from $k=6$ | Written proof (extends the earlier construction by re-assigning roughness exponents among shifts and changing the residues of $n$ mod 3, 5, 7); certificate re-run; one adversarial AI read found no logical error after filling some unargued steps | `codex-replies/413-07-…`, [`erdos-413/certificates/round2/`](erdos-413/certificates/round2/) |
| 7 | Total tolerance 36 (profile $5,5,4,4,3,4,3,2,2,2,1,1$, then 0); within the method, exact inequalities from shift 4 are impossible at the top roughness exponent $1/36$, and uniform tolerance 3 is impossible for a stated family of schedules (Theorem D, cost $>1.1256$) | Certificates re-run; obstruction statements hold only for the families stated | as for 6 |
| 8 | At least $X^{1-o(1)}$ integers $n\le X$ with $\omega(n-k)\le16\log(k+1)$ for all $k<n$ (an explicit constant of Lau's type, for $\omega$ only) | Round 2 gave only a sketch with an unargued step; round 3 gives a complete replacement proof. Arithmetic re-run; read by Claude; **not yet adversarially reviewed** | [`erdos-413/LOGARITHMIC-BOUND.md`](erdos-413/LOGARITHMIC-BOUND.md) |
| 8b | **Round 4.** $\gg X/\log^3X$ integers $n\le X$ with $n-1$ prime, $\omega(n-2)\le3$, $\omega(n-3)\le15$ (tolerances $(0,1,12)$ on the first three shifts; no control of later shifts). Adapts Heath-Brown–Li's almost-prime triples | Written proof and certificate (re-run); one adversarial AI review found no error; relies on a cited proposition used slightly outside its literal hypotheses; thin margin | [`erdos-413/CHEN-DIVIDED-SHIFT.md`](erdos-413/CHEN-DIVIDED-SHIFT.md) |
| 8c | **Round 5, conditional on GRH for Dirichlet L-functions.** At least $X\exp(-(\tfrac14+o(1))L^2)$ integers $n\le X$ with $n-1$ prime, $\omega(n-2)\le3$, $\omega(n-k)\le k+21$ for $3\le k\le26$, and $\omega(n-k)\le k$ for **every** $k\ge27$ (also: $+20$ for $3\le k\le27$, exact from 28). The Chen-type head and the barrier tail hold for the same $n$ | Written proof and certificate (re-run); two adversarial AI reviews found no error affecting the claim; thin margins (0.006–0.008); asymptotic only; **conditional** | [`erdos-413/CONDITIONAL-CHEN-HEAD-GRADED-TAIL.md`](erdos-413/CONDITIONAL-CHEN-HEAD-GRADED-TAIL.md) |
| 8d | **Round 6b, conditional on GRH for Dirichlet L-functions.** Same shape as 8c with better constants: $n-1$ prime, $\Omega((n-2)/2)\le2$, $\omega(n-k)\le k+18$ for $3\le k\le19$ and $\omega(n-k)\le k$ for every $k\ge20$ (margin 0.026); also $(+20,\ \text{exact from }19)$ (margin 0.013), $(+17, 21)$, $(+16, 22)$, and a thin $(+19, 19)$ (margin 0.0009). Within the stated family of certificates, exactness from shift 9 or earlier is impossible | Written proof and exact-arithmetic certificates by Codex. **The first version of this round (cut 1/4; rows such as $(+17,19)$ and "total 200") contained a fatal coefficient error found by two review agents and is withdrawn**; the corrected version was re-run here (12 tables byte-identical, all logs identical) and refereed by two fresh review agents, who found no error. Not read by a mathematician | [`erdos-413/CONDITIONAL-ROUND6B.md`](erdos-413/CONDITIONAL-ROUND6B.md), [`certificates/round6b`](erdos-413/certificates/round6b), [`certificates/round6-withdrawn`](erdos-413/certificates/round6-withdrawn/WITHDRAWN.md), four reports in [`verification/`](verification) |
| 8e | **Round 7, conditional on GRH.** On the same integers as 8d (rows $(+18,20)$ and $(+20,19)$): at least $0.0017\,\mathcal M$ of them have $(n-2)/2$ prime, **or** $(n-2)/2=ru$ with primes $r<u$ and $X^{0.0965}<r<X^{0.498}$ (resp. $X^{0.0962}<r<X^{0.499}$). This removes balanced semiprimes and a thin band above the roughness threshold; it does **not** make shift 2 exact. Also: an explicit statement of what would suffice (an upper bound for the composite mass), shown to be consistent with the Hardy–Littlewood prediction (expected 2.27 against 2.54 allowed) but equivalent in strength to a Sophie Germain-type statement | Proof and exact certificates by Codex; re-run here (logs identical); two review agents: refinement sound, the "bilinear hypothesis" is a correct deduction but a restatement of the conclusion, all nine citations verified online. Not read by a mathematician | [`erdos-413/round7`](erdos-413/round7), [`certificates/round7`](erdos-413/certificates/round7), [`review-round7-refinement.md`](verification/review-round7-refinement.md), [`review-round7-bilinear-sources.md`](verification/review-round7-bilinear-sources.md) |
| 8f | **Round 8, conditional on GRH.** Stronger Chen head (two-band weight with a positive pair term; head 0.132 against 0.095): $n-1$ prime, $\Omega((n-2)/2)\le2$, $\omega(n-k)\le k+17$ for $3\le k\le19$ and $\omega(n-k)\le k$ for every $k\ge20$ (margin 0.033); also $(+18,\ \text{exact from }19)$ (margin 0.011) and $(+16, 21)$ (0.016); thin rows $(+15,27)$ and graded total 213. Method-specific obstruction improved: exactness from shift 10 or earlier is impossible in the two stated certificate families | Proof and exact certificates by Codex; re-run here (11 tables byte-identical, 10 logs identical); two fresh review agents: head sound (independent values 0.1333–0.1335 against certified 0.13225; classical normalisation reproduces Halberstam–Richert's 0.689), tail, tables, frontier and walls sound. Nothing from Wu, Cai, Lichtman or Pascadi enters the certificates. Not read by a mathematician | [`erdos-413/round8`](erdos-413/round8), [`certificates/round8`](erdos-413/certificates/round8), [`review-round8-head.md`](verification/review-round8-head.md), [`review-round8-tail-tables-wall.md`](verification/review-round8-tail-tables-wall.md) |
| 8g | **Round 9, conditional on GRH.** A recursive (adaptive) factorial-moment charge for failing shifts roughly halves the tail cost. Results: $n-1$ prime, $\Omega((n-2)/2)\le2$, $\omega(n-k)\le k+16$ for $3\le k\le18$ and $\omega(n-k)\le k$ for every $k\ge19$ (margin 0.022); $(+15,\ \text{exact from }21)$ (0.027); **exact from shift 18** with tolerance 21 on shifts 3–17 (margin 0.0087; 0.032 with tolerance 46); thin rows $(+20,18)$ and graded total 191. The round 8 obstruction, recomputed with accurate logarithms, gives $13\le K_0^{\rm opt}\le19$ for the two old certificate families; the recursive charge lies outside them, and no obstruction is known for it | Proof and exact certificates by Codex; re-run here (22 tables byte-identical, 17 logs identical); two fresh review agents: pointwise inequality re-proved and tested on 2,864 exponent multisets, cost recomputed by independent dynamic programming and Monte Carlo (true cost 0.00701 against tabulated 0.00731 at the reference cell; 1,147 cells checked), head and frontier confirmed with unrestricted assignment. Not read by a mathematician | [`erdos-413/round9`](erdos-413/round9), [`certificates/round9`](erdos-413/certificates/round9), [`review-round9-recursive-charge.md`](verification/review-round9-recursive-charge.md), [`review-round9-head-frontier-wall.md`](verification/review-round9-head-frontier-wall.md) |
| 8h | **Round 10, conditional on GRH.** The recursive charge of 8g optimised by a Bellman recursion (orders 1–3, all grid cutoffs, early stopping), on finer grids. Same shape of theorem: $(+16,\ \text{exact from }19)$ margin 0.028 (recommended), $(+21, 18)$ margin 0.0136, $(+20, 18)$ margin 0.0071, $(+15, 21)$ margin 0.0325; thin rows $(+15,20)$, $(+14,29)$ and graded total 190. **Obstruction for the recursive family**: no certificate with nonnegative mark-only recursive witnesses can have exactness from shift 10 or earlier, so $11\le K_0^{\rm opt}\le18$ there; in the shipped tables start 17 falls short by 0.037 | Proof and certificates by Codex; re-run here (18 tables byte-identical, 8 logs identical); two fresh review agents: every action of the menu re-proved and tested on 8,200 exact evaluations of the stored policies, the integer enclosure re-implemented independently (all 18 tables reproduced exactly), true cost by Monte Carlo below the certified value in all 4,278 cells swept (reference cell: certified 0.0070118, true 0.0069197 ± 0.0000014); wall proof checked, 4,902 certified cells all above the wall. Not read by a mathematician | [`erdos-413/round10`](erdos-413/round10), [`certificates/round10`](erdos-413/certificates/round10), [`review-round10-bellman-recursion.md`](verification/review-round10-bellman-recursion.md), [`review-round10-wall-frontier.md`](verification/review-round10-wall-frontier.md) |
| 9 | Counts of barriers and relaxed barriers up to $10^9$, residue structure, first failures | Barrier counts reproduce known values (see credits); relaxed counts computed twice with independent code (Claude, Codex); all re-run for this repository | [`erdos-413/README.md`](erdos-413/README.md) |

In words, claim 3 says: the original inequalities of Erdős's problem can be satisfied simultaneously at every shift except the first twelve, where an additive error of at most 4 remains. **The qualitative form of this is not new**: Lau's theorem ($\omega(N-j)\le C\log j$ for all $1<j<N$, infinitely often), translated by one, already gives infinitely many $n$ with tolerance 0 from some shift onwards and bounded tolerance before it, with unspecified constants. What claims 3–7 add are explicit constants (exact from shift 13 with tolerance 4, …, exact from shift 5 with tolerance 12; total 36) and the count $X\exp(-(\tfrac14+o(1))L^2)$. The original problem (tolerance 0 at every shift) is untouched: already the first two shifts together ($n-1$ a prime power and $\omega(n-2)\le2$) are beyond what sieves are known to give.

**What is not ours.** The heuristic prediction $B(X)=X\exp(-(\tfrac14+o(1))L^2)$ and the bound $B(X)\ll_A X/(\log X)^A$ for every $A$ are in **jartox11**'s write-up (23 December 2026). The barrier counts are known: jartox11's write-up credits them to Lu ($10^8$), Mian–Siddique ($10^9$) and backlands420 ($10^{10}$, $10^{11}$); our values up to $10^9$ are reproductions. Several existing results already imply or come close to the upper bound of claim 1 (see `erdos-413/UPPER-BOUND.md`). That some fixed additive tolerance $c$ works infinitely often already follows from **Lau**'s theorem. The translation trick relating relaxed barriers to "tail" barriers is in **Mian–Siddique** and in Lau. Details and references: [`erdos-413/README.md`](erdos-413/README.md).

### #414

| # | Claim | Status | Where |
| --- | --- | --- | --- |
| 10 | The hypothesis we call H1 ($\lvert U_k\rvert\le2$, opposite parity) holds for every $2785\le k\le99{,}999$; the exceptions below that are listed | Exhaustive computation; reproduced independently by the maintainers of `MARKUS-LEARNING/erdos-414-squares`, who also extended it to $k\le200{,}000$ | [`erdos-414/README.md`](erdos-414/README.md) |
| 11 | "Hit law": the fraction of odd squares $K^2$ on which the odd river lands, times $\ln K^2$, stays near 2.83 from $K\approx3\cdot10^4$ to $3\cdot10^7$ (26,989 hits in 257,000 squares) | Measured; all seven counts reproduced exactly by Codex with a different method. Empirical, not a theorem | [`erdos-414/README.md`](erdos-414/README.md) |

## Reproducing

Plain C (no dependencies) and Python 3 (standard library only).

```sh
# certificates for claims 2-5 (a few minutes in total)
python3 erdos-413/certificates/cert_tolerance4.py
python3 erdos-413/certificates/cert_graded.py
python3 erdos-413/certificates/cert_first_two_shifts.py
(cd erdos-413/certificates && python3 cert_profiles_extra.py)
# round 2 (claims 6-8); under a minute each
(cd erdos-413/certificates/round2 && for f in frontier lower allocation signed dual extra_profiles_round2; do python3 $f.py; done)
# the certificates use `assert`: do not run them with python3 -O

# barrier counts up to 10^9 (a few minutes; also writes barriers.txt and near.txt in the current folder)
gcc -O2 -o b erdos-413/code/b.c -lm && ./b 1000000000

# #414: 4424 hits on the 35,000 odd squares with 30001 <= K <= 99999
gcc -O2 -o hc erdos-414/code/hc.c -lm && ./hc 30000 35000
```

The exact commands and outputs of the publication-day re-run are in [`verification/RERUN.md`](verification/RERUN.md).

## How this was made, and its limits

The human author has no formal training in number theory. The workflow was: he asked questions and proposed directions in plain language; Claude turned them into computations and into precise prompts; Codex answered with proofs and its own computations; Claude re-ran Codex's certificates and read the arguments; disagreements went back to Codex. Several results came from his suggestions (relaxing the barrier by an additive tolerance; letting the tolerance decrease step by step instead of being uniform).

Known corrections made along the way are part of the record and are listed in [`codex-replies/README.md`](codex-replies/README.md). In particular, an "impossibility at tolerance 3" argument was **withdrawn** by Codex in its last reply, and two optimality side-claims in that last reply ("minimum total tolerance 43", "exact from shift 13 is optimal") are **false as stated**: they hold only if every tolerance is at most 4 (found by a review agent; see claim 5).

An AI checking an AI is not peer review. If you are a number theorist and find an error, please open an issue.

## Licence

Text: CC BY 4.0. Code: MIT. See [`LICENSE`](LICENSE).
