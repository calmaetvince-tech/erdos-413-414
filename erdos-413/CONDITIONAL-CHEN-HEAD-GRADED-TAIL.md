> Written by Codex (OpenAI), 31 December 2026, round 5; reproduced verbatim below the line. **Conditional on GRH for Dirichlet L-functions.**
>
> Status: certificate `certificates/round5/round5.py` re-run (passes). Two adversarial AI reviews, one of sections 1 and 4 (`../verification/review-round5-analytic.md`), one of sections 2, 3, 5, 6 and the script (`../verification/review-round5-sieve.md`), found no error that affects the claim. **Not refereed by a mathematician.**
>
> Corrections and caveats from the reviews:
> 1. Section 3: the lower multiplier should read $f(u)-\Delta E F(u)$, not $f(u)-\Delta F(u)$. This lowers the certified head margin by about $3\cdot10^{-8}$ (the true block loss is about $1.3\cdot10^{-7}$, far below the $\Delta=10^{-4}$ used), so the conclusion is unchanged.
> 2. Section 3, "Large-shift convention": correct in conclusion but too compressed as written; the sieve review contains an explicit multi-prime version of the argument, which should be read in its place.
> 3. Section 1: "the real part is $O(\log X)$" should read "at most $O(\log X)$" (a one-sided bound, which is what Borel–Carathéodory needs).
> 4. The margins are thin (0.0059 and 0.0079) and the two profiles sit at the edge of what this certificate allows: neighbouring profiles fail, and an error of about 0.1 in the constant $\mu_0=8.62$ or of 0.3 in the constant 2.76 would remove the margin for profile A. With sharp constants the margins are 0.0066 and 0.0086.
> 5. The result is purely asymptotic; the implied thresholds are astronomically large and not made explicit.
> 6. The cited linear-sieve statement (Heath-Brown–Li, §3.1 (7)–(9)) was used in its standard form; its text was not checked against the paper.

---

# Erdős 413, round 5. A Chen head and a graded tail on the same integers

**PROVED conditional on Dirichlet GRH.** Write $L=\log\log X$. For either $(C,K)=(20,28)$ or $(21,27)$, separately, at least
$$
 X\exp(-(1/4+o(1))L^2)
$$
integers $X/2<n\le X$ satisfy
$$
p=n-1\text{ prime},\quad \Omega((p-1)/2)\le2,\qquad
\omega(n-k)\le k+C\,1_{k<K}\quad(3\le k<n).
$$
In particular $\omega(n-2)\le3$. We impose $n\equiv(0,0,0,5)\pmod{(4,3,5,7)}$. Natural logarithms are used. The lower bound means a liminf for the logarithm of the relative count divided by $L^2$ of at least $-1/4$.

All analytic steps below are **PROVED conditional on GRH**. The finite inequalities marked **VERIFIED** are enclosed by round5.py. The only external sieve input needed is the one-dimensional Rosser–Iwaniec sieve, for example [Heath-Brown and Li, §3.1, (7)–(9)](https://arxiv.org/pdf/1504.00533). We do not apply their Proposition 1. We also use the classical PNT, Mertens' theorem, Stirling's formula and standard complex analysis. The GRH assumption is independent of the status of any announcement.

## 1. Uniform distribution for the two underlying sequences

Take primes $X/2<p\le X-1$ and, separately, ordered products $s=r u v$ of primes with
$$
X^a\le r\le X^{1/3}<u,v,\qquad X/2<2s+1\le X-1,\qquad a=.105.
$$
For each reduced class modulo $q\le X$, the count in either sequence is its unrestricted mass divided by $\phi(q)$ plus $O(X^{1/2}\log^{O(1)}X)$ **with the following principal-character correction for products**. In the product sequence the extra error is $O(\omega(q)X^{1-a}/\phi(q))$. Alternatively retain the coprime mass until summation. The correction summed over $q\le X$ is $O(X^{1-a}\log^{O(1)}X)$ by Euler products. For primes the correction is $O(\omega(q)/\phi(q))$.

Here is a derivation including the sharp product cutoff. For a nonprincipal Dirichlet character modulo $q$, in $\sigma\ge1/2+1/\log X$, $|t|\le 3X^5$, one has $|L'/L(\sigma+it,\chi)|\ll\log^{O(1)}X$. Indeed for $\sigma\le2$ use an analytic branch of $\log L$ in the disc about $2+it$ of radius $3/2-1/(4\log X)$, possible by GRH including for induced characters (the extra Euler-factor zeros have real part zero). The centre value is bounded by the Euler series. The real part is $O(\log X)$ there by partial summation using the bound $q$ on character partial sums. Borel–Carathéodory on the disc of radius $3/2-1/(2\log X)$ and Cauchy's derivative estimate give the assertion. For $\sigma>2$ use absolute convergence.

For $2\le U\le X$, $|\tau|\le X^4$, apply truncated Perron at $\lfloor U\rfloor+1/2$ with height $X^5$ and initial line $1+1/\log X$ to $-L'/L(z+i\tau,\chi)$. Its coefficients are $\Lambda(m)\chi(m)m^{-i\tau}$. The cutoff error is $O(X\log^{O(1)}X/X^5)$ by the half-integer separation and the harmonic sum over nearby integers. Shift to $1/2+1/\log X$ with no pole. The horizontal sides are negligible and the vertical integral is $O(\sqrt U\log^{O(1)}X)$. Removing prime powers and partial summation give the same bound for the unweighted twisted prime sum. In particular every prime polynomial on an interval in $[2,X]$ evaluated at $1/2+i\tau$ with character coefficients is $\ll\log^{O(1)}X$, by another partial summation.

For the product use three such finite prime polynomials (truncate each range at $X$), now with the same character. Apply Perron to their product for each endpoint of the product interval at a half-integer, at height $X^4$. On the starting line the absolute sum is $O(\log^3 X)$, and each product has at most six orderings. Thus the same cutoff estimate applies. Shift to $1/2$ using the polynomial bound above, valid throughout the strip by partial summation. This gives $O(\sqrt X\log^{O(1)}X)$ for each nonprincipal character. Orthogonality proves the claims. A lost product in the principal term contains a prime dividing $q$ of size at least $X^a$, giving the stated correction. Thus no GRH for higher-degree functions is used.

## 2. Population and local masses

Let
$$
H=\lceil10L\rceil,\quad w=L^{3/2},\quad W=2\prod_{\ell\le w}\ell,\quad
z=X^{L^{-5}},\quad y_b=X^{1/(11500\cdot2^b)}.
$$
Products over $\ell$ are over primes. Impose $n\equiv0$ at all factors of $W$ including modulo 4, except $n\equiv5\bmod7$. Then $p=n-1$ is a unit modulo $W$ and $s=(n-2)/2$ a unit modulo $W/2$. For $3\le k\le H$ the small prime count is
$$
s_k=\omega(k)-1_{7\mid k}+1_{k\equiv5\bmod7}.
$$
Set $T_k=k+C1_{k<K}$ and
$$
h_k=\min(T_k+1-s_k,40+\lfloor\sqrt k\rfloor),\qquad
a_k=\min(\lfloor L\rfloor,T_k+1-s_k-h_k).
$$
Assign exactly $a_k$ distinct primes in $(w,z]$ to divide $n-k$, using disjoint sets for distinct shifts. On the other primes there forbid $n\equiv j$ for $2\le j\le H$. On each nonempty block $(\max(z,y_{b+1}),y_b]$ forbid $2\le j\le m_b=\min(H,\lfloor7(3/2)^b\rfloor)$. In addition exclude factors of $s$ in $(y_0,X^a)$ by a linear sieve. Endpoints throughout may be taken as stated, excluding primes strictly below the roughness cutoff. Thus all primes of $s$ are at least $X^a$. At shift $3\le k\le H$, above the prescribed primes all remaining primes exceed $y_{b(k)}$, where $b(k)$ is the least index with $m_b\ge k$. Indeed $11500\,2^{b(H)}=O(H^{\log 2/\log(3/2)})=o(L^5)$.

For an assignment, write $P$ for the product of assigned primes. All the indicated residues at $\ell>w$ are distinct units on both the prime variable $p=j-1$ and the product variable $s=(j-2)/2$, **except the head residue**. On the prime variable the head is $j=2$ (avoid $s=0$), and on the switched variable replace it by $j=1$ (avoid $2s+1=0$). Each version has exactly one forbidden head unit and the same tail units $j\ge3$. At assigned primes the prescribed unit avoids both heads. At fixed small primes the factor $W/2$ on the switched side ensures $2s+1$ is coprime to $W$.

Let $\nu_\ell$ count forbidden units in the blocks including $(w,z]$ at unassigned primes. Let $V$ denote the product of $1-\nu_\ell/(\ell-1)$ over those blocks. Put
$$
V_c=\prod_{y_0<\ell<X^c}(1-1/(\ell-1)),\quad
M_0=\frac{\pi(X-1)-\pi(X/2)}{\phi(W)}
  \sum_{\rm assignments}\frac{V V_a}{\phi(P)},\qquad
M=2e^\gamma a M_0 .
$$
For fixed $c>1/11500$, $V_c/V_a\sim a/c$, uniformly on closed subintervals away from $1/11500$. The assignment populations counted with the exact avoidance conditions are disjoint.

To estimate $M$, start with no assignments. On $(w,z]$ the log avoidance product is $-(H-1)(L+O(\log L))+O(H^2/w)$ by Mertens and Taylor expansion. The larger blocks cost $O(H\log L)$ in log mass since there are $O(\log L)$ blocks. Also $\log W=O(w)=o(L^2)$ and the prime density costs $O(L)$. Relative to the empty assignment each prescribed prime carries weight $1/(\ell-H)$. These weights sum to $L+O(\log L)$, and after deleting any $O(L^2)$ of them the remaining sum is still $L+o(L)$, since each is $O(1/w)$. Choose the primes successively and divide by $\prod a_k!$. Thus
$$
\log(M/X)=-(H-1)L+\sum_{k=3}^H(a_k\log L-\log(a_k!))+o(L^2).
$$
Uniformly $a_k/L=\min(k/L,1)+o(1)$ by the reserve above. Stirling and a Riemann sum give
$$
\log(M/X)=-L^2\int_0^1(1-u+u\log u)\,du+o(L^2)
=-(1/4+o(1))L^2 .
$$

## 3. Block polynomials, linear sieve and accumulated errors

Use even orders $R_*=2\lceil100HL\rceil$ on $(w,z]$ and $R_b=4m_b+6$ on the other blocks. For the number $Z_i$ of violated primes in a block let
$$
U_i=\sum_{j=0}^{R_i}(-1)^j\binom{Z_i}{j},\quad D_i=\binom{Z_i}{R_i},\quad I_i=1_{Z_i=0}.
$$
Then $0\le I_i\le U_i$ and $U_i-I_i\le D_i$. The sum of $\mathbb E D_i/\mathbb E I_i$ in the independent local unit model is at most $\Delta=10^{-4}$ eventually. Indeed, writing $\lambda_i=\sum\nu_\ell/(\ell-1)$ in the block, each numerator is at most $\lambda_i^{R_i}/R_i!$. On the first block $\lambda_*\le2HL$ and the inverse avoidance probability is at most $\exp(2\lambda_*)$, so its loss tends to zero. On every other block $\lambda_b\le .7m_b$ and inverse avoidance is at most $3^{m_b}$ by Mertens, since all endpoints are at least $z$ and the quadratic error is $O(H^2/z)$. Removal of primes only helps. Since $.7e/4<1/2$, the loss is at most $2^{-6}(3/16)^{m_b}$. On active blocks $m_b\ge7+3b$ eventually by Bernoulli and $b=O(\log L)$. Sum the geometric bound. Write $E=1.001>e^\Delta$.

On the disjoint large-prime range $(y_0,X^c)$ apply the linear sieve of level $X^d$ with $u=d/c$, local density $1/(\ell-1)$ and zero elsewhere or at deleted primes. Its product hypothesis (7) holds uniformly by Mertens with error $O(1/\log v)$ at lower endpoint $v$, and deletion only decreases the inverse product. Let $U_0',L_0'$ be its upper and lower divisor polynomials. Write $U=\prod U_i$ and $D_*=\sum_i D_i\prod_{j\ne i}U_j$. A pointwise upper bound for complete avoidance is $UU_0'$ and a lower bound is $UL_0'-D_*U_0'$, by telescoping the differences from the true indicators. In the model $\mathbb E U/V\in[1,E]$ and $\mathbb E D_*/\mathbb E U\le\Delta$. Hence the complete upper multiplier on $VV_c$ is $EF(u)+o(1)$ for $u\ge1$. The lower multiplier is at least $f(u)-\Delta F(u)+o(1)$ when this difference is positive and $u\ge2$. The numerical certificate below guarantees positivity in the only lower application.

Let $D=.4889$. When a squarefree divisor $d_0=X^t$ is forced, use $d=D-t$ for the linear level exponent. The extra divisor is either a prime of $s$ at least $X^a$ or a tail divisor supported above the shift cutoff, of size at most $X^\rho$, $\rho=.48$. In upper bounds put $c=\min(a,D-t)$, weakening the linear sieve as necessary. For $t=0$ in the switch take $c=D/2$. In all cases $c\ge.0089$. If a forced prime meets a forbidden residue discard the incompatible term. If the forced class is zero on $p$, no such prime $p>X/2$ occurs. Otherwise delete forced primes from the sieve. Each such prime replaces its local probability by $1/(\ell-1)$. Relative to the undeleted mass this gives $1/(\ell-1-\nu_\ell)$ where $\nu_\ell$ now includes the linear range, equal to one there and zero outside all sieve ranges. For $k>H$ use only forced primes above $w$, which can coincide with assigned primes. **For this case use the convention below**, rather than imposing a prime of $P$ twice.

**Large-shift convention.** For $k>H$ and $\ell\mid P$, $\ell\mid n-k$ implies $\ell\mid k-j$ for some assigned $3\le j\le H$. Before expanding any large-shift upper bound sum over the assignments that touch $d_0$. For a fixed subset $T$ of the forced primes assigned to prescribed shifts, the shift $j$ for each prime is uniquely determined by $k\bmod\ell$ because $\ell>H$. If inadmissible the contribution is zero. In the weighted assignment sum, deleting one assigned prime of label $j$ and replacing it by any unused prime in $(w,z]$ gives a total available replacement weight $\ge L-o(L)$, uniformly even after excluding $O(L^2)$ further primes. Each resulting assignment has at most $a_j$ inverse choices. Thus conditional on previously required inclusions, the relative weight for this inclusion is at most
$$
\frac{a_j}{L-o(L)}\frac1{\ell-H}\le\frac{1+o(1)}{\ell-H}.
$$
The replacement must preserve all previous inclusions and can do so by changing only this prime. In fact the subset is unique. If an assignment at the forced residue is possible, leaving that prime unassigned forbids this residue. Otherwise the prime must be unassigned. Iteration gives at most $\prod_{\ell\mid d_0}1.1/(\ell-1-H)$ relative forced mass eventually, since an unassigned prime contributes at most $1/(\ell-1-H)$. No uniform relative $1+o(1)$ is asserted for the whole product. For $k\le H$ the forced tail primes are all above $z$, so no assignment issue arises. For $k>H$ we will use $h=\lfloor k/2\rfloor$ as the number of required primes above $w$.

**Remainders.** The product of block moduli is at most $X^{\beta+o(1)}$, with
$$
\beta=\frac{28/(1-3/4)+12}{11500}=\frac{124}{11500}.
$$
Indeed $R_*L^{-5}=o(1)$ and $\sum_b R_b/(11500\cdot2^b)\le\beta$. The fixed modulus and prescribed product are $X^{o(1)}$. Thus every expanded modulus is at most $X^{D+\beta+o(1)}$, where $D+\beta<.4997$. For any given modulus all assignments, sieve monomials, and forced-divisor splits together have multiplicity $X^{o(1)}$. To see this, the distinct parts for fixed modulus, assignment, blocks, linear sieve and forced divisor can be marked in a bounded number of ways per prime, including overlap of assignment and force. The number of distinct primes in a modulus $\le X$ is $O(\log X/L)$ by the factorial bound. Only $O(HL)$ primes have a choice of one of $H$ labels, since $\sum_bR_b+R_*+\sum a_k=O(HL)$. Their labels cost at most $\exp(O(HL\log H))$. The block index is determined by the prime, linear coefficients have modulus at most one, and telescoping costs $O(1+\log L)$. Each marking determines at most one CRT class. There are only $O(\log X)$ relevant shifts by $\omega(m)\le\log X/\log 2$. The normalized subset weights used below are bounded (one may restrict to $r\le\lfloor h/3\rfloor$ in the infinite ranges, and the finite ranges have fixed bounds). Summing §1 therefore costs
$$
O(X^{1/2+D+\beta+o(1)}+X^{1-a+o(1)})=o(M).
$$
This reasoning uses the modulus itself to sum the forced divisors. There is no separate factor $X^\rho$ outside this count.

## 4. Chen subtraction

Let $S$ count the population just constructed on primes without any $\Omega$ test. Let $S_\ell$ impose $\ell\mid s$ for $X^a\le\ell\le X^{1/3}$. Let $N$ count members where $s=r u v$ as in §1 with $u<v$. Then the count with $\Omega(s)\le2$ is at least
$$
S-\tfrac12\sum_\ell S_\ell-\tfrac12N-O(X^{1-a}).
$$
Indeed square divisors of $s$ cost $O(\sum_{j\ge X^a}X/j^2)$ even without other conditions, using disjointness. A squarefree product with at least three factors has at least one factor at most $X^{1/3}$ and if only one, the other two put it in $N$.

Write $A(u)=uF(u)/(2e^\gamma)$, $B(u)=uf(u)/(2e^\gamma)$. The functions have initial values $A=1$ through 3, $B=0$ through 2, and derivatives $A'(u)=B(u-1)/(u-1)$ after 3 and $B'(u)=A(u-1)/(u-1)$ after 2. They are nondecreasing. By §3,
$$
S/M\ge [B(D/a)-\Delta A(D/a)]/D+o(1).
$$
For a forced prime of $s$ the extra factor is $1/(\ell-1)$, as the cutoff is at most $X^a$. Hence by Mertens summation,
$$
\sum_\ell S_\ell/M\le EJ+o(1),\qquad
J=\int_a^{1/3}\frac{A((D-t)/a)}{t(D-t)}\,dt .
$$
Here $D-1/3>a$. All uses of variable levels can alternatively take a fixed partition of the exponent interval, reduce the available level to its value at each right endpoint, then refine after taking the limit.

Switch to the ordered products in §1, count both orders of $u,v$ and divide by two, allowing the diagonal for an upper bound. Sieve $2s+1$ at $X^{D/2}$ in place of testing primality, retaining every tail condition in the population. For $Y\asymp X$ half the unrestricted ordered count up to $s\le Y$ is asymptotic to $Y I/\log X$ where
$$
I=\int_a^{1/3}\int_{1/3}^{(1-t)/2}
\frac{dz\,dt}{tz(1-t-z)}
=\int_a^{1/3}\frac{\log(2-3t)}{t(1-t)}\,dt .
$$
Indeed sum $\pi(Y/(ru))-\pi(X^{1/3})$ over $ru\le Y/X^{1/3}$ in the given ranges. The subtracted term is $O(X/\log^2 X)$ by bounding the count of $u$ by $O(Y/(r X^{1/3}\log X))$ and summing $1/r$. For the first term use uniform PNT followed by reciprocal prime summation, giving the full inner range $1/3<z<1-t-1/3$ halved by symmetry. Its boundary has measure zero. Subtract the endpoint asymptotics. Relative to the prime mass the result is $I/2+o(1)$. Since $\phi(W)/\phi(W/2)=2$, the ratio after progressions is $I+o(1)$. The block and prescribed factors agree exactly. With $V_{D/2}/V_a\sim2a/D$ and $F(2)=e^\gamma$ this gives
$$
N/M\le EI/D+o(1).
$$
Thus the normalized surviving mass is at least
$$
G+o(1),\qquad G=\frac{B(D/a)-\Delta A(D/a)}D-\frac E2(J+I/D).
$$

## 5. All remaining violations

For $3\le k\le H$ a violation needs at least $h=h_k$ primes above $Y_k=y_{b(k)}$. For $k>H$, take $Y_k=w$ and $h=\lfloor k/2\rfloor$. Indeed the number of small prime divisors is at most $\omega(k)+1\le 1+\log k/\log2$, also when $k>w$. It suffices to treat $k\le\log X/\log2$.

For any $1\le r<\rho h$, select $h$ distinct primes witnessing the violation. Their $\log_X$ exponents sum to at most one. Counting appearances among all $r$-subsets gives
$$
\sum_{d_0\mid n-k,\ \mu^2(d_0)=1,\ \omega(d_0)=r,\ P^-(d_0)>Y_k}
 (\rho-\log_X d_0)_+\ \ge\ \binom hr(\rho-r/h).
$$
One can also use $r=0$ with the empty product. Apply the forced upper bound of §3 on all of $S$, without requiring the Chen conclusion. For $t=\log_Xd_0\le\rho$ the linear multiplier normalized by $2e^\gamma a V_a$ including its own avoidance product is at most
$$
(E+o(1))\frac{A(\max(1,(D-t)/a))}{D-t}.
$$
The crucial cancellation is $(\rho-t)/(D-t)\le1$. Hence, dropping distinctness and the product cutoff after cancellation, the normalized loss at a shift is at most
$$
2.76\,\frac{\mu_k^r}{(h)_r(1-r/(\rho h))}
$$
apart from the accumulated remainders already bounded. Here $(h)_r$ is the falling factorial. The factor $r!$ for ordered tuples cancels the one in the binomial coefficient. We used $EA(D/a)/\rho<2.76$ with strict slack, absorbing uniform errors. The prime masses may be taken to be
$$
\mu_k=\sum_{Y_k<\ell\le X^\rho}\frac{1+0.1\,1_{k>H}}{\ell-1-H}.
$$
For $k\le H$ this is at most $8.62+.694 b(k)$ eventually by Mertens, since $\log(11500\rho)<8.62$ and $\log 2<.694$. The denominator correction is uniformly $O(H/w)=o(1)$. For $k>H$ it is at most $1.2L$ eventually by the same estimate, using the large-shift convention in §3. Since $h\ge5L-1$ in this latter range, $\mu_k\le h/4$ eventually. Taking $r=\lfloor h/3\rfloor$ yields at most $10(3/8)^{\lfloor h/3\rfloor}$ using $(h)_r\ge(2h/3)^r$. This sums to $o(1)$ over $k>H$.

For $2500\le k\le H$ we have $h=40+\lfloor\sqrt k\rfloor$ by $s_k\le1+\log k/\log2$. Moreover
$$
8.62+.694(1+2.5\log(k/7))<(39+\sqrt k)/4
$$
by checking 2500 and comparing derivatives, and $\log(3/2)>.4$. Again take $r=\lfloor h/3\rfloor$. Grouping $\lfloor\sqrt k\rfloor=50+3i,51+3i,52+3i$ gives an upper bound
$$
30(3/8)^{30}\sum_{i\ge0}(105+6i)(3/8)^i<10^{-8}.
$$

## 6. VERIFIED — finite enclosures and conclusion

The script round5.py uses Python integers and fractions. For the delay equations the mesh is $1/50000$. Each derivative is bounded by monotonicity of the numerator and the opposite endpoint of the positive denominator. Rounding is outward in units of $10^{-22}$. The integrals use 4000 subintervals with separate upper bounds for every positive factor. The log enclosure uses the series for twice the inverse hyperbolic tangent with geometric remainder. Exponential lower bounds use partial sums with positive terms. For $3\le k<2500$ the script computes the residue counts and minimizes the displayed bound over integer orders separately.

|Quantity|Enclosure|
|---|---:|
|$B(D/a)/D$|$\ge2.66210215$|
|$A(D/a)$|$\le1.31280672$|
|$J$|$\le4.25326347$|
|$I$|$\le.46257894$|
|$G$|$\ge.05952084$|
|Finite cost, $(20,28)$|$\le.05361243$|
|Finite cost, $(21,27)$|$\le.05162932$|

**PROVED conditional on GRH.** For either choice the survivors number at least $(.005+o(1))M$. Section 2 gives the claimed exponent. The two profiles are separate existence assertions. Nothing requires $s$ to be prime.
