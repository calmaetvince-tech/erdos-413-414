# Source checks and exact scope of the adaptations

**VERIFIED (source inspection).** I read the relevant original statements and portions of their proofs online. I did not referee the articles. A positive numerical defect from another sequence is never treated as a proved input. The comparisons below all use schedule X. The table numbers are downward integers in units $10^{-12}$, each for that particular discretization. They are alternative head bounds rather than sums of improvements.

|Step|$G$ down|Scope|
|---|---:|---|
|Round 6b, features off|94946706223|exact old certificate|
|Independent integration of same weight|95197926566|different meshes|
|Single-prime weight scan|95227643836|best tested cut .300, both weights 1/2|
|Wu 2004 Lemma 4.2|95227643836|retain prior bound, no positive defect proved|
|Wu 2007-inspired comparison|109274995734|fresh residual switches|
|Cai-inspired comparison|109692300527|fresh residual switches|
|Two bands with small-pair recovery|132250880654|used in the frontier|

## 1. PROVED · Linear-mark tests

I use “Richert-type” only to describe additive penalties per prime. No external weighted-sieve theorem is being invoked. For $a=.096$ take bins $[a,.2),[.2,b),[b,1]$ with $b=.296,.300,.303,.306$. For counts $i,j,l$ the raw value is $1-u i-v j$, where $16u,16v\in\{6,7,8,9,10\}$. This is at most 1 for one or two factors. Subtract its positive part for every type of three or more. At least three marks imply a nonpositive value. With at most two marks a product with six or more factors is impossible since $4b>1$. Thus weights8.py tests the whole family with the general density formula of proof8.md. The switched coefficient is twice the positive part times each unordered density. The best grid point uses the old constant weights, with a different cut. This is a finite optimization, not a proof about all measurable weights. The broader floating-point LP explored in pilot8.py and search8.py is **HEURISTIC** only. The later exact evaluations are independent of its arithmetic.

## 2. Wu's upper inequality

**VERIFIED.** [J. Wu, Acta Arith. 114 (2004), §4 Lemma 4.2 and §9 Lemma 9.2](https://arxiv.org/pdf/0705.1652). Theorem 1 is an upper bound for Goldbach and Theorem 2 is the .836 lower result. Lemma 4.2 has $1\le s\le\kappa_3<\kappa_2<\kappa_1\le s'\le10$ and $\sigma\in U_k(N)$. It bounds $5\Phi$ **above** by the weighted sum of $\Gamma_1-\Gamma_2-\Gamma_3-\Gamma_4+\Gamma_5+\cdots+\Gamma_{21}$ with a remainder. The lower-bound weighted construction there is Lemma 9.2. The two roles cannot be interchanged.

**PROVED (pointwise specialization of the 21 terms).** For squarefree remaining inputs already free of primes below the initial cutoff, form a sorted string $z$ of the factors in the four successive bins A, B, C, D with boundaries $\underline d^{1/s'},\underline d^{1/\kappa_1},\underline d^{1/\kappa_2},\underline d^{1/\kappa_3},\underline d^{1/s}$, where $\underline d=Q/d$. Ignore primes outside the sieving set. Denote the counts by $a,b,c,d'$ in this paragraph only. Let $[w]$ for a word of length $j$ count selections with the first $j-1$ factors fixed to the first $j-1$ positions of $z$ and the last chosen from any later position, matching the letters of $w$. The signed first six terms are
$$4+1_{a=0},\quad-|z|,\quad-a-b,\quad-a-b-c,\quad \binom{a+b}{2},\quad ac.$$
The positive remaining terms, in order, are the bracket sums on each row below, with one row per term.

    AA
    AB
    BBB BBC BCC CCC
    BBC BBD
    BCC
    AAD
    ABC ABD
    ACC ACD ADD
    BCD
    CCCC
    CCCD
    CCDD
    BDDD
    CDDDD
    DDDDDD

Their sum with the first six terms is at least $5\,1_{|z|=0}$. Indeed the first six count unconstrained marks. A residual sieve to the penultimate selected prime forces exactly the prefix convention above. Below the initial cutoff all terms vanish if a smaller sieving factor is present. For the inequality itself weights8.py checks every count vector in $\{0,\ldots,6\}^4$ and the forward difference in any direction at its cap. If any count exceeds 6, truncating to 6 preserves the first five letters, so the prefix terms are affine in all the excess counts. The only nonlinear terms are $\binom{a+b}{2}$ and $ac$ with nondecreasing forward differences. Thus the finite test proves the inequality for all nonnegative counts. It applies to squarefree cofactor strings, not blindly to a multiset containing primes of an already forced divisor. No term in this test is used as an extra switched charge.

**OPEN.** To earn a double-sieve gain one must evaluate these signed averages with both lower and upper defects for the actual family, rather than only verify the combinatorial inequality. [Wu 2007, §3 (3.1)–(3.8)](https://arxiv.org/pdf/0709.3764) defines the defects over specific convolutions of short prime intervals, with nested inequalities $V_1\cdots V_{i-1}V_i^2\le Q$, specific lower endpoints and with the base set $N-p$. In particular our single forced primes with exponents above $D/2$ fail the first inequality for the available level. The assignment sums, signed block coefficients, reversed affine form and changed local mass are also outside that definition. A bound for the whole positive Goldbach average does not distribute its saving to every thin subpopulation. I have not proved replacements for the defect recurrences, their initial numerical inequalities and all auxiliary switched sums uniformly after expansion. I use zero additional defect. This does not prove that the method cannot transfer.

## 3. Lower inequalities and modifications

**VERIFIED.** [Wu 2007, §2 Lemmas 2.1 and 2.2](https://arxiv.org/pdf/0709.3764) gives the lower combination with coefficients $3,1,-1,-1,1,1,-2,-1,-1,-1,-1$ on $\Upsilon_1,\ldots,\Upsilon_{11}$, divided by 4, with the printed remainder. The constraints are $\kappa_2>\kappa_1>1/18$, $3\kappa_1+\kappa_2<1/2$, $3\kappa_1-\kappa_2<1/6$. Our comparison uses $.075,.120$, which satisfy them and give $1/2-3\kappa_1=.275$. [Y. Cai 2008, Lemma 6, pp. 1344–45](https://www.sciencedirect.com/science/article/pii/S0022314X07001217) was inspected in the publisher's extracted text. It uses two initial sifting limits, positive pair terms and split negative single sums including a portion sifted at the higher limit. The comparison below changes the cuts and replaces the final compensation terms. I do not attribute its constants to Cai or Wu.

**PROVED.** Here are the exact substitutes implemented, including the pointwise proof. For the Wu comparison let $i,j,k,l$ count successive bins with endpoints $.075,.120,.275,1/3,1$. Use the following numerator in eighths
$$6+2\,1_{i=0}-4(i+j)-2k+i(i-1)+2ij.$$
This retains the first six terms of the Wu combination. The first two bounds are on the populations sifted at .075 and .120, respectively. All single and pair marks use roughness .075. The pair with two tiny primes is unordered. For the Cai comparison take endpoints $.075,.120,.272,.277,1/3,1$, counts $i,j,k,l,m$, and numerator
$$6+2\,1_{i=0}-4(i+j)-2(k+l)-2k\,1_{i=0}+i(i-1)+2ij.$$
The extra negative mark in the .272–.277 band uses roughness .120. The pair recovery uses only positive lower integrals with $t+u<D-2a$. For both numerators, a direct expansion over unordered pairs gives $2\binom i2+2ij$. Alternatively mark one tiny prime at a time and give it $i-1+2j$ partners with multiplicity. On one or two factors the numerators are at most 8, since a two-factor product has a large factor eventually. For every other type subtract exactly the positive numerator divided by eight. This last step replaces the paper-specific subtractions, and is justified by the switched lemma of proof8.md. The exhaustive integer tables are types-wu.csv and types-cai.csv. Each entry follows the same two independent ordering derivations as in §2 there. These are comparison heads only. No tail theorem here uses the .075 cutoff.

## 4. Beyond the half level

**VERIFIED (source statements).** [Runbo Li, arXiv:2405.05727v4 (2025), introduction and Theorems 1.1 and 1.3](https://arxiv.org/pdf/2405.05727) reports 1.9728 for Goldbach and 1.2759 with the twin normalization. It describes 1.733 for Goldbach in the previous version. I did not verify these long computations. [J. D. Lichtman, arXiv:2309.08522, §1](https://arxiv.org/pdf/2309.08522) and [A. Pascadi, arXiv:2505.00653, Definition 1.1 and Theorem 1.3](https://arxiv.org/pdf/2505.00653) concern structured weights. In particular Pascadi gives level $5/8-\epsilon$ for triply well-factorable weights, and $3/5-\epsilon$ for his specified upper linear-sieve weights. For nonzero fixed $a$, the bound on the signed sum of prime discrepancies for residue $a$ is $O_{\epsilon,A,a}(X/\log^A X)$ for each fixed $A$. Triply well-factorable means that for every three-way decomposition of the level, the coefficients admit the corresponding convolution of three 1-bounded sequences. Pascadi describes the earlier Lichtman triply well-factorable exponent as $66/107-\epsilon$.

**PROVED (input comparison).** On an unswitched expansion the prime residue is 1 on forced head divisors, $k-1$ on a forced tail divisor at shift $k$, and prescribed separately modulo the CRT and assignment factors. It generally varies with the labeled modulus. The joint coefficient need not be a single linear sieve sequence. Moreover $X/\log^A X$ divided by $\mathcal M$ tends to infinity for every fixed $A$. GRH summed absolutely gives only $X^{1/2+\vartheta+o(1)}$ for aggregate level $\vartheta$. Neither estimate as written pays the new error bill.

**OPEN.** A sufficient replacement would control the sums of signed discrepancies over all labeled expansions used in the proof, with CRT-dependent reduced residues and divisors up to $X^{D+\beta+o(1)}$, by $o(\mathcal M)$ in total, including the analogous ordered product discrepancies for every switched type used above the old level. It would also suffice to control separate groups by summable allowances, e.g. a power saving after summing all labels. One must check both linear sieve signs and the forced tail-divisor versions. I found no such bound, unconditionally or as a consequence of Dirichlet GRH. There is no claim of logical nonimplication.
