> Written by Codex (OpenAI), 30 December 2026, round 4; reproduced verbatim below the line. Status: certificate `certificates/round4/chen4.py` re-run (passes); one adversarial AI review found no error in the proof or the certificate (`../verification/review-round4-chen.md`); **not refereed by a specialist**.
>
> **Caveat from the review.** The proof adapts Proposition 1 and Lemma 2 of Heath-Brown and Li, *Almost-prime triples and Chen's theorem* (arXiv:1504.00533). Proposition 1 is stated there with local densities $h\in(0,1]$; here, as in that paper's own application, some local densities are zero. The limiting argument assumes that the constants of Proposition 1 depend only on $C_1$, $L$, $\epsilon$ and the bounds for $s_1,s_2$. This, and the proof of Proposition 1 itself, were not independently verified (the reviewer could not obtain the full text of the paper). The margin is thin: 0.0177 against a leading term of about 2.66.

---

# Round 4. A divided third shift

**PROVED (argument below, subject to independent review).** For all sufficiently large $X$ there are $\gg X/\log^3 X$ primes $p\le X$ in the union of the two classes $23,35\bmod36$ such that, writing $s=(p-1)/2$ and $v=(p-2)/3$,
$$
P^-(s)\ge X^{.105},\quad \Omega(s)\le2,\qquad
P^-(v)>X^{.002},\quad \Omega(v)\le14.
$$
This gives tolerances $(0,1,12)$ for $\omega$ at $n=p+1$. The congruence makes $3\mid p-2$. The assertion with undivided roughness is a different problem.

**PROVED — inputs.** Use Heath-Brown and Li, [Almost-prime triples and Chen's theorem](https://arxiv.org/pdf/1504.00533), Proposition 1 and Lemma 2, with their linear sieve functions $F,f$. Write $A(u)=uF(u)/(2e^\gamma)$ and $B(u)=uf(u)/(2e^\gamma)$. Thus $A=1$ through 3, $B=0$ through 2, and thereafter respectively $A'(u)=B(u-1)/(u-1)$ and $B'(u)=A(u-1)/(u-1)$. Both are nondecreasing. All exponents below are fixed rationals.

## PROVED — Chen inequality

Put $a=.105,b=1/3,\delta=.002,D=.4889,V=5.5,Z=X^a,y=X^\delta$. Let $S$ count primes in the stated classes with $s,v$ having no prime divisor below $Z,y$ respectively. Let $S_l$ add $l\mid s$ for prime $Z\le l\le X^b$. Let $N$ count members of $S$ with $s=r u w$ for primes $Z\le r\le X^b<u<w$. The count of squarefree $s,v$ in $S$ with $\Omega(s)\le2$ is at least
$$
S-\tfrac12\sum_l S_l-\tfrac12 N-O(X/y).
$$
Indeed square divisors cost $O(\sum_{j\ge y}X/j^2)$ by counting multiples in $s,v$. On squarefree inputs with at least three factors of $s$, at most two can exceed $X^b$. If only one is at most $X^b$, the input is counted by $N$. The weight on each excluded nonsquarefree input is at most one.

## PROVED — common sieve and errors

The prime classes give $s\equiv11,17\bmod18$ and $(sv,6)=1$. On the prime variable $p$, the two divisibilities at a prime $l\ge5$ specify distinct unit residues $1,2$. On the switched variable $s$ the forms $2s+1,(2s-1)/3$ likewise specify distinct units $-1/2,1/2$. Consequently each density is $1/(l-1)$ and the intersection density is zero. At 2 and 3 both densities are zero. With squarefree forced $d$ dividing one coordinate, all its primes at least the corresponding cutoff, strip its primes from the coordinates before sieving. The other coordinate automatically avoids them. This costs a main factor $1/\phi(d)$ by CRT. Here $d$ has at most six primes, all at least $y$. The omitted Euler factors change products by $1+O(1/y)$.

These multiplicative densities satisfy the dimension-one product condition (7) by Mertens and the convergent $O(l^{-2})$ corrections, and the local bounds (12) in the cited paper (zero forbidden intersections as in their §4). For first cutoff $X^c$, second $y$, $c\ge\delta$, the product in Proposition 1 is asymptotic to
$$
W(c)=\prod_{5\le l<y}(1-2/(l-1))\prod_{y\le l<X^c}(1-1/(l-1)),
$$
over primes. Replacing separate factors above the preliminary cutoff by joint ones incurs relative $o(1)$ since that cutoff tends to infinity and the differences are $O(l^{-2})$. Thus $W(a)\asymp(\log X)^{-2}$ and $W(c)/W(a)\sim a/c$.

For $t=\log_X d\le .48$ use levels $X^{D-t},X^{\delta V}$ and $c=\min(a,D-t)\ge .0089$ for the prime-variable upper bounds, enlarging the sifted set if needed. Proposition 1 gives multiplier $F((D-t)/c)F(V)$. For the unspecialized lower bound use $t=0,c=a$ and multiplier
$f(D/a)F(V)+F(D/a)f(V)-F(D/a)F(V)$.
For the switch use $d=1,c=D/2$ and multiplier $F(2)F(V)$. The level parameters are bounded, at least one in each upper coordinate and above two for the lower bound. The logs of the cutoffs are comparable. Alternatively for variable $t$ partition into fixed intervals and use the right endpoint for the available level and cutoff, then refine after taking the limit.

Here are details on the total remainder. The prime-variable reference mass before forcing is $\pi(X)/6$ from two classes among twelve. The switched mass is one third of the unrestricted ordered triple count from two classes among six, before dividing by two. Every compatible pair of sieve divisors $d_1,d_2$ gives two reduced classes modulo $q=36dd_1d_2$ or $18d_1d_2$ respectively. Incompatible terms vanish. With $\epsilon=.0001$ in Proposition 1 the exponent apart from constants is at most
$t+(D-t+\delta V)(1+\epsilon)\le .49994999<1/2$.
Thus Lemma 2 applies with one prime or three ordered primes in independent ranges and total product bounded by $X$ or $(X-1)/2$. The number of decompositions per modulus and the remainder weights together are bounded by a fixed power of $\tau(q)$, even after summing over forced $d$. This gives $O_A(X/\log^A X)$ for arbitrary fixed $A$. Replacing coprime counts by unrestricted counts in those main terms adds at most $O((1+X^{1-a})\tau(q)^{O(1)}/\phi(q))$ per modulus including weights, since any triple lost has a factor dividing $q$ of size at least $Z$ and each product has at most six orderings. Summing costs only a further log power by Euler products. Relative sieve errors sum to $o(1)$ in normalized units since $\sum_d1/\phi(d)=O(1)$ by Mertens over $[y,X]$ with at most six prime factors.

**PROVED — two technical conventions.** The text before (12) prints a strictly positive range for $h$. To pass to zeros, at each prime mix the local law with weight $\eta$ of two independent Bernoulli variables of mean $1/(2l)$. All local inequalities then hold with strict positivity and uniform product constants, since the marginals are bounded by $1/(l-1)$ for $l\ge5$ and by $1/(2l)$ otherwise. For fixed $X$ adjust the remainders by the differences in main terms and let $\eta$ decrease to zero in the finite sieve inequalities. Their constants use only the dimension bounds and sieve parameters. Multiplicities can also be represented by distinct pairs by multiplying a coordinate by distinct auxiliary primes above every sieve and remainder cutoff.

## PROVED — integrals

Normalize by $M=(\pi(X)/6)W(a)\,2e^\gamma a F(V)$. The preceding estimates and Mertens summation give
$$
S/M\ge f_0+o(1),\quad f_0=\frac{B(D/a)-A(D/a)(1-B(V)/A(V))}{D},
\quad \sum_l S_l/M\le J+o(1),\quad
J=\int_a^b\frac{A((D-t)/a)}{t(D-t)}\,dt .
$$
For the switch count ordered triples $s=r u w\le Y=(X-1)/2$ with $r$ in the stated interval and both $u,w>X^b$, then divide by two. Diagonals only increase this upper bound. Sieve $2s+1$ instead of testing primality, which is valid since $2s+1>X^{D/2}$ here. Retain the sieve on $v$.

Half the unrestricted ordered count is asymptotic to $X I/(2\log X)$ where
$$
I=\int_a^b\int_b^{(1-t)/2}\frac{dz\,dt}{tz(1-t-z)}
=\int_a^b\frac{\log(2-3t)}{t(1-t)}\,dt.
$$
Indeed sum $\pi(Y/(ru))-\pi(X^b)$ over $ru\le Y/X^b$. The subtracted term costs $O(X/\log^2 X)$ by $\pi(Y/(rX^b))\ll Y/(rX^b\log X)$ and $\sum_r1/r=O(1)$. Uniform PNT for the first term and reciprocal prime summation give the full range $b<z<1-b-t$, halved by symmetry. Its boundary has measure zero. The half length and the doubled progression density cancel. Using $W(D/2)/W(a)\sim2a/D$ and $F(2)=e^\gamma$ gives $N/M\le I/D+o(1)$.

For squarefree $v$ with at least $h=15$ factors select any 15. Their log exponents sum to at most one. Summing $(\rho-t)_+$ over products of $r=6$ distinct factors, $\rho=.48$, gives at least $\binom hr(\rho-r/h)$ by counting appearances among those selected. Apply the forced-divisor upper bound on the whole of $S$ and divide by this quantity. By reciprocal prime summation the excluded count divided by $M$ is at most $C+o(1)$ with
$$
C=\frac{1}{(h)_r(\rho-r/h)}
\int_{u_i\ge\delta,\ t=\sum u_i\le\rho}
\frac{(\rho-t) A(\max(1,(D-t)/a))}{D-t}\prod_{i=1}^r\frac{du_i}{u_i}.
$$
Here $(h)_r$ is falling factorial, incorporating the $r!$ for ordered tuples. Repeated primes have negligible reciprocal mass. Equality at $y$ costs $O(X/y)$ by divisibility.

## VERIFIED — finite inequalities

Run python chen4.py. The lower bound for $f_0-J/2-I/(2D)$ exceeds .05997318 and $C<.04228305$. The certificate uses opposite endpoints for numerator and denominator in the delay equations, rounding outwards. In the integrals it bounds each positive factor separately. The log bound is the odd power series in $(x-1)/(x+1)$ with geometric remainder. The convolution bins have width $1/6000$. For index sum $i$, $t$ lies between $i/6000$ and $(i+6)/6000$. Coefficients are rounded up and the checked base $2^{192}$ prevents carries. Discarded high bins cannot return to the integration range. All operations use integers or fractions.

**PROVED.** The resulting lower bound is $(.01769014+o(1))M$ or larger, proving the assertion.

