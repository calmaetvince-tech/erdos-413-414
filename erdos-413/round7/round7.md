# Erdős 413 · Round 7 · What would detect the second prime?

Labels apply to the following paragraphs through the next label. The companion note sources.md records the scope of source checks. The two included earlier proof files are historical prerequisites. Use only their corrected Round 6b versions and the two schedules below.

## Setup

**PROVED.** Write $p=n-1$, $p-1=2^e s$ with $s$ odd. Exact shift 2 means $s=1$ or $s=q^j$ with $q$ an odd prime. Both schedules impose $n=0\bmod12$, so $e=1$ and $s=5\bmod6$. Squares and 1 are impossible. On their $\Omega(s)\le2$ output exactness is therefore equivalent to $s$ prime. A change to $e>1$ changes the population. In particular shifting to a different exponent cannot complete this very same certificate.

**PROVED conditional on Dirichlet GRH, using Round 6b.** Denote the preliminary count by $S$. Use the actual prime variable, all prescribed assignments, all exact block avoidances and $P^-(s)\ge X^\eta$, $\eta=.096$, before charging any remaining tail failures or imposing the Chen conclusion. Call the final subset with $\Omega(s)\le2$ and the whole required tail $F$. The scales are $D=.486$, Chen cut $.303$, $L=\log\log X$, and
$$
\mathcal M=2e^\gamma\eta\,
\frac{\pi(X-1)-\pi(X/2)}{\phi(W)}
\sum_{\rm assignments}VV_\eta/\phi(P)
=X\exp(-(1/4+o(1))L^2).
$$
Here $W$ fixes the small residues, $P$ is the product of prescribed primes, $V$ is the block avoidance product and $V_\eta$ the remaining linear avoidance product of revised Round 5 §3, with Round 6b's cutoffs. The name V for a schedule is separate. Use the slot permutations printed by check.py. In units of $\mathcal M$, suppressing additive $o(1)$,
$$
S\ge S_-=(B(D/\eta)-\Delta E A(D/\eta))/D,\qquad
S\le S_+=EA(D/\eta)/D.
$$
Here $A,B$ are the scaled upper and lower linear functions in Round 5, $E=(1-\Delta)^{-1}$. The charge $T$ bounds **all** graded-tail failures on $S$. The net $m$ lower-bounds the Chen weighted count after charging $T$. Thus $|F|\ge(m+o(1))\mathcal M$. The pointwise weight on a squarefree semiprime is $1-\frac12\#\{\text{prime factors below the Chen cut}\}$, and on primes it is 1. Disallowed inputs have weight at most zero. Repeated factors in $S$ cost $O(X^{1-\eta})$ by summing $X/r^2$.

**VERIFIED.** Integer bounds below use denominator $10^{12}$. Residues are in order 5,7,11,13. $(C,K)$ means tolerance $C$ on $3\le k<K$, zero thereafter.

|schedule|$(C,K)$|residues|$S_-$ down|$S_+$ up|$T$ up|$m$ down|
|---|---|---|---:|---:|---:|---:|
|X|(18,20)|4,5,8,12|2918874422067|2929611776008|68987395187|25959311036|
|V|(20,19)|3,4,7,0|2918981679300|2929504518774|82046683838|13110667610|

## A · What blindness can mean

**PROVED (literal H1–H5).** If shift 2 is added as an exact shift charged under H4, H1 forces $s_2\ge1$, so $h\le 2+1-s_2\le2$. Consequently $1\le r<\rho h<Dh<1$ is impossible. No certificate keeping this requirement can pass, whatever extra progression facts it receives. This is a feasibility obstruction, not the parity theorem. If instead shift 2 is part of the head, H3 gives only the Chen minorant. As a pointwise function of factor types it is 1 on a pair with both exponents above $b<1/2$. Such exponents form an open interval around $1/2$. A claim that these types do not occur on the actual support, or that new inequalities remove them, needs additional information. H1–H5 do not define what other operations an arbitrary extension allows.

**PROVED.** The proposed universal extension by arbitrary progression input is too broad. Take $\theta>1/2$. Exact sums in every residue class modulo every $d\le X^\theta$ determine any vector $v_s$ supported on $1\le s\le X$. Indeed $\sum v_s Z^s$ is known at every such root of unity by discrete Fourier transformation. There are $\gg X^{2\theta}$ distinct roots. Among pairs up to $Q=\lfloor X^\theta\rfloor$ at most $Q^2\sum_{d\ge2}d^{-2}<Q^2$ are noncoprime, and symmetry gives the claim for reduced fractions. Interpolation gives uniqueness. The same holds for errors strictly below half a unit on integer counts by rounding. Even divisibility data alone on the **final** support suffice at level $1/2$ with enough accuracy. For squarefree $s$ with $\Omega(s)\le2$, subtract from the total the sums for $r\mid s,\ r$ prime, $r\le\sqrt{s}$, using the interval $s\ge r^2$ for each. This counts every composite exactly once. Such postselection and precision are not conventional sieve input. Neither argument establishes the desired positive lower bound.

**PROVED (conditional indistinguishability lemma).** Let $u_s$ be the indicator of the prescribed interval, the fixed CRT class including all four residues, primality of $2s+1$, and the exact graded conditions on $2s+2-k$ for $k\ge3$. One may also include any chosen preliminary filters, provided the following hypothesis is checked anew. Put
$$
u_s^{\rm even}=u_s(1+\lambda(s)),\qquad u_s^{\rm odd}=u_s(1-\lambda(s)),\qquad \lambda(s)=(-1)^{\Omega(s)}.
$$
For each finite vector of tests $\psi_i$ used on the input, including a mass test, let the admissible data be centered at $b_i$ with allowed error norm $\epsilon$ (for example sum over moduli of maxima over classes). Suppose for some $\epsilon_0\le\epsilon$ that
$$
\|(\sum u_s\psi_i(s)-b_i)_i\|\le\epsilon_0,\quad
\|(\sum u_s\lambda(s)\psi_i(s))_i\|\le\epsilon-\epsilon_0 .
$$
Require the mass error to be smaller than the main mass, and the conclusion to hold for every nonnegative weight satisfying the supplied inequalities. Both witnesses then pass by the triangle inequality, have positive mass and disjoint parity supports, and the first has no primes. This forbids a positive prime lower bound in that formal system. With tests centered at the actual data the second inequality with $\epsilon_0=0$ is also necessary for this specific pair. For pointwise interval bounds one can equivalently require the absolute discrepancy plus the absolute twist to fit each allowance. Any independently used switched inequalities must also hold for the witnesses. An upper bound for unit weights need not survive doubling. If the weight class requires values at most one, the example as given is inapplicable.

**OPEN.** Cancellation for these tail-weighted Liouville twists is an extra assumption. In fact on $F$ cancellation even for the constant test would give asymptotically half primes, and the preceding divisor test defeats that example with adequate accuracy. Even on $S$ a roughness cutoff can bias parity. I have no such theorem under GRH, EH or GEH. The Round 6b H1–H5 restrictions on a certificate are not axioms asserting these twists or a full alternative sequence model. Their existing minorant cannot simply be used for primality because it assigns positive weight to semiprimes with no small factor. Neither the finite Walsh tests nor the residue tests imply a general impossibility result. See the scope of the Ford–Maynard and Polymath comparisons in sources.md.

## E · A narrower alternative on the same integers

**PROVED conditional on Dirichlet GRH.** For either row a positive proportion of $F$ satisfies
$$
s\text{ prime}\quad\text{or}\quad s=ru,\quad r<u\text{ primes},\quad X^x<r<X^y,
$$
where $(x,y)=(.0965,.498)$ for X and $(.0962,.499)$ for V. In particular $u/r>X^{1-2y}/5$ eventually in the composite case. The result holds separately on each row, with at least $.0017\mathcal M$ integers for all sufficiently large $X$.

**PROVED conditional on Dirichlet GRH (proof and reusable endpoint estimates).** For $\eta<x\le.1$, the normalized count in $S$ divisible by any prime in $[X^\eta,X^x]$ is bounded above, up to $o(1)$, by
$$
U(x)=E\log(x/\eta) A((D-\eta)/\eta)/(D-x).
$$
Indeed use the forced-prime bound of revised Round 5 §4 with exponent $t$, sum by Mertens over this range and bound the numerator by monotonicity and the denominator from below. Here $D-t\ge.386$ and the total distribution level is unchanged. For $.48\le y<1/2$ the count of semiprimes with both primes at least $X^y$ is bounded in the same units by
$$
V(y)=\frac{E}{D}\log\frac{1-y}{y}.
$$
To check the coefficient, the unrestricted unordered product count up to $Z\asymp X$ is
$$
(1+o(1))\frac{Z}{\log X}\frac12\int_y^{1-y}\frac{dt}{t(1-t)}.
$$
Sum $\pi(Z/r)-\pi(X^y-)$ over primes $X^y\le r\le Z/X^y$. The subtraction costs $O(X/\log^2 X)$ by PNT. Uniform PNT and reciprocal prime summation give the integral, with two orders per distinct pair and negligible squares. Difference the two endpoints for $s$. In progressions use the two prime polynomials supported on $[X^y,X]$ in place of three in Round 5 §1. Each nonprincipal twisted polynomial is polylogarithmic on the half line up to height $X^4$ there. Perron for their product at half-integer endpoints gives $O(\sqrt X\log^{O(1)}X)$ by the same shift, with at most two orderings. One can retain ordered pairs through sieving and divide by two after discarding squares. The coprimality correction is $O(\omega(d)X^{1-y}/\phi(d))$ per modulus $d$. These errors fit the identical block multiplicity and level bounds in Round 6b §1 and Round 5 §§1–3. The interval length ratio $1/2$ cancels $\phi(W)/\phi(W/2)=2$. The switched head sieves $2s+1$ to $X^{D/2}$ with $F_{\rm lin}(2)=e^\gamma$ and $V_{D/2}/V_\eta\sim 2\eta/D$. Dividing by $2e^\gamma\eta$ gives the indicated $E/D$. All products are rough enough for this switch. No estimate for a prime at the shifted product was used.

Remove the low band at **half** cost because its semiprimes have at least one small factor in the Chen weight. Remove the high band at full cost. On all other inputs the weighted lower bound still minorizes the desired indicator after the tail charge. Thus the remaining lower coefficient is $m-U(x)/2-V(y)$. Divide by $S_+$ for a proportion relative to either $S$ or $F$.

**VERIFIED.** Directed lower numerators at scale $10^{12}$ are 1742089630 and 1775110547 respectively. The numerical count in regression.py tests the independent product coefficient, not prime distribution in sifted progressions.

**OPEN.** No lower bound for either branch individually follows. In particular this does not prove that the composite case occurs infinitely often.
