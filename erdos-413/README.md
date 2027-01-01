# Erdős #413: barriers for ω

Notation: $\omega(m)$ is the number of distinct prime factors of $m$; $L=\log\log X$.

- $n$ is a **barrier** if $\omega(n-k)\le k$ for every $1\le k<n$. $B(X)$ = number of barriers $n\le X$.
- $n$ is a **$c$-relaxed barrier** if $\omega(n-k)\le k+c$ for every $1\le k<n$. $B_c(X)$ counts them. ($c=0$ is a barrier.)
- A **graded profile** is a sequence of tolerances $c_1,c_2,\dots$; $n$ satisfies it if $\omega(n-k)\le k+c_k$ for every $1\le k<n$.

All counts below start at $n=3$ (the integers 1 and 2 are excluded by convention).

**Status of everything on this page: AI-written, AI-checked, not refereed.** Claims 2–5 are asymptotic (they need $L>100$) and give no explicit example. The certificate scripts check the final numerical inequalities only.

## 1. Upper bound

**Claim 1.** $B(X)\le X\exp\left(-\tfrac14L^2+O(L\log L)\right)$, and the same with $O_c$ for $B_c(X)$, any fixed $c$.

Proof: [`UPPER-BOUND.md`](UPPER-BOUND.md). One page; pure Brun sieve (Bonferroni truncation) on the primes in $(K,z]$ with $K=\lfloor L\rfloor$, $z=X^{1/(4R)}$, $R=2\lceil10L^2\rceil$, and a different weight $t_k=k/L$ for each shift $k\le K$. The exponent $\tfrac14$ is $\tfrac12-\tfrac14$: the sieve saves $\tfrac12L^2$ and the weights cost $\int_0^1x\log(1/x)\,dx=\tfrac14$.

## 2. Relaxed barriers: tolerance 4

**Claim 2.** There are infinitely many 4-relaxed barriers, and

$$B_4(X)\ge X\exp\left(-\left(\tfrac14+o(1)\right)L^2\right).$$

Together with Claim 1: $\log\bigl(X/B_c(X)\bigr)\sim\tfrac14L^2$ for every fixed $c\ge4$.

Proof text: [`../codex-replies/413-05-tolerance-4.txt`](../codex-replies/413-05-tolerance-4.txt) (an earlier version with $c=6$ is in `413-04-relaxed-barriers-c6-and-414-verification.txt`). Certificate: [`certificates/cert_tolerance4.py`](certificates/cert_tolerance4.py).

Outline of the construction, in Codex's notation:

1. Restrict to $n\in(X/2,X]$ with $W\mid n$, $W=\prod_{p\le L^{3/2}}p$. Then for $k\le H=\lceil10L\rceil$ the small prime factors of $n-k$ are exactly those of $k$.
2. Prescribe exactly $a_k\approx\min(k,L)$ prime factors of $n-k$ in $(L^{3/2},X^{1/L^5}]$ for each $k\le H$. The density of this population is $\exp(-(\tfrac14+o(1))L^2)$; this is where the exponent comes from.
3. Lower-bound sieve in blocks: for block $b$, forbid primes in $(X^{1/(Aq^{b+1})},X^{1/(Aq^b)}]$ from dividing the first $m_b$ shifts, with Bonferroni level $R_b$. Parameters $A=36$, $q=39/25$, $m_b=\lfloor5\cdot1.149^b\rfloor$, $R_b=2\lceil0.911\,m_b\rceil$.
4. A violation at shift $k$ then needs at least $h_k$ further prime factors above the roughness threshold of that shift. Its frequency is bounded from above with a weighted $r$-subset inequality and a Selberg upper-bound sieve whose level depends on the size of the forced divisor.
5. The certificate checks, in exact integer arithmetic with directed rounding, that the block loss plus the sum of all violation bounds is below 1 (it is below 0.848 for $c=4$).

**Prior work.** The barrier counts in section 5 are known (Lu, Mian–Siddique, backlands420, as credited in jartox11's write-up). That *some* fixed $c$ works infinitely often follows at once from Lau's theorem ($\omega(N-j)\le C\log j$ infinitely often, with an unspecified absolute $C$) by translation; the translation is noted by Lau and by Mian–Siddique. A block Brun sieve on a primorial progression with factorial moments is used in Uyar's Lean development. We did not find an explicit numerical tolerance or the quantitative lower bound in the sources we could open, and we do not claim more than that.

**Exact equivalence (elementary).** $n$ is $c$-relaxed if and only if $N=n+c$ satisfies $\omega(N-k)\le k$ for every $c+1\le k<N$. So Claim 2 says: the barrier inequalities hold from shift 5 onwards for infinitely many $N$, with no control at all on shifts 1 to 4 (in the construction, $\omega(N-4)=\omega(n)\to\infty$).

## 3. Graded barriers

**Claim 3 (Theorem G′).** There are infinitely many $n$ with

$$\omega(n-k)\le\begin{cases}k+4,&1\le k\le12,\\k,&13\le k<n,\end{cases}$$

and at least $X\exp(-(\tfrac14+o(1))L^2)$ of them up to $X$.

**Claim 4 (Theorem G).** The same with

$$\omega(n-k)\le\begin{cases}k+4,&1\le k\le7,\\k+3,&8\le k\le10,\\k+2,&11\le k\le12,\\k+1,&13\le k\le14,\\k,&15\le k<n.\end{cases}$$

Proof text: [`../codex-replies/413-06-graded-barriers-and-joint-survival.txt`](../codex-replies/413-06-graded-barriers-and-joint-survival.txt), sections 3 to 7. Certificates: [`certificates/cert_graded.py`](certificates/cert_graded.py).

Unlike Claim 2, these control **every** shift of the same integer $n$; they do not follow from Claim 2 by translation. **Qualitatively they are not new:** Lau's Theorem 1.3 translated by one gives $\omega(n-k)\le C\log(k+2)$ for all $k$, hence tolerance 0 from some shift on and bounded tolerance before, with unspecified constants. The explicit constants and the count are what is claimed here.

**Claim 5 (stronger profiles, same proof).** The proof in section 3 of Codex's text allows any bounded tolerance profile, but its search only tried tolerances up to 4. Using the same certified cost table with tolerances up to 6 (found by a review agent on 30 December 2026, re-checked by Claude; arithmetic in [`certificates/cert_profiles_extra.py`](certificates/cert_profiles_extra.py)):

- tolerance 5 for $1\le k\le10$ and $\omega(n-k)\le k$ for every $k\ge11$: total cost $<0.757$;
- tolerance 6 for $1\le k\le9$ and 0 for every $k\ge10$: total cost $<0.881$;
- the profile $5,5,5,4,3,4,3,2,2,2,1,1$ and 0 for every $k\ge13$ (total tolerance 37): total cost $<0.937$.

Each comes with the same lower bound $X\exp(-(\tfrac14+o(1))L^2)$. This claim has had less scrutiny than claims 3–4: nobody but the two AI systems has looked at it.

Certified costs (budget is 1):

| Profile | Block loss | Shifts 1–22 | Tail allowance | Total |
| --- | --- | --- | --- | --- |
| G′: 4 for $k\le12$, then 0 | 0.0244 | 0.919049… | $(0.000985…+0.001)/0.77$ | $<0.947$ |
| G: 4444444 333 22 11, then 0 | 0.0244 | 0.966580… | same | $<0.994$ |

Limits, as certified in the same file, **all under the restriction that every tolerance is at most 4**: zero tolerance from shift 12 does not pass (a lower bound for the cost, with every rounding taken in the method's favour, is 1.044986), and no profile of total tolerance 42 passes on the parameter grid used. Codex's text states these without the restriction ("$K_0=13$ is optimal", "minimum total tolerance 43"); as Claim 5 shows, that is wrong. With tolerances up to 6 on this grid the smallest passing total is 37 (the best profile of total 36 costs 1.0015). The tail $k\ge128$ (allowance 0.001) is bounded by a hand argument in the text, not by a script, and `cert_graded.py` takes the constant 0.77 from `cert_tolerance4.py`. All of these are statements about this proof architecture, not about the true problem.

## 3b. Round 2: exact inequalities from shift 5

Source: [`../codex-replies/413-07-corrected-frontier-reallocation-shift5.txt`](../codex-replies/413-07-corrected-frontier-reallocation-shift5.txt); scripts and their outputs in [`certificates/round2/`](certificates/round2/); reviews in `../verification/review-round2-proofs.md` and `review-round2-code.md`. **This round has had one adversarial AI read and one AI code audit, and no human review.**

Two changes to the construction of sections 2–3:

1. *Re-assigning the roughness exponents.* The block sieve only uses **how many** shifts are forbidden in each block, not which. So the strongest cutoffs can be given to the shifts with zero tolerance instead of to shifts 1–5. The cost of putting shift $k$ in slot $i$ is the table entry $Q(\mathrm{block}(i),h_k)$, and the best assignment is a minimum-cost matching (exact Hungarian algorithm with a dual certificate in `allocation.py`).
2. *Changing the residues of $n$ modulo 2, 3, 5, 7* (keeping $p\mid n$ for $11\le p\le w$), which changes how many small primes divide each $n-k$.

**Theorem R.** At least $X\exp(-(\tfrac14+o(1))L^2)$ integers $n\le X$ satisfy $\omega(n-k)\le k+10$ for $1\le k\le5$ and $\omega(n-k)\le k$ for every $6\le k<n$. (Change 1 only; certified cost $<0.9326$, and $<0.9352$ with the original block loss.)

**Theorem R′.** At least $X\exp(-(\tfrac14+o(1))L^2)$ integers $n\le X$ satisfy

$$\omega(n-k)\le\begin{cases}k+12,&1\le k\le4,\\k,&5\le k<n.\end{cases}$$

(Both changes. With $n\equiv0,1,3,2$ mod $2,3,5,7$: cost $<0.9781$. With $n\equiv0,1,4,3$, found by the code reviewer: cost $<0.9178$; see `extra_profiles_round2.py`.) In Codex's text the list "8, 9, 6, 7, 5, 10, 11, 13, 12, 1, 2, …" is the map **slot → shift**: the five strongest slots go to shifts 8, 9, 6, 7, 5.

**Total tolerance 36.** The profile $5,5,4,4,3,4,3,2,2,2,1,1$, then 0 from $k=13$, passes (cost $<0.99890$ with re-optimised Bonferroni orders, which use 35.99985 of the budget 36). The proof reviewer notes that it already passes with the original orders once two rounded constants are tightened, so "37" in section 3 was an artefact of rounding, and that total 35 fails clearly in the original ordering.

**Limits of the method (not of the problem).** Exact inequalities from shift 4 cannot pass at top exponent $1/36$ with single-subset charges added up, for any residue class (`allocation.py`, last two assertions). Uniform tolerance 3 costs more than 1.1256 for every schedule in the family of section 7.1 of the text: ratio $q=39/25$, $W\mid n$, any top exponent, any nested choice of protected shifts, any even orders (`dual.py`). Other ratios, other residues, signed majorants and joint-survival arguments are not covered. Statements of the form "smallest $K_0$ for cap $C$" in the tables of the text are "first passing on the grid", not proved minima, except $K_0=10$ (original order), 6 ($W\mid n$) and 5 (any residues).

**A signed improvement.** A lower bound for the population with a forced divisor up to $X^{0.175}$ (`lower.py`) makes one negative correction term usable; it lowers the single-shift charge at $h=5$ from 0.551670 to 0.551152 (`signed.py`). Correct but far too small to matter yet.

**Sketch: an explicit logarithmic bound.** Codex outlines a proof that $\omega(n-k)\le16\log(k+1)$ for all $1\le k<n$ holds for infinitely many $n$ (compare Lau's $\Omega(N-j)\le C\log j$ with unspecified $C$; this is for $\omega$ only and is not an extraction of Lau's constant). The arithmetic is checked; the proof reviewer found that the error terms need the prime number theorem with a de la Vallée Poussin error term rather than Mertens, and that uniformity in the large shifts is not argued. **Treat as a sketch.**

Things the reviewers had to supply that the text does not argue: why the fixed allowance for $k\ge128$ survives the change of residues ($s(k)\le\log_2k+4$), the range $H<k\le L^2$ with the new residues, and the meaning of "compatible" forced divisors. See the round-2 proof review.

## 3c. Round 3: where the real wall is

Source: `../codex-replies/413-08-first-shifts-parity-and-logarithmic-proof.txt`. **Not yet adversarially reviewed.**

- Our limit "exact from shift 5" is a limit of the cost accounting, not the parity barrier. In isolation, a generalised Chen theorem already gives infinitely many $n$ with $n-1$ prime and $\omega(n-2)\le3$ (tolerances $(0,1)$ on shifts 1–2), with no control of later shifts; almost-prime tuple results give $(7,7,6,5)$ on shifts 1–4.
- The populations of Theorems R and R′ cannot have $c_1=0$: they impose $n\equiv1\pmod 3$, so $3\mid n-1$.
- No argument is known that intersects a Chen-type set (size about $X/\log^2X$) with our population (size $X\exp(-(\tfrac14+o(1))L^2)$, much smaller); this would need distribution estimates for primes inside the sifted population.
- With all shifts but the first two removed, tolerance $(0,0)$ in the progression $n=72m$ is the Sophie Germain prime-pair problem.
- Complete proof of the logarithmic bound: [`LOGARITHMIC-BOUND.md`](LOGARITHMIC-BOUND.md), checks in `certificates/round3/`.

## 3d. Round 4: a first step from the Chen side

Source: `../codex-replies/413-09-chen-with-divided-third-shift.txt`; proof in [`CHEN-DIVIDED-SHIFT.md`](CHEN-DIVIDED-SHIFT.md); scripts in `certificates/round4/`; review in `../verification/review-round4-chen.md`.

- **Theorem (Chen with a divided third shift).** $\gg X/\log^3X$ primes $p\le X$, $p\equiv23,35\pmod{36}$, have $\Omega((p-1)/2)\le2$ and $\Omega((p-2)/3)\le14$. For $n=p+1$: $\omega(n-1)=1$, $\omega(n-2)\le3$, $\omega(n-3)\le15$, i.e. tolerances $(0,1,12)$. Read the caveat at the top of the proof file.
- **Local obstruction.** Asking instead that $p-2$ itself be rough forces $p=6q+1$ with $q$ prime (a prime-pair problem); one of three consecutive integers is divisible by 3.
- **Truncated problem.** Infinitely many $n$ with $\omega(n-1)\le1$ and $\omega(n-2)\le2$ is, as far as we found, open; it contains the Sophie Germain problem as a subfamily.
- **Residues with $n-1$ free of forced small factors** (necessary if $n-1$ is ever to be prime in our population): exact inequalities then start at shift 6 instead of 5 with the existing cost table (e.g. tolerance 12 for $k\le5$, residues $(0,2,0,4)$, cost $<0.525$); exact from shift 5 is impossible under that constraint in this architecture (`residues4.py`). The numbers were re-derived independently.
- **No intersection yet.** The Chen-type set has size about $X/\log^3X$; our populations are far smaller, and standard Bombieri–Vinogradov error terms ($X/\log^AX$) exceed their size. A growing window needs a new idea.

### Numerical note: shifts as a survival process

Reading the shift $k$ as time, the fraction of integers that still satisfy all conditions dies off almost entirely at $k\le4$. Among $n\le10^9$ the first violated shift is 1 for 949,148,775 integers, 2 for 47,151,460, 3 for 1,992,119, 4 for 399,871, 5 for 7,818, 6 for 11,354, and none later (1,288,601 barriers remain); shift 7 first kills at $n=16{,}828{,}638{,}834$. `code/mem.c` compares, for $n\le3\cdot10^8$, the actual conditional survival at each shift with the prediction from the residue class of $n$ mod 30030 alone: the ratios are 0.986, 0.982, 0.989, 0.9994, 0.9993 for shifts 2 to 6. So, empirically, the conditions at different shifts are nearly independent given the residue class. This is a measurement, not a theorem.

Two further measurements with `code/info.c` ($n\le10^9$). (i) Conditional mutual information between $\omega(n-1)$ and $\omega(n-2)$ given the residue of $n$: about 0.00061 bits given $n$ mod 210 and about 0.00034 bits given $n$ mod 2310 (after a small-sample bias correction), against roughly 2 bits of entropy for $\omega(n-1)$ alone; it barely changes between $10^7$ and $10^9$ and drops as more primes are conditioned on. (ii) Gaps between consecutive barriers in $(10^8,10^9]$, normalised by the local mean gap (about 827): variance 0.936 (1 for a Poisson process, about 0.18 for random-matrix spacings), cumulative distribution within 0.02 of the exponential law, correlation of consecutive gaps $-0.006$. So barriers are spaced like a Poisson process apart from a small deficit of very short gaps (all gaps are multiples of 6). Both are measurements only.

`code/first8.c` enumerates every $m\le X$ with $\omega(m)\ge K+1$ and tests whether $n=m+K$ passes shifts $1,\dots,K-1$. For $K=7$, $X=10^{11}$ it reproduces the known 66 integers (first: 16,828,638,834). For $K=8$, $X=10^{12}$ it finds 1,234 integers, the first being $n=55{,}445{,}348{,}538$ with $n-8=2\cdot5\cdot11\cdot13\cdot17\cdot29\cdot31\cdot43\cdot59$ (factorisations of $n-1,\dots,n-8$ checked directly). jartox11's level tables to $10^{11}$ presumably already contain the start of this; no novelty is claimed.

## 3e. Round 5: head and tail on the same integers, conditional on GRH

Source: `../codex-replies/413-10-conditional-chen-head-with-graded-tail.txt`; proof with the reviewers' corrections listed at the top: [`CONDITIONAL-CHEN-HEAD-GRADED-TAIL.md`](CONDITIONAL-CHEN-HEAD-GRADED-TAIL.md); script in `certificates/round5/`; reviews `../verification/review-round5-analytic.md` and `review-round5-sieve.md`.

**Theorem R″ (assuming GRH for Dirichlet L-functions).** For $(C,K_0)=(20,28)$ and for $(21,27)$ there are at least $X\exp(-(\tfrac14+o(1))L^2)$ integers $X/2<n\le X$ with

$$n-1=p\ \text{prime},\qquad\Omega((p-1)/2)\le2,\qquad\omega(n-k)\le k+C\ (3\le k<K_0),\qquad\omega(n-k)\le k\ (K_0\le k<n).$$

In particular $\omega(n-2)\le3$. The tolerance profile is $(0,1,C,\dots,C,0,0,\dots)$.

- Why GRH: the obstruction of round 4 was that Bombieri–Vinogradov saves only powers of $\log X$, less than the density $\exp(-\tfrac14L^2)$ of the population. Under GRH each progression has error $O(\sqrt X\log^{O(1)}X)$, and the same is proved for the switched sequence of products of three primes (twisted prime sums plus Perron). All moduli stay below $X^{0.4997}$.
- Architecture: a growing-dimensional block Brun sieve with tiny total level ($X^{124/11500}$), then a one-dimensional linear sieve on $(p-1)/2$, Chen's weights, and the weighted-subset bounds for violations.
- Not claimed: $\omega(n-2)\le2$ (the parity problem), or any unconditional version. Codex notes that an unconditional distribution estimate with exponential saving exists for primes (Ford–Green–Konyagin–Maynard–Tao, with a possible exceptional prime), but the corresponding estimate for the switched sequence, and the treatment of the exceptional prime, are open.
- GRH itself: on 20 November 2026 L. Alpöge released a Lean formalisation (about 17 million lines) of a proof, found with Claude, of the Riemann hypothesis and of GRH for Dirichlet L-functions. The Lean FRO and the Mathlib Initiative certified the statement and proof of RH; A. Sutherland's verification page covers the Dirichlet GRH statements as well; an independent dashboard lists the status as "announced, machine-checked, not yet refereed" (checked by web search on 31 December 2026: arXiv:2611.38553, arXiv:2612.09198, github.com/nasqret/riemann-rev). Theorem R″ needs exactly Dirichlet GRH and nothing broader. We keep the theorem stated as conditional; neither Codex nor Claude verified the GRH proof.

## 3f. Round 6 (withdrawn) and round 6b: better constants, and an error caught in review

**Conditional on GRH for Dirichlet L-functions**, like round 5.

Round 6 as first delivered moved the Chen cut from 1/3 to 1/4 and claimed tolerance 15–17 with exact inequalities from shift 19–22, exact from 18, and a minimum total tolerance of 200. Two review agents, working separately, found the same error: integers $s=(p-1)/2$ that are a product of three primes all above the cut must be removed with weight 1, and the formula and the code removed them with half of that (coefficient 1/3 instead of 2/3 in $I_3$). The head of the certificate was overstated by about 0.153 and is in fact negative for every schedule with cut 1/4. Those results are **withdrawn**; the files are kept in [`certificates/round6-withdrawn`](certificates/round6-withdrawn/WITHDRAWN.md).

Round 6b corrects the coefficient, states the normalisation rule once (a class with unordered density $\delta$ and subtraction weight $w$ enters with coefficient $2w\delta$), adds a counting self-test, and re-optimises: cut $b=0.303$ with roughness exponent $a=0.094$ or $0.096$ (so that $a+3b>1$ and the four-prime class is empty), level $D\in[0.485,0.487]$.

**Theorem R‴ (round 6b).** For each row, separately, there are at least $X\exp(-(\tfrac14+o(1))(\log\log X)^2)$ integers $X/2<n\le X$ with $n-1=p$ prime, $\Omega((n-2)/2)\le2$, $\omega(n-k)\le k+C$ for $3\le k<K_0$ and $\omega(n-k)\le k$ for all $k\ge K_0$:

| $C$ | $K_0$ | certified margin | charge inflation that exhausts it |
| ---: | ---: | ---: | ---: |
| 16 | 22 | 0.005703 | 6.4% |
| 17 | 21 | 0.028299 | 42.5% |
| 18 | 20 | 0.025959 | 37.6% |
| 19 | 19 | 0.000935 | 1.0% (thin) |
| 20 | 19 | 0.013111 | 16.0% |
| 21 | 19 | 0.021768 | 29.7% |

Round 5 had $(20,28)$ and $(21,27)$ with margins 0.006–0.008. A graded profile of total tolerance 222 on shifts 3–24 is also certified (margin 0.00046, thin). "Minimum 222" and "no pass below cap 16" are statements about the twelve shipped tables only.

**Obstruction (unconditional, method-specific).** Under five explicit hypotheses (separate Bonferroni blocks within a level below 1/2, this Chen subtraction with $1/4\le b<D$, each violation charged separately by a positive subset integral), no certificate can have $K_0\le9$. So for this family $10\le K_0^{\rm opt}\le19$. It says nothing about other methods.

What was checked here: every script re-run (12 JSON tables byte-identical, 7 logs identical); the disputed coefficient recomputed directly; two review agents on the corrected package — one re-derived the weight inequality for all factorisation types, the coefficients, and the head with an independent delay-equation solver (certified heads are below the independent values by about 0.0005); the other brute-forced the forced-prime count for all $k<2500$ and all 1485 residue vectors, recomputed every margin with unrestricted assignment, and spot-checked the charge tables. Reports: [`review-round6-chen-FATAL.md`](../verification/review-round6-chen-FATAL.md), [`review-round6-tables-and-wall.md`](../verification/review-round6-tables-and-wall.md), [`review-round6b-head.md`](../verification/review-round6b-head.md), [`review-round6b-charges-tail-wall.md`](../verification/review-round6b-charges-tail-wall.md). Proof: [`CONDITIONAL-ROUND6B.md`](CONDITIONAL-ROUND6B.md), which builds on [`CONDITIONAL-ROUND5-REVISED.md`](CONDITIONAL-ROUND5-REVISED.md) (round 5 with the three corrections requested by its reviewers).

Caveats: asymptotic only; conditional on GRH; AI-written and AI-reviewed; the rows with margins below 0.001 should not be relied on; that a serious error passed the author's own checks in the first version is a reason for caution about the rest. The second shift is still not exact: this does not touch the parity barrier.

### Exploratory measurements

Five measurements prompted by analogies with other fields (diffraction, large deviations, statistical-query learning, circuit complexity, arithmetic topology) are summarised in [`code/explorations/README.md`](code/explorations/README.md). Short version: the barriers' diffraction pattern is that of a limit-periodic set and is fully accounted for by residue preferences; conditioned on being a barrier, the first four neighbours sit at their caps and the excluded small primes pile up in $n$, $n-3$, $n-4$, $n-5$; neither residue counts nor low-degree functions of the binary digits distinguish a prime from a product of two large primes in $(n-2)/2$. Note that $\omega(n-2)\le2$ means $n-2=2^a q$ with $q$ prime; $a=1$ in about half of the barriers.

## 3g. Round 7: the second shift — what is proved and what would be needed

Write $s=(n-2)/2$. On the round 6b populations $n\equiv0\pmod{12}$, so $n-2=2s$ with $s\equiv5\pmod6$ odd, and "shift 2 exact" means exactly "$s$ prime".

**Proved (conditional on GRH).** For the rows $(18,20)$ and $(20,19)$ of round 6b, at least $0.0017\,\mathcal M$ integers of the population have $s$ prime or $s=ru$ with primes $X^{x}<r<u$, $r<X^{y}$, where $(x,y)=(0.0965,0.498)$ and $(0.0962,0.499)$. Two extra charges are subtracted from the round 6b margin: semiprimes with a factor just above the roughness cut (at half cost, because the Chen weight already gives them weight 1/2) and semiprimes with both factors near $\sqrt X$ (full cost, by a switched upper sieve). Certified remaining margins 0.001742 and 0.001775: thin, and asymptotic only. It is not known that either alternative alone occurs.

**What blocks exactness, made precise.**
- Inside the certificate family H1–H5 of round 6b, shift 2 cannot be charged as an exact shift at all: it would need $1\le r<\rho h$ with $h\le2$ and $\rho<1/2$.
- A universal "no progression information can ever help" theorem is false as stated: exact counts in all classes to moduli $X^\theta$, $\theta>1/2$, determine the sequence. The honest statement is conditional (a Selberg-type pair of weights $u_s(1\pm\lambda(s))$ passes every test that is blind to the Liouville twist), and the needed cancellation on our sparse population is not known.
- In units of $\mathcal M$ the population has mass $2.92$; Hardy–Littlewood predicts primes $0.50$ and composites $2.42$ (of which $2.27$ with least prime factor between $X^{0.100}$ and $X^{0.480}$). An upper bound $2.54$ for that composite mass would give primes with the whole graded tail. The reviewer's assessment, which we adopt: this "hypothesis BI" is true if Hardy–Littlewood holds here, but it is the conclusion in other words (as strong as a positive-proportion Sophie Germain statement on this population); the parity witness gives $2.73>2.54$, so no parity-blind argument, at any level of distribution, can prove it; and no sieve upper bound comes within a factor 2.
- None of the known parity-breaking theorems (Friedlander–Iwaniec, Heath-Brown, Fouvry–Iwaniec, Heath-Brown–Li, Maynard, Bourgain, Xylouris, R. Li) transfers to "$p$ prime and $(p-1)/2^a$ prime", even in a sparse family; see [`round7/sources.md`](round7/sources.md) (citations checked online by a review agent).
- The freedom $n-2=2^aq$ does not help: the accepted populations fix $a=1$, and for unrestricted pairs the shares are $2^{-a}$ (counted: 46,741 / 24,132 / 12,586 / 14,003 for $a=1,2,3,\ge4$ with $2\cdot10^7<p\le4\cdot10^7$), a constant factor and no new variable.

**Conditional full statement.** Under an explicit uniform Hardy–Littlewood hypothesis for growing tuples, $B(X)=X\exp(-(\tfrac14+o(1))(\log\log X)^2)$ ([`round7/full-barriers.md`](round7/full-barriers.md)); the hypothesis is very strong (about $10\log\log X$ simultaneous primes with uniformity), and the upper bound is the unconditional one of section 1.

Files: [`round7/round7.md`](round7/round7.md), [`round7/bilinear.md`](round7/bilinear.md); reviews [`review-round7-refinement.md`](../verification/review-round7-refinement.md), [`review-round7-bilinear-sources.md`](../verification/review-round7-bilinear-sources.md). The reviewers' requested wording fixes (define $R$ as a count of assignments; present BI as a bound on the composite mass rather than as a Type II estimate) have not yet been applied to Codex's text.

## 3h. Round 8: a stronger Chen head

**Conditional on GRH for Dirichlet L-functions.** Rounds 5–7 used the basic Chen weight (in the classical normalisation, the 0.67–0.689 computation). Round 8 replaces it. With $s=(n-2)/2$ squarefree, all prime factors at least $X^{0.072}$, let $i$, $j$ count its prime factors with exponent in $[0.072,0.2)$ and $[0.2,1/3)$. The raw weight is
$$R(s)=1-\tfrac58 i-\tfrac38 j+\tfrac14\binom i2,$$
and on every type with at least three prime factors the positive part of $R$ is removed by a switched upper-bound sieve (27 such types, up to 13 factors). The positive pair term gives back part of what repeated small-prime penalties remove; it needs a lower-bound sieve with two forced primes. Semiprimes end with weight 3/8, 5/8 or 1 according to the size of the smaller factor, primes with weight 1. The head rises from 0.0949 to 0.1323 on the same schedule (+39%). In the classical normalisation the basic weight at level 1/2 gives $4G\in[0.6875,0.6898]$, in agreement with Chen's 0.67 and Halberstam–Richert's 0.689, which is a genuine test of the normalisation.

| $C$ | $K_0$ | certified margin | comment |
| ---: | ---: | ---: | --- |
| 15 | 27 | 0.002387 | thin (fails if the initial sieve term is off by 0.06%) |
| 16 | 21 | 0.015538 | |
| 17 | 20 | 0.033075 | recommended main row |
| 18 | 19 | 0.010737 | moderate |
| graded, total 213 | (shifts 3–22) | 0.003317 | thin |

Round 6b had $(18,20)$ and $(20,19)$; those rows now have margins 0.062 and 0.049. No row passes with $K_0\le18$ in these tables. The tail charges were re-derived for the new head through the envelope $W_+\le\tfrac38\,1_{P^-(s)\ge X^{0.072}}+\tfrac58\,1_{P^-(s)\ge X^{0.2}}$.

**Obstruction.** With finer boxes, exactness from shift 10 or earlier is excluded both for the original family H1–H5 and for the new fixed-weight family, so $11\le K_0^{\rm opt}\le19$ for their union (a reviewer's non-certified recomputation suggests 11 is excluded as well). It does not cover other weights.

**Not used.** Wu's and Cai's numerical double-sieve gains and the Lichtman–Pascadi levels beyond 1/2 could not be justified on this sparse, CRT-restricted population (errors of size $X/\log^AX$ exceed the population) and do not enter any certificate.

Checked here: all scripts re-run (11 tables byte-identical, 10 logs identical); review agent 1 enumerated the 62 factorisation types independently, re-derived $S$, $J$, $K_{\rm pair}$, $V_*$ with its own sieve-function solver (each certified value on the safe side; total slack about 0.001) and brute-forced the pointwise inequality on 3.04 million integers; review agent 2 re-derived the tail envelope and its normalisation, spot-checked 40 table cells, recomputed all margins with unrestricted assignment and confirmed the frontier and the minimality of 213 within the tables. Files: [`round8/proof8.md`](round8/proof8.md), [`round8/transfer8.md`](round8/transfer8.md), [`round8/wall-and-bands.md`](round8/wall-and-bands.md). The round 7 statement about the second shift is not superseded (the new population starts at exponent 0.072, so its surviving semiprime interval is wider).

## 3i. Round 9: a recursive charge for failing shifts

**Conditional on GRH for Dirichlet L-functions.** In rounds 5–8 a failing exact shift (one that needs at least $h$ further prime factors above its cutoff) was charged by one Markov step: choose $r<\rho h$ of the factors and average $(\rho-u)_+$ over $r$-subsets. Round 9 iterates. With $t$ the exponent already marked, choose $r$ and $b<D$ (depending on $h$ and $t$) with $d=b-t-\tfrac rh(1-t)>0$ and put
$$Q_h(t)=\sum_{\text{ordered lists of }r\text{ further factors}}\frac{(b-t-u)_+}{(h)_r\,d}\,Q_{h-r}(t+u),\qquad Q=1\text{ at a terminal node}.$$
Then $Q_h(t)\ge1$ whenever the shift fails, because the remaining factors have total exponent at most $1-t$. The one-step Markov inequality is tight only for equal exponents; the recursion re-averages over the remaining primes with the remaining budget, continuing when the marked primes are small and stopping when they are large. On the reference cell (schedule X, slot 0, reserve 20) every one-stage choice costs at least 0.0137 and the recursive policy at most 0.0073. The sieve multiplier is applied once, at the terminal exponent, with the existing distribution estimates. The Chen head also gains a little from splitting the lowest band (0.1343 against 0.1323).

| $C$ | $K_0$ | certified margin | comment |
| ---: | ---: | ---: | --- |
| 15 | 21 | 0.027413 | |
| 16 | 19 | 0.022449 | recommended main row |
| 16 | 20 | 0.055829 | |
| 17 | 19 | 0.056897 | |
| 21 | 18 | 0.008706 | exactness from 18; moderate margin, passes with the round 8 head as well |
| 46 | 18 | 0.032008 | exactness from 18 with a very large cap |
| 20 | 18 | 0.001697 | thin |
| graded, total 191 | (shifts 3–21) | 0.000151 | very thin; 192 has margin 0.0036 |

No row with $K_0\le17$ passes in these tables (short by 0.043 even with cap 46); that is a statement about the tables, not an impossibility result. Round 8 had $(17,20)$ and $(18,19)$.

**Joint failures.** A Hunter-type correction for two simultaneous failures was proved but its certified saving is below $10^{-28}$ and is not used. Charging by the first failing shift, or by the total excess, gives nothing. The negative association seen in the census of barriers cannot be used: smaller intersections make a union bound worse, not better.

**Obstruction.** With accurate logarithms the wall of round 8 becomes $13\le K_0^{\rm opt}\le19$ for the two earlier certificate families. The recursive charge violates one of the wall's hypotheses (a single fixed-order integral per shift), which is how it reaches 18; no lower wall is known for the recursive family.

Checked here: every script re-run (22 tables byte-identical, 17 logs identical). Review agent 1 re-proved the pointwise inequality, evaluated $Q$ exactly on 2,864 exponent multisets (minimum 1 to $10^{-15}$), recomputed the cost of the same policy by its own dynamic programme and by Monte Carlo (0.00701 against the tabulated 0.00731), swept 1,147 table cells (all on the safe side), and checked that the convexity repair only raises entries. Review agent 2 enumerated the factorisation types of the new head (151, identical to the shipped table), recomputed its components, and confirmed all margins and the frontier with unrestricted assignment. Files: [`round9/proof9.md`](round9/proof9.md), [`round9/bands-and-wall9.md`](round9/bands-and-wall9.md).

Caveats: as before (asymptotic, GRH, AI-written and AI-reviewed, inherited lemmas from rounds 5–8); with the split-band weight the pointwise weight inequality holds only for large $X$ (four exceptional types disappear above about $10^{15}$); the second shift is untouched.

## 3j. Round 10: optimal recursive policy and a wall for the recursive method

**Conditional on GRH for Dirichlet L-functions**; head unchanged from round 9.

The recursive witness of round 9 is valid for any deterministic choice of action at each node (remaining reserve, exponent already marked). Round 10 computes the cost-minimising policy by backward induction over a finite menu (mark 1, 2 or 3 further primes with any grid cutoff, or stop), extends the recursion to reserve 46 (no fallback to the old charge, no convexity repair), and uses grids of 2000, 4000 and 8000 cells. At the reference cell the certified cost goes from 0.007309 to 0.007012 (true cost of the new policy about 0.006920).

| $C$ | $K_0$ | certified margin | comment |
| ---: | ---: | ---: | --- |
| 16 | 19 | 0.028188 | recommended main row |
| 15 | 21 | 0.032514 | |
| 21 | 18 | 0.013581 | exactness from 18 |
| 20 | 18 | 0.007123 | moderate |
| 15 | 20 | 0.000336 | thin; needs the 4000-cell table |
| 14 | 29 | 0.000228 | thin; needs the 8000-cell table |
| graded, total 190 | (shifts 3–21) | 0.001074 | thin; the 191 profile has margin 0.0064 |

In these tables no row passes with $K_0\le17$: with cap 46 the shortfall is 0.0368 at 17 and 0.195 at 16.

**Wall for the recursive family (unconditional, method-specific).** For certificates whose charges are recursive witnesses with nonnegative kernels depending only on the marked exponents (any order, any depth; this contains everything round 10 optimises over), with the pair-weight heads and a block budget below level 1/2, exactness from shift 10 or earlier is impossible. The proof tests an arbitrary witness against independent logarithmically distributed exponents and bounds all depths at once. So $11\le K_0^{\rm opt}\le18$ for this family. Reviewer's scope note, not yet in Codex's text: the wall assumes the witness is at least 1 on every sub-tuple of marks with total at most 1; witnesses exploiting "exponents sum to exactly 1", joint or signed charges are outside.

Checked here: all scripts re-run (11 base, 5 fine and 2 extra tables byte-identical; 8 logs identical). Review agent 1 proved the validity of each action from scratch, evaluated the stored policies exactly on 8,200 exponent multisets (no violation), re-implemented the integer enclosure independently (all 18 tables reproduced exactly; integers only, normalisation applied once) and estimated the true cost by Monte Carlo in all 4,278 table cells (certified value never below; ratio 1.002–1.066 on the cells sampled at high precision). Review agent 2 checked the wall proof step by step, reproduced its numbers, compared 4,902 certified cells with the wall (smallest ratio 1.33), searched 400 finite toy problems by linear programming for a counterexample (none; the bound is attained), and recomputed the frontier with unrestricted assignment. One packaging defect: `regress10.py --rebuild` needs `r6_X.json` and `r6_V.json`, which Codex's archive omits (they are in `certificates/round9`).

## 4. What is open

- **Tolerance 3 (uniform).** Open in general; excluded for one family of schedules by Theorem D (section 3b). An earlier "impossible within this family" argument was **withdrawn** by Codex (wrong formula in a Jensen step). What survives is narrower: with the roughness cutoff fixed at $X^{1/36}$, the first two shifts alone cost more than 1.00489 (`certificates/cert_first_two_shifts.py`), so the present parameters cannot reach tolerance 3; other allocations of the roughness exponents are not excluded. Note that `cert_tolerance4.py` still contains three final assertions about the withdrawn obstruction; they are true as arithmetic but the argument they served is withdrawn.
- **Multiplying survival probabilities** instead of adding failure probabilities (the union bound). Heuristically the gain is large (for uniform tolerance 3 the first 22 failure bounds sum to 1.79 but the product of survivals is about 0.095). Not proved: near-independence of two shifts is proved only in the independent-residue model, and the transfer to actual integers is open.
- **Tolerance 0**, i.e. Erdős's question. Untouched. Already the first two shifts together require $n-1$ to be a prime power and $\omega(n-2)\le2$ simultaneously, which is beyond what sieve methods are known to give (the parity problem).

## 5. Numerical data

Computed with `code/b.c` (barriers; `b2.c` is the same with per-decade diagnostics), `code/r.c`, `r2.c`, `r3.c` ($c=1,2,3$), `code/b3.c` (exceptional residues) and `code/corr.c` (dependence between shifts); `code/opt.py` is the parameter search used for the early $c=6$ version. Usage: `./PROGRAM N`, e.g. `./b 1000000000`; the programs also write `barriers.txt` and `near.txt` in the current folder. All are segmented sieves for $\omega$; they test shifts $k\le12$ only, which is complete for $n\le10^9$ because $\omega(m)\le9$ for $m<6{,}469{,}693{,}230$.

Barriers ($3\le n\le X$; these reproduce known counts, which in the literature include $n=1,2$ and are therefore larger by 2):

| $X$ | $10^5$ | $10^6$ | $10^7$ | $10^8$ | $10^9$ |
| --- | --- | --- | --- | --- | --- |
| $B(X)$ | 1,187 | 5,942 | 32,873 | 200,209 | 1,288,601 |

- Largest gap between consecutive barriers up to $10^9$: 11,274, after $n=795{,}867{,}960$.
- Residues mod 30 up to $10^9$: $0$: 628,337; $18$: 220,424; $24$: 439,755; all other classes together: 85 barriers.
- The first integer whose first violated shift is $k=7$ is $16{,}828{,}638{,}834$, with $n-7=7\cdot11\cdot13\cdot17\cdot19\cdot23\cdot31\cdot73$ (found by Codex, factorisation checked by Claude). Such integers up to $10^{11}$ were already counted (66 of them) by jartox11.

Relaxed barriers ($3\le n\le X$):

| $X$ | $10^6$ | $10^7$ | $10^8$ | $10^9$ |
| --- | --- | --- | --- | --- |
| $B_1(X)$ | 212,187 | 1,525,230 | 11,328,001 | 86,349,983 |
| $B_2(X)$ | | | | 464,091,126 |
| $B_3(X)$ | | | | 831,782,542 |

Largest gap between consecutive 1-relaxed barriers up to $10^9$: 174, after $n=884{,}065{,}650$.

These counts agree between Claude's code (this folder) and Codex's independent code (`codex-replies/413-01-verification-to-1e9-and-prediction-greek.txt`, `413-04-relaxed-barriers-c6-and-414-verification.txt`).

A heuristic for $B(X)$ built from Bateman–Horn for the pairs ($n-1$ prime, $n-2=2^a q$) with a correction for dependence between shifts is in `codex-replies/413-02-dependence-correction-and-upper-bound.txt`; it is a model, not a proof.

## 6. References (as located by Claude and Codex)

- P. Erdős, 1979 paper in which the problem appears (see the problem page).
- jartox11, *Erdős Problem #413 — barriers of ω and Ω: an upper bound with every power of log, and an exact census to $10^{11}$*, 23 December 2026, <https://github.com/jartox11/erdos-mining> (`problems/413/WRITEUP.md`). Contains $B(x)\ll_Ax/(\log x)^A$, the heuristic prediction with constant $\tfrac14$ (stated as "not proved, not used"), level tables to $10^{11}$, and credits for the earlier counts (Lu; Mian–Siddique; backlands420).
- Lau, arXiv:2604.15042, Theorem 1.3.
- I. Mian, S. Siddique, *Kernel-Checked Reductions and Certified Ω-Barriers for Erdős Problem 413* ("Signifer"): $B_\omega(x)\ll x/\log^2x$ and the translation remark.
- A. Uyar, Lean formalisation related to #413 (block Brun sieve).
- K. Ford, *Sieve Methods* lecture notes (2023), Theorems 1.5 and 1.7.
- T. Tao, J. Teräväinen, arXiv:2512.01739, simultaneous $O(k)$ bounds (a different, weaker condition).
- B. Hughes, growing-window bound for #647 (June 2026); P. D. T. A. Elliott's probabilistic sieve as restated by O. Gorodetsky, arXiv:2608.14190: see the prior-art note in `UPPER-BOUND.md`.
- Further December 2026 manuscripts with related growing-window estimates are discussed in `codex-replies/413-03-priority-and-proof-audit.txt`.
