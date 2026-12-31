# Round 6 reproduction notes

**PROVED conditional on Dirichlet GRH.** Read round5-revised.md first, then round6-proof.md. No independent review of Round 6 has yet taken place. These are asymptotic results. The rows are separate existence assertions.

**VERIFIED.** Margins are lower bounds in the paper's normalization, printed downwards. Relative sensitivity is the percentage increase in all violation charges, with the head held fixed, which would exhaust this margin. Residues are for n modulo 5,7,11,13, with n zero modulo 4 and 3. A larger cap can always reuse a smaller-cap witness.

|Cap on shifts 3 through K−1|Earliest K in the 12 tables|Witness schedule|Residues|Margin|Charge increase to break even|
|---|---:|---|---|---:|---:|
|0–14|No pass| | | | |
|15|22|E|0,0,10,0|0.01584374|13.23%|
|16|20|F|4,5,7,12|0.01826661|15.69%|
|17–22|19|E, cap 17|0,4,7,0|0.01743116|14.75%|
|23 and above|18|D, cap 23|0,3,5,0|0.00194861|1.46%|
|25 and above, alternative|18|I, cap 25|0,3,6,0|0.00857919|6.75%|
|Minimum middle total 200|25 for this witness|C|0,0,10,0|0.00208468|1.56%|

**VERIFIED.** The minimum middle total witness has values for shifts 3 to 24 inclusive

    19 18 17 17 15 14 13 14 10 11 9 9 8 6 5 5 3 3 3 0 0 1

and zero afterwards. The total including the second shift is 201. C and H both achieve middle total 200. This is a minimum within the twelve certified tables, with a uniform tail allowance and adjustable shifts 3–42. The exact starting point of 25 is for the displayed minimum-total witness, with no secondary minimization. The solver outputs include shift orders and the matching is checked by exact primal-dual equality. The sensitivity log lists the exact order for every highlighted cap witness. In each row the margin itself is the absolute reduction in the normalized head that exhausts it. The exact thresholds for an increase in J or in I3+I4 separately are 2 margin / E and 2D margin / E at fixed other parameters. The sensitivity script prints conservative figures using .999 in place of 1/E.

**VERIFIED — reproduction.** Use Python 3.11 or later with the standard library, assertions enabled, from the extracted directory. The table generator writes r6_*.json to its own directory. Precomputed copies are included. Run the following in order.

    python round5_revised.py
    python cert6.py old A B C D E F G H I B475 B485
    python solve6.py old A B C D E F G H I B475 B485
    python effects6.py
    python sensitivity6.py
    python wall6.py
    python wall6plus.py

The included logs concatenate successful results from separate invocations. The tables old, A and B were generated with the earlier build6.py, which has identical formulas for them. The file effects6.py imports that version. The other tables use cert6.py. The solve and sensitivity scripts independently read the generated integer tables. All margins and charges in the solve/effects/sensitivity logs are in units of 10^-12 except for the ppm columns. The wall logs use 10^-14. The logarithm and convolution enclosures use no binary floating point. The separate exploratory floating-point schedule searches do not enter the proof.

**VERIFIED — correction.** The reissue uses the conservative factor Delta times E throughout the lower linear term. With the original constants the change is about 2.69 times 10^-7. The smaller figure in the sieve review is a decimal-place error. Factoring out the full expectation of U first also proves the earlier stronger bound when the bracket is positive. We retain the conservative version for reproducibility.

**OPEN.** The optimum over arbitrary continuous schedules, modified subtraction weights, different covers of violations, or additional residue primes is not computed. The obstruction in §5 of round6-proof.md applies only to its specified class.
