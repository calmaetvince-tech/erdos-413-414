# Erdős 413 — Round 10

**PROVED conditional on Dirichlet GRH**, using the prior analytic lemmas. Separately for each passing row there are at least
$$X\exp(-(1/4+o(1))(\log\log X)^2)$$
integers $X/2<n\le X$ with $n-1$ prime, $\Omega((n-2)/2)\le2$, and $\omega(n-k)\le k+c_k$ for all $3\le k<n$. A cap C applies to shifts 3 through K−1 inclusive and $c_k=0$ thereafter. The head is unchanged. My recommendation is **W (16,19)**. For earliest exactness with more margin than the frontier use Q (21,18). See proof10.md for the argument and wall10.md for the obstruction. The inherited files are historical, including history9.md. Their links and script names refer to earlier packages. This report supersedes the older statements on scope and verification.

## VERIFIED — Finite frontier and sensitivity

Computed over schedules P–Z and 1,485 residue choices using the shipped directed charges, capped at reserve 46. Columns after margin give floors of the individual break-even relative changes in parts per million. Decrease S or K (positive head contributions), increase J or V (subtractions), or inflate all charges together, each separately. For strict room take less than the listed figure. Multiple errors must be added in absolute margin units. Thin rows are especially sensitive to head changes.

|Cap, start|Schedule|Margin × $10^{12}$|S|J|K|V|Charges|
|---|---|---:|---:|---:|---:|---:|---:|
|14,29 thin|P|227790358|58|66|570|298|1789|
|15,20 thin|W|335571078|86|98|836|440|2507|
|16,19|W|28188075740|7232|8282|70281|37034|265947|
|20,18|Q|7122765157|1827|2090|17843|9339|58994|
|21,18|Q|13580507945|3484|3986|34021|17807|118836|
|15,21|V|32513853300|8341|9554|81061|42719|318537|
|Graded 190 thin|Y|1073770951|275|315|2689|1408|8459|
|Old 191|Y|6412185067|1644|1882|16063|8408|52733|

Minimum caps are 14 for starts 29–43, 15 for 20–28, 16 for 19 and 20 for 18. No pass at 17 or earlier. The smallest total is 190 on Y with residues $(0,6,10,0)$ and shifts 3–21
$$18,17,16,17,13,13,12,13,10,10,10,8,8,6,5,5,3,4,2$$
and zero thereafter. All matching orders and residues are in logs/sol10.txt. The other exclusion lines there are relaxed sorted tests for positivity. To quantify **deficits** use logs/def10.txt, where the feasible suffix threshold is raised by .2. This tests all assignments that could have deficit below .2. At cap 46 (saturated) the best deficits in table units are in [36768053160,36768053171] for start 17 and [194999690056,194999690067] for start 16. The lower endpoints use the relaxation, the upper endpoints raw matchings. These statements concern the finite tables. **PROVED** The wider positive recursive family satisfies $11\le K_{\rm opt}\le18$ under the certificate rules of wall10.md. **OPEN** The exact optimum there.

## VERIFIED — Where the changes helped

* The old procedure already made state-dependent choices. We expanded its menu to all allowed integer-grid hinges for orders 1–3, stops and one-factor quota steps, changed the cost enclosure and extended through reserve 46. No old-charge fallback or upward convex repair. The step extension supplied no winning action. The 2000-grid counts over stored states including unreachable cells and reserve zero are 2558839 one-mark, 65577 two-mark, 186025 three-mark, 1429100 stop. These frequencies do not weight branches by their contributions.
* At X slot 0 reserve 20 the Round 9 value 7309353791 becomes 7110662462 at the same grid size with the new action search **and** new enclosure, then 7011794285 at double resolution. This comparison does not isolate a pure policy effect. The base grid alone gives 14,31 and 15,21. The 4000 refinement gives 14,30 and 15,20. The 8000 refinement adds 14,29. For (20,18) the successive margins are 1697431296 (Round 9), 6496321593 and 7122765157, gain 5425333861. For the old graded 191 profile they are 151337562, 5541601798 and 6412185067, gain 6260847505. This includes rematching for the same tolerances. The actual comparison is defined by the exact profiles in solver10.py, differing by one tolerance at shift 12.
* test10.py covers 3,000 random, equal and concentrated multisets, 500 brute-force action searches, the omitted types and a grid comparison. toy10.py tests 90 finite versions of the recursive wall. The old audit9.py is a same-scheme cross-check. It is not used as independent evidence. Excluded stale a9 files and the exploratory head9.py with misleading certificate lines. The historical coarse fixed-weight wall at 13 is +0.0651396429245514 (about +0.065140). The Round 9 accurate-box value is different. The sufficiently-large-X proviso is explicit in proof10.md.
* A preliminary local run divided by the convolution normalization twice. The order-of-magnitude check exposed this, and that run and its policies are excluded. The correct formula is in proof10.md. The new results have no external review yet.

**HEURISTIC — independent numerical check.** compare10.py uses the stored decisions but neither the directed kernel bounds nor the Bellman optimizer. It solves the delay equations by trapezoids, splits log mass linearly across lattice endpoints preserving its first moment, takes FFT powers and directly evaluates the fixed tree by backward quadrature at two resolutions. For overlapping grids the diagnostic compares the minimum of the two numerical estimates with the minimum of the certificates. The two estimates do not give rigorous error bars. logs/compare10.txt gives schedule, slot, reserve, certified integer, coarse and finer estimate, relative overhead. At h=20 the fine estimates are .00517942 (Q0), .00692015 (X0), .03605178 (W2). **VERIFIED** None of the 138 comparisons placed the finer estimate above the directed upper value. Relative rounding losses can be enormous near the absolute floor of a few units at high reserves.

## VERIFIED — Reproduction

Run in this directory with assertions enabled. Use Python, NumPy and Numba. SciPy is used for the numerical cross-check. No installation was needed here. Main commands executed (order of schedules can be changed):

    python regress10.py --rebuild
    python dp10.py X Q Y W V P R S T U Z
    python front10.py
    python fine10.py W Y V
    python fine10.py P Q
    python extra10.py
    python solver10.py
    python deficit10.py
    python wall10.py
    python test10.py
    python toy10.py
    python compare10.py
    python recheck10.py
    python package10.py

The initial tables are cost_*.json with actions_*.npz at N=2000. Fine tables minimize against N=4000 for slots 0–4 through reserve 28. Extra tables additionally allow N=8000 on slot 0 of P and W through reserve 21. A saved action is (r,B), with zero for stop and negative first coordinate encoding the negative step denominator. Each finer computation is a standalone policy, minimized only at the root. The solver uses the most refined file available in its hard-coded list. recheck10.py checks all base and 4000 tables and actions. To replay intermediate searches, change the reader in solver10.py to omit the unwanted tiers. The earlier exploratory variants were superseded. The logs include the base solver, final solver and comparisons. regress10.py checks all eleven rebuilt d9 tables byte-for-byte, the exact text of the Round 8 and 9 head and margin runs, seven and eight margins respectively, and the classical interval [0.687542823999,0.689684739564] for 4G. Round 8 charge tables are imported as historical inputs.

**OPEN / unchecked.** No continuous Bellman optimum, global optimization over schedules, new joint correction, all-slot independent numerical integration, full re-audit of inherited analytic estimates, formal proof, or live comparison with the remote repository. The files used were local Round 9 materials. No work on improving the second shift.
