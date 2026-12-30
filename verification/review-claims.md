# Claims / attribution / consistency / privacy review

Repository reviewed (read-only): `/home/claude/repo`. Date of review: 2026-12-30.
What I actually ran: `b.c` to 10^8 (B = 200,209, matches), `hc 30000 35000` (4,424 hits, 2.785, matches; about 4 min wall),
an awk recount of the #414 CSV (all table entries match), greps over all 13 Codex replies, a read of jartox11's WRITEUP.md,
a clone of MARKUS-LEARNING/erdos-414-squares, and web fetches of erdosproblems.com/413 and /414, four arXiv records and Ford's notes.
Not done: I did not re-run the three Python certificates or the 10^9 counts, and I did not check the mathematics of the proofs.

Verdict: no blocking privacy problem. Four things should be fixed before going public:
(A) broken `verification/` links, (B) Theorems G/G' are presented without saying that their qualitative form already follows from Lau,
(C) the description of what the third-party maintainer "wrote in the issue" is not confirmed and misstates the range,
(D) credit for the censuses is given to the wrong party (backlands420, Mian-Siddique, Lu are missing).

---------------------------------------------------------------------------------------------------

## 1. Claims of novelty, priority, correctness

**1.1 (HIGH) Graded theorems: the qualitative statement is already a corollary of Lau. Not said anywhere.**
- `README.md` l.37: "In words, claim 3 says: the original inequalities of Erdős's problem can be satisfied simultaneously at every shift except the first twelve, where an additive error of at most 4 remains."
- `erdos-413/README.md` l.55: "Unlike Claim 2, these control **every** shift of the same integer $n$; they do not follow from Claim 2 by translation."
- Problem: Lau, arXiv:2604.15042v3, Theorem 1.3 reads (fetched today): infinitely many n with ω(n−k) ≤ Ω(n−k) ≤ C log k for every 1 < k < n; the text right after it says that by translating n the same holds with C log(k+2) for 0 ≤ k < n. Since C log(k+2) ≤ k for all k ≥ K1(C), this gives at once: infinitely many n with ω(n−k) ≤ k for every k ≥ K1 and ω(n−k) ≤ k + c for k < K1, on the same integer, for some unspecified absolute (K1, c) (and with Ω for the first part). That is exactly the shape of G'. What is new here is only the explicit numbers (12 and 4; total 43) and the count. The second sentence is true but answers the wrong question (it compares with Claim 2, not with Lau). (This deduction is mine; Codex's 413-04 l.19-30 uses the same translation but only draws the uniform-c conclusion.)
- Fix, main README l.37: "In words, claim 3 says: the barrier inequalities hold at every shift from 13 onwards, and with an additive error of at most 4 at shifts 1-12, for the same integer n. That such a statement holds with *some* unspecified cutoff and error already follows from Lau's Theorem 1.3 and his translation remark; what is claimed here is the explicit values 12 and 4 and the lower bound for the count."
- Fix, 413 README l.55: add "The qualitative form (zero tolerance from some unspecified shift on, bounded tolerance before, same n) follows from Lau's Theorem 1.3 by the translation n → n−1; the claim here is the explicit profile and the count."

**1.2 (HIGH) Census credit is misattributed; our own 10^9 counts are reproductions.**
- `README.md` l.39: "The conjecture ..., the bound ..., and a census to $10^{11}$ are due to **jartox11** (23 December 2026)."
- `README.md` l.35 (claim 5): "Counts of barriers and relaxed barriers up to $10^9$, residue structure, first failures | Computed twice with independent code (Claude, Codex), re-run for this repository"
- Problem: jartox11's own WRITEUP (sect. 1, 5, 7) says the ω counts are *not* his: k ≤ 8 Lu, k = 9 Mian-Siddique, k = 10, 11 backlands420 ("The ω counts at 10^10 and 10^11 are not claimed as new"). His new items are the Ω counts beyond 10^8 and the level tables. His Table 1 has B_ω(10^9) = 1,288,603 counting n = 1, 2, i.e. exactly our 1,288,601; the values at 10^5..10^8 match the same way. Mian-Siddique already had "n−1 is a prime power and ω(n−2) ≤ 2" (which is the mod-30 structure). Codex's 413-01 l.600, l.928 and 413-02 l.359 cite backlands420 and conglu1997; the READMEs never mention either.
- Fix l.39: "... and the level statistics to 10^11 (including the 66 integers of level 7) are due to jartox11. The ω-barrier counts themselves are older: Lu (to 10^8), Mian-Siddique (to 10^9), backlands420 (to 10^11)."
- Fix claim 5 status: "B(X) for X ≤ 10^9 reproduces published values (Lu; Mian-Siddique; OEIS A005236), shifted by 2 because we start at n = 3. The relaxed counts B_1, B_2, B_3 and the gap data we did not find elsewhere." Add the three references to `erdos-413/README.md` §6.

**1.3 (HIGH) Third-party statement, see 3.10.** `erdos-414/README.md` l.36 and `README.md` l.45.

**1.4 (MEDIUM) Upper bound: prior art is understated compared with Codex's own audit.**
- `erdos-413/UPPER-BOUND.md` l.5: "Codex's audit judged it a short corollary of standard quantitative sieve estimates (for example Ford's *Sieve Methods* lecture notes, Theorem 1.7), and found closely related growing-window estimates in other December 2026 manuscripts."
- `erdos-413/README.md` l.108: "T. Tao, J. Teräväinen, simultaneous $O(k)$ bounds (a different, weaker condition)."
- Problem: 413-03 says more: (a) the solved-conjectures Pomerance-Sárközy fluctuation proof §2 "already implies our result" (l.299-327, "The crucial growing-window incidence estimate was already written down"); (b) Elliott's probabilistic sieve via Gorodetsky arXiv:2608.14190 (August, not December) also suffices (l.328-370); (c) Hughes's #647 bound X·exp(−(log log X)^{2−o(1)}) by growing window + Rankin moment + sieve, announced 8 June 2026 (l.371-398, "its announced strategy is very close to ours"); (d) Ruiz Hortal's survey of 27 December (l.418-447); (e) Tao-Teräväinen Remark 2.1 gives the scale x·exp(−c(log log x)²) and suggests a sieve upper bound ("a significant conceptual precedent", l.537-545). "other December 2026 manuscripts" is wrong for (b), (c), (e). The main README's "What is not ours" paragraph mentions none of this.
- Fix: replace the sentence by "Codex's audit (413-03) classifies it as a short corollary of existing results: Ford's Theorem 1.7 gives it directly, and so, by the audit's account, do the incidence comparison in the solved-conjectures Pomerance-Sárközy fluctuation proof and Elliott's probabilistic sieve (as restated by Gorodetsky, arXiv:2608.14190). The same growing-window / Rankin / sieve strategy was announced by S. Hughes for the divisor analogue (#647) in June 2026, and the scale exp(−c(log log x)²) with a sieve upper bound is anticipated in Tao-Teräväinen, Remark 2.1. The only problem-specific step is the choice of a different weight for each shift." Add one line to the main README's "What is not ours". Change the Tao-Teräväinen reference to "... O(k) bounds (Theorem 1.1) and Remark 2.1 on the exp(−c(log log x)²) scale".

**1.5 (MEDIUM) "checked by another AI" is only documented for claim 1.**
- `README.md` l.7: "The proofs were written by one AI system and checked by another; the numerical certificates and all counts were re-run independently"
- Problem: claim 1 has a line-by-line reading plus a second audit (413-03 E). For claims 2-4 the record shows only that the certificates were executed. The certificates check finite arithmetic inequalities; they do not check the analytic reductions (population density, block sieve, Selberg bound, tail) that turn those inequalities into theorems. 413-06 is the last reply, so Theorems G/G' have had no later audit at all, and Codex itself says of 413-05 "The proof has not been independently peer-reviewed".
- Fix: "Claim 1 was read line by line by Claude and audited a second time by Codex. For claims 2-4 the finite numerical certificates were re-run and pass; the analytic part of those proofs (about 1,100 and 1,700 lines of Codex text) has been read by Claude but not audited step by step, and the certificate does not cover it." Put the same caveat in the Status cells of rows 2-4 (e.g. "Written proof (not audited step by step) plus certificate for its numerical inequalities").

**1.6 (MEDIUM) The asymptotic law is stated flatly.**
- `README.md` l.32: "With claim 1 this gives $\log(X/B_c(X))\sim\tfrac14L^2$ for every fixed $c\ge4$"; `erdos-413/README.md` l.25 likewise.
- Problem: this is the strongest sentence in the repository (it settles the relaxed analogue of jartox11's heuristic) and it is the one a reader will quote. It inherits every caveat of 1.5.
- Fix: prefix with "If claims 1 and 2 are both correct, ...".

**1.7 (MEDIUM) Wrong reason given for the tolerance-0 obstacle.**
- `erdos-413/README.md` l.70: "The first shift requires $n-1$ to be a prime power, which is a parity-barrier problem for sieves."
- Problem: n−1 prime on its own is not a parity problem (there are infinitely many primes). The obstruction is the *pair*: n−1 a prime power and simultaneously ω(n−2) ≤ 2, i.e. n−2 = 2^a q^b, a Sophie-Germain-type two-form condition (Mian-Siddique's "classical two-form obstruction", Codex 413-04 l.52; Tao-Teräväinen Remark 1.2 per 413-03 l.535). A number theorist will stop at this sentence.
- Fix: "The first two shifts require n−1 to be a prime power and n−2 to have at most two prime factors at the same time (essentially p and (p−1)/2 both prime): a two-linear-forms prime problem, out of reach of sieves because of the parity obstruction."

**1.8 (MEDIUM) Hit law: Codex's caveats dropped.**
- `erdos-414/README.md` l.56: "with no visible drift. Codex reproduced all seven counts exactly ... and fitted $2.837\pm0.032$ with one free constant"; l.58: "**Where the constant comes from (heuristic).** ... reproduces the rate to about 1.4%; treating a gate as a random odd number overshoots by about 10%."
- Problem: 413-04 l.6 and l.700-701: "Allowing a second-order term substantially widens the uncertainty" (interval [2.6724, 3.1364]); l.810: "I would not claim a first-principles derivation of the observed constant 2.83". The 1.44% and 10.95% figures (l.800-807) are errors relative to 2.785495, i.e. the first window only, and the 1.4% version uses the *measured* feeder counts and the *measured* river density, so it is an accounting identity check, not an explanation of the constant. The seven windowed values in the README's own table range from 2.753 to 2.898.
- Fix: "... fitted 2.837 ± 0.032 with one free constant; with a second-order term allowed the interval widens to [2.67, 3.14], so a slow drift is not excluded." Retitle l.58 "A decomposition of the rate (not a derivation)" and add "figures for the first window, K ≈ 3·10^4".

**1.9 (MEDIUM) "Li's hypothesis H1"; missing credit for the small-k facts.**
- `README.md` l.45: "Li's hypothesis H1 ($\lvert U_k\rvert\le2$, opposite parity)"; `erdos-414/README.md` l.30-31.
- Problem: Li's paper does not use the names H1/H2 (checked in the PDF: Theorem 12.2 has a "size and parity" assumption and a "square gate" assumption, and Li's Remark 12.5 lists them as open). Per the maintainers' result file, |U_k| = 1 at 3, 5, 315 was already known for k ≤ 5000 (Mian-Siddique 2609.22298 §6 and their ledger), and Li's illustrative table (k ≤ 12) already shows k = 9 same-parity and |U_k| = 3 at 7, 8, 10, 11.
- Fix: "the size-and-parity hypothesis of Li's Theorem 12.2 (we call it H1; the names H1, H2 are ours)". Add: "The collapse values k = 3, 5, 315 were known for k ≤ 5000 (Mian-Siddique), and k ≤ 12 is in Li's table."

**1.10 (LOW) "conjecture" vs what jartox11 wrote.** `README.md` l.39 and `UPPER-BOUND.md` l.5 say "The conjecture". The source has a remark: "Heuristically (not proved, not used): ... suggests B_ω(x) = x·exp(−(¼ + o(1))(log log x)²)". `erdos-413/README.md` l.103 gets it right. Fix: "The heuristic prediction".

**1.11 (LOW) Origin of the ideas.**
- `README.md` l.69: "Several results came from his suggestions (relaxing the barrier by an additive tolerance; letting the tolerance decrease step by step instead of being uniform)."
- Problem: the additive relaxation is, after translation, Lau's Corollary 1.5 / the "m ≤ n − C" weakening printed on erdosproblems.com/413, and the decreasing profile is implicit in Lau's C log k. Fix: add "(both suggested independently; the first is equivalent to the weakening already on the problem page, see below)".

**1.12 (LOW) Stale first-person paragraph.** `UPPER-BOUND.md` l.38: "I am making no priority claim for this bound. I checked the live Erdős #413 page ... but have not established whether the following upper bound occurs elsewhere in the literature." It predates the 413-03 audit summarised at l.5 and reads as if written by the repository author. Fix: delete it, or prefix "[Codex, in the original reply, before the literature audit:]". Also l.3 says "The text below is Codex's proof, reformatted only", but the "Remark: relaxed barriers" (l.283-289) is not in 413-02 section F (it comes from 413-04 D); label it.

**1.13 (LOW) A lower bound rounded upwards.** `erdos-413/README.md` l.64: "is 1.04499". The certificate has 1.044986241992. Fix: "is above 1.04498".

**1.14 (LOW) "independent code (Claude, Codex)".** Codex's programs (JavaScript) are not in the repository, so the independence cannot be checked by a reader. Say so in one clause.

**1.15 (OK, no change)** The top "Read this first" box, "An AI checking an AI is not peer review", the "Limits of the method" paragraph, the withdrawn tolerance-3 obstruction, and "Empirical, not a theorem" are honest and well placed.

---------------------------------------------------------------------------------------------------

## 2. Consistency, links, commands

**2.1 (HIGH) `verification/` is empty; four references to it are broken.**
- `README.md` l.21 "[`verification/`](verification/) | Log of the re-run of every count and certificate on the day of publication, and the reports of the independent review agents"; l.65 "[`verification/RERUN.md`](verification/RERUN.md)"; `codex-replies/README.md` l.28 "see `verification/RERUN.md`". Also l.7/l.32-34 "re-run, passes" rests on that file.
- The directory exists locally with no files; git will not even create it. Fix: add RERUN.md and the review reports before publishing, or remove the row and the two sentences.

**2.2 (MEDIUM) `erdos-413/` has no data.** `README.md` l.18: "certificates for the relaxed and graded barrier claims, counting code, data". There is only `certificates/` and `code/`. Fix: drop "data" or add the output logs.

**2.3 (MEDIUM) Usage of `h1d.c` and `h1f.c` is not documented where the README says.** `erdos-414/README.md` l.71-72: "see header comment". The header comment of both files is the three lines copied from `h1s.c` and gives neither arguments nor output columns. Real usage (from `main`): `./h1d LO HI`, `./h1f LO HI`; `h1d` prints `k, hit flag, step used, gate steps separated by ';', number of gates`. Fix the table.

**2.4 (MEDIUM) Undocumented behaviour of the #413 programs.**
- No program checks `argc`; run without an argument they crash (all of `b.c b2.c b3.c corr.c r*.c h1*.c hc.c mdl.c rho2.c`).
- `b.c b2.c b3.c r.c r2.c r3.c` silently create `barriers.txt` and `near.txt` in the current directory (line 19 / 24). Add a `.gitignore` and one sentence.
- `r.c r2.c r3.c` print "barriers" for what are relaxed barriers (they differ from `b.c` only in `>k+1`, `>k+2`, `>k+3` on line 30).
- `code/b2.c` and `code/opt.py` are not mentioned in any README. Describe or remove.
- The README gives no usage line for `r*.c`, `b3.c`, `corr.c` (all take one argument N).

**2.5 (MEDIUM) Abbreviated file names are not paths.** `erdos-413/README.md` l.27 "`413-04-…`", l.96 "`codex-replies/413-01-…`, `413-04-…`", l.98 "`codex-replies/413-02-…`"; `erdos-414/README.md` l.56 "`../codex-replies/413-04-…`", l.58 "`../codex-replies/414-*.txt`". Write the full names and link them. `UPPER-BOUND.md` l.3 gives `codex-replies/413-03-...` relative to the repository root although the file sits in `erdos-413/`; and l.5 "see the main README for references" (the references are in `erdos-413/README.md` §6).

**2.6 (LOW) Code comment contradicts README.** `h1s.c` line 28: "U offsets (2 smallest)". The code prints U[0], U[1] in order of discovery (sorted among themselves); the README (l.34) is right and the maintainers of the other repository noticed the same thing (94 rows). Fix the comment. Also the header says `1<=j<=2k+2` where Li has `j ≤ 2k−2`; harmless (τ is too small for the extra j) but say so.

**2.7 (LOW) Run time.** `README.md` l.61-62 gives no time for `./hc 30000 35000`; it took about 4 minutes wall here (1 min 11 s CPU). The "several minutes each" comment sits only on the `b` line.

**2.8 Checked and consistent (no action).**
- All other relative links resolve. 13 reply files, as stated.
- `./b N`, `./hc K0 NSQUARES`, `./h1s LO HI` (LO ≤ k < HI), `./mdl K`, `./rho2 K` match the `main` functions. `hc 30000 35000` does cover odd K from 30,001 to 99,999.
- CSV: 99,997 rows; |U_k| = 1, 2, 3, 4 for 3 / 99,781 / 210 / 3 values; largest exception 2784; |U_k| = 1 at 3, 5, 315; same parity only k = 9; odd-square hits with 30,001 ≤ K ≤ 99,999: 4,424 of 35,000. All as in the README.
- mod 30: 628,337 + 220,424 + 439,755 + 85 = 1,288,601.
- Theorem statements, block parameters (A = 36, q = 39/25, g = 1.149, m_0 = 5, R_b = 2⌈0.911 m_b⌉), costs 0.0244 / 0.919049 / 0.966581 / <0.947 / <0.994 / 0.848 / 1.00489, B_1, B_2, B_3, both record gaps, 16,828,638,834, 26,989 / 257,000, 2.837 ± 0.032 agree between the READMEs, the certificates and the Codex files named.
- UPPER-BOUND.md follows 413-02 section F (same R, z, t_k, error terms).

**2.9 The four listed corrections in `codex-replies/README.md`: all present, all fairly described.**
1. Priority: 413-03 l.2, l.18 ("I would withdraw any suggestion that we originated the 1/4 conjecture"), l.58. Fair.
2. Tolerance-3 obstruction: claimed in 413-05 l.10, l.1053-1055; withdrawn in 413-06 l.9 and §9.1 (l.988-1013). Fair. Note the same withdrawal also kills the 413-05 "PROVED failure" rows for c = 1 and c = 2 (l.1094-1095); say "tolerance ≤ 3".
3. Property E: 414-05 l.2, l.15-101 (two counterexamples). Fair.
4. Execution: 413-05 l.765; 413-06 l.11, l.553. Fair.

**2.10 (MEDIUM) Retractions and corrections inside the replies that the index does not list.**
- 414-02 l.4: waiting-time record corrected (402 → 498 steps at k = 36746).
- 414-02 l.234 "3.1 An important correction", l.263 (counterexample to the shorter criterion), l.686 "Necessary correction to the theorem statement", l.860 "I therefore withdraw the PROVED status of the proposition as stated" (repaired in 414-03 §2.4, l.588).
- 414-04 l.87 "an important correction to the original interpretation"; l.282-322 correction to the renewal-rate argument (1/μ vs 1/μ²); l.697-784 digit-sum premise and Stolarsky attribution withdrawn.
- 414-05 l.261 (Model C's 1.7% agreement withdrawn as a scale-independent law); l.420-422 (the 27.4% figure withdrawn, could not be reproduced).
- 414-07 l.741 ("I would withdraw any suggestion that the two proven 1/log X hazards alone suffice"), l.594 and l.930 (a pseudo-randomness hypothesis proved false).
- 413-02 l.93 ("I would withdraw the stronger assertion that it accounts for the entire discrepancy"); l.319 (correction makes the prediction worse at 10^6).
- 413-03 l.331 and l.549: bibliographic corrections (Gorodetsky not Ford; Lau's corollary is 1.5 in v3, 1.4 in v1).
- Fix: add a fifth item, "Other corrections inside the #414 files", listing at least 414-02 l.860, 414-04 l.322 and l.784, 414-05 l.261 and l.422, 414-07 l.741.

**2.11 (LOW) "saved exactly as received".** The prompts are not included, and the replies refer to them ("the pasted attachment", "Task 1 of the attachment", "your collaborator's profile", "Idea 1c"). Add one sentence: "The prompts are not included; 'your collaborator' in 413-06 is the human author." I could not verify "verbatim" (no originals to compare).

---------------------------------------------------------------------------------------------------

## 3. Attribution check

| # | Attribution in the READMEs | Status | Evidence |
| --- | --- | --- | --- |
| 3.1 | jartox11: B(x) ≪_A x/(log x)^A | CONFIRMED | Local clone, WRITEUP.md, Theorem 1 + Corollary 2. Title in our reference matches. |
| 3.2 | jartox11: heuristic constant 1/4, "not proved, not used"; "uniform only for fixed K, so it does not reach this" | CONFIRMED | §3, Remark (3), both quotes verbatim. It is a heuristic remark, not labelled a conjecture (see 1.10). |
| 3.3 | jartox11: census to 10^11; 66 integers of first failure 7 | CONFIRMED for the 66 ("exactly 66 integers have level 7 and 13 have level 8"); CONTRADICTED for "a census to 10^11 [is] due to jartox11" as far as ω is concerned (he credits backlands420, Mian-Siddique, Lu; see 1.2). | §5, §7. Add his own caveat: in 74 of the 90 blocks of (10^10, 10^11] the level counts "rest on one program". |
| 3.4 | jartox11: date 23 December 2026 | CONSISTENT, NOT INDEPENDENTLY CONFIRMED from git | The clone is shallow (one commit, 29 December 2026, about another problem). The write-up itself dates its review and literature search 23 December 2026; Codex cites a historical commit c64686af. |
| 3.5 | Lau, arXiv:2604.15042, Theorem 1.3; unspecified C; translation noted by Lau | CONFIRMED | arXiv record (C. F. Lau, "On the Number of Prime Factors of Consecutive Integers", v1 16 April 2026, v3 13 October 2026) and PDF: Thm 1.3 is ω(n−k) ≤ Ω(n−k) ≤ C log k, 1 < k < n; C not explicit; translation remark follows; Corollary 1.5 is the tail-barrier statement. Our reference lacks author initials, title and version. Note Codex is internally inconsistent (Ω in 413-03 l.553, ω in 413-04 l.19); the theorem has both. erdosproblems.com/413 states Lau's weakening as "for all 1 ≤ m ≤ n − C". |
| 3.6 | Mian-Siddique, "Signifer": B_ω(x) ≪ x/log²x; translation remark | CONSISTENT WITH CODEX'S NOTES AND WITH JARTOX11'S WRITE-UP; not independently confirmed | A web search did not find the manuscript (it is a GitHub repository, September 2026, Theorem 4.2 per jartox11). Codex says the translation there is "for multiplicative relaxation" (413-05 l.1081); our wording "relating relaxed barriers to tail barriers" is slightly more than that. |
| 3.7 | Mian-Siddique, arXiv:2609.22298 (#414 certificates) | CONFIRMED | arXiv record: "Kernel-Checked Frontier Certificates for Erdős Problem 414", 14 September 2026. |
| 3.8 | Uyar, Lean formalisation (block Brun sieve) | CONSISTENT WITH CODEX'S NOTES; existence also in jartox11's write-up (Zenodo 10.5281/zenodo.24765171, 3 December 2026); not independently confirmed | Web search found nothing. Add the DOI to the reference. |
| 3.9 | Ford, *Sieve Methods* notes (2023), Theorems 1.5 and 1.7 | CONFIRMED | PDF on Ford's Illinois page: Thm 1.5 is Brun's pure sieve; Thm 1.7 is S(A,z) = XV(z) + O(XV(z)^{3/2}) + remainder over d ≤ z^{k+1}, k = ⌊4 log(1/V(z))⌋, as Codex quotes. (jartox11 uses Thm 2.4, a different theorem; no conflict.) |
| 3.10 | Tao-Teräväinen, O(k) bounds | CONFIRMED (existence and Theorem 1.1: arXiv:2512.01739, v2 25 April 2026); Remark 2.1 CONSISTENT WITH CODEX'S NOTES only | Our reference omits the arXiv number and Remark 2.1 (see 1.4). |
| 3.11 | Eric Li, arXiv:2606.17926, Theorem 12.2 | CONFIRMED | "Square-Annular Dynamics and Coalescence Frontiers for n+τ(n)", 16 June 2026. Theorem 12.2 has the two assumptions as described; the labels H1/H2 are not Li's; Li's table for k ≤ 12 agrees with our CSV (|U_k| = 3 at 7, 8, 10, 11; k = 9 same parity). |
| 3.12 | MARKUS-LEARNING PR #31 (GGPY, infinitely many gated squares) | CONFIRMED | Their git log: "Merge pull request #31" on 25 December 2026, directly after the commit "L2: infinitely many n with n+tau(n) a square, via GGPY E2 triples"; file `theory/fed_squares_ggpy.md`. |
| 3.13 | Goldston-Graham-Pintz-Yıldırım | CONSISTENT WITH CODEX'S NOTES and with the MARKUS-LEARNING notes (GGPY 2009, Theorem 2; arXiv math/0609615). Not opened by me. |
| 3.14 | Issue #49: what the maintainer did and wrote | **Issue page: COULD NOT REACH** (the fetch service's shared limit on github.com refused three tries; the GitHub API is not enabled for that repository in this session). Substance partly CONFIRMED from the maintainers' own repository files; one detail CONTRADICTED. | See below. |

**3.14 in detail.** `erdos-414/README.md` l.36: "The maintainer reproduced the table with two independent programs, extended the exhaustive check to $k\le200{,}000$ (we had only sampled that range), and wrote in the issue that, as far as they could tell, the statement for $2785\le k\le200{,}000$ had not appeared in the literature before that issue. See the issue for their exact words."
- Confirmed from `predictions/RESULT_2026-12-30_p52_issue49.md` and `NOTES.md` §70 in their repository (commits of 30 December 2026, 01:28 and 02:13 UTC): C and Python programs with byte-identical output for k ≤ 99,999; our CSV agrees on every row; full range to k ≤ 200,000 run with both programs, no exception; "We did not find the statistics '|U_k| ≤ 2 for 2785 ≤ k ≤ 99999', the opposite-parity count, or the mod-4 mechanism count in the literature before issue 49. Credit for them belongs to Tsakalis (issue 49); our contribution is the independent confirmation."
- Contradicted: their literature sentence is about 2785 ≤ k ≤ **99,999**, not 200,000. The 200,000 range is their own extension, which they label "not preregistered; it is an extension, not a test".
- Not confirmed: that these words were written *in the issue*. Their NOTES.md at the commit I cloned says "Reply to the issue drafted, NOT posted". It may have been posted since; I could not open the issue to see.
- Not mentioned in our README: they could not match two other numbers from the issue (the gate count 18,039 and the fitted curve 1 − 0.826^f, "a fit, not a test"). Neither number is in this repository's READMEs, so no correction is needed, only awareness.
- Fix: "The maintainers reproduced the table with two independent programs (C and Python) and then ran the full range k ≤ 200,000, which we had only sampled, finding no exception. Their result file (`predictions/RESULT_2026-12-30_p52_issue49.md` in that repository) states that they did not find the statement for 2785 ≤ k ≤ 99,999 in the literature before the issue." Link that file as well as the issue, and check the issue thread by hand before keeping "wrote in the issue". Same edit for `README.md` l.45.

**Other.** erdosproblems.com/413 and /414 reached: both open; /413 (last edited 17 April 2026) records Lau; /414 (last edited 16 November 2025) mentions neither Li nor Mian-Siddique. `erdos-413/README.md` l.102 "P. Erdős, 1979 paper" should be the full reference Codex verified (Acta Math. Acad. Sci. Hungar. 33 (1979), 71-80).

---------------------------------------------------------------------------------------------------

## 4. Privacy and safety of publishing

Searched every file (Markdown, 13 replies, C, Python, CSV, LICENSE) for e-mail addresses, home or temp paths, drive letters, `~/`, `file://`, key and token patterns, usernames, and names of unrelated projects.

1. **Personal name, 3 hits, all deliberate-looking:** `README.md:3` ("**Author:** Alexios Tsakalis"), `codex-replies/README.md:3`, `LICENSE:5` ("Copyright (c) 2026 Alexios Tsakalis"). Confirm that the real name is wanted. Note that the MARKUS-LEARNING repository already publishes the same name next to a GitHub handle (their PREREG file, line 3), so the account used to publish this repository will be linkable to it.
2. **E-mail addresses:** none. **Local paths / usernames / machine names:** none. **API keys, tokens, passwords:** none. **Private repository names or unrelated business content:** none.
3. **Third parties named in the Codex replies, with unverified characterisations.** Not private data (all from public pages), but they are an AI's judgments published under your name:
   - `413-03:99` on jartox11's submission: "I found no indication of independent human refereeing."
   - `413-03:591` "A #647 entry identifying an incorrect proof."
   - `413-03:374-398` ScottHughes; `413-03:421` Juan Sebastián Ruiz Hortal; `413-03:253` "a claimed joint Gumbel limit" (C. Davis's manuscript); `413-03:570-572` commenters Cong and Alfaiz with timestamps; `413-01:928` conglu1997; `413-03:331` a bibliographic error attributed to another manuscript.
   - Suggested: one sentence in `codex-replies/README.md`: "Statements about other people's work in these files are Codex's reading of public sources and were not checked by us."
4. **Chat residue:** "your collaborator" (413-06 l.68, 111, 117, 967, 1495, 1608, 1656), "the pasted attachment" (413-04 l.8, 468, 903). Harmless; explain (2.11).
5. **Sizes:** 36 files, about 3.0 MB in total. Largest: `erdos-414/data/erdos414_rivers_k3_to_99999.csv` 2,442,245 bytes (plain ASCII CSV). Replies 22-50 KB each. No binaries, no archives, no hidden files, no `.git` yet. Nothing unexpectedly large.
6. **Hygiene:** no `.gitignore`; running the #413 programs from the repository root drops `barriers.txt` and `near.txt` there (2.4), which could be committed by accident.
7. **Licence:** CC BY 4.0 is applied to "Text, data and proofs", which includes verbatim Codex output and short quotations from jartox11; fine as far as I can judge, but the LICENSE file contains only a one-line pointer for CC BY and the MIT text for code. No problem found.

---------------------------------------------------------------------------------------------------

## 5. How a number theorist would read it cold

Would make them dismiss it:
- The headline asymptotic "log(X/B_c(X)) ~ ¼(log log X)² for c ≥ 4" rests on about 1,100 lines of chat-formatted AI text plus a script that checks constants. There is no self-contained proof document for claims 2-4; they would have to reconstruct it from a transcript.
- "The first shift requires n−1 to be a prime power, which is a parity-barrier problem" (1.7) is wrong as stated and signals that nobody on the project knows the area.
- Theorems G/G' are presented as the striking result, with no mention that Lau's Theorem 1.3 already gives the qualitative statement (1.1). They will see this in a minute and assume the rest is equally unaware.
- The upper bound is a two-page pure Brun sieve exercise; Codex's own audit calls it a short corollary. Calling it "Claim 1" at the top of the table oversells it; the honest framing is "the expected upper bound, written out".
- Names H1/H2 attributed to Li, a 2.83 "law" from seven windows, and replies partly in Greek and tab-separated tables all read as amateur.

Would make them take it seriously:
- The "Read this first" box, the explicit list of what is not theirs, the published retractions, and "an AI checking an AI is not peer review". This is more candid than most such repositories.
- Everything numerical is small, dependency-free and re-runs: I reproduced B(10^8), the 4,424 hits and the whole H1 table in minutes; a third party reproduced and extended the H1 data.
- The upper-bound proof is short, standard and checkable in ten minutes; the shift-dependent weights t_k = k/L giving ½ − ¼ = ¼ is a clean observation, and matching jartox11's heuristic constant is a real (if modest) point.

What they would look for first and not find:
- A single LaTeX/PDF note for Claim 2 with all lemmas stated: the density exp(−(¼+o(1))L²) of the prescribed population, the lower-bound block sieve with its level of distribution, the Selberg bound for violations with a forced divisor, and uniformity in the H = ⌈10L⌉ shifts. Without it the lower bound cannot be assessed.
- A precise comparison with Lau (what Corollary 1.5's k_0 would be if made explicit) and with Tao-Teräväinen Remark 2.1, Hughes (#647) and the Elliott/Kubilius-model route.
- Any sanity check of the lower-bound construction against data (for instance, does the predicted density of 4-relaxed barriers in the W | n progression agree with a count?), and the `verification/RERUN.md` log that the README promises.
