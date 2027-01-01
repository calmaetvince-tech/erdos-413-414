# Re-run log, 30 December 2026

Everything below was executed again from the files in this repository on the day of publication (cloud Linux machine, gcc -O2, Python 3 standard library).

## #413 counts

```
$ ./b 1000000000
upto 100000: barriers 1187 (this decade 905)
upto 1000000: barriers 5942 (this decade 4755)
upto 10000000: barriers 32873 (this decade 26931)
upto 100000000: barriers 200209 (this decade 167336)
upto 1000000000: barriers 1288601 (this decade 1088392)
maxgap 11274 after 795867960
barriers mod 30: 0:628337 3:2 4:2 5:2 6:4 8:18 9:2 10:1 12:17 14:14 17:1 18:220424 20:18 22:1 24:439755 26:1 28:2

$ ./r 1000000000        # 1-relaxed
upto 1000000: barriers 212187 (this decade 181567)
upto 10000000: barriers 1525230 (this decade 1313043)
upto 100000000: barriers 11328001 (this decade 9802771)
upto 1000000000: barriers 86349983 (this decade 75021982)
maxgap 174 after 884065650

$ ./r2 1000000000       # 2-relaxed
upto 1000000000: barriers 464091126 (this decade 410984042)
maxgap 26 after 992039475

$ ./r3 1000000000       # 3-relaxed
upto 1000000000: barriers 831782542 (this decade 744338432)
maxgap 10 after 736313418

$ ./b3 1000000000       # barriers outside the classes 0, 18, 24 mod 30
exceptions mod30 85, largest 725594114, composite n-1 18
```

All values agree with `erdos-413/README.md`.

## #413 certificates

```
$ python3 cert_tolerance4.py        ->  All certificate inequalities passed.
$ python3 cert_graded.py            ->  K0=13: 919049066166
                                        K0=12 lower bound: 1044986241992
                                        Monotone optimum: (966580875910, '4444444333221100000000')
                                        Unrestricted optimum: (962578760407, '4444344333231100000000')
                                        All certificate assertions passed.
$ python3 cert_first_two_shifts.py  ->  All assertions passed.
$ python3 cert_profiles_extra.py    ->  Extra profile assertions passed.
```

The first three files are Codex's code exactly as printed in its replies (the only addition is a final `print` in the third). "Optimum" in the output of `cert_graded.py` means optimum among profiles with every tolerance at most 4.

## #414

```
$ ./h1s LO HI   (several overlapping runs covering k = 3 … 99,999; rows matched by k)
```
All 99,997 rows (k = 3 … 99,999) are identical to `erdos-414/data/erdos414_rivers_k3_to_99999.csv`.

```
$ ./hc 30000 35000 ; ./hc 100000 40000 ; ./hc 300000 40000 ; ./hc 1000000 40000 ; ./hc 3000000 40000
k0=30000 squares=35000 merged=35000 hits=4424 rate=0.1264 hit*ln=2.785
k0=100000 squares=40000 merged=40000 hits=4891 rate=0.1223 hit*ln=2.894
k0=300000 squares=40000 merged=40000 hits=4423 rate=0.1106 hit*ln=2.816
k0=1000000 squares=40000 merged=40000 hits=4030 rate=0.1008 hit*ln=2.792
k0=3000000 squares=40000 merged=40000 hits=3867 rate=0.0967 hit*ln=2.886
```
These five windows agree with the table in `erdos-414/README.md`. The two largest windows (K from 10,000,001 and from 30,000,001) were **not** re-run today because the job hit a time limit; their values in the table are from the original run of 30 December and from Codex's independent reproduction; the numbers review agent reproduced both counts (3,595 and 1,759) with its own program.

## Independent reviews

Three separate AI review agents (fresh instances of Claude with no access to the working conversation) examined the repository before publication. Their reports are in this folder, unedited:

- `review-proofs.md`: adversarial read of the upper bound, of Theorems G and G′ and of the certificate code.
- `review-claims.md`: wording, credit, consistency, privacy.
- `review-numbers.md`: independent recomputation of the numerical claims with the agent's own programs (added in a second commit; it found no wrong number).

The reports describe the repository **before** the corrections they asked for were made. The main changes made in response: credit to Lau for the qualitative form of the graded theorems; credit for the known barrier counts; fuller prior-art note for the upper bound; the false "minimum 43 / optimal from shift 13" side-claims flagged and the stronger profiles added as Claim 5; description of the third-party reproduction of the #414 data made neutral.

## Round 2 (evening of 30 December 2026)

```
$ cd erdos-413/certificates/round2
$ python3 frontier.py     # exit 0; output identical to Codex's reported output
$ python3 lower.py        # exit 0; factors 0.978244 (t=0) ... 0.476077 (t=0.175), 0 from t=0.2
$ python3 allocation.py   # exit 0; total 36; 'permute 10 6 932527031453'; 'residues 12 5 978023847734 (0, 1, 3, 2)'
$ python3 allocation.py --rebuild   # exit 0; embedded table equals frontier.py's table
$ python3 signed.py       # exit 0; 551670401372 518498640 551151902732; comparison checks pass
$ python3 dual.py         # exit 0; 14 lower bounds, minimum 1125691069465
$ python3 extra_profiles_round2.py   # exit 0; R' with residues (0,1,4,3): 917700668897
```
Full outputs are stored next to the scripts as `output_*.txt`. All scripts rely on `assert`; do not run them with `python3 -O`.

Two further AI review agents examined this round before it was added: `review-round2-proofs.md` (adversarial read of the new arguments; no logical error found; several unargued steps supplied; section 2.3 judged a sketch) and `review-round2-code.md` (independent recomputation of every printed number; no unsupported number found). Neither is a substitute for review by a mathematician.

## Round 3 (late evening of 30 December 2026)

```
$ python3 erdos-413/certificates/round3/round3_checks.py
Logarithmic proof: budget, mass, block losses and summability passed.
GGPY triple: admissibility and three affine identities passed.
```
Exit 0 (30 assert statements). This round has not been examined by review agents.

## Round 4 (night of 30 December 2026)

```
$ python3 erdos-413/certificates/round4/chen4.py      # exit 0; net lower 1769014 (units of 1e-8)
$ python3 erdos-413/certificates/round4/residues4.py  # exit 0
$ python3 erdos-413/certificates/round4/total4.py     # exit 0
$ ./mem 300000000                                     # memory ratios 0.9863 0.9823 0.9886 0.9994 0.9993
```
The residue-constrained numbers of round 4 were also re-derived with separate code from the round-2 table (identical). One review agent refereed the Chen-type theorem: `review-round4-chen.md`.

## Round 5 (31 December 2026)

```
$ python3 erdos-413/certificates/round5/round5.py
head 5952084 5952085 units 1e-8
20 28 finite upper 5361243 net lower 590841 units 1e-8
21 27 finite upper 5162932 net lower 789152 units 1e-8
```
Exit 0. Both review agents re-ran the script unmodified and recomputed its numbers independently (finite costs 0.0536124254 and 0.0516293167 in exact fractions; head margin 0.0603 in floating point against the certified 0.0595).


## Round 6 and 6b (31 December 2026)

Round 6 (withdrawn): all scripts exit 0 and the 12 tables regenerate byte-identically, but the head is wrong (coefficient 1/3 for 2/3 in I_3). Direct check: with b = 1/4, the ordered double integral over the two free exponents is 0.883324, the once-per-integer density of zero-small triples is 0.147221, the required contribution is 0.294441 and the code used 0.147221; effect on G at D = 0.48: 0.153355.

Round 6b:
```
$ python3 round5_revised.py; python3 effects6.py; python3 regression.py; python3 count_types.py   # exit 0
$ python3 cert6.py Q R T U S P old V W X Y Z     # 12 JSON tables byte-identical to the shipped ones
$ python3 solve6.py Q R U T S P old V W X Y Z    # identical to logs/frontier.txt (as a set of lines)
$ python3 sensitivity6.py; python3 wall6.py; python3 wall6plus.py   # identical to the shipped logs
```
Certified heads (units 1e-12): V 95157351448, W 94885696802, X 94946706223, Y 88357895286, Z 102753826560, old 59834755671.

## Round 7 (31 December 2026)

```
$ python3 replay.py       # X and V tables byte-identical (and identical to round 6b)
$ python3 check.py        # net 1742089630 (X), 1775110547 (V); slack 93468128611, 80526629159 (units 1e-12)
$ python3 regression.py; python3 paired.py   # logs identical; 46741 prime pairs; a-shares 46741/24132/12586/14003
```
build6.py, cert6.py, solve6.py and round6-proof.md are unchanged from round 6b.

## Round 8 (31 December 2026)

```
$ python3 classical8.py; python3 weights8.py; python3 head8.py
$ python3 tail8.py X V Y Z W P Q R S T U      # 11 JSON tables byte-identical to the shipped ones (about 30 s)
$ python3 solve8.py P Q R S T U V W X Y Z; python3 sensitivity8.py
$ python3 types8.py; python3 bandcheck.py; python3 oldwall8.py; python3 wall8.py
```
All ten logs identical to the shipped ones. Heads: X 0.132250880654, V 0.132566851497.

## Round 9 (31 December 2026)

README command list run in order (charge9.py for all eleven schedules takes about 25 s, audit9.py 30 s). d9_*.json (11) and f9_*.json (11) byte-identical to the shipped ones; 17 logs identical (classical, regressions, audit, joint, solverA, head, bands, types, final, solver, sensitivity, oldwall, wall, sharpwall, separation). The files a9_P/V/X.json in Codex's package are not read or written by any program and were not copied.

## Round 10 (1 January 2027)

Needs numba. `dp10.py` for the eleven schedules (about one minute), `fine10.py W Y V`, `fine10.py P Q`, `extra10.py`: cost_*.json (11), fine_*.json (5), extra_*.json (2) byte-identical to the shipped ones. `front10.py`, `solver10.py`, `deficit10.py`, `wall10.py`, `toy10.py`, both fine runs and `extra10.py`: logs identical. `test10.py` exit 0.
