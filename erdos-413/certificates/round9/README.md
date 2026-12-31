# Erdős 413 · Round 9

**PROVED conditional on Dirichlet GRH and the inherited sieve lemmas.** A recursive divisor charge certifies exactness from shift 18 while keeping the Round 8 head conditions. The more robust witness is $(21,18)$, and $(20,18)$ has less room. The original profiles $(17,19)$ and $(16,20)$ requested as tests now have substantial margins. No result here changes the second shift. These calculations are pending independent review.

Read [the adaptive proof](proof9.md) and [the new head and obstruction](bands-and-wall9.md). Earlier proof files included for the inherited results are round5-revised.md, round6-proof.md, proof8.md and wall-and-bands.md. Earlier references to scripts and schedules outside this package concern their original archives.

## VERIFIED · Where the saving came from

Margins in units $10^{-12}$, maximizing over the schedules and classes at each stage. A negative number means that stage did not pass. The saturated test uses cap 46 to give shifts 3–17 their largest represented reserves. It still pays their residual charges.

|Cap, exact start|Round 8|Adaptive only|Adaptive gain|Final|
|---|---:|---:|---:|---:|
|17,19|−29371849758|54877484670|84249334428|56896788704|
|16,20|−30126416755|53809691114|83936107869|55829464526|
|46,18|−41963560952|29900302650|71863863602|32007982711|
|21,18|−80841829290|6598202261|87440031551|8705501616|
|20,18|−93528367255|−409868059|93118499196|1697431296|

The genuine Hunter saving for a single adjacent edge at starts 18, 19 or 20 is **PROVED conditional on GRH** to exceed $10^{-28}$ in normalized coefficient. This conservative guarantee is omitted from all tables. It does not explain the large change. The recursive factorial-moment majorant and the finite signed overlap correction are separate results. The gain for the same fixed witness, without reselecting residue classes, is recoverable from logs/sensitivity.txt.

## VERIFIED · Frontier and sensitivity

The printed margins use the tighter split160 head. Sensitivities are downward parts per million in one adverse component change, all others held fixed. $S,K$ decrease, $J,V$ and the tail increase. For a schedule name followed by a cap and start, the slot and residue witness is in logs/solver.txt. The capped frontier is 15 from start 21 onward, 16 at 19 or 20, and 20 at 18. The first 40 tail shifts are optimized. From 43 the same upper charge is used for every cap. Start 17 still fails the saturated test by .042875873329. This is only a finite table result.

|Cap, start|Schedule|Margin × $10^{12}$|S ppm|J ppm|K ppm|V ppm|Tail ppm|
|---|---|---:|---:|---:|---:|---:|---:|
|15,21|V|27413171684|7033|8055|68344|36018|255784|
|16,19|W|22448640024|5759|6596|55971|29493|200917|
|20,18|Q|1697431296|435|498|4252|2225|13454|
|21,18|Q|8705501616|2233|2555|21808|11415|73060|
|17,19|V|56896788704|14597|16718|141851|74756|732362|
|16,20|W|55829464526|14324|16404|139199|73350|712567|
|46,18|P|32007982711|8211|9395|80189|41969|335160|
|Graded 191|Y|151337562|38|44|379|198|1183|

The minimum total for the conservative tables is 191 on Y, residues $(0,6,10,0)$ at $(5,7,11,13)$. Its tolerances at shifts 3–21 are
$$
18,17,16,17,13,13,12,13,10,11,10,8,8,6,5,5,3,4,2
$$
and zero thereafter. This is extremely thin. The adaptive-only table has total 192 with .003588486218 room. The true three-rate alternative gives .001450226915 for $(20,18)$ and does not pass the graded 191 witness. See logs/sensitivity.txt.

**PROVED.** For the two old restricted families, accurate logs plus a finer level grid give $13\le K_{\rm opt}\le19$. The lower bound does not apply to the recursive scheme. In the new scheme there is an existence witness at 18, with no corresponding continuous-family optimum claimed. The single-slot separation test is in logs/separation.txt.

## VERIFIED · Reproduction

Run in this directory with Python and NumPy, with assertions enabled. SciPy is needed only for the exploratory LP. No library installation was necessary. The following are the commands I executed for the final results. The logs are plain text. The three stored stages r8, d9 and f9 are the old tables, adaptive raw costs, and the same costs with revised heads. front9.py applies its conservative convex majorant when reading the final files. Use the solver outputs rather than assuming raw rows are convex.

    python sensitivity8.py
    python head8.py
    python classical8.py
    python classical9.py
    python charge9.py X P W V T Y
    python charge9.py Q R S U Z
    python audit9.py
    python joint9.py
    python solve9.py P Q R S T U V W X Y Z
    python head9.py
    python bands9.py
    python types9.py
    python final9.py
    python front9.py P Q R S T U V W X Y Z
    python sensitivity9.py
    python oldwall9.py
    python wall9.py
    python sharpwall9.py
    python separate9.py
    python package9.py

The replay of the archived head8.py, classical8.py and sensitivity8.py output matched the old logs, including all seven margins. The classical enclosure was additionally tightened because the previous upper bound .689807760884 slightly exceeded .6898. The seven old margins are asserted explicitly in package9.py. Raw r8 tables are inputs, not freshly rebuilt in this round. The extra cap-14 check is a direct enumeration at start 43 over the same readers and order function. Its maximum margin is −.002670156144. I also ran pilot9.py, grid9.py, small diagnostic commands and development versions of the adaptive program. Only the exact scripts above are certificate inputs.

**VERIFIED.** The finite type counts use squarefree odd inputs between two and four million. The normalization is 134213 primes. Observed $I$ in ppm versus the integral upper bound is 542076 versus 739555 for split160 and 560988 versus 737898 for three185. The tables include empty high-factor bins. Finite tests do not establish the analytic normalization or high-factor asymptotics. Interpret the bins column as text to preserve leading zeroes.

## Changes and limitations

**VERIFIED.** Added a conditional recursion for witness costs, a separate signed forest correction, an integer cross-check, a conservative table repair, two new head variants, finer integration, corrected wording in the included Round 8 proof, range-reduced logarithms, tighter level boxes, and a one-cell strict separation. During development the raw combination of adaptive and old rows failed a convexity assertion near the truncation at 32. The reported optima use the upward repair rather than that failed check. An exploratory version of the H4 separation code had an extra mesh factor and was discarded. The shipped code uses the corrected scaling derived in bands-and-wall9.md.

**OPEN.** I did not recompute the supplied empirical census, optimize all measurable charges or cuts, prove a recursive-family wall, verify the global optimum over schedules or signed majorants, independently audit every inherited analytic lemma, compare against the latest remote repository, or obtain external or formal verification. The independent integer implementation checks slot zero of Q, V and W through reserve 32, not every cell in all eleven schedules. The work concerns the requested tail problem only.
