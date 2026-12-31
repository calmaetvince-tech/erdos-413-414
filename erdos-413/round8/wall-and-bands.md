# The obstruction and the semiprime test

## PROVED · Scope of the wall

Use H1, H2 and H5 exactly as in the enclosed Round 6b §5. In particular every slot of cutoff $\theta$ must be covered continuously from exponent zero, each block uses fixed even order with the stated Bonferroni loss test, and the level budget is $D+\sum R_jd_j\le1/2$. Allow **either** of these H3/H4 options.

1. The entire original H3 and H4, arbitrary admissible $a,b,D$, including the corrected $2/3$ and the rule for $b>1/3$.
2. The fixed two-band weight of proof8.md with $.072,.200,1/3$, $1/3<D<1/2$, head at most its stated integral, and H4 with $A$ replaced by $(3A+5)/8$ as in §4. In both options exact shifts use $1\le r<\rho h,\ \rho<D,\ h\le k+1-s_k$ and the analogous full positive integral. A certificate using a larger upper charge also qualifies.

**This definition does not include arbitrary optimized weights or the exploratory comparison heads.** No lower wall for such a larger family is claimed. The result is a statement about what a certificate with these rules can do.

**PROVED with the finite checks below.** Neither option can pass for exactness starting at shift 10 or earlier. In each option, dropping all block losses produces an upper envelope $G_0(D)$. It is nondecreasing in $D$ at fixed cuts. Indeed $B(v/a)/v$ is nondecreasing, $A(v/a)/v$ nonincreasing by the delay equations and $f\le1\le F$ (extend the lower by zero and the upper by its initial formula below argument 1). The positive pair recovery extends by zero where unavailable and has a nonnegative integrand increasing with level. Unordered costs are proportional to $1/D$. Thus for a level box ending at $D_+$ one may reject the whole box if $G_0(D_+)\le0$, and otherwise use $D_+G_0(D_+)$ to bound the positive part of $DG$. At a fixed old cut admissible anywhere in the box the larger endpoint is admissible for this relaxed comparison, allowing $1/2$ by continuity.

For the old envelope, oldwall8.py keeps the earlier argument $a>.032$ for a positive margin and takes mesh $1/2000$ in cut and integration variables. For $D_+=d/N$, $a\in[i,i+1]/N,\ b\in[j,j+1]/N$ the upper $B$ uses $d/i$. In a full single-mark cell $[t,t+1]/N$ the lower contribution to $DJ$ is
$$
 A((d-t-1)/(i+1))\,d/((t+1)(d-t)).
$$
The triple lower sum uses $b=(j+1)/N$, right endpoints in the positive logarithm and the larger denominator $(t+1)(N-t)/N^2$. Give the first part weight 1 through cells ending by $j/N$ and $2/3$ thereafter, dropping the first partial cell. This also underestimates the integral for $b>1/3$. Drop quadruples. The code covers $D\le.45$ by the endpoint .45 and uses boxes of width .002 above. The first possible positive box begins at .468. This bound improves the resolution of the old head, without changing its formula.

For the new envelope, wall8.py takes upper $B$ and lower $A$ on mesh $1/30000$ in the single-mark integral. The pair integral at sum cell $[i,i+1]$ uses the enlarged scaled interval $[x,y]=[\max(a_N,i-c_N),\min(c_N,i+1-a_N)]$. Use the upper logarithm $\log(y/x)+\log((i-x)/(i-y))$ divided by $i/N$, upper $B$ at the left endpoint and denominator at the right. All endpoints align, the positive numerator ends at $D-2a$, and the unordered pair factor is $1/8$. Keep only triple subtractions. The density lower sum uses the deletion identity with both remaining cells wholly inside the permitted sum strip and masses rounded down from $1/(i+1)$. The triple-only lower bound on $D V_*$ at zero block loss is .3604423016263109. The first possibly positive box begins at .46, with level width .01. The .42 endpoint covers every lower level.

For both cases reuse the proof of Round 6b §5 that $2\sum\theta_k\le1/2-D$. In brief the loss test implies $R_j>2m_j\log(d_j/d_{j+1})$ by $(R!)^{1/R}\le (R+1)/2$ for $R\ge2$ and $e^{1/2}/2>3/4$. Use $\log x\ge1-1/x$ and telescope. On $[y,v]^r$, $y\ge\theta_k$, take $v$ with $(v-y)/\log(v/y)\le1/h$. Under the normalized reciprocal measure the mean exponent sum is at most $r/h$. Both multipliers have numerator at least 1, so the positive-part inequality in Round 6b gives
$$D Q_k\ge \min_{0\le r<h/2}\frac{\log(v/y)^r}{(h)_r}.$$
Use the largest possible $h=k+1-1_{2\mid k}-1_{3\mid k}$, and include order zero to weaken the bound. The right side for this choice is still valid for smaller actual reserves. The programs use $y$ at the right endpoint of each slot cell of width $1/20000$, and a lower log in the mean test. A degenerate $v=y$ gives the trivial lower bound zero if a positive order is available. The possible slot budgets fit the enumerated grids. For nonnegative price $\lambda$, minimize the lower charge plus price times left slot endpoint, separately on each shift through 25, sum and deduct the price times the full available slot budget at the left level endpoint. Every price gives a lower bound. Keep the largest. Logarithms in the mean test and dual bounds use positive series rounded down.

**VERIFIED.** Upper bounds on $D$ times the margin, old at scale $10^{14}$ and new at $10^{16}$, are as follows.

|Start|Old|New|
|---|---:|---:|
|9|−17965377656946|−1379372410065234|
|10|−5264205182957|−103714479339772|
|11|3600037302711|690451947910012|

The positive entries are inconclusive. The positive schedule X witness at start 19 gives $11\le K_{\rm opt}\le19$ for the union. There is no disproof of earlier arithmetic exactness.

## PROVED conditional on Dirichlet GRH · Semiprime exclusions

Use row-specific net lower margin $m$. Let $x=.072+i/10000,\ y=.5-j/10000$ with positive integers $i,j$, $x\le.092$ and $y\ge.48$. Remove semiprimes whose smaller prime exponent is at most $x$ or at least $y$. For the low band the weight is $3/8$, and for the high band it is 1. The normalized charge is
$$
\frac{E}{D}\left(\frac38\log\frac{x(1-.072)}{.072(1-x)}+\log\frac{1-y}{y}\right).
$$
Indeed the sorted product integral over the smaller exponent is $\int dt/[t(1-t)]$. Equivalently mark either factor on the two reflected disjoint exponent ranges in the ordered integral and divide by two. The low factor lies in only one range when marked first. For the high interval the two reflected ranges meet at a single point. This gives the displayed difference of logarithms and the same normalization as §2. Use the two-prime version of §3 with fixed factor intervals. The reflected constraint on the cofactor can be relaxed to the entire large band for low marks, since the total product interval forces the missing endpoints up to $o(1)$ in the exponent. As an independent finite test bandcheck.py directly counts ordered and sorted pairs, using wider cuts to avoid empty intervals at finite scale.

**VERIFIED.** sensitivity8.py enumerates the maximum feasible $j$ for every $i$ by monotonicity and checks both outer edges are already too costly. It maximizes $i+j$ with remaining margin breaking ties, and separately maximizes $\min(i,j)$ with equal widths. “Widest” means these grid objectives for the indicated row, with the displayed conservative charges. In the continuum strict positivity need not have an attained maximum. The choice of schedule and residues was optimized for the unrefined margin first. These tests are not a joint optimization over all weights and residues. In particular changing $a$ means a wider exclusion at the high end may leave a wider surviving interval overall.
