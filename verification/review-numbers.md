# Numerical audit of the #413 / #414 repository

Auditor: independent review agent. Date: 30 December 2026.
Repository audited read-only: `/home/claude/repo`. All auditor code and outputs: `/home/claude/reviews/numbers/`.

**Result: no numerical claim was found to be wrong.** Every count I could recompute matches exactly. There are six wording/labelling issues (listed after the table) and a few items I could not check.

Note: the repository was edited while the audit ran (READMEs changed, `verification/` and `cert_profiles_extra.py` appeared). The table refers to the files as they stood at 17:22; I re-read the changed sections and checked the new Claim 5 numbers too.

## Claims table

| Claim | Where stated | My independent value | Verdict |
| --- | --- | --- | --- |
| B(10^5) = 1,187 | erdos-413/README §5 | 1187 (own sieve; also brute force over ALL shifts k<n) | CONFIRMED |
| B(10^6) = 5,942 | same | 5942 | CONFIRMED |
| B(10^7) = 32,873 | same | 32873 | CONFIRMED |
| B(10^8) = 200,209 | same | 200209 | CONFIRMED |
| B(10^9) = 1,288,601 | same | 1288601 | CONFIRMED |
| Largest barrier gap to 10^9: 11,274 after 795,867,960 | same | 11274 after 795867960 | CONFIRMED |
| Mod 30 to 10^9: 0: 628,337; 18: 220,424; 24: 439,755; others 85 | same | 628337 / 220424 / 439755 / 85 (sum 1288601) | CONFIRMED |
| B_1 at 10^6, 10^7, 10^8, 10^9 = 212,187; 1,525,230; 11,328,001; 86,349,983 | same | identical | CONFIRMED |
| Largest 1-relaxed gap: 174 after 884,065,650 | same | 174 after 884065650 | CONFIRMED |
| B_2(10^9) = 464,091,126 | same | 464091126 | CONFIRMED |
| B_3(10^9) = 831,782,542 | same | 831782542 | CONFIRMED |
| 2-relaxed max gap 26 after 992039475; 3-relaxed 10 after 736313418 | verification/RERUN.md | identical | CONFIRMED |
| omega(m) <= 9 for m < 6,469,693,230; so k <= 12 is complete for n <= 10^9 | erdos-413/README §5 | 2·3·5·7·11·13·17·19·23·29 = 6469693230; max omega seen below 10^9 is 9 (first at 223092870) | CONFIRMED (k <= 8 would already suffice for c = 0) |
| n = 16,828,638,834: first violated shift is 7, n-7 = 7·11·13·17·19·23·31·73 | same | omega(n-k) = 1,2,2,3,3,3 for k=1..6; omega(n-7) = 8; product equals n-7 | CONFIRMED |
| ...and it is the FIRST such integer | same | exhaustive enumeration of all m <= 1.7·10^10 with omega(m) >= 8 (4,358,931 of them): only one n, namely 16828638834 | CONFIRMED |
| 66 such integers up to 10^11 (jartox11) | same | 66 (enumeration of 50,326,892 candidates) | CONFIRMED |
| Certified numbers 0.0244, 0.919049…, 0.000985…, <0.947, <0.994, 1.044986, 1.00489 | erdos-413/README §3–4 | asserted exactly: loss < 244/10000; 919049066166/10^12; tail 985435171/10^12; totals 0.946028 and 0.993559; lower12 = 1044986241992/10^12; 2·(100489/200000) = 1.00489 | CONFIRMED |
| 0.966581… | erdos-413/README §3 table | script value 966580875910/10^12 = 0.966580875… | CONFIRMED as a rounding; the "…" is misleading (see issue 3) |
| "below 0.848 for c = 4" | erdos-413/README §2 | asserted: 0.0244 + 0.801 + 17/770 < 0.848 | CONFIRMED |
| Claim 5: costs <0.757, <0.881, <0.937; smallest passing total 37; best total-36 profile costs 1.0015 | erdos-413/README §3, main README | 0.756942, 0.880468, 0.936844; my own DP over tolerances 0..7: smallest passing total 37 (5554343222110…), best of total 36 = 1.001538 | CONFIRMED |
| No profile of total 42 passes with every tolerance <= 4 | erdos-413/README §3 | best total-42 cost 1.01399 (with the full fixed term); smallest passing total 43 | CONFIRMED |
| Three certificates exit 0 | README | `python3 -I` from /tmp: all three exit 0 (0 s, 16 s, 90 s) | CONFIRMED |
| \|U_k\| distribution 1: 3, 2: 99,781, 3: 210, 4: 3 for k in [3, 99999] | erdos-414/README §1 | identical, from my own program for ALL k = 3..99999 | CONFIRMED |
| \|U_k\| >= 3 for exactly 213 k, largest 2784 | same | 213, largest 2784 | CONFIRMED |
| \|U_k\| = 1 only for k = 3, 5, 315 | same | [3, 5, 315] | CONFIRMED |
| Same-parity pair only at k = 9 | same | [9] | CONFIRMED |
| Repo CSV, all 99,997 rows, all 9 columns | erdos-414/data | my program reproduces every row and column: 0 mismatches | CONFIRMED |
| Odd K in [30001, 99999]: 4,424 hits in 35,000 rows | erdos-414/README §2 | CSV: 35000 rows, sum 4424; my own full-annulus program: 4424 | CONFIRMED |
| Seven hit counts 4424, 4891, 4423, 4030, 3867, 3595, 1759 | same | my own program (different criterion): identical seven counts | CONFIRMED |
| Totals 26,989 and 257,000 | same | 26989; 257000 | CONFIRMED |
| Printed rates 2.785, 2.894, 2.816, 2.792, 2.886, 2.898, 2.753 | same | 2.7855, 2.8938, 2.8161, 2.7917, 2.8862, 2.8979, 2.7532 using hits / Σ(1/ln K²) | CONFIRMED, but column label is inexact (issue 1) |
| "near 2.83" / Codex fit 2.837 | same | mean of the seven = 2.832; pooled hits/Σ(1/ln K²) = 2.8374 | CONFIRMED |
| ± 0.032 on the fit | same | Poisson standard error is 0.0173; the meaning of ±0.032 is not stated | COULD NOT CHECK |
| Three starts merged in all 257,000 cases | same | rerun shows merged = squares for the first five windows (195,000); last two windows not re-run and my method does not test merging | CONFIRMED for 195,000; COULD NOT CHECK for 62,000 |
| 0.908 to 0.917 gates per odd square; river density 0.154 to 0.102 | same | rerun windows 1–5: 0.910, 0.915, 0.917, 0.915, 0.909; density 0.1540 … 0.1168. The values 0.908 and 0.102 would come from the two windows not re-run | COULD NOT CHECK the end values |
| "first 22 failure bounds sum to 1.79, product about 0.095" | erdos-413/README §4 | not recomputed | COULD NOT CHECK |
| b3 output "largest 725594114, composite n-1 18" | verification/RERUN.md | not recomputed (the 85 is confirmed) | COULD NOT CHECK |

## Comparison with the fresh re-run in /home/claude/rerun

- `d_b/out.txt`, `d_b3/out.txt`: B = 1187, 5942, 32873, 200209, 1288601; maxgap 11274 after 795867960; mod 30 as claimed, the 14 other classes sum to 85. Matches README and my values.
- `d_r/out.txt`: 212187, 1525230, 11328001, 86349983; maxgap 174 after 884065650. Matches.
- `d_r2/out.txt`: 464091126. `d_r3/out.txt`: 831782542. Match.
- `hc.txt`: hits = 4424, rate 2.785. `hc_big.txt`: four lines only (K0 = 100000, 300000, 1000000, 3000000): 4891, 4423, 4030, 3867. Match. The windows from 10,000,001 and 30,000,001 were not re-run there (no hc process was left running, no `s3.done`); I reproduced both myself (3595, 1759).
- `h1.csv` (complete, 99,997 lines): byte-identical to the repo CSV minus its first line. `diff` is empty; sha256 of both is bc987e4f…7196. The only difference is the 125-byte header line `k,entries_E_k,…,next_square_is_odd` in the repo file, which `h1s` does not print.

## Discrepancies and ambiguities, with suggested corrections

1. **Hit table column label.** The column "hits/squares × ln K²" is not computed with one K. `hc.c` prints hits / Σ(1/ln K²) over the window. With K = first K of the window the values would be 2.606, 2.816, 2.789, 2.784, 2.884, 2.897, 2.753 (the first row differs a lot: 2.606 against 2.785). Suggested label: "hits / Σ 1/ln K² (window average)".
2. **Code comment contradicts the README.** `h1s.c` says "U offsets (2 smallest)" in the comment above `printf`. The code prints the first two exits found, sorted. In 94 of the 213 rows with |U_k| > 2 they are not the two smallest. The README column note is right; fix the comment.
3. **0.966581…** The exact value is 0.966580875910. Write "0.966580…" or "≈ 0.96658".
4. **RERUN.md wording.** (a) "`./h1s 3 100000` (run in three pieces)": what I observed was three simultaneous `./h1s 3 100000` processes (started 16:18:57, 16:25:08, 16:25:58), all writing the same `h1.csv`; files `h1b.csv` and `h1c.csv` appeared later. The final file is correct, but the log should say what was actually run. (b) Five hc output lines are shown under the single command `./hc 30000 35000`; lines 2–5 come from other invocations (`./hc 100000 40000`, etc.). (c) It mentions `review-numbers.md` "(if present)".
5. **`cert_profiles_extra.py` does not run under `python3 -I`** (ModuleNotFoundError: `-I` removes the script folder from the import path). It runs with plain `python3` from any folder (exit 0). Either say so or insert the folder into `sys.path` in the script. Also: all certificates rely on `assert`, so `python3 -O` would silently check nothing; worth one line in the README.
6. **Faithfulness of E_k, U_k.** `h1s.c` scans m = k²−j for 1 <= j <= 2k+2 and keeps those with h(m) >= k². This is exhaustive: tau(m) < 2·sqrt(m) < 2k, so only m in I_{k−1} can reach I_k and no orbit can jump over an annulus (my program asserts both; a brute-force scan of ALL m < k² for k <= 60 agrees). So E_k is exactly "entry points of all orbits started below k²" and U_k is their first entry into I_{k+1}. That is a faithful reading of the README wording. I did not read Li's paper, so I cannot confirm it is Li's own definition (the README says "as we read it", which is the right caveat).

Minor facts, not errors: the CSV column `river_hits_door` is 1 in 6,833 rows, 6,806 on odd squares and 27 on even squares. Assert statements per script: `cert_first_two_shifts.py` 3, `cert_tolerance4.py` 27, `cert_graded.py` 22 (two sit inside loops), `cert_profiles_extra.py` 4.

## How each thing was computed

- **#413 counts** (`my413.c`): my own segmented sieve. omega is counted by marking multiples of each prime; a leftover large prime is detected by comparing the product of sieved prime powers with m (no remainder division, unlike the repo). For each n >= 3 it computes d(n) = max over k <= min(n−1, 20) of omega(n−k) − k; n is c-relaxed iff d(n) <= c. Truncation is rigorous because omega <= 9 below 6,469,693,230. One pass to 10^9 gives c = 0..3, gaps and residues. `brute413.py` checks all shifts k < n for n <= 3000 (and k < 400 up to 10^5) with a separate sieve verified against trial division.
- **n = 16828638834** (`t34.py`, `first7.c`): trial-division factorisation of n−1..n−12; then a depth-first enumeration of every m <= 10^11 with at least 8 distinct primes, testing omega(m+7−k) <= k for k = 1..6 (trial division to 4700 plus Miller–Rabin).
- **#414** (`my414.c`): tau by a prime-power sieve over blocks of annuli; E_k from all m in [(k−1)²−3, k²); exits by backward dynamic programming over the annulus (the repo iterates forward). All exits are kept. Run for k = 3..99999 and compared field by field with the CSV (`cmp414.py`). `brute414.py` (trial-division tau, forward orbits) agrees for k <= 300.
- **Hit table** (`myhit.c`, `t7.py`): for each odd K, sieve the last 60,000 integers before K², compute by backward DP which integers land exactly on K², and call it a hit if some odd integer in the first 2,000 of the window does. This differs from `hc.c` (three forward starts plus a merge test) and gives the same seven counts.
- **Certificates**: run with `python3 -I` from `/tmp`; assert statements counted with Python's `ast`. `extra.py` imports the certified cost table and redoes the profile optimisation with tolerances up to 7.
