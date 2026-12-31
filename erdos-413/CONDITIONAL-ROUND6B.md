# Erdős 413, Round 6b. Reallocating the middle shifts

**PROVED conditional on Dirichlet GRH.** This is an amendment to round5-revised.md. For each passing row of the frontier in README.md, separately, there are at least
$$X\exp(-(1/4+o(1))(\log\log X)^2)$$
integers $X/2<n\le X$ with $p=n-1$ prime, $\Omega((p-1)/2)\le2$, and $\omega(n-k)\le k+c_k$ for every $3\le k<n$. In a cap row take $c_k=C$ for $3\le k<K$ and zero otherwise. The total-tolerance rows specify the individual $c_k$ instead. Neither an effective threshold nor an unconditional result is asserted. All proof steps below use the hypotheses and notation of the revised paper. **VERIFIED** denotes checks by exact arithmetic. No external referee or proof assistant has checked this extension.

## 1. PROVED — admissible classes and slots

Keep $n\equiv0\bmod4$, which is necessary for $(n-2)/2$ odd when $p$ is odd. At each odd prime avoid residues 1 and 2, forcing residue 0 at 3. Vary residues in order $5,7,11,13$ and use zero at all larger small primes. This gives exactly $3\cdot5\cdot9\cdot11=1485$ classes. In the revised proof replace the forced count by
$$s_k=\omega(k)+\sum_{\ell=5,7,11,13}
(1_{k\equiv r_\ell\bmod\ell}-1_{\ell\mid k})\quad(3\le k\le H).$$
For $k>H$ the small-prime count is at most $\omega(k)+4$, which still permits the reserve $\lfloor k/2\rfloor$ eventually. Use $h_k=\min(46,k+1+c_k-s_k)$ for $3\le k\le42$, and the original reserve for $k\ge43$. A passing row always has positive $h_k$. Keep the original prescription formula using these reserves. All masses, unit conditions, progression ratios, multiplicity bounds, and the large-shift completion argument of the revised proof are unchanged. The finitely many altered reserves do not change the Riemann integral for the exponent.

Use $y_j=X^{1/(Y q^j)}$. Write $m_j$ for the **number** of excluded units at an unassigned block prime, including one head unit. Assign the other $m_j-1$ places to the first $m_j-1$ shifts in a single permutation of shifts 3 through 42 followed by natural order. Cap $m_j$ at $H-1$. The first block $(w,z]$ is unchanged. For the unpermuted slot numbered $k$ starting at 3, the cutoff index is the first $j$ with $m_j\ge k-1$. All cutoffs exceed $z$ eventually because the eventual geometric growth $g$ has $\log q/\log g<5$. No prime sees the same shift twice.

**VERIFIED.** The authoritative schedules are in cert6.py. The original A–I schedule data serve only for regression. The new schedules P–Z use the explicit prefix of counts and thereafter floor the last count times $1.4$ raised to the number of steps since that count. At indices after the explicit even-order prefix take $R_j=4m_j$. Use $D$ and $a$ from the script. The check is
$$D+Y^{-1}\sum_j R_j q^{-j}<.49999.$$
In the geometric tail the code drops the floor and cap to obtain an upper bound. The sums of all orders, including the first block, are still $O(HL)$.

**PROVED.** For a fixed prefix block the limiting Bonferroni loss is bounded by $q^{m_j}(m_j\log q)^{R_j}/R_j!$. For later blocks eventually $\lambda_j\le .96m_j$ and inverse avoidance is at most $3^{m_j}$ by Mertens. Since $.96e/4<2/3$, the loss is at most $(16/27)^{m_j}$. The first such count is at least 45, increasing by at least one per index until capped. Even after capping the linear lower bound $45+j-j_0$ holds eventually on all active indices since these are $O(\log L)$ and $H\asymp L$. The geometric sum and a strict rounding allowance give $\Delta$ in the script. Take $E=1/(1-\Delta)$. All linear-sieve estimates and the conservative lower multiplier $f-\Delta E F$ of round5-revised.md apply. The linear range starts above $y_0$. Upper applications all use $D-t>1/Y$.


## 2. PROVED — Chen normalization and the three exceptional classes

**Correction.** In the superseded Round 6 proof the all-large triple term was undercharged by a factor two. All previous claims relying on that table at $b=1/4$ are withdrawn. The word “density” below means the coefficient of $Y/\log Y$ for products up to $Y\asymp X$, with exponent thresholds relative to $X$. It does not mean natural density.

For a class of unordered density $\delta$ and Chen subtraction weight $\omega$, **the general rule is to enter $2\omega\delta$ in $I$**. Indeed the product interval has half the length of the prime interval, and $\phi(W)/\phi(W/2)=2$. The remaining progression factors are identical as shown in round5-revised.md. The upper sieve on $2s+1$ uses level $D$, cutoff $D/2$, and $F(2)=e^\gamma$, hence the normalized cost before the subtraction weight is $E\delta/D$. The formula for $G$ factors out $E/(2D)$.

Take $1/4\le b<D$, $a<\min(b,D/2)$ and $D-b>1/Y_{\rm block}$ where $Y_{\rm block}$ denotes the schedule denominator. Call a prime factor of $s$ small here if its exponent lies in $[a,b]$. There are at most three larger factors because their exponents exceed $b$. On squarefree $s$ subtract half for every small prime factor. A disallowed product with two or more small factors has remaining weight at most zero. With one small factor it must have two or three larger factors and needs a further half. With none it must have exactly three larger factors and needs a full unit. Permitted integers have weight at most one. Non-squarefree inputs cost $O(X^{1-a})$ as before.

Write $u=1-2b$, $P_b(t)=\log((1-b-t)/b)/(t(1-t))$, and interpret integrals with nonpositive interval length as zero. Let
$$
L_1=\int_a^{\min(b,u)}P_b(t)\,dt,\quad L_0=\int_b^u P_b(t)\,dt,\quad
L_4=\int_{a+b}^{1-2b}\frac{\log((1-b-s)/b)\log((s-a)(s-b)/(ab))}{s(1-s)}\,ds .
$$

|Small, large prime counts|Ordered coefficient with small variable first if present|Ordering divisor|Unordered $\delta$|Weight|Contribution inside $I$|
|---|---:|---:|---:|---:|---:|
|1,2|$2L_1$|2|$L_1$|$1/2$|$L_1$|
|0,3|$2L_0$|6|$L_0/3$|1|$2L_0/3$|
|1,3|$2L_4$|6|$L_4/3$|$1/2$|$L_4/3$|

For completeness, the density of an ordered product of $j$ primes in independent exponent ranges is integrated using $\prod_{i<j}(dt_i/t_i)/(1-\sum_{i<j}t_i)$, with the last exponent in its specified range. Sum the last prime using the uniform PNT down to $X^b$, then sum reciprocals of the other primes. The last-prime lower endpoint costs $O(X/\log^2 X)$ by bounding the penultimate count by $O(X^{1-b}/(\log X\prod_{i<j-1}p_i))$ when the region is nonempty. The other reciprocal masses are bounded, and the faces have measure zero. Subtract the endpoint asymptotics. For two remaining large exponents summing to $1-t$, the integral of $1/[v(1-t-v)]$ from $b$ to $1-t-b$ is $2\log((1-t-b)/b)/(1-t)$. This gives both triple formulas, with $t$ in the indicated intervals. For four factors put $s=t+v$ for the small exponent and one large exponent. The last two give $2\log((1-b-s)/b)/(1-s)$. As $s-b\le1-3b\le b$, the remaining integral is
$$\int_a^{s-b}\frac{dt}{t(s-t)}=\frac1s\log\frac{(s-a)(s-b)}{ab}.$$
This proves the table. Repeated primes may be retained in the ordered upper bounds for the squarefree target.

At $b=1/4$ the four-factor class is present for $a<1/4$. For $1/4<b<1/3$ the all-large triples remain, but the four-factor class disappears when $a+3b\ge1$. At $b=1/3$ only the one-small triple integral remains, with upper endpoint $b$. At $b>1/3$ it stops at $1-2b$ and disappears too if $a+2b\ge1$. The upper endpoint of the **single-prime** integral remains $b$ throughout.

The product-side estimate of §1 in round5-revised.md applies to four finite prime polynomials as well. The sharp cutoff has multiplicity at most $4!$, the vertical integral gains only log powers, and every product removed for non-coprimality contains a prime $\ge X^a$ dividing the modulus. These are separate subtractions and cost no additional level.

Consequently
$$
I_3=L_1+\tfrac23 L_0,\quad I_4=L_4/3,\quad
J=\int_a^b\frac{A(\max(1,(D-t)/a))}{t(D-t)}\,dt,\qquad
G=\frac{B(D/a)-\Delta E A(D/a)}D-\frac E2\left(J+\frac{I_3+I_4}{D}\right).
$$
**VERIFIED.** The shared function build6.parts uses upper sums with mesh $1/30000$ and adverse endpoints for each positive factor. In the last integral defining $L_4$ the first logarithm decreases and the second increases. The delay equations use mesh $1/40000$ with directed integer rounding. The logarithm is reduced to $[1,2]$ and evaluated with an upper geometric remainder. The alternative numerical self-test in count_types.py uses a different parameterization for the four-factor density and counts factorizations by sorted prime tuples. It is not a proof of the limits.

## 3. PROVED — divisor charges, infinite tail and distribution

For the first 40 tail shifts take the reserve $h$ above and the assigned cutoff $X^\theta$ with $\theta=1/(Y q^j)$. Choose any listed $\rho<D-1/Y$ and $1\le r\le15$ with $r<\rho h$. The normalized upper charge for this pair is
$$
Q(h,\theta;r,\rho)=\frac{E}{(h)_r(\rho-r/h)}
\int_{x_i\ge\theta,\ t=\sum x_i\le\rho}
\frac{(\rho-t) A(\max(1,(D-t)/a))}{D-t}\prod_{i=1}^r\frac{dx_i}{x_i}.
$$
This follows by keeping the multiplier inside the weighted subset sum in §5 of round5-revised.md. The divisor density there differs from $1/\ell$ by $O((H+1)/\ell^2)$, with total error $o(1)$ above these cutoffs. All dimensions in this integral are fixed, collisions have negligible reciprocal mass, and Mertens summation gives the product measure. A partition into fixed exponent boxes followed by refinement justifies the level depending on $t$. All new errors for these 40 shifts are additive $o(M)$.

**VERIFIED.** For the upper convolution use bins $[i/4000,(i+1)/4000)$ with upper log mass after clipping at $\theta$. The factor multiplying the product measure decreases with $t$ since both $A$ and $(\rho-t)/(D-t)$ vary in the required direction. Use the sum of left endpoints and zero beyond $\rho$. The packed integer polynomial convolution uses base $2^{192}$ and verifies a no-carry bound at every multiplication. All roundings are upward. The minimum over tested $r,\rho$ therefore remains an upper bound. Gaps $1000(D-\rho)$ are $1,3,5,8,12,16,20,25,30,40,50,65,80,100,120$, with the baseline adding $\rho=.48$. Infeasible cells use a sentinel above the available budget and are never used as witnesses.

**PROVED.** For $43\le k<2500$ bound $s_k$ by $6+\lfloor\log_{17} k\rfloor$ (the six primes through 13 plus larger factors). For V through Z subtract $1_{2\nmid k}+1_{3\nmid k}$ from that bound. The reserve is thus at least the one in the code and only that many primes are needed. For these finite shifts take $r=\lfloor2h/5\rfloor$ in V through Z and $r=\lfloor h/3\rfloor$ otherwise. Use the crude bound of Round 5 with multiplier 3.3, $\rho=.47$ (3 and $.48$ for old) and a strict upper enclosure of $\log(\rho Y q^j)$. The code checks $EA(D/a)/\rho$ is smaller than the multiplier. For $2500\le k\le H$ the reserve equals $40+\lfloor\sqrt k\rfloor$. Write $m_j=\lfloor n_0 g^j\rfloor$ after the prefix and before capping, where $n_0$ is the last count divided by $g$ raised to its index, or take $n_0=7$ for old. Here $k$ exceeds the last prefix count plus one, and $j\le1+3\log(k/n_0)$ since $g^3>e$. The prime mass is eventually at most $.36h$ by the endpoint check and derivative comparison ($3\log q\le 2.88 < .18\sqrt k$). For $k>H$ the bound of §3 in the revised proof gives $\mu_k\le1.2L$ with $h=\lfloor k/2\rfloor$. Both ranges use $r=\lfloor h/3\rfloor$ and cost at most $12(.54)^{\lfloor h/3\rfloor}$ per shift, giving the grouped geometric bound in the code and $o(1)$ respectively. The total remainders remain $o(M)$ by §3 of the revised paper, since the total exponent stays strictly below $1/2$. This proves the claimed result for any positive final margin.

## 4. VERIFIED and PROVED — finite optimization scope

Run solve6.py on the generated tables. Its unit is $10^{-12}$. The available budget is the downward-rounded $G$ less the uniform upward tail allowance from 43 on. Each table row represents a slot in order of decreasing cutoff. The baseline uses the original head and block schedule with the tightened integral quadrature, the new first-40 reserve and the same uniform tail convention. The numbers in effects6.py illustrate head terms with zero block loss and unit upper multiplier. They are diagnostic only.

For each residue vector, the zero-tolerance starting values are $b_k=k+1-s_k$. For cap $C$ and endpoint $K$ take $h_k=\min(46,b_k+C1_{k<K})$ on the first 40 shifts. The check routine verifies the following properties in every table used for a frontier.

* The first feasible column $l_i$ (cell below budget) is nondecreasing in slot $i$ and costs are nonincreasing thereafter.
* On feasible columns the differences $Q_i(h)-Q_i(h+1)$ are nonnegative, nonincreasing in $h$, and nondecreasing in $i$ on the common feasible range.

Consequently any feasible assignment can be sorted in increasing $h$ by exchanging inversions without increasing cost. Indeed, if the weaker slot carries the smaller $h$, the stronger slot can afford it individually. Summing the consecutive differences gives the exchange inequality. Infeasible cells need no exchange comparison. For each winning witness a separate Hungarian primal-dual computation checks every dual inequality and equality of primal and dual sums. The search covers all 1485 vectors, reports the margins and failures at the preceding endpoint, and uses monotonicity in the cap. At cap 15 all 40 adjustable slots fail together even with maximal tolerance. The separate sensitivity program checks failure from shift 18 with all earlier slots free by assigning the remaining exact shifts the strongest slots. It charges the same uniform tail from 43 as the table. These two tests eliminate smaller caps and earlier starts, respectively, in the stated tables.

For minimum total, any feasible final sorted list dominates the sorted starting list coordinatewise. Conversely such a list is reachable by assigning each starting value to its sorted partner. Start each slot at the maximum of that starting value and $l_i$. Each extra unit attains the largest remaining marginal decrease by taking the top of a heap of nonincreasing sequences. This solves the relaxed budget problem without the sortedness constraint. The script checks the resulting sequence is sorted and checks the winning matching dual. Thus the lower and upper answers coincide **for this finite table**, including its reserve cap, fixed late slots, tail allowance, chosen block schedule and grid. The total reported excludes the one unit at shift 2.

**OPEN.** Continuous optimization over all schedules, cuts, grids, reserves, or permutations beyond the first 40 shifts is not covered by this argument.

## 5. PROVED — a lower limit for this certificate family

The family is defined by the following hypotheses. These are restrictions on a certificate, not hypotheses about the actual distribution of barriers.

1. Use the same unit head at 2 and 3. Let $s_k$ count forced small distinct prime divisors. In particular $s_k\ge1_{2\mid k}+1_{3\mid k}$.
2. Use disjoint exponent blocks $(d_{j+1},d_j]$, $d_j\downarrow0$, with $m_j$ forbidden units and fixed even orders $R_j$ at each fixed index. A slot of cutoff $\theta_k$ is covered throughout $(0,\theta_k]$ in the limiting blocks. Require $\sum_jR_jd_j+D\le1/2$. The loss test requires $e^{\lambda_j}\lambda_j^{R_j}/R_j!<1$ for each block, $\lambda_j=m_j\log(d_j/d_{j+1})$. The asymptotic finite-window truncations of §§1–3 are included.
3. Require $1/4\le b<D<1/2$, $0<a<\min(b,D/2)$ and the half-weight single-prime subtraction, switched at $D/2$. The available normalized head is at most the $G$ of §2 with $\Delta\ge0,E\ge1$. In particular $I_3=L_1+2L_0/3$. For $b>1/3$ take $I_3=\int_a^{1-2b}P_b(t)\,dt$ when $a<1-2b$, zero otherwise, and $I_4=0$. One may grant the formula even if the actual split of levels would not permit that choice.
4. At each exact shift charge at least the §3 integral $Q$ for some integer $1\le h\le k+1-s_k$, $1\le r<\rho h$ and $0<\rho<D$, with $E\ge1$. Allow independent choices or minimization over these choices. Granting the infimum only weakens the obstruction. The larger crude charges are included.
5. The pass criterion requires positive $G$ minus the sum of separate charges. All unmentioned losses are nonnegative. One may grant zero cost to all nonexact shifts.

**PROVED.** Exactness from 9 or earlier cannot have positive certified margin in this family.

First write $d_j$ for a block's upper cutoff exponent, with lower exponent $d_{j+1}$. Its limiting reciprocal mass is $\lambda=m_j\log(d_j/d_{j+1})$. For fixed blocks the normalized loss used by this method is $e^\lambda\lambda^R/R!$ in the limit, since the largest local density tends to zero and the order is fixed. A pass requires each loss below one. This forces $R>2\lambda$. Otherwise for even $R\ge2$ the arithmetic-geometric mean bound $R!\le((R+1)/2)^R$ gives loss at least $(\sqrt e\,R/(R+1))^R>1$. Order zero cannot pass either. Thus the modulus budget implies
$$
1/2-D\ \ge\ \sum_j R_jd_j\ \ge\ 2\sum_j m_j(d_j-d_{j+1})
\ \ge\ 2\sum_{k=9}^{25}\theta_k .
$$
Here each selected slot is excluded all the way down to exponent zero in the limiting blocks. Taking finite partial sums and then limits suffices. Ignoring the head and all other slots weakens this constraint. The inequality presumes the block product budget used here, not a different treatment of overlaps of inclusion-exclusion supports.

At shift $k$ take the most generous possible $h=k+1-1_{2\mid k}-1_{3\mid k}$. Any actual reserve is at most this since $n$ must be zero modulo 2 and 3. For $y\ge\theta_k$ choose $v\ge y$ such that $(v-y)/\log(v/y)\le1/h$. On $[y,v]^r$ the reciprocal measure normalized to a probability has expected sum at most $r/h$. Since $A\ge1$ and $1/(D-t)\ge1/D$ for $t<\rho$, the positive part of $\rho-t$ has mean at least $\rho-r/h$. This applies even when $v>\rho$, extending the integrand by zero above the cutoff. Thus the cost multiplied by $D$ is at least
$$
P_h(y)=\min_{0\le r<h/2}\frac{\log(v/y)^r}{(h)_r}.
$$
For smaller actual reserves the allowable orders are a subset, the factorial denominator decreases, and the same mean bound suffices. Order zero is included to weaken the lower bound. If a smaller reserve is nonpositive the shift cannot be certified by that charge.

**VERIFIED — wall6plus.py.** The following details specify the box proof. Denote the linear functions by $A,B$ as above. Since $f\le1\le F$ (also from the linear-sieve model inequalities (8)–(9)), positivity requires $\log(b/a)<2$, by comparing the unforced term with half the single-prime integral. Thus $a>.032$ as $b\ge1/4$. The check uses mesh $1/N$, $N=500$, and intervals $D\in[(d-5)/N,d/N]$, $a\in[i/N,(i+1)/N]$, $b\in[j/N,(j+1)/N]$. These cover the whole domain. For each box it upper-bounds
$$D G\le B(D/a)-(D J+I_3)/2$$
by dropping all block and quadruple losses. The upper endpoint for $B$ is $d/i$. In a full cell $[t,t+1]/N$ of the single-prime integral a lower contribution to $D J$ is
$$
 A\big(\max(1,(d-5-t-1)/(i+1))\big)\ d/((t+1)(d-t)).
$$
The code uses $A=1$ also below 1. For $I_3$ it uses the positive part of the logarithm at the largest possible $b$ and largest argument $t/N$ in the cell (right endpoint $(t+1)/N$), divides by the upper denominator, weights by one below the lower cut and two thirds thereafter, and omits the initial partial cell. This is a lower sum even if $b>1/3$. The delay equations use mesh $1/4000$ with outward rounding. Logarithms use lower odd-power partial sums.

All boxes with $d\le225$ have negative upper bound. In the remaining boxes the budget is at most $.035$ for the sum of slot exponents. Put $s=20000$. On a slot cell $[(i-1)/s,i/s]$ use $y=i/s$ and the binary search in the script for a valid $v$ (a lower log tests the mean condition). For any price $\lambda\ge0$, add $\lambda(i-1)/s$ before minimizing over cells. Sum these minima over the selected shifts and subtract $\lambda(1/2-(d-5)/N)/2$. This gives a lower bound for $D$ times the total charge. The program maximizes that bound over the listed prices. The worst upper bound on $D$ times the margin for start 9 is $-0.08940287712861$. This remains an obstruction if earlier shifts are exact too. The script wall6.py separately uses just the individual top cutoff bound and excludes start 8.

**OPEN.** The upper enclosure for start 10 is $+0.03638904233618$, which is inconclusive. The upper endpoint 19 comes from the positive schedule V certificate at cap 19. The full continuous-family optimum lies between 10 and 19 inclusive in the stated rules. This assertion excludes changes such as jointly charging failures, signed weights, other Chen decompositions or periods of unrestricted free presieving. A negative margin is never a disproof of the corresponding arithmetic conjecture.
