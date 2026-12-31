# Round 9 · Head, normalization and obstruction

## B. PROVED conditional on Dirichlet GRH · Two extensions

Retain the base sieve to $X^{.072}$ and all notation in the amended proof8.md. Write $i,j,k,l$ for prime counts in increasing exponent bins with edges $(.072,c,d,1/3,1)$. The final switched weight is the raw numerator $v$ divided by eight for one or two factors, and $\min(v,0)/8$ otherwise. Here are the two raw numerators.

|Name|$c,d$|$v$|
|---|---|---|
|split160|.160, .200|$8-5(i+j)-3k+i(i-1)+2ij$|
|three185|.185, .215|$8-5i-4j-3k+i(i-1)+ij$|

The old interval split in split160 leaves the two lowest single-prime penalties equal. It changes the pair reward by deleting the middle-middle pair. The genuine three-rate alternative three185 also halves the low-middle reward. No third-order recovery is claimed. A finite linear program guided the search. An exact finite comparison then selected the cuts among the 30 candidates in bands9.py. This optimizes those tested choices, without any optimality assertion over general step weights. The final certificates use split160. The alternative heads are saved for every schedule.

**PROVED.** For $X/4-1>X^{2/3}$ a single prime is in bin 3, and two primes have one factor in bin 3. Their raw numerators for types 03,13,23,33 are respectively $(3,3,5,8)$ or $(3,4,5,8)$. For every other type the subtraction is $(v)_+/8$, leaving weight at most zero. This proves the indicator inequality for every type, without assuming that a positive residual disappears for many factors. The full tables types-split160.csv and types-three185.csv use strings of bin digits. The rows cover the types meeting the limiting exponent simplex, including the upper-boundary cases. If a sum of lower endpoints is at least 1 the product is impossible. A sum of upper endpoints strictly below 1 is excluded by $s>X/4-1$ for sufficiently large $X$ since there are finitely many types. The formula still defines the correction for such types. The repeated-prime estimate is unchanged.

**Coefficient derivations.** First sum rewards over unordered pairs. Two low primes earn $2/8$, one low and one middle earn $2/8$ or $1/8$, and all others earn zero. Alternatively tag each low prime and pay it $(i-1+2j)/8$ or $(i-1+j)/8$. Summing gives the same numerators. Thus the low-low ordered integral always has multiplier $1/8$ and the disjoint low-middle integral, low coordinate first, has $2/8$ or $1/8$. The single loss integral uses rates $(5,5,3)/8$ or $(5,4,3)/8$. Use the positive lower sieve integrals of proof8.md §3 restricted to the indicated rectangles. Switched weights come from the positive residual of these two pointwise calculations. Compute the unordered density by one labeled range assignment divided by $\prod n_t!$, or by partitioning all ordered strings into $m!/\prod n_t!$ assignments and dividing by $m!$. The simplex and PNT proof in proof8.md applies with four bins. The external factor is $E/(2D)$, so an unordered density $\delta$ with subtraction $w$ enters $I$ as $2w\delta$. One derivation uses the half interval and doubled totient ratio followed by $V_{D/2}/V_a\sim2a/D$ and $F(2)=e^\gamma$. The second directly divides the switched main mass $Xw\delta EVV_{D/2}e^\gamma/(4\log X\,\phi(W/2)\phi(P))$ by $Xe^\gamma a VV_a/(\log X\,\phi(W)\phi(P))$. Both yield $Ew\delta/D$. Finite counts test combinatorics only.

**Tail envelope.** Write $S_x=1_{P^-(s)\ge X^x}$ on the preliminary population. The true three-rate pointwise envelope is $(3S_{.072}+S_{.185}+S_{.215}+3S_{1/3})/8$. For split160 it is $(3S_{.072}+2S_{.200}+3S_{1/3})/8$. This follows by successively taking the differences between the four allowed numerators. Equivalently a random threshold drawn with the indicated masses accepts each allowed type with probability its weight. Since $D\le.487$ and all the higher thresholds exceed $D/3$, every higher component has $A=1$ after any forced-product level reduction, including a weakened cutoff for residual levels below the threshold. This proves equality of the integrated multipliers for all head choices. No convolution table needs to be estimated by extrapolation. charge9.py generates the common costs, final9.py attaches each certified head, and the unchanged $k\ge43$ charge is inherited from the Round 8 files. For the switch and pair distribution use proof8.md §3 with exactly the same range of factor counts and the same absolute-error budget. Stages of the charge are evaluated separately from the head.

**VERIFIED.** At X the coarse to finer change for four or more factors is $3000\to9000$ in the reciprocal mesh. The triple mesh remains 120000. For the original weight the downward coefficient changes from .132250880654 to .132562395591, a gain of .000311514937. This is a finite refinement, not the limiting discretization error. The split weight gives .134270548651, and the distinct-rate weight .134093404377. The coarse old charge data and all seven old margins are regression inputs. classical9.py uses mesh 900000 for the upper endpoint and proves $.687542823999\le4G\le.689684739564$ at the classical point, relative to $C(N)N/\log^2 N$. See the amended normalization in proof8.md.

## C. PROVED · What the wall tests now say

Use exactly the two families defined in wall-and-bands.md. Their analytical arguments and box comparisons are unchanged. Only the computational enclosures described here replace the older ones. A lower log is computed by writing $x/y=2^m u$, $1\le u\le2$. Evaluate $m\log2+\log u$ by the positive odd-power expansion with $z=(u-1)/(u+1)$ through degree 31 and integer floors. Since $z\le1/3$, the omitted tail per evaluation is at most $2(1/3)^{33}/(33(1-1/9))$. Every downward rounding is harmless for these lower sums. For example, the scaled powers have error less than 3 units by the recursion $e_{j+2}\le e_j/9+2/9+1$ with $e_1\le1$. The sum therefore loses at most 128 units plus the series tail per reduced logarithm. The earlier floor scales $10^{14},10^{16}$ are retained.

**VERIFIED.** The following are upper bounds for $D$ times the margin in the indicated units. sharpwall9.py also reduces the fixed-weight level box width from .010 to .002, using the corresponding left endpoint in the slot constraint. The endpoint .45 rejects all smaller levels by the monotonicity already proved.

|Start|Original, $10^{-14}$|Fixed Round 8, $10^{-16}$|Fixed Round 8 finer boxes, $10^{-16}$|
|---|---:|---:|---:|
|11|−8784978876780|−463887055692588|−785152731483281|
|12|−3802385791281|17068912541388|−254655123307922|
|13|2635156363604|651396429245514|413781963213323|

Thus logarithms alone give necessary starts 13 and 12 respectively. With the additional box refinement **both require at least 13**. The earlier passing rows at 19 give the bracket $13\le K_{\rm opt}\le19$ within each old family. A positive upper enclosure is inconclusive.

**PROVED.** The new argument departs from H4 even if no joint subtraction is used. It no longer pays one fixed-order integral for each exact shift. The parent action is followed by different orders at different residual levels. The forest subtraction also departs from H5's sum of separate charges. The changed head is outside the earlier H3 choices. To isolate H4, separate9.py uses X's first slot $\theta=1/4341$, $D=.486$, $h=20$ under the original Round 8 weight. Drop $E$ and the envelope numerator to one. The old charge remains at least
$$
\frac1{(20)_r(\rho-r/20)}
 \int\frac{(\rho-\sum x_j)_+}{D-\sum x_j}\prod_j dx_j/x_j,
$$
where the kernel is zero at sums above $\rho$. For smaller reserves the denominator can only decrease and the admissible orders shrink. Use grid $N=2000$ with $d=ND$, right endpoints for the sum and lower log masses with clipped initial bin. In each cutoff cell $[b,b+1]/N$ use the left endpoint in the positive numerator, right endpoint in the outside denominator. If the convolution mass at sum index $i$ is $p_i/T$, accumulate $\lfloor Np_i/(d-i)\rfloor$ with weight $b-i$ for $i<b$, then multiply by $20/((20)_r(20(b+1)-rN))$. This accounts for the mesh factor once. Integer packing verifies no carry. All $r=1,\ldots,9$ and all legal cutoffs are covered.

**VERIFIED.** The one-stage lower bound is .01374777636828. The adaptive upper bound is .007309353791. Thus the new calculation is strictly outside H4 on an explicit cell. This single-slot separation does not itself construct a profile below 13.

**OPEN.** There is no certified lower wall here for the recursive family. The existence witness at 18 supplies an upper endpoint for its optimum. The negative start-17 test in the finite tables cannot exclude all possible schedules.
