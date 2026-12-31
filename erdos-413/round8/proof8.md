# Round 8 · A two-band Chen weight with pair recovery

The labels in each section apply until replaced. This note amends the included revised Round 5 proof and corrected Round 6b supplement. Use their analytic lemmas and notation. Here $n$ always lies in $(X/2,X]$, $p=n-1$, $s=(n-2)/2$, $n=0\bmod12$, and $L=\log\log X$. All logarithms are natural. The term “density coefficient” for a product class means the leading coefficient relative to $Z/\log X$ for products up to $Z\asymp X$.

## 1. PROVED conditional on Dirichlet GRH · Statement

For each passing row in README.md separately there are at least
$$X\exp(-(1/4+o(1))L^2)$$
integers with $p$ prime, $\Omega(s)\le2$ and $\omega(n-k)\le k+c_k$ for every $3\le k<n$. A cap row $(C,K)$ takes $c_k=C$ through $K-1$ and zero thereafter. The graded row uses the stated individual tolerances. The hypotheses do not include any improved level of distribution. The proof does not give an effective onset.

### Normalization

**PROVED.** Use the mass $\mathcal M=2e^\gamma a M_0$ of revised Round 5 §2, with the current roughness exponent $a$. A useful conversion is the formal local two-prime main term $\mathcal M/2$. Indeed conditional on the prime variable, replacing the remaining head's avoidance to $X^a$ by its formal prime density multiplies by
$$\frac{1}{\log X}\prod_{\ell<X^a}(1-1/\ell)^{-1}\sim e^\gamma a.$$
At fixed and assigned primes the head is already a unit. At free primes divide out the one forbidden head unit before conditioning the other exclusions. Locally $(1-1/(\ell-1))(1-(\nu-1)/(\ell-2))=1-\nu/(\ell-1)$. The singular correction beyond the cutoff is $1+o(1)$ by summability of $\ell^{-2}$. This is an identity of formal masses, with no assertion of a prime-pair asymptotic. The Goldbach convention has model mass $2C(N)N/\log^2 N$, the twin convention $C_2x/\log^2 x$ with $C_2=2\prod_{\ell>2}(1-1/(\ell-1)^2)$. Thus $G\mathcal M$ corresponds to **$4G$ in the Goldbach convention, $2G$ in the twin convention**, relative to the respective local models. Actual theorems about different sequences cannot be compared by silently applying their coefficients here.

**VERIFIED.** At $D=1/2$ with zero block loss, $a=.100,b=1/3$, classical8.py brackets $4G$ between .687542823999 and .689807760884. With $.096,.303$ the bracket is [.762298918401,.764761024849]. The first agrees in scale with the classical .67 lower bound and later .689 calculation. The second uses a different cut. No positive block budget is asserted at the endpoint. The script uses the old lower sums and, for the reverse bound, upper $B$, lower $A$ and the log series truncated from below in the triple integral. Neither example has a positive-volume one-small quadruple.

## 2. PROVED · Pointwise inequality and coefficient audit

Fix $a=.072$, $c=.200$, $b=1/3$. Work on the exact preliminary sifted set of Round 6b before the Chen or remaining violation subtractions. All factors of $s$ have exponents $\log_X r\ge a$. First take squarefree $s$. Let $i,j,l$ be the counts in $[a,c),[c,b),[b,1]$ respectively. Define
$$R=1-\tfrac58 i-\tfrac38 j+\tfrac14\binom i2,\qquad v=8R=8-5i-3j+i(i-1).$$
For each type with $i+j+l\ge3$ subtract $v_+/8$ on that type. The resulting signed weight $W$ satisfies
$$ W\le 1_{\Omega(s)\le2}.$$
Here is an exhaustive compressed table, with all entries in eighths. The expanded table types-pair.csv lists the separate tuples, including the zero-volume boundaries.

|Factors|Type|Raw|Subtraction|Final|
|---|---|---:|---:|---:|
|1|large|8|0|8|
|2|small, large|3|0|3|
|2|middle, large|5|0|5|
|2|large, large|8|0|8|
|3 or more|$i=0$|$8-3j$|$(8-3j)_+$|$\min(0,8-3j)$|
|3 or more|$i=1$|$3-3j$|$(3-3j)_+$|$\min(0,3-3j)$|
|3 or more|$i=2$|$-3j$|0|$-3j$|
|3 or more|$i=3$|$-1-3j$|0|$-1-3j$|
|3 or more|$i=4$|$-3j$|0|$-3j$|
|3 or more|$5\le i\le13$|$(i-2)(i-4)-3j$|positive part|minimum with 0|

The excluded one- and two-factor types cannot occur eventually since $s\asymp X$. There are at most 13 prime factors. A repeated factor costs $O(X^{1-a})$ by summing $X/r^2$ over $r\ge X^a$. Every local weight is bounded, so repeated factors can be discarded in the lower sums and retained in positive upper counts. The signed inequality is used **before** any tail charges.

**Independent checks of the coefficients.** First count choices inside a fixed integer. Each small factor is charged $5/8$, each middle factor $3/8$, and each unordered small pair earns $1/4$. Alternatively sum over ordered distinct marks. Each small mark has $i-1$ possible small partners and earns $(i-1)/8$ back, giving $1-i(6-i)/8-3j/8$. Thus the ordered pair integral has coefficient $1/8$ and the residual is exactly the same polynomial. For the switch one can label all $m$ variables with one fixed bin ordering and divide by $\prod n_h!$ for bin counts $n_h$. Alternatively give every variable all ranges, partition into the $m!/\prod n_h!$ possible bin strings and divide by $m!$. A product of distinct primes has exactly one sorted list, and both routes give the unordered integral
$$\delta_{\bf n}=\frac1{\prod n_h!}\int_{\sum t_i=1,\ t_i\text{ in their bins}}\frac{dt_1\cdots dt_{m-1}}{\prod_{i=1}^m t_i}.$$
In particular the three positive-volume triple classes 022, 112 and 122 have raw weights $3/8,2/8,5/8$, each with bin factorial 2. Here 0 denotes small, 1 middle, 2 large. The 00000 class is a boundary only. Higher positive classes cannot be dropped. The CSV and types8.py check both ways of counting, including the analogues for the other tested weights.

The switch conversion is **$2w\delta$ inside $I$ for unordered density $\delta$ and subtraction weight $w$**. First derivation by ratios. The interval length halves, the totient ratio is 2, the avoidance ratio is $2a/D$, the upper sieve has $F(2)=e^\gamma$ and the denominator is $2e^\gamma a$. This gives $Ew\delta/D$, hence the claimed entry with external factor $E/(2D)$. Second derivation by direct counting of labeled lists. For length $X/4+O(1)$ the switched upper main term per assignment is
$$
\frac{X\,w\,\delta}{4\log X}\frac{V}{\phi(W_{\rm CRT}/2)\phi(P)}
\ V_{D/2} E e^\gamma .
$$
Here $W_{\rm CRT}$ is the fixed modulus called $W$ in Round 5. Substitute $V_{D/2}\sim 2a V_a/D$ and $\phi(W_{\rm CRT}/2)=\phi(W_{\rm CRT})/2$. The coefficient relative to $X e^\gamma a VV_a/(\log X\,\phi(W_{\rm CRT})\phi(P))$ is again $Ew\delta/D$. The two audits share the local sieve lemma. They are not independent proofs of that lemma.

## 3. PROVED conditional on Dirichlet GRH · Evaluation

Keep the scaled linear functions $A(u)=uF(u)/(2e^\gamma)$ and $B(u)=uf(u)/(2e^\gamma)$ of Round 5, with $A=1$ below 3 and $B=0$ below 2. Put $E=(1-\Delta)^{-1}$ and define
$$
P_a(v)=\frac{B(v/a)-\Delta E A(v/a)}v,\qquad U_a(v)=\frac{EA(v/a)}v .
$$
The following normalized head is valid, up to $o(1)$,
$$
\begin{aligned}
S&=P_a(D),\\
J&=\tfrac58\int_a^c U_a(D-t)\frac{dt}t+
\tfrac38\int_c^{1/3}U_a(D-t)\frac{dt}t,\\
K&=\tfrac18\int_{[a,c]^2,\ t+u<D-2a}
 [P_a(D-t-u)]_+\frac{dt\,du}{tu},\\
V_*&=\frac ED\sum_{|{\bf n}|\ge3}(R_{\bf n})_+\delta_{\bf n},\\
G&=S-J+K-V_* .
\end{aligned}
$$
Positive recovery uses the lower sieve only where its lower bound is positive. Everywhere else discard the positive term. This is legitimate term by term, with the errors on retained terms bounded in absolute value. No factor twice marked is counted in the pair sum.

For $K$ force distinct primes $r,r'$ in the small band on $s$. This is $p=1\bmod rr'$ alongside the fixed progression. Both primes exceed all block cutoffs and are units on the prime variable. Endpoint coincidences have negligible reciprocal mass. Remove them from the linear sieve if necessary. Their relative densities are $1/(r-1),1/(r'-1)$, yielding reciprocal measures by Mertens. Use residual level exponent $D-t-u>2a$ with cutoff $X^a$. The lower multiplier is $f-\Delta E F$. Together with ordered multiplicity this gives $K$. Single marks have level $D-t$ and give $J$. Mesh the exponent ranges into fixed boxes before taking limits, using the smaller residual level on each and then refining. Moving the hyperplane faces has measure tending to zero. The same argument applies to two distinct marked bands with no $1/2$ for interchanging different bands.

**Switched distribution lemma.** For any fixed list of $m\le13$ prime intervals with endpoints between $X^a$ and $X$, the ordered products in the dyadic $s$ interval have, on each reduced class modulo $q\le X$, their unrestricted mass divided by $\phi(q)$ plus
$$
O_m(\sqrt X\log^{O_m(1)}X+\omega(q)X^{1-a}/\phi(q)).
$$
Indeed use the twisted prime-polynomial bound proved in revised Round 5 §1, uniformly to height $X^4$. Multiply $m$ finite polynomials, whose product on $\Re z=1/2$ is polylogarithmic for each nonprincipal character. Perron inversion at each half-integer endpoint on $1+1/\log X$ costs $O_m(X\log^{O_m(1)}X/X^4)$ using at most $m!$ representations and the harmonic sum near the cutoff. Shift to $1/2$ with the same horizontal-side estimate as in §1 (partial summation from the half line bounds each factor throughout). The vertical integral costs $\sqrt X$ times log powers. Character orthogonality averages these bounds. Products lost to the principal character have a factor dividing $q$ of size at least $X^a$, giving the second error by bounded multiplicity. For the main coefficient sum the last prime by uniform PNT and the remaining reciprocal masses over boxes. Equivalently take differences of unrestricted upper-cut formulas at the endpoints. A fixed boundary layer of exponent thickness $\epsilon$ has normalized contribution $O_m(\epsilon)$ by bounding the other prime reciprocals and using PNT on a remaining variable. This follows for $m\ge2$ by leaving a different variable last for each specified face. Shrinking the layer gives the stated simplex integral.

Use the same switched block sieve as in Round 6b, with one head unit now excluding $2s+1=0$. All factors exceed the block cutoffs. The linear sieve on $2s+1$ uses level $D$ and cutoff $D/2$. Assignment, coprimality and avoidance factors are unchanged. Extra marks in the unswitched calculation have only finitely many label choices per factor. There are finitely many switches. Thus the modulus multiplicity remains $X^{o(1)}$ by Round 5 §3, maximal modulus $X^{D+\beta+o(1)}$ with $D+\beta<.49999$. The summed nonprincipal errors are $o(\mathcal M)$ and principal corrections cost $X^{1-a+o(1)}$ by the reciprocal totient sum. The separate lower and upper estimates have independent level budgets, never multiplied together.

## 4. PROVED conditional on Dirichlet GRH · Paying for the graded tail

The cutoff change alters the population. Use the same assignment prescription, CRT, permutation, blocks and reserves as in the two earlier proof files. The preliminary linear cutoff is now $X^{.072}$, and $\mathcal M$ uses this same $a$. Its log asymptotic is unchanged since $V_a$ varies inversely with $a$. The new positive pair reward is already included before the tail subtraction. On the good prime and semiprime types alone we have the following pointwise upper envelope for the positive part of the final signed weight:
$$
 W_+\le \tfrac38\,1_{P^-(s)\ge X^a}+\tfrac58\,1_{P^-(s)\ge X^c}.
$$
Indeed a good type with a small factor has weight $3/8$ and every other good type has weight at most one. For bad types the left side vanishes. Charge a violation on these two full preliminary populations. Each may be enlarged if needed by lowering its linear cutoff to $D-t$ for forced exponent $t$. The scaled upper factor becomes
$$\frac E{D-t}\left[\tfrac38 A((D-t)/a)+\tfrac58\right],$$
since $D/c<3$ and the avoidance ratios cancel the normalization. Deleted forced primes on other shifts may change this by $1+o(1)$ in the fixed-dimensional integrals. For growing violations use the original per-prime deletion allowance including the $1.1^{|T|}$ assignment comparison. This avoids charging any simultaneous switch and tail divisor.

Consequently use Round 6b §3 unchanged with $A$ in its charge replaced by the convex combination just displayed. It is still monotone in residual level. All first 40 convolution integrals are regenerated. For $k\ge43$ the old crude multiplier 3.3 is rechecked for this combination at $\rho=.47$. All other geometric and large-shift bounds use only this multiplier, the schedule and the unchanged reserves, so the proof there applies verbatim. This gives the promised result whenever $G$ exceeds the sum of certified charges. The improvement is a joint change to head and tail accounting, not an assertion that the old tail table is valid for a smaller $a$.

## 5. PROVED · Directed enclosures

All grid endpoints in head8.py are integers after multiplication by the displayed mesh. The scaled delay functions use the Round 6b recurrences, extended through 9. On a single-mark cell $[i,i+1]/N$ the upper sum uses numerator $A((d-i)/a_N)$ with $d=DN,a_N=aN$, and denominator $i(d-i-1)$ after multiplying by $N$. For pair cells put $s=t+u$. At $Ns\in[i,i+1]$ a common inner interval in scaled coordinates is $[x,y]=[\max(l,i+1-w),\min(r,i-v)]$ for bands $[l,r],[v,w]$. For $y>x$ a lower bound for the scaled inner integral is
$$\frac{N}{i+1}\left(\log(y/x)+\log((i+1-x)/(i+1-y))\right).$$
Use $B$ at the lower residual endpoint, $A$ at the higher, denominator $(d-i)/N$ for the positive numerator, and width $1/N$. The log series truncates from below. This also accounts for the two different marked bands of the comparison weights.

To enclose a density insert $\sum t_i=1$ in the numerator and delete one coordinate at a time. Deletion in bin $h$ gives $n_h$ copies of the integral of the remaining log measures with sum in $[1-e_{h+1},1-e_h]$. Here $e$ denotes the successive bin boundaries. Use mesh $1/120000$ for triples and $1/3000$ for the others. In each remaining cell the mass is at most $1/i$ before rounding up. A sum of left endpoints may fall short by at most the number of remaining variables in grid units. Keep all touching cells. For triples use prefix sums, for higher orders clipped integer convolutions. Each convolution bound checks the largest coefficient times the other coefficient sum before multiplication. The clipping cannot remove a possible completion as all indices are nonnegative. Scales are $10^{10}$ and $10^8$ respectively. The three-variable product check bounds each element and the final reduction uses Python integers. The enclosing density may be positive on a zero-volume face, which only increases a subtraction. The nonconstant term in the head is rounded adversely at each stage. The feasibility tests use integer units $10^{-12}$ and strict positivity.

**VERIFIED.** The dual assignment check, discrete convexity and crossing inequalities are as in Round 6b §4. In detail the feasible columns on each slot are a terminal interval. If a smaller reserve is assigned to a later slot, both assignments are feasible after swapping, with no cost increase by the verified difference inequality. Thus sorted matching suffices. For a fixed residue vector sort base reserves and impose per-slot feasibility minima. Every tolerance unit buys a nonincreasing marginal saving on each slot. The heap selects the largest remaining saving, with later slots first on ties. Even allowing unordered final reserves this minimizes cost at fixed total, and the resulting list is checked sorted. Minimizing over all residue vectors and tables proves the minimum for these finite choices. The cap search uses monotonicity and a matching dual on each reported witness. The same bound for $k\ge43$ is always paid, so relaxing shifts beyond 42 earns no credit in this search.
