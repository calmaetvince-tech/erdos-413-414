# Round 9 · Adaptive factorial moments and a joint correction

**PROVED conditional on Dirichlet GRH.** For each witness in README.md separately there are at least
$$X\exp(-(1/4+o(1))(\log\log X)^2)$$
integers $X/2<n\le X$ with the unchanged Round 8 head and with $\omega(n-k)\le k+c_k$ for every $3\le k<n$. The head here means $p=n-1$ prime and $\Omega((n-2)/2)\le2$. A cap row uses $c_k=C$ for $3\le k<K$, zero thereafter. No effective threshold is claimed. This is a deduction from the analytic estimates of the enclosed revised Round 5, corrected 6b and Round 8 proofs, with changes detailed here. The labels apply to the following argument until replaced.

## 1. PROVED · A recursive witness for a single violation

Write $s=(n-2)/2$. Keep the CRT, prescribed primes, block avoidances, and reserves of Round 8. For one of shifts 3–42 let $\theta$ be its assigned roughness slot, and $h$ its required number of extra distinct prime factors above $X^\theta$ upon failure. We only require a necessary condition for failure. Let $t$ be the sum of exponents $\log_X p'$ of factors already marked on this shift. They are distinct. At a node write $h$ for the **remaining** requirement. If the root failed, at least $h$ unmarked factors remain, of total exponent at most $1-t$, on every branch.

A leaf costs 1. At a nonleaf choose $r\in\{1,2,3\}$ and $b<D$ such that
$$d=b-t-\frac rh(1-t)>0.$$
For every ordered list of $r$ new distinct factors above the cutoff let $u$ be its exponent sum. The node's value is
$$
Q_h(t)=\sum_{\rm lists}\frac{(b-t-u)_+}{(h)_r d}\ Q_{h-r}(t+u).
$$
Only terms with $t+u<b$ are visited. The action may depend on $t,h$ and the shift's slot but cannot use information about other unmarked factors. Child values may stop even when $h-r>0$.

**Pointwise proof.** All values are nonnegative. At any failing node choose any $h$ remaining primes. Each is used $r(h-1)_{r-1}$ times among their ordered lists. Thus the mean $u$ is at most $r(1-t)/h$. Replacing a signed quantity by its positive part increases it. Induction from the leaves gives $Q_h(t)\ge1$. Equivalently, using unordered subsets, the inclusion probability of any given factor is $\binom{h-1}{r-1}/\binom hr=r/h$. The reciprocal-prime integral receives a $1/r!$ for unordered sets, giving $1/(r!\binom hr)=1/(h)_r$ again. There is no independent charge for a parent and its descendants. The parent's witness is replaced by the weighted sum of its children.

This is why the construction can save substantially. If the marked product is small, there can still be enough level to require further factors. Large products can stop. The saving is per shift, even when the ultimate union is bounded by the sum of these witnesses.

## 2. PROVED conditional on GRH · Integration

Use the positive envelope of the final Chen weight. For Round 8 it is the weighted sum of preliminary populations sifted at .072 and .200 with coefficients $3/8,5/8$. The two new versions below have the same integrated envelope. Write
$$
A_*(v)=\tfrac38 A(v/.072)+\tfrac58,\qquad
F_{\rm stop}(t)=E A_*(D-t)/(D-t).
$$
By the forced-divisor estimate of Round 8 §4 the normalized upper charge for each terminal list of prime divisors is this multiplier times reciprocal-prime measure. Indeed a terminal list forces a single squarefree product on a single label. The product is at most $X^{D-.001}$, allowing residual level $D-t\ge.001>1/Y$ for every schedule. All forced stages together use the same total level $D$ prior to blocks. They do not consume separate copies of that level. Incompatible CRT conditions are discarded. At compatible primes the local density after deletion is $1/\ell+O((H+1)/\ell^2)$ as before. Tuple length is bounded by 32, so repeated coordinates and the accumulated local errors are negligible. An ordered product may have several splittings into batches. The number is bounded by $32!2^{32}$, an absolute constant, and no counting identity requires those splittings to be unique. For a fixed policy, denominators on its active cells have strictly positive uniform lower bounds. The multiplicity argument of revised Round 5 §3 therefore still gives $X^{o(1)}$ per modulus, total exponent below .49999 and $o(\mathcal M)$ normalized-scale errors. This also covers separate estimates selected for the two envelope terms. The parameter $\mathcal M$ throughout is the Round 8 mass at .072.

In particular the upper cost function for a chosen action is
$$
F_h(t)=\frac1{(h)_r d}
\int_{x_j\ge\theta}(b-t-u)_+ F_{h-r}(t+u)\prod_{j=1}^r\frac{dx_j}{x_j},\qquad u=\sum x_j .
$$
This follows by expanding the finite tree **before** sieving and summing the terminal upper bounds. It is not a conditional independence assertion. The exponents range over finitely many piecewise smooth cells with measure-zero boundaries, and all lower endpoints are positive constants. Fixed-box approximation followed by refinement justifies Mertens summation and varying residual linear levels. At the root we may take the smaller of this estimate and the old one-stage estimate. For $h>32$ we simply use the old charge. Shifts from 43 on retain the earlier charge and proof.

## 3. VERIFIED and PROVED · Directed dynamic program

charge9.py uses $N=1000$, $Z=10^9$, $T=10^{16}$, output scale $U=10^{12}$. Write $R=N(D-.001)$ and $B=Nb$. Every chosen cutoff is an exact grid point. A cell at index $i$ denotes $i/N\le t<(i+1)/N$. The stored upper bound, in units $1/Z$, is on **$(D-t)F_h(t)$**. A stop uses $EA_*(D-i/N)$. Three details are important.

1. For the $r$ fresh factors the program convolves upper bin log masses in scale $T$ with upward rounding at each multiplication. Packed coefficients cannot carry by the checked sum-of-coefficients bound. For the resulting integer vector $p$ let $P=\sum p_j$. Replace it by $b_j=\lceil Zp_j/P\rceil$ with multiplier $P/(ZT)$. The truncation at index $R$ only removes terms with zero kernel. The leftmost bin is clipped at the actual slot cutoff.
2. With $j$ the sum of fresh lower indices, the child index lies in $i+j,\ldots,i+j+r$. Take the maximum of these $r+1$ entries, ignoring indices beyond the zero kernel. The remaining factor $(b-t-u)_+/(D-t-u)$ decreases as $t+u$ increases below $b$, so use its value at $(i+j)/N$ rounded up after multiplication by the child bound. The convolution with the reversed vector is exactly the correlation over $j$. Products and sums fit signed 64-bit arithmetic because the envelope entries are below $2Z$, the kernel ratio is at most one, and $\sum b_j\le Z+R$. The ratio numerator before division is bounded by $2Z\cdot 500\cdot1000$. All other large products use arbitrary-precision integers.
3. The outer ratio $(D-t)/[b-t-r(1-t)/h]$ increases with $t$ because $D\le1$ and $b<D$. Require a strictly positive denominator even at the right endpoint. Thus $i+1\le\lfloor(Bh-rN-1)/(h-r)\rfloor$. Multiply the inner upper sum by the right-end ratio and divide by $(h)_r$. At the point root $t=0$ instead use $1/(b-r/h)$ for the **unscaled** cost. An action feasible only at the root need not be feasible throughout cell zero. Use the lowest certified option independently on each cell. The finite minima correspond to actual choices, with no minimization inside an unobserved integral.

**VERIFIED.** audit9.py redoes the first slot of Q, V and W using Python integers, an independent convolution and explicit maxima. The raw adaptive charges need not be convex at the boundary $h=32$. solve9.py and front9.py construct a conservative majorant from high reserves down, lifting each successive marginal saving to be at least zero, the next saving on its row and the corresponding saving in the preceding slot. The cost is never reduced. Only the terminal feasible interval is modified. The ordered feasibility, crossings, convexity and Hungarian dual checks are then performed on the resulting tables as in Round 8. The graded minimum refers to this conservative table, not a global optimum. No intersection saving is used in those choices.

## 4. PROVED conditional on GRH · Genuine joint charging

Let $U_k$ denote failure in the preliminary population, and $B_+$ the nonnegative upper envelope from §2. For any forest $\mathcal T$,
$$
 B_+1_{\cup U_k}\le B_+\left(\sum_k Q_k-\sum_{ij\in\mathcal T}1_{U_i\cap U_j}\right).
$$
For each integer the induced forest on its failing vertices has at most their number minus one edges if nonempty. This proves the inequality, also for the old charge. The lower bound on intersections must concern the same envelope whose union was majorized. It need not concern the final good Chen set.

Take one edge $K,K+1$ for $K=18,19,20$. On both exact shifts the reserve is $h_i=i+1-s_i$ with $1\le h_i\le21$, and there are no prescribed factors on these labels. Here $s_i$ counts the forced small primes. In the band with exponents $(1/Y,10/Y]$ prescribe exactly $h_i$ primes at each of the two labels. This guarantees both failures. The band starts at the top block cutoff. Every selected prime is larger than $H$, so the label choices are disjoint and the two prescribed units are distinct from the ordinary head unit. Leave all earlier blocks and assignments alone. For every other prime in the band forbid the two labels and the head, by one extra even block of order 28. Resume the one-dimensional linear sieve above the band up to .072 with level exponent .24. Since $10/Y<.072$ this is legitimate. In each schedule
$$.24+(42+28)10/Y\le D.$$
Thus these extra estimates fit the old overall level. The order and all extra multiplicities are bounded. The linear lower multiplier is $f-\Delta' E'F$ with
$$\Delta'=\Delta+1000(6.91)^{28}/28!,\qquad E'=1/(1-\Delta').$$
Indeed the limiting reciprocal mass is $3\log 10<6.91$ and inverse avoidance tends to 1000. The comparison with the original band avoidance for the head alone is $10^{-2}$ by the product of $(1-3/(\ell-1))/(1-1/(\ell-1))$. Marked primes restore the corresponding deleted factors with reciprocal weights. Summing unordered disjoint lists gives $(\log 10)^{h_i+h_j}/(h_i!h_j!)$, independently obtained by choosing the colors of the union and dividing by $(h_i+h_j)!$. The exact band requirements make the resulting populations disjoint. The initial envelope component alone has coefficient $3/8$. We therefore save at least the following coefficient up to $o(1)$:
$$
\frac3{800}
\frac{B(.24/.072)-\Delta'E'A(.24/.072)}{.24}
\frac{(2.30)^{h_i+h_j}}{h_i!h_j!}.
$$
**VERIFIED.** joint9.py checks a strict uniform lower bound $10^{-28}$ on this coefficient. This is a lower guarantee, not an upper bound on the actual saving. It is below the table resolution and is deliberately omitted from the margins.

## 5. PROVED · Other approaches and their limits

* First failure partitions the same union. Passing earlier shifts is an upper constraint and does not spend the prime-factor reserve of a different integer. Disjointness by itself permits an outcome with just one failing label. With only marginal upper bounds of sum at most one, a probability space with disjoint events attaining each bound realizes equality. One may attach disjoint private prime sets to the failing labels in this abstract model. This rules out a gain from disjoint marks alone, not from fuller arithmetic information. Quantifying the loss from conditioning is again an intersection problem.
* The total positive excess $Z_0$ is integer-valued. Its first moment bounds the union but counts large failures repeatedly. A single factorial moment of order at least two vanishes at $Z_0=1$, so cannot majorize it by itself. Any linear combination with nonnegative higher factorial coefficients must pay at least unit coefficient at order one. Any nonnegative polynomial in separate mark counts that passes each single-axis test has no saving from positive mixed terms alone when its constant term is zero. A nonzero common baseline is a different optimization. These are restrictions on the proposed simple argument only.
* The forest subtraction is an actual signed mixed term. Other negative terms require lower estimates in the corresponding restricted populations. Subtracting products of marginal upper bounds would have the wrong inequality direction. Even a negative association theorem for failures would give an upper, not a lower, estimate for intersections and would tend to increase the union at fixed marginals. The supplied empirical means condition on survivors and do not determine the needed mixed moments. I did not recompute the census.

**OPEN.** Stronger signed joint majorants, better intersection lower estimates and a wall for the recursive method remain open. No independence of shifts or arithmetic prime factors was assumed.
