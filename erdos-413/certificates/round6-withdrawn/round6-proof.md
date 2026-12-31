# Erdős 413, Round 6. Reallocating the middle shifts

**PROVED conditional on Dirichlet GRH.** This is an amendment to round5-revised.md. For each passing row of the frontier in ROUND6.md, separately, there are at least
$$X\exp(-(1/4+o(1))(\log\log X)^2)$$
integers $X/2<n\le X$ with $p=n-1$ prime, $\Omega((p-1)/2)\le2$, and $\omega(n-k)\le k+c_k$ for every $3\le k<n$. In a cap row take $c_k=C$ for $3\le k<K$ and zero otherwise. The total-tolerance rows specify the individual $c_k$ instead. Neither an effective threshold nor an unconditional result is asserted. All proof steps below use the hypotheses and notation of the revised paper. **VERIFIED** denotes checks by exact arithmetic. No external referee or proof assistant has checked this extension.

## 1. PROVED — admissible classes and slots

Keep $n\equiv0\bmod4$, which is necessary for $(n-2)/2$ odd when $p$ is odd. At each odd prime avoid residues 1 and 2, forcing residue 0 at 3. Vary residues in order $5,7,11,13$ and use zero at all larger small primes. This gives exactly $3\cdot5\cdot9\cdot11=1485$ classes. In the revised proof replace the forced count by
$$s_k=\omega(k)+\sum_{\ell=5,7,11,13}
(1_{k\equiv r_\ell\bmod\ell}-1_{\ell\mid k})\quad(3\le k\le H).$$
For $k>H$ the small-prime count is at most $\omega(k)+4$, which still permits the reserve $\lfloor k/2\rfloor$ eventually. Use $h_k=\min(46,k+1+c_k-s_k)$ for $3\le k\le42$, and the original reserve for $k\ge43$. A passing row always has positive $h_k$. Keep the original prescription formula using these reserves. All masses, unit conditions, progression ratios, multiplicity bounds, and the large-shift completion argument of the revised proof are unchanged. The finitely many altered reserves do not change the Riemann integral for the exponent.

Use $y_j=X^{1/(Y q^j)}$. Write $m_j$ for the **number** of excluded units at an unassigned block prime, including one head unit. Assign the other $m_j-1$ places to the first $m_j-1$ shifts in a single permutation of shifts 3 through 42 followed by natural order. Cap $m_j$ at $H-1$. The first block $(w,z]$ is unchanged. For the unpermuted slot numbered $k$ starting at 3, the cutoff index is the first $j$ with $m_j\ge k-1$. All cutoffs exceed $z$ eventually because the eventual geometric growth $g$ has $\log q/\log g<5$. No prime sees the same shift twice.

**VERIFIED.** The authoritative schedules are in cert6.py. A and B have $m_j=\lfloor n_0 g^j\rfloor$ before capping, with $(n_0,g)=(4,1.5),(5,1.4)$ respectively. Custom schedules use the explicit prefix of counts and thereafter floor the last count times $1.4$ raised to the number of steps since that count. At indices after the explicit even-order prefix take $R_j=4m_j$. Use $D$ and $a$ from the script. The check is
$$D+Y^{-1}\sum_j R_j q^{-j}<.49999.$$
In the geometric tail the code drops the floor and cap to obtain an upper bound. The sums of all orders, including the first block, are still $O(HL)$.

**PROVED.** For a fixed prefix block the limiting Bonferroni loss is bounded by $q^{m_j}(m_j\log q)^{R_j}/R_j!$. For later blocks eventually $\lambda_j\le .96m_j$ and inverse avoidance is at most $3^{m_j}$ by Mertens. Since $.96e/4<2/3$, the loss is at most $(16/27)^{m_j}$. The first such count is at least 45, increasing by at least one per index until capped. Even after capping the linear lower bound $45+j-j_0$ holds eventually on all active indices since these are $O(\log L)$ and $H\asymp L$. The geometric sum and a strict rounding allowance give $\Delta$ in the script. Take $E=1/(1-\Delta)$. All linear-sieve estimates and the conservative lower multiplier $f-\Delta E F$ of round5-revised.md apply. The linear range starts above $y_0$. Upper applications all use $D-t>1/Y$.

## 2. PROVED — moving the Chen cut

Take $a=.105$ and $b=1/4$ in the new certificates. For comparison allow $1/4\le b\le1/3$. The single-prime subtraction is now half the sum over $X^a\le\ell\le X^b$. If $s=(p-1)/2$ is squarefree with at least three factors, two factors in this range suffice to give nonpositive weight. With exactly one in the range there can be two or three larger factors. With none there can be just three larger factors. Thus subtract **half** the one-small triples, **half** the one-small quadruples and **all** the zero-small triples. These three classes are disjoint. Square divisors still cost $O(X^{1-a})$.

The proof of progression distribution in §1 of the revised proof works for four finite prime polynomials as well. The product cutoff has multiplicity at most $4!$, its vertical integral has only one more log power, and a product lost to non-coprimality still contains a prime $\ge X^a$ dividing the modulus. The principal correction is therefore unchanged up to constants. Apply the same switch to each class. On the product side sieve $2s+1$ with cutoff $X^{D/2}$ and level $X^D$. The progression factor cancels the half length as before.

Write $u=1-2b$, $P_b(t)=\log((1-b-t)/b)/(t(1-t))$. The normalized head bound is
$$
G=\frac{B(D/a)-\Delta E A(D/a)}D
-\frac E2\left(J+\frac{I_3+I_4}{D}\right),
\quad J=\int_a^b\frac{A(\max(1,(D-t)/a))}{t(D-t)}\,dt,
$$
$$
I_3=\int_a^b P_b(t)\,dt+\frac13\int_b^{u} P_b(t)\,dt,\qquad
I_4=\int_{a+b}^{1-2b}
\frac{\log((1-b-s)/b)\log((s-a)(s-b)/(ab))}
{3s(1-s)}\,ds .
$$
Use zero for an empty integral. To see the factors, unrestricted ordered product counts have simplex densities $\prod_{i<j}dt_i/t_i$ times $1/(1-\sum_{i<j}t_i)$, with $j$ the total number of factors. This follows by PNT for the last prime and reciprocal summation for the others as in Round 5. More explicitly the subtraction of the last-prime lower endpoint $X^b$ costs $O(X/\log^2 X)$ by bounding the penultimate prime count by $O(X^{1-b}/(\log X\prod_{i<j-1}p_i))$ when the region is nonempty. The reciprocal masses of the remaining prime intervals are bounded. The faces have measure zero.

For a fixed first exponent $t$, integrating the next of two remaining large exponents gives $2P_b(t)$ including the first reciprocal factor. Divide by $2!$ for the one-small triple. For all-large triples divide by $3!$ and multiply by two because the Chen subtraction there has weight one. For the four-factor case divide by $3!$ and group the first small exponent $t$ with one large exponent $v$ by $s=t+v$. The last two give $2\log((1-b-s)/b)/(1-s)$. As $s-b\le1-3b\le b$, the remaining integral runs from $a$ to $s-b$ and equals
$$\int_a^{s-b}\frac{dt}{t(s-t)}=\frac1s\log\frac{(s-a)(s-b)}{ab}.$$
This proves the formula including its factor $1/3$. Repeated-prime diagonals can only increase the ordered upper bound. The larger switched populations cost no additional level since they are separate terms.

**VERIFIED.** The script encloses these one-dimensional integrals with mesh $1/30000$, bounding each positive factor in the adverse direction. For $I_4$ the first logarithm decreases and the second increases. The delay equations use mesh $1/40000$ with outward rounding. The logarithm is range-reduced to $[1,2]$ and evaluated with an upper geometric remainder.

## 3. PROVED — divisor charges, infinite tail and distribution

For the first 40 tail shifts take the reserve $h$ above and the assigned cutoff $X^\theta$ with $\theta=1/(Y q^j)$. Choose any listed $\rho<D-1/Y$ and $1\le r\le15$ with $r<\rho h$. The normalized upper charge for this pair is
$$
Q(h,\theta;r,\rho)=\frac{E}{(h)_r(\rho-r/h)}
\int_{x_i\ge\theta,\ t=\sum x_i\le\rho}
\frac{(\rho-t) A(\max(1,(D-t)/a))}{D-t}\prod_{i=1}^r\frac{dx_i}{x_i}.
$$
This follows by keeping the multiplier inside the weighted subset sum in §5 of round5-revised.md. The divisor density there differs from $1/\ell$ by $O((H+1)/\ell^2)$, with total error $o(1)$ above these cutoffs. All dimensions in this integral are fixed, collisions have negligible reciprocal mass, and Mertens summation gives the product measure. A partition into fixed exponent boxes followed by refinement justifies the level depending on $t$. All new errors for these 40 shifts are additive $o(M)$.

**VERIFIED.** For the upper convolution use bins $[i/4000,(i+1)/4000)$ with upper log mass after clipping at $\theta$. The factor multiplying the product measure decreases with $t$ since both $A$ and $(\rho-t)/(D-t)$ vary in the required direction. Use the sum of left endpoints and zero beyond $\rho$. The packed integer polynomial convolution uses base $2^{192}$ and verifies a no-carry bound at every multiplication. All roundings are upward. The minimum over tested $r,\rho$ therefore remains an upper bound. Gaps $1000(D-\rho)$ are $1,3,5,8,12,16,20,25,30,40,50,65,80,100,120$, with the baseline adding $\rho=.48$. Infeasible cells use a sentinel above the available budget and are never used as witnesses.

**PROVED.** For $43\le k<2500$ bound $s_k$ by $6+\lfloor\log_{17} k\rfloor$ (the six primes through 13 plus larger factors). The reserve is thus at least the one in the code. Witness only that many primes. Use $r=\lfloor h/3\rfloor$ and the crude bound of Round 5 with multiplier 3, $\rho=.47$ ($.48$ for the old schedule), and a strict upper enclosure of $\log(\rho Y q^j)$. For $2500\le k\le H$ the reserve equals $40+\lfloor\sqrt k\rfloor$. Except for F the index is bounded by $1+3\log(k/4)$, since $m_j\ge\lfloor4(1.4)^j\rfloor$ before capping. For F use $1+3\log(k/2)$ and $\log q<.7$. Thus the prime mass is eventually at most $.32h$ by the endpoint checks in cert6.py and decreasing relative slope ($3\cdot .96<.16\sqrt k$). For $k>H$ the bound of §3 in the revised proof gives $\mu_k\le1.2L$ with $h=\lfloor k/2\rfloor$. Both ranges cost at most $11(.48)^{\lfloor h/3\rfloor}$ per shift, giving the grouped geometric bound in the code and $o(1)$ respectively. The total remainders remain $o(M)$ by §3 of the revised paper, since the total exponent stays strictly below $1/2$. This proves the claimed result for any positive final margin.

## 4. VERIFIED and PROVED — finite optimization scope

Run solve6.py on the generated tables. Its unit is $10^{-12}$. The available budget is the downward-rounded $G$ less the uniform upward tail allowance from 43 on. Each table row represents a slot in order of decreasing cutoff. The baseline uses the original head and block schedule with the tightened integral quadrature, the new first-40 reserve and the same uniform tail convention. The numbers in effects6.py for Round 5 sharp constants alone use the earlier reserve and original cutoffs separately.

For each residue vector, the zero-tolerance starting values are $b_k=k+1-s_k$. For cap $C$ and endpoint $K$ take $h_k=\min(46,b_k+C1_{k<K})$ on the first 40 shifts. The check routine verifies the following properties in every table used for a frontier.

* The first feasible column $l_i$ (cell below budget) is nondecreasing in slot $i$ and costs are nonincreasing thereafter.
* On feasible columns the differences $Q_i(h)-Q_i(h+1)$ are nonnegative, nonincreasing in $h$, and nondecreasing in $i$ on the common feasible range.

Consequently any feasible assignment can be sorted in increasing $h$ by exchanging inversions without increasing cost. Indeed, if the weaker slot carries the smaller $h$, the stronger slot can afford it individually. Summing the consecutive differences gives the exchange inequality. Infeasible cells need no exchange comparison. For each winning witness a separate Hungarian primal-dual computation checks every dual inequality and equality of primal and dual sums. The search covers all 1485 vectors, reports the margins and failures at the preceding endpoint, and uses monotonicity in the cap. A failure at cap 14 even with all 40 columns relaxed rules out smaller caps in this finite certificate. In particular at the attempted endpoint 17 the later exact shifts alone can be tested by giving all preceding shifts free cost.

For minimum total, any feasible final sorted list dominates the sorted starting list coordinatewise. Conversely such a list is reachable by assigning each starting value to its sorted partner. Start each slot at the maximum of that starting value and $l_i$. Each extra unit attains the largest remaining marginal decrease by taking the top of a heap of nonincreasing sequences. This solves the relaxed budget problem without the sortedness constraint. The script checks the resulting sequence is sorted and checks the winning matching dual. Thus the lower and upper answers coincide **for this finite table**, including its reserve cap, fixed late slots, tail allowance, chosen block schedule and grid. The total reported excludes the one unit at shift 2.

**OPEN.** Continuous optimization over all schedules, cuts, grids, reserves, or permutations beyond the first 40 shifts is not covered by this argument.

## 5. PROVED — a lower limit for this certificate family

Here is the precise scope. Assume the disjoint preliminary blocks with separate Bonferroni loss criterion of §1, a common linear budget $D$, the half-weight Chen subtraction above with $1/4\le b<D<1/2$, $0<a<\min(b,D/2)$ and switched cutoff $D/2$, and the separate positive $r$-subset integral charges of §3 with $0<\rho<D$, including the crude relaxations. Allow free choices of orders, block widths, slot assignment, continuous parameters and residues consistent with a unit head at 2 and 3. For $b>1/3$ the one-small triple integral stops at $1-2b$ if this exceeds $a$ and there is no all-large triple term. Under these rules **exact from 9 or earlier cannot have positive certified margin**. This concerns the method, not the existence of the integers.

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
The code uses $A=1$ also below 1. For $I_3$ it uses the positive part of the logarithm at the largest possible $b$ and largest argument $t/N$ in the cell (right endpoint $(t+1)/N$), divides by the upper denominator, weights by one below the lower cut and one third thereafter, and omits the initial partial cell. This is a lower sum even if $b>1/3$. The delay equations use mesh $1/4000$ with outward rounding. Logarithms use lower odd-power partial sums.

All boxes with $d\le215$ have negative upper bound. In the remaining boxes the budget is at most $.035$ for the sum of slot exponents. Put $s=20000$. On a slot cell $[(i-1)/s,i/s]$ use $y=i/s$ and the binary search in the script for a valid $v$ (a lower log tests the mean condition). For any price $\lambda\ge0$, add $\lambda(i-1)/s$ before minimizing over cells. Sum these minima over the selected shifts and subtract $\lambda(1/2-(d-5)/N)/2$. This gives a lower bound for $D$ times the total charge. The program maximizes that bound over the listed prices. The worst upper bound on $D$ times the margin for start 9 is $-0.05451702648043$. This remains an obstruction if earlier shifts are exact too. The script wall6.py separately uses just the individual top cutoff bound and excludes start 8.

**OPEN.** The test for start 10 is inconclusive. The full continuous-family optimum lies between 10 and 18 inclusive in the stated rules. This assertion excludes changes such as jointly charging failures, signed weights, other Chen decompositions or periods of unrestricted free presieving. A negative margin is never a disproof of the corresponding arithmetic conjecture.
