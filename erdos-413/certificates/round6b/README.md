# Erdős 413 • Round 6b • Correction and reproduction

**PROVED conditional on Dirichlet GRH.** Read round5-revised.md followed by round6-proof.md. The statements are asymptotic and have no usable numerical threshold. This replacement has not been independently refereed. The old Round 6 claims at cut 1/4, including total 200, are withdrawn. No attempt is made here on the exact second shift.

## VERIFIED • Certified finite tables

Each row holds separately, with the Chen condition in the proof. Residues below are for n modulo 5,7,11,13, with n zero modulo 4 and 3. All later small primes have residue zero. Exact means starting at K inclusive. All printed margins are rounded down.

|Cap from 3|Earliest K|Schedule|Residues|Net lower bound|Uniform charge inflation to exhaust margin|
|---|---:|---|---|---:|---:|
|0–15|No pass in these tables| | | | |
|16|22|W|0,0,10,0|0.00570294|6.3946%|
|17|21|W|0,6,9,0|0.02829931|42.5001%|
|18|20|X|4,5,8,12|0.02595931|37.6290%|
|19|19|V|3,4,7,0|0.00093526|0.9926%|
|20|19|V|3,4,7,0|0.01311066|15.9795%|
|21|19|V|3,4,7,5|0.02176847|29.6618%|
|22 and higher|19|V, cap 22|3,4,7,5|0.02595186|37.4997%|
|Graded total 222|25 for this witness|Y|0,6,10,0|0.00046195|0.5255%|

The listed graded witness for k=3,...,24 is

    20 19 18 19 15 15 14 15 11 12 11 9 9 7 6 6 4 5 3 2 1 1

and zero afterwards. The total including the one unit at shift 2 is 223. The minimum refers to the fixed tables old and P through Z only, including their first-40 assignment restriction, cap of 46 on the reserve, grid, divisor orders and tail allowances. There is no secondary minimization of K for graded profiles. Failure from 18 even with free earlier shifts is checked in sensitivity6.py. The independent family lower bound from §5 excludes start 9 and earlier under its explicit hypotheses. **OPEN.** The optimum over that full family lies in [10,19].

The sensitivity log includes the actual slots, checks matching duality, and prints one-at-a-time thresholds. With net m and total charge C, the exhaustion thresholds are m/C for relative charge inflation, m for loss of head, 2m/E for J, 2Dm/E for the sum of switched integrals, and Dm/E for additional zero-small unordered density. The ppm column in the separate solver log refers only to the 40 adjustable charges. The table above uses all charges. The asymptotic o(1) errors are outside these finite sensitivity tests.

## VERIFIED • Changes since Round 6

* The zero-small triple term has twice its previous weight. Its formula is centralized in build6.parts. Both cert6.py and effects6.py import it. Both wall scripts use the corrected lower sum. The integral accepts cuts above one third, clipping the one-small range.
* New schedules P–Z replace the rejected tables in the optimization. The historical schedules are retained for the regression test only. P–U use (D,a,b)=(.485,.094,.303), V–X use (.486,.096,.303), Y uses (.485,.096,.303), Z uses (.487,.096,.303). The baseline old uses (.4889,.105,1/3).
* The tail multiplier is 3.3 for new schedules. From 43 through 2499, V–Z account for actual divisibility by 2 and 3 and use floor(2h/5). The other schedules use floor(h/3). The geometric tail estimate was weakened uniformly, including for old, to cover every schedule. The old head, frontier and minimum 299 are unchanged, but the reported margins are slightly lower. The q and growth checks are explicit in the generator. The unused coarse diagnostic matrix was removed.
* The solver retains the original assignment and discrete optimization method. The tested cap list includes 50. New independent counts, coefficient regression, sensitivity tests and both wall logs are included.

## Reproduction

**VERIFIED.** Run with Python 3.11+ and assertions enabled, from the extracted directory. The scripts use the standard library. The generator writes the JSON files next to the script. Existing copies are included. The commands below group separate runs for convenience.

    python round5_revised.py
    python effects6.py
    python regression.py
    python count_types.py
    python cert6.py Q R T U S P old V W X Y Z
    python solve6.py Q R U T S P old V W X Y Z
    python sensitivity6.py
    python wall6.py
    python wall6plus.py

The log files concatenate actual runs and may differ in order or repeated schedule headers because of caching. The main cost logs use units of 10^-12, the wall logs 10^-14, and the Round 5 script 10^-8. The head sweep uses ideal loss 0 and E=1 to compare parameters. It is not a stand-alone certificate. The exact generator uses schedule-specific losses. The numerical count test uses exact integer prime comparisons and floating quadrature for the continuous comparison, with a regression assertion against the production integrals. The finite counts do not verify an asymptotic theorem.

**HEURISTIC.** Floating schedule discovery used scan.py, focus.py, hill.py and graded_search.py. The optional search directory requires NumPy and SciPy. These scripts have no role in the certificate. They take the decimal D as an argument, for example python search/hill.py .486. They are included to document search choices, not as evidence of global optimality.
