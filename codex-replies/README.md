# Codex's replies, verbatim

These are the replies of Codex (OpenAI) to prompts prepared by Alexios Tsakalis with Claude (Anthropic), 29–30 December 2026, saved exactly as received (plain text; formulas in LaTeX with `\( \)` and `\[ \]` delimiters; tables are tab-separated). They are the written record of the proofs referred to in the READMEs. Codex labels each statement PROVED, VERIFIED, HEURISTIC or OPEN; those labels are Codex's own.

| File | Subject |
| --- | --- |
| `414-01-independent-computation.txt` | Independent recomputation of the first #414 findings (in Greek) |
| `414-02-highway-route-to-H1.txt` | Structure of the exceptional annuli for H1 |
| `414-03-live-gates-and-2-adic-trap.txt` | Live gates, density-one entry |
| `414-04-coalescence-rates-renewal-model.txt` | Renewal model for coalescence rates |
| `414-05-out-of-sample-renewal-experiments.txt` | Out-of-sample tests |
| `414-06-arithmetic-of-escape.txt` | Merger budget census, a lower-bound sieve |
| `414-07-conditional-hazards.txt` | Conditional hazards, revised H1 criterion |
| `413-01-verification-to-1e9-and-prediction-greek.txt` | Independent barrier counts to 10^9, heuristic prediction (in Greek) |
| `413-02-dependence-correction-and-upper-bound.txt` | Dependence-corrected model; **the upper bound with constant 1/4** (section F) |
| `413-03-priority-and-proof-audit.txt` | Literature and priority audit; second audit of the upper-bound proof |
| `413-04-relaxed-barriers-c6-and-414-verification.txt` | Relaxed barriers with tolerance 6; reproduction of the #414 hit counts |
| `413-05-tolerance-4.txt` | **Tolerance 4** with certificate |
| `413-06-graded-barriers-and-joint-survival.txt` | **Graded barriers (Theorems G, G′)** with certificate; withdrawal of the tolerance-3 obstruction |
| `413-07-corrected-frontier-reallocation-shift5.txt` | Accepts correction 5 below; **Theorems R, R′ (exact from shift 6, from shift 5)**, total tolerance 36, lower population factor, signed correction, new obstruction for tolerance 3. Links to Codex's local files were replaced by the file names; nothing else was changed |
| `413-08-first-shifts-parity-and-logarithmic-proof.txt` | Round 3: where the parity barrier really sits (Chen gives tolerances (0,1) on shifts 1–2 in isolation), why this cannot yet be combined with Theorem R′, a complete replacement proof of the $16\log(k+1)$ bound, a small parity lemma. Not yet adversarially reviewed |
| `413-09-chen-with-divided-third-shift.txt` | Round 4: the truncated problem; local obstruction at the prime 3; **Chen with a divided third shift, profile (0,1,12)**; residue optimisation with $n-1$ free of forced factors |
| `413-10-conditional-chen-head-with-graded-tail.txt` | Round 5: **conditional on GRH**, the Chen head (n-1 prime, omega(n-2) <= 3) and a graded barrier tail on the same integers; status of the November 2026 GRH announcement as Codex found it; an unconditional exponential-saving distribution result and what is still missing unconditionally |
| `413-11-round6-WITHDRAWN.txt` | Round 6 as first delivered. **Withdrawn**: fatal coefficient error (see note 9) |
| `413-12-round6b-corrected.txt` | Round 6b: the correction, coefficient audit, counting self-test, new frontier (18,20), (20,19), obstruction K0 >= 10 |
| `413-13-round7-second-shift.txt` | Round 7: refined alternative at shift 2 (prime, or semiprime with unbalanced factors), what would suffice, literature audit, conditional full statement |
| `413-14-round8-stronger-head.txt` | Round 8: two-band Chen weight with pair recovery, new frontier (17,20), (18,19), obstruction K0 >= 11 |
| `413-15-round9-recursive-charge.txt` | Round 9: recursive factorial-moment charge, exactness from shift 18, split-band head, wall with accurate logarithms (the summary table misquotes one wall value: fixed-weight family, start 13 is +0.065140) |
| `413-16-round10-bellman.txt` | Round 10 (summary message): Bellman-optimised recursive charge, frontier (16,19), (21,18), wall 11 <= K0 <= 18 for the recursive family |

## Corrections that later files make to earlier ones

Read the files with these in mind.

1. **Priority (413-02 → 413-03).** 413-02 presents the constant 1/4 without knowing of jartox11's write-up. 413-03 finds it and withdraws any suggestion that the conjecture or the bound "every power of log" originated here.
2. **Tolerance-3 obstruction (413-05 → 413-06).** 413-05 claims that a single weighted-subset bound with the stated budget cannot reach tolerance 3 for any allocation of roughness exponents. 413-06, section 9, withdraws this (an incorrect equation in the Jensen argument) and replaces it by a narrower statement at the fixed cutoff $X^{1/36}$.
3. **Property E (414-05).** 414-05 gives a counterexample to the formulation of "Property E" used in the earlier #414 files.
4. **Execution of the certificates.** In 413-05 and 413-06 Codex says it could not execute the Python transcription of its certificates in its own environment. They were executed for this repository; see `verification/RERUN.md`.

5. **Optimality side-claims in 413-06 (found in review, not corrected by Codex).** 413-06 sections 1, 5.2, 6 and 18 say that total tolerance 43 is the minimum and that exact inequalities from shift 13 are optimal for its architecture. Its search only tried tolerances up to 4. With tolerances 5 and 6 the same cost table passes stronger profiles (see `erdos-413/README.md`, Claim 5). Theorems G and G′ themselves are not affected.
6. **Consequence of correction 2.** The rows of 413-05 that record "PROVED failure" at tolerances 1 and 2 rest on the withdrawn obstruction and should be read as "not achieved".
7. **Other self-corrections inside the #414 files and 413-02.** The #414 replies revise their own earlier models and statements in several places (for example in 414-02, 414-04, 414-05 and 414-07); when two files disagree, the later one is the intended reading.

8. **Notes on 413-07 from the round-2 reviews.** (a) The assignment list in its section 5.2 is slot → shift; read the other way it fails. (b) "Minimum 37 / true original frontier" in sections 1 and 1.3 is an artefact of two rounded constants: total 36 already passes in the original schedule with tight constants. (c) Its section 2.3 is a sketch with an unargued step. (d) It says the `--rebuild` cross-check of `allocation.py` was not executed; it was executed for this repository and passes. (e) Its `alloc` output as first received was truncated; the full output is in `erdos-413/certificates/round2/output_allocation.txt`.

9. **413-11 is withdrawn.** Its head used coefficient 1/3 where 2/3 is required for products of three primes above the Chen cut; every result at cut 1/4 in it is unproved. 413-12 is the corrected replacement. (413-12 says 275,950 for one count where its own log has 276,950.)

The replies also contain Codex's judgments about other people's manuscripts (what they prove, how they were produced). These are Codex's unverified readings, not statements of fact by the author.

Nothing in these files has been refereed by a mathematician.
