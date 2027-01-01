# Round 14: $\varepsilon = 1/3$ in Erdős #413 (second question), conditional on GRH — written proof

**Post-review note (1 January 2027).** After this file was written, two independent AI referees checked it
(`verification/review-round14-proof-analytic.md`: sections 1–3, 6, 7; `verification/review-round14-proof-charges.md`: sections 4–5 and the scripts).
Both reran `cert_eps_grh.py` (output identical: 0.889541 / 0.025699 / TOTAL 0.9152392…) and found no mathematical error.
The hand checks h1–h6 and the sums of Props. 5.1–5.2 are now asserted in exact arithmetic by `certificates/check_extra_round14.py` (79/79 pass).
Caveat 2 below and items of the "Honest list" saying that no script was run are therefore superseded. Small corrections from the reports:
Lemma 4.1 reads "at least h primes; pick any h" and assumes rho <= 2; `tail2(3)` is exactly 105/10^12 (rounding-up of 105 terms; un-rounded 3.8e-17);
the Le Cam term in Prop. 4.3 is O(40^2 Y^(-1/36000)); in (3.6) use R_* >= 200 L^2 and e·10L^2/R_* <= e/20; in Prop. 3.2(c) a term -L is absorbed in the error;
the README path is `erdos-413/round14/README.md`. **Status: written by AI, refereed by AI, not read by a mathematician.**

**Read this first (status and caveats).**

1. **No mathematical gap or error was found in the claim.** Every analytic step of the transplant is written out below and goes through.
2. **I could not execute any script in this session** (the shell tool was refused by the environment before the first run). So every number labelled VERIFIED (script) is quoted from `round14/README.md` and from the referee's independent rerun recorded in `verification/review-round14-eps-third-grh.md` (finding 7: "output identical"), not from a run of mine. I read both scripts line by line and checked that each script quantity is the bound the proof needs (§4.4, §5). The small supplementary inequalities that the scripts do not assert were checked by hand arithmetic and are listed in §7.
3. Three points where the sources were imprecise, all repaired here, none changing a number:
   - the near range is shifts $2\le k\le H$ with block multiplicities capped at $H-1$ (the README does not say);
   - the tail for shifts $\ge 129$ uses $r=\lfloor h/4\rfloor$ (referee finding 4); my bound for it is $<10^{-10}$;
   - in the far range the "$2.8k$ further primes" holds only after splitting $H<k<w$ and $w\le k\le L^2$ (the referee's one-line version is false for $k$ just above $H$ if read without the split); §6 does the split.
4. The line `best=F(1)` in `tail2` presupposes that a relative charge $\le 1$ (before the division by $0.77$) is always available; §5.1 justifies it and shows it is never the active value.

---

## 0. Statement, conventions, and what is proved / verified / imported

**Theorem (conditional on GRH for all Dirichlet $L$-functions).** Let $L=\log\log X$. For $X\to\infty$ there are at least
$$X\exp\!\big(-(\tfrac14+o(1))L^2\big)$$
integers $X/2<n\le X$ such that $n-1$ is prime and $\omega(n-k)\le 3k$ for every $2\le k<n$.

**Corollary.** For such $n$ and every $1\le m<n$: $m+\omega(m)/3\le n$. (Put $k=n-m$; for $k=1$, $\omega(n-1)=1\le 3$.)

**Conventions.** $\ell$ always denotes a prime; $p$ is the prime $n-1$. $\omega$ counts distinct prime factors. Logarithms are natural. $o(1)$ means a quantity tending to $0$ as $X\to\infty$, **uniformly** in all other parameters in play (assignment, shift, forced divisor), unless said otherwise. "For large $X$" means $X\ge X_0$ with an unspecified absolute $X_0$ (at least $L>101$ is needed, so the result is purely asymptotic). $Y=X^{1/2}$; the **$Y$-exponent** of a prime is $u_\ell=\log\ell/\log Y$.

**Labels.**
- **PROVED (GRH)**: proved in this file, using GRH only through Lemma 2.1.
- **VERIFIED (script)**: an exact-integer inequality evaluated by `erdos-413/certificates/cert_graded.py` (imported by) `cert_eps_grh.py`; see caveat 2 above.
- **IMPORTED**: taken from a source without re-derivation.

**What is PROVED here (GRH):** Lemma 2.2 (transfer), Prop. 3.1 (population lower bound, replaces C2 of 413-05), Prop. 3.2 (size of $M$, replaces §3.2 of 413-06), Lemma 4.1 (pointwise inequality, replaces Lemma 1 of 413-05 with constant 2), Prop. 4.2 (Selberg bound with forced divisor, replaces C3), Prop. 4.3 (lower bound for the Selberg probability at finite $X$, replaces C4), Prop. 4.4 (charge formula and its bound by the table), Prop. 5.1–5.2 (tails), Prop. 6.1–6.2 (far range), and the Theorem (§7). None of C2, C3, C4, C6, C7, Lemma 1 of 413-05 or §3–4 of 413-06 is used as a black box: each was restated for primes (density $1/(\ell-1)$ on unit classes, unit $Y$, GRH remainder) and reproved, because each of these three things changes the statement.

**What is VERIFIED (script)** (file, line, variable):
| Quantity | Where | Used in |
|---|---|---|
| $\sum_b R_b q^{-b}<35.513$ | `cert_graded.py` l.45–49, `budget` | (2.3), modulus of block sieve |
| block loss $<0.0244$ | `cert_graded.py` l.51–59, `loss` | Prop. 3.1 |
| small-jump mean $<0.05859$, variance $<2.38\cdot10^{-5}$, Cantelli ratio $<1/200$ | `cert_graded.py` l.63–75, `moment`, `mean`, `var` | Prop. 4.3 |
| lower CDF table `CDF[0..18000]`; `CDF[7934]`$>0.8245\,S$ | `cert_graded.py` l.81–130 (`poisson(False)`), assertion after it | Prop. 4.3, §5 |
| table `Q2[(b,h)]`, $0\le b\le 11$, $2\le h\le 64$ | `cert_eps_grh.py` l.17–37 | Prop. 4.4 |
| $\sum_{k=2}^{23}$ `charge2(3,k)`$/U=0.889541$ (first four: 0.7174, 0.1580, 0.0133, 0.0008) | `cert_eps_grh.py` l.40–42, 54, 57 | §7 |
| `tail2(3)`$/U=0.000000$ (to 6 decimals) | `cert_eps_grh.py` l.43–51 | Prop. 5.1 (I also give a hand bound $<5\cdot10^{-5}$) |
| `fixed`$=0.025699$, `TOTAL`$=0.915239<1$ | `cert_eps_grh.py` l.56–58 | §7 |

**What is IMPORTED (standard theorems, unchanged):**
- (I1) GRH $\Rightarrow$ primes in progressions with error $O(x^{1/2}\log x)$, uniformly for $q\le x$: Montgomery–Vaughan, *Multiplicative Number Theory I*, Cor. 13.8; a self-contained derivation with error $O(X^{1/2}\log^{O(1)}X)$ is §1 of `erdos-413/CONDITIONAL-ROUND5-REVISED.md` (prime case only; nothing about the product sequence $s$ or the Chen head is used here).
- (I2) Mertens: $\sum_{\ell\le x}1/\ell=\log\log x+B+O(1/\log x)$; Chebyshev $\theta(x)\le 2x$; PNT in the form $\mathrm{li}(X)\sim X/\log X$; Stirling $\log a!=a\log a-a+O(\log(a+2))$.
- (I3) Le Cam's inequality (total variation between a sum of independent Bernoulli$(p_i)$ and Poisson$(\sum p_i)$ is $\le\sum p_i^2$), $d_{TV}(\mathrm{Po}(a),\mathrm{Po}(b))\le|a-b|$, Cantelli's inequality, and the Panjer recurrence for a compound Poisson law on the integers.

From 413-05/413-06 I import **no lemma**, only the parameter choices ($q,g,m_b,R_b$, the number 36) and the idea of each step.

---

## 1. Parameters and the population

$X$ large, $L=\log\log X$, $Y=X^{1/2}$,
$$H=\lceil 10L\rceil,\qquad w=L^{3/2},\qquad W=\prod_{\ell\le w}\ell,\qquad z=X^{1/L^5}=Y^{2/L^5}.$$
For large $X$: $H<w$ and $L^2<w^2$. $W$ is squarefree and $\log W=\theta(w)\le 2w$, so $W=X^{o(1)}$.

**Blocks (in $Y$-units).** $q=39/25$, $g=1149/1000$,
$$y_b=Y^{1/(36q^b)},\quad m_b=\min\big(H-1,\lfloor 5g^b\rfloor\big),\quad R_b=2\Big\lceil\frac{911\,m_b}{1000}\Big\rceil\qquad(b\ge0).$$
Block $b$ is the set $\mathcal P_b$ of primes in $(\max(z,y_{b+1}),\,y_b]$; $\mathcal P=\bigcup_b\mathcal P_b$ is the set of primes in $(z,y_0]$, $y_0=Y^{1/36}=X^{1/72}$. Only $B=O(\log L)$ blocks are non-empty. For $\ell\in\mathcal P_b$ put $m(\ell)=m_b$. The uncapped value $\lfloor 5g^b\rfloor$ is `M(b)` in the script.

*Coverage.* $b(k):=\min\{b:\lfloor5g^b\rfloor\ge k-1\}$ (this is `C.block(k-1)`). If $b(k)\ge1$ then $\lfloor5g^{b(k)-1}\rfloor<k-1$, so $g^{b(k)}<gk/5$. Write $q=g^{\kappa}$ with $\kappa=\log q/\log g<3.21$ (§7, h4). Then $q^{b(k)}=(g^{b(k)})^{\kappa}<(gk/5)^{3.21}\le(gH/5)^{3.21}=O(L^{3.21})$ for $k\le H$. Hence $36q^{b(k)}<L^5/2$ for large $X$, which is the statement $y_{b(k)}=Y^{1/(36q^{b(k)})}>Y^{2/L^5}=z$, for every $2\le k\le H$. Put $E_k=1/(36q^{b(k)})$, so $y_{b(k)}=Y^{E_k}$. For $k\le H$ the cap does not change $b(k)$ (because $k-1\le H-1$).

**Reserves and assigned numbers.** For $2\le k\le H$:
$$h_k=\min\big(3k+1-\omega(k),\ 101+\lfloor\sqrt{k-2}\rfloor\big),\qquad a_k=\min\big(\lfloor L\rfloor,\ \max(0,\,k+1-\omega(k)-h_k)\big).$$
$h_k$ is `reserve(3,k)` (l.38–39). $a_k$ is the assigned number of Theorem G of 413-06 with tolerance $0$ (there $d_k-h_k$ with $d_k=k+1-\omega(k)$), clipped at $0$ because our $h_k$ is larger than $d_k$ for small $k$. Two facts are used:
$$\text{(1.1)}\quad a_k+h_k\le 3k+1-\omega(k);\qquad\text{(1.2)}\quad a_k=\min(k,L)+O(\sqrt L)\ \text{uniformly for }2\le k\le H.$$
(1.1): $a_k+h_k\le\max(h_k,k+1-\omega(k))\le 3k+1-\omega(k)$. (1.2): $k-\log_2k-101-\sqrt k\le k+1-\omega(k)-h_k\le k$ and $k\le H=O(L)$.

**Sequence.** $\mathcal A=\{p\text{ prime}: X/2<p+1\le X,\ p\equiv-1\ (\mathrm{mod}\ W)\}$, $n=p+1$. So $W\mid n$ and, for every $k\ge1$ and every prime $\ell\le w$: $\ell\mid n-k\iff\ell\mid k$. Hence
$$\text{(1.3)}\qquad \#\{\ell\le w:\ell\mid n-k\}=\omega_{\le w}(k)\le\omega(k)\quad(k\ge1),\ \text{with equality for }k\le H<w.$$

**Assignments.** An assignment is $\mathfrak a=(A_2,\dots,A_H)$, pairwise disjoint sets of primes in $(w,z]$ with $|A_k|=a_k$. $N=\sum_ka_k\le (H-1)L\le 10L^2$. The population $\Pi_{\mathfrak a}$ is the set of $p\in\mathcal A$ with
- (P1) $p\equiv k-1\pmod\ell$ for every $\ell\in A_k$, $2\le k\le H$ (i.e. $\ell\mid n-k$);
- (P2) $p\not\equiv j\pmod \ell$ for $1\le j\le H-1$, for every prime $\ell\in(w,z]$ not in $\bigcup_kA_k$ (i.e. $\ell\nmid n-k$ for $2\le k\le H$);
- (P3) $p\not\equiv j\pmod\ell$ for $1\le j\le m_b$, for every $\ell\in\mathcal P_b$, every $b$ (i.e. $\ell\nmid n-k$ for $2\le k\le m_b+1$).

Shift $1$ ($=p$) is not sieved. All classes named are **non-zero and pairwise distinct** modulo $\ell$, because $1\le j\le H-1<w<\ell$. So (P2) forbids $H-1$ of the $\ell-1$ unit classes and (P3) forbids $m_b$ of them.

**Lemma 1.1 (structure; PROVED, elementary).** Let $p\in\Pi_{\mathfrak a}$, $2\le k\le H$. Then (i) the primes in $(w,z]$ dividing $n-k$ are exactly those of $A_k$; (ii) every prime $>z$ dividing $n-k$ is $>Y^{E_k}$; (iii) $\omega(n-k)=\omega(k)+a_k+\#\{\ell>Y^{E_k}:\ell\mid n-k\}$; (iv) the sets $\Pi_{\mathfrak a}$ for different $\mathfrak a$ are disjoint.

*Proof.* (i) An unassigned $\ell\in(w,z]$ does not divide $n-k$ by (P2). If $\ell\in A_j$, $j\ne k$, divided $n-k$ then $\ell\mid k-j$ with $0<|k-j|<H<\ell$, impossible. (ii) Shift $k$ is forbidden in block $b$ iff $m_b\ge k-1$ iff $b\ge b(k)$ ($m_b$ is non-decreasing); the blocks $b\ge b(k)$ cover $(z,y_{b(k)}]$. (iii) from (1.3), (i), (ii). (iv) by (i), $A_k$ is determined by $n$. $\square$

$\Pi=\bigsqcup_{\mathfrak a}\Pi_{\mathfrak a}$. The number of assignments is at most $\pi(z)^N\le z^{10L^2}=X^{10/L^3}=X^{o(1)}$.

**Model and main term.** The *unit model* is the probability space in which the residues $(p\bmod\ell)_{\ell>w}$ are independent and uniform on the $\ell-1$ non-zero classes; $\mathbb E$ is its expectation. Put $P=\mathrm{li}(X-1)-\mathrm{li}(X/2-1)\sim X/(2\log X)$, $P_0=P/\varphi(W)$,
$$\mu(\mathfrak a)=\prod_{\ell\in\cup A_k}\frac1{\ell-1}\ \prod_{\substack{w<\ell\le z\\\ell\notin\cup A_k}}\Big(1-\frac{H-1}{\ell-1}\Big)\ \prod_{\ell\in\mathcal P}\Big(1-\frac{m(\ell)}{\ell-1}\Big)=\mathbb E\,1_{\Pi_{\mathfrak a}},\qquad \boxed{M=P_0\sum_{\mathfrak a}\mu(\mathfrak a)}.$$

---

## 2. The GRH input and the remainder bookkeeping

**Lemma 2.1 (IMPORTED, I1; GRH).** Uniformly for $2\le x\le X$, $1\le Q\le x$, $(a,Q)=1$: $\pi(x;Q,a)=\mathrm{li}(x)/\varphi(Q)+O(X^{1/2}\log^{C_0}X)$, $C_0$ absolute.

(Bombieri–Vinogradov cannot replace this: the moduli below are multiples of $W=\exp((1+o(1))L^{3/2})$, which exceeds every fixed power of $\log X$, and we need each individual modulus.)

**Definition.** A *congruence polynomial* is a finite sum $f(p)=\sum_jc_j\,1[p\equiv r_j\ (\mathrm{mod}\ D_j)]$ with $D_j$ squarefree, all prime factors $>w$. Its *mass* is $\|f\|=\sum_j|c_j|$ and its *level* is $\max_jD_j$. $\mathbb Ef=\sum_jc_j\,1[(r_j,D_j)=1]/\varphi(D_j)$.

**Lemma 2.2 (transfer; PROVED, GRH).** If the level of $f$ is at most $X^{0.4996}/W$, then
$$\sum_{p\in\mathcal A}f(p)=P_0\,\mathbb Ef+O\big(\|f\|\,X^{1/2}\log^{C_0}X\big).$$

*Proof.* For one term, $p\equiv-1\ (W)$ and $p\equiv r_j\ (D_j)$ is one class modulo $Q=WD_j\le X^{0.4996}$ (CRT, $(W,D_j)=1$). If $(r_j,D_j)=1$ the class is reduced ($-1$ is a unit mod $W$), and two applications of Lemma 2.1 (at $x=X-1$ and $x=X/2-1$, both $\ge Q$) give $P/\varphi(W D_j)+O(X^{1/2}\log^{C_0}X)$. If $(r_j,D_j)>1$, a prime in the class would divide $Q<X/2-1<p$, so the count is $0=\mathbb E$ of the term. Sum with the weights $c_j$. $\square$

**Remainder table.** In each use below the pointwise sieve inequality is a congruence polynomial; the table gives the bound for level and mass (proofs at the places indicated) and the resulting remainder after summing over everything that is summed.

| Use | level $\le$ | mass $\le$ | summed remainder | proof |
|---|---|---|---|---|
| block lower bound (Prop. 3.1), per $\mathfrak a$ | $X^{o(1)}Y^{0.9865}=X^{0.49325+o(1)}$ | $X^{0.49325+o(1)}$ | $X^{0.99325+o(1)}$ | §3 |
| Selberg, forced $d=Y^t$ at a near shift (Prop. 4.2) | $X^{o(1)}Y^{t}\cdot Y^{0.998-t}=X^{0.499+o(1)}$ | $X^{o(1)}Y^{0.998-t}$ | $X^{1/2+o(1)}\sum_{d\le Y}Y^{0.998}/d=X^{0.999+o(1)}$ | §4.2, §4.4 |
| Selberg in the far range $H<k\le L^2$ (Prop. 6.1) | same | same | $X^{0.999+o(1)}$ | §6 |
| $k>L^2$ | — (no sieve, all integers) | — | — | §6 |

The main term is $M=X\exp(-(1/4+o(1))L^2)=X^{1-o(1)}$ (Prop. 3.2), since $L^2=o(\log X)$. Hence each remainder is $o(M)$; explicitly $X^{0.999+o(1)}/M\le X^{-0.001+o(1)}$. The factors $X^{o(1)}$ absorbed are: $W\le e^{2w}$; the assigned primes $\le z^{N}\le X^{10/L^3}$; the number of assignments $\le X^{10/L^3}$; at most $R_*=2\lceil100L^2\rceil$ primes $\le z$ from the Bonferroni polynomial of $(w,z]$, $z^{R_*}\le X^{202/L^3}$; class multiplicities $\le H^{\,\#\text{primes}}$ with at most $L^5+O(L^2)$ primes $>z$ in any modulus $\le X$ and $O(L^2)$ primes $\le z$, i.e. $\exp(O(L^5\log L))=X^{o(1)}$ because $\log X=e^{L}$; the number of shifts $\le L^2$; $\log^{C_0}X$.

---

## 3. Population: lower bound and size

### 3.1 Bonferroni tools (PROVED, elementary)

For a finite set $\mathcal Q$ of primes with forbidden class sets $F_\ell$ let $Z=\#\{\ell\in\mathcal Q:p\bmod\ell\in F_\ell\}$, $I=1[Z=0]$, and for an even integer $R$: $U=\sum_{j=0}^R(-1)^j\binom Zj$, $D=\binom ZR$. Since $\sum_{j\le R}(-1)^j\binom Zj=\binom{Z-1}{R}$ for $Z\ge1$ and $R$ even:
$$\text{(3.1)}\qquad 0\le I\le U,\qquad 0\le U-I\le D.$$
For several disjoint sets $\mathcal Q_i$ (indices $i$), telescoping $\prod U_i-\prod I_i=\sum_i\big(\prod_{j<i}I_j\big)(U_i-I_i)\big(\prod_{j>i}U_j\big)$ and (3.1) give
$$\text{(3.2)}\qquad \prod_iI_i\ \ge\ \prod_iU_i-\sum_iD_i\prod_{j\ne i}U_j .$$
In the unit model, with $p_\ell=|F_\ell|/(\ell-1)$, $\lambda=\sum_{\ell\in\mathcal Q}p_\ell$, $V=\prod(1-p_\ell)=\mathbb EI$:
$$\text{(3.3)}\qquad \mathbb ED=e_R\big((p_\ell)\big)\le\frac{\lambda^R}{R!},\qquad V\le\mathbb EU\le V+\mathbb ED,\qquad \delta:=\frac{\mathbb ED}{V}\le\frac{\lambda^R}{R!\,V}.$$

### 3.2 Local estimates (PROVED; uses I2 and two script assertions)

The index set is: $i=*$ for $\mathcal Q_*(\mathfrak a)=\{\ell\in(w,z]\}\setminus\bigcup A_k$ with $F_\ell=\{1,\dots,H-1\}$, $R_*=2\lceil100L^2\rceil$; and $i=b$ for $\mathcal P_b$ with $F_\ell=\{1,\dots,m_b\}$ and the $R_b$ of §1.

*Blocks above $z$.* By (I2), $\sum_{\ell\in\mathcal P_b}\frac1{\ell-1}\le\log q+O(1/\log z)=\log q+O(L^5/\log X)$ (the block may be truncated at $z$, which only lowers the sum). Since $\log q=0.444686<0.445$ (§7, h2), for large $X$: $\lambda_b\le0.445\,m_b$ and $e^{\lambda_b}\le q^{m_b}(1+o(1))$ uniformly in $b$ (because $H L^5/\log X\to0$). Also $-\log(1-x)\le x+x^2$ for $0\le x\le\frac12$ gives $V_b^{-1}\le\exp(\lambda_b+2H^2/z)=(1+o(1))e^{\lambda_b}$. Hence, $e^{\lambda}\lambda^R$ being increasing in $\lambda$,
$$\text{(3.4)}\qquad \delta_b\le(1+o(1))\,q^{m_b}\frac{(0.445\,m_b)^{R_b}}{R_b!}.$$
- Blocks with $b<20$: for large $X$ they are uncapped; their sum is the first part of `loss` (l.51–56).
- Every block: $R_b\ge1.822m_b$ and $R!\ge(R/e)^R$ give $q^{m}(0.445m)^{R}/R!\le q^m(0.445e/1.822)^{R}\le\big(q\,(2/3)^{1.822}\big)^m<(3/4)^m$, using $0.445e/1.822=0.6639<2/3$ and $q(2/3)^{1.822}=0.7452<3/4$ (§7, h1).
- Uncapped blocks with $b\ge20$: the $m_b=\lfloor5g^b\rfloor$ are distinct integers $\ge80$ ($5g^{20}=80.4$, increments $\ge5g^{20}\cdot0.149>1$; §7, h1), so they contribute at most $\sum_{m\ge80}(3/4)^m=4(3/4)^{80}$, the second part of `loss` (l.58).
- Capped blocks ($m_b=H-1$): at most $B=O(\log L)$ of them, each $\le(1+o(1))(3/4)^{H-1}$; total $o(1)$.

**VERIFIED (script, l.59):** `loss < 244/10000`. Therefore
$$\text{(3.5)}\qquad \sum_b\delta_b\le0.0244+o(1).$$

*The range $(w,z]$.* $\lambda_*\le(H-1)\sum_{w<\ell\le z}\frac1{\ell-1}\le(H-1)L\le10L^2$ for large $X$ (by (I2) the sum is $L-5\log L-\log\log w+O(1)<L$). $V_*^{-1}\le\exp(\lambda_*+2H^2/w)$, using $H/(w-1)\le\frac12$. So
$$\text{(3.6)}\qquad \delta_*\le e^{10L^2+O(\sqrt L)}\Big(\frac{e\cdot10L^2}{200L^2}\Big)^{200L^2}\le e^{10L^2+O(\sqrt L)-399L^2}=o(1),$$
uniformly in $\mathfrak a$, and also if further primes are removed from $\mathcal Q_*$ (monotonicity in $\lambda$).

*Moduli.* **VERIFIED (script, l.45–49):** $\sum_{b\ge0}R_b^{\rm uncapped}q^{-b}<35.513$ (the two tail terms of `budget` bound $b\ge50$ via $R_b\le9.11g^b+2$). Capping only lowers $R_b$. So
$$\text{(3.7)}\qquad \prod_by_b^{R_b}=Y^{\sum_bR_b/(36q^b)}\le Y^{35.513/36}\le Y^{0.9865}=X^{0.49325}.$$

### 3.3 Population lower bound

**Proposition 3.1 (PROVED, GRH; replaces C2).** $|\Pi|\ge(1-0.0244-o(1))\,M-X^{0.99325+o(1)}$.

*Proof.* Fix $\mathfrak a$. On $\mathcal A$, $1_{\Pi_{\mathfrak a}}=J_{\mathfrak a}\,I_*\prod_bI_b$, where $J_{\mathfrak a}$ is the indicator of (P1), a single congruence modulo $\prod_{\ell\in\cup A_k}\ell$. By (3.2),
$$1_{\Pi_{\mathfrak a}}\ \ge\ f_{\mathfrak a}:=J_{\mathfrak a}\Big(\prod_iU_i-\sum_iD_i\prod_{j\ne i}U_j\Big).$$
Expand each $\binom{Z_i}{j}=\sum_{T\subset\mathcal Q_i,|T|=j}\prod_{\ell\in T}\sum_{c\in F_\ell}1[p\equiv c\ (\ell)]$. The index sets are pairwise disjoint and disjoint from $\bigcup A_k$, so $f_{\mathfrak a}$ is a congruence polynomial with coefficients $\pm1$.

*Level.* At most $R_*$ primes $\le z$, at most $R_b$ primes $\le y_b$ from block $b$, and the assigned primes: level $\le z^{N+R_*}\prod y_b^{R_b}\le X^{o(1)}\cdot X^{0.49325}$ by (3.7). With $W=X^{o(1)}$ this is below $X^{0.4996}/W$.

*Mass.* A monomial is fixed by the index of the term in $f_{\mathfrak a}$ ($\le B+2$ choices) and, for each $i$, a subset $T_i\subset\mathcal Q_i$ with $|T_i|\le R_i$ and a class in $F_\ell$ for each $\ell\in T_i$. So $\|f_{\mathfrak a}\|\le(B+2)(R_*+1)(Hz)^{R_*}\prod_b(R_b+1)(Hy_b)^{R_b}$. Here $\sum_bR_b=O(HB)=O(L\log L)$, so all factors except $\prod y_b^{R_b}$ are $X^{o(1)}$: $\|f_{\mathfrak a}\|\le X^{0.49325+o(1)}$.

*Main term.* The unit model is a product over primes and the sets are disjoint, so with $V_i=\mathbb EI_i$, $\delta_i$ as in (3.3):
$$\mathbb Ef_{\mathfrak a}=\Big(\prod_{\ell\in\cup A_k}\frac1{\ell-1}\Big)\prod_i\mathbb EU_i\cdot\Big(1-\sum_i\frac{\mathbb ED_i}{\mathbb EU_i}\Big)\ \ge\ \Big(\prod_{\ell\in\cup A_k}\frac1{\ell-1}\Big)\prod_iV_i\cdot\Big(1-\sum_i\delta_i\Big)=\mu(\mathfrak a)\Big(1-\sum_i\delta_i\Big).$$
The inequality uses $\mathbb EU_i\ge V_i>0$ twice and that $1-\sum\delta_i>0$, which holds by (3.5), (3.6). So $\mathbb Ef_{\mathfrak a}\ge(1-0.0244-o(1))\mu(\mathfrak a)$, uniformly in $\mathfrak a$.

Lemma 2.2 gives $|\Pi_{\mathfrak a}|\ge P_0\mu(\mathfrak a)(1-0.0244-o(1))-X^{0.99325+o(1)}$. Sum over the $X^{o(1)}$ assignments. $\square$

### 3.4 Size of $M$: the entropy count

**Proposition 3.2 (PROVED; replaces C2(size) and 413-06 §3.2).** $\log(M/X)=-(\tfrac14+o(1))L^2$.

*Proof.* Put $g(\ell)=\frac{1}{\ell-H}=\frac{1/(\ell-1)}{1-(H-1)/(\ell-1)}$, $V_*^{\emptyset}=\prod_{w<\ell\le z}(1-\frac{H-1}{\ell-1})$, $V_{>z}=\prod_{\ell\in\mathcal P}(1-\frac{m(\ell)}{\ell-1})$. Then
$$\frac M{P_0}=V_{>z}\,V_*^{\emptyset}\sum_{\mathfrak a}\prod_{\ell\in\cup A_k}g(\ell)=V_{>z}\,V_*^{\emptyset}\,\frac{1}{\prod_ka_k!}\sum_{(\ell_1,\dots,\ell_N)\ \rm distinct}\ \prod_{i\le N}g(\ell_i),$$
the last sum over ordered $N$-tuples of distinct primes in $(w,z]$ (an ordered tuple, cut into consecutive pieces of lengths $a_2,\dots,a_H$, gives an assignment; each assignment arises $\prod a_k!$ times).

(a) $\log(P_0/X)=-L-\log2+o(1)-\log\varphi(W)=O(L^{3/2})$ in absolute value ($\log\varphi(W)\le2w$).

(b) $G:=\sum_{w<\ell\le z}g(\ell)=L+O(\log L)$: by (I2), $\sum_{w<\ell\le z}1/\ell=\log\log z-\log\log w+O(1)=L-5\log L+O(\log\log L)$, and $\sum(g(\ell)-1/\ell)\le2H/w=o(1)$.

(c) $\log V_*^{\emptyset}=-(H-1)\sum_{w<\ell\le z}\frac1{\ell-1}+O(H^2/w)=-HL+O(L\log L)$.

(d) $0\ge\log V_{>z}\ge-\sum_b(\lambda_b+o(1))\ge-0.445\,HB-o(1)=-O(L\log L)$.

(e) Choosing the primes successively, $(G-N g_{\max})^N\le\sum_{\rm distinct}\prod g\le G^N$ with $g_{\max}\le1/(w-H)$, $Ng_{\max}=O(L^{1/2})$. So $\log\sum_{\rm distinct}\prod g=N\log L+O(N L^{-1/2})=N\log L+O(L^{3/2})$.

Collecting, with Stirling ($a\log L-\log a!=a-a\log(a/L)+O(\log L)$ for $0\le a\le L$, $0\log0=0$) and $I(u)=1-u+u\log u$:
$$\log\frac MX=-HL+\sum_{k=2}^{H}\big(a_k\log L-\log a_k!\big)+O(L^{3/2})=-L\sum_{k=2}^{H}I(a_k/L)+O(L^{3/2}).$$
$I$ is continuous on $[0,1]$, $I(1)=0$, and by (1.2) $a_k/L=\min(k/L,1)+O(L^{-1/2})$ uniformly. Hence $\sum_{k=2}^HI(a_k/L)=\sum_{k\le H}I(\min(k/L,1))+o(L)=L\int_0^1I(u)\,du+o(L)$ (Riemann sum with mesh $1/L$; the terms with $k>L$ vanish), and $\int_0^1(1-u+u\log u)\,du=1-\frac12-\frac14=\frac14$. $\square$

---

## 4. Violations at the near shifts $2\le k\le H$

### 4.1 Violation events and the pointwise inequality

Let $p\in\Pi_{\mathfrak a}$ and $2\le k\le H$. Shift $k$ is *violated* if $\omega(n-k)\ge3k+1$. By Lemma 1.1(iii) and (1.1), a violation implies
$$\text{(4.1)}\qquad \#\{\ell>Y^{E_k}:\ \ell\mid n-k\}\ \ge\ 3k+1-\omega(k)-a_k\ \ge\ h_k .$$
The same holds with $h_k$ replaced by any smaller positive integer $h$ (a weaker event); the script uses $h=\min(h_k,64)$ (l.41).

**Lemma 4.1 (PROVED; Lemma 1 of 413-05 with the constant 2).** Let $n-k\le X$ have $h$ distinct prime factors $\ell_1,\dots,\ell_h$, all $>Y^{E}$. Let $r\ge1$ be an integer and $\rho>0$ real with $\rho h>2r$. Then
$$\sum_{\substack{d\mid n-k,\ \mu^2(d)=1\\ \omega(d)=r,\ P^-(d)>Y^{E}}}\Big(\rho-\frac{\log d}{\log Y}\Big)_+\ \ge\ \binom hr\Big(\rho-\frac{2r}h\Big)>0 .$$

*Proof.* Put $u_i=\log\ell_i/\log Y$. The $\ell_i$ are distinct primes dividing $n-k$, so $\prod\ell_i\le n-k\le X=Y^2$, i.e. $\sum_{i\le h}u_i\le2$ — exactly $2$, because the unit is $Y=X^{1/2}$ (the number $0.998$ enters only the Selberg support, §4.2). The left side is at least the sum over the $d=\prod_{i\in J}\ell_i$, $J\subset\{1..h\}$, $|J|=r$ (all terms are $\ge0$), and, by $x_+\ge x$ and since each $i$ lies in $\binom{h-1}{r-1}$ sets $J$,
$$\sum_{|J|=r}\Big(\rho-\sum_{i\in J}u_i\Big)_+\ge\binom hr\rho-\binom{h-1}{r-1}\sum_{i\le h}u_i\ge\binom hr\rho-2\binom{h-1}{r-1}=\binom hr\Big(\rho-\frac{2r}{h}\Big).\qquad\square$$

### 4.2 Selberg upper bound with a forced divisor

Let $(B_\ell)_{\ell\in\mathcal P}$ be independent Bernoulli variables, $\Pr(B_\ell=1)=g_\ell:=m(\ell)/(\ell-1)$, and
$$S_X=36\sum_{\ell\in\mathcal P}B_\ell\,u_\ell,\qquad F_X(s)=\Pr(S_X\le s).$$
(This probability space is an identity for the Selberg denominator, see (4.3); nothing is assumed about the factorisation of actual integers.)

**Proposition 4.2 (PROVED, GRH; replaces C3).** Let $2\le k\le H$, $\mathfrak a$ an assignment, $d$ squarefree with all prime factors $>z$, $d=Y^{t}$, $0\le t\le0.84$. Then
$$\#\{p\in\Pi_{\mathfrak a}:\ d\mid n-k\}\ \le\ \frac{(1+o(1))\,P_0\,\mu(\mathfrak a)}{\varphi(d)\,F_X\big(18(0.998-t)\big)}+O\big(X^{1/2+o(1)}\,Y^{0.998-t}\big),$$
uniformly in $k,\mathfrak a,d$.

*Proof.* If some $\ell\mid d$ lies in a block $b\ge b(k)$, the left side is $0$ by (P3). Otherwise let $\mathcal P'=\mathcal P\setminus\{\ell:\ell\mid d\}$, and for squarefree $e$ composed of primes of $\mathcal P'$ let $\chi_e(p)=\prod_{\ell\mid e}1[p\bmod\ell\in\{1,\dots,m(\ell)\}]$. Let $R=Y^{(0.998-t)/2}\ge1$ and let $(\lambda_e)$ be real numbers supported on such $e\le R$, with $\lambda_1=1$. On $\Pi_{\mathfrak a}$ all $\chi_\ell$ vanish and $I_*=1$, so, using $U_*\ge I_*$ and $U_*\ge0$ from (3.1), pointwise on $\mathcal A$:
$$1_{\Pi_{\mathfrak a}}\cdot1[d\mid n-k]\ \le\ f:=J_{\mathfrak a}\cdot U_*\cdot1[p\equiv k-1\ (\mathrm{mod}\ d)]\cdot\Big(\sum_e\lambda_e\chi_e\Big)^2 .$$
The four factors involve pairwise disjoint sets of primes (assigned primes and $\mathcal Q_*$ are $\le z$; $d$ and $\mathcal P'$ are disjoint by construction). The class $k-1$ is a unit modulo each $\ell\mid d$ ($1\le k-1<H<\ell$). So in the unit model
$$\mathbb Ef=\prod_{\ell\in\cup A_k}\frac1{\ell-1}\cdot\mathbb EU_*\cdot\frac1{\varphi(d)}\cdot\mathcal Q(\lambda),\qquad \mathcal Q(\lambda)=\sum_{a,b}\lambda_a\lambda_b\,g([a,b]),\quad g(e)=\prod_{\ell\mid e}g_\ell .$$

*Diagonalisation (standard; included to show only multiplicativity of $g$ is used).* Let $h(e)=\prod_{\ell\mid e}g_\ell/(1-g_\ell)=\prod_{\ell\mid e}\frac{m(\ell)}{\ell-1-m(\ell)}$. Since $1/g(c)=\sum_{e\mid c}1/h(e)$ and $g([a,b])=g(a)g(b)/g((a,b))$, we get $\mathcal Q(\lambda)=\sum_e y_e^2/h(e)$ with $y_e=\sum_{e\mid a}\lambda_ag(a)$, and conversely $\lambda_ag(a)=\sum_{a\mid e}\mu(e/a)y_e$. Choose $y_e=\mu(e)h(e)/G(R)$ for $e\le R$ (and $0$ otherwise), $G(R)=\sum_{e\le R}h(e)$ (sum over squarefree $e$ composed of primes of $\mathcal P'$). Then $\lambda_1=\sum_e\mu(e)y_e=1$ and
$$\text{(4.2)}\qquad \mathcal Q(\lambda)=\frac1{G(R)},\qquad \lambda_a=\mu(a)\prod_{\ell\mid a}(1-g_\ell)^{-1}\,\frac{G_a(R/a)}{G(R)},\quad G_a(x)=\sum_{f\le x,\ (f,a)=1}h(f).$$
Moreover $|\lambda_a|\le1$: $G(R)=\sum_{c\mid a}h(c)\sum_{f\le R/c,(f,a)=1}h(f)\ge G_a(R/a)\prod_{\ell\mid a}(1+h(\ell))=G_a(R/a)\prod_{\ell\mid a}(1-g_\ell)^{-1}$.

*Probabilistic identity.* With $V'=\prod_{\ell\in\mathcal P'}(1-g_\ell)$,
$$\text{(4.3)}\qquad V'G(R)=\sum_{e\le R}\ \prod_{\ell\mid e}g_\ell\prod_{\ell\in\mathcal P',\,\ell\nmid e}(1-g_\ell)=\Pr\Big(\prod_{\ell\in\mathcal P'}\ell^{B_\ell}\le R\Big)\ \ge\ \Pr\Big(\prod_{\ell\in\mathcal P}\ell^{B_\ell}\le R\Big)=F_X\big(18(0.998-t)\big),$$
because $\prod_{\mathcal P}\ell^{B_\ell}\le R\iff\sum B_\ell u_\ell\le(0.998-t)/2\iff S_X\le18(0.998-t)$.

*Main term.* Dividing by $\mu(\mathfrak a)=\prod_{\cup A_k}\frac1{\ell-1}\cdot V_*\cdot V_{>z}$:
$$\frac{\mathbb Ef}{\mu(\mathfrak a)}=\frac{\mathbb EU_*}{V_*}\cdot\frac{V'}{V_{>z}}\cdot\frac{1}{\varphi(d)\,V'G(R)}\le\frac{(1+\delta_*)\,\exp\!\big(2\omega(d)H/(z-1)\big)}{\varphi(d)\,F_X(18(0.998-t))}=\frac{1+o(1)}{\varphi(d)F_X(18(0.998-t))},$$
by (3.3), (3.6), $V'/V_{>z}=\prod_{\ell\mid d,\ell\in\mathcal P}(1-g_\ell)^{-1}$ and $\omega(d)\le\log X$.

*Remainder.* $f$ is a congruence polynomial. Level: $z^{N+R_*}\cdot d\cdot R^2=X^{o(1)}Y^{t}Y^{0.998-t}=X^{0.499+o(1)}\le X^{0.4996}/W$. Mass: $\le\|U_*\|\cdot\sum_{a,b\le R}|\lambda_a\lambda_b|\prod_{\ell\mid[a,b]}m(\ell)\le(R_*+1)(Hz)^{R_*}\cdot R^2H^{2L^5}=X^{o(1)}Y^{0.998-t}$, using $|\lambda|\le1$ and $\omega(a)\le\log R/\log z\le L^5$. Apply Lemma 2.2. $\square$

### 4.3 Lower bound for $F_X$ at finite $X$

Let `CDF` be the integer table of `cert_graded.py` (`poisson(False)`, scale $S=10^{55}$).

**Proposition 4.3 (PROVED + VERIFIED; replaces C4).** There is $\eta_X\to0$ with
$$F_X(s)\ \ge\ \frac{199}{200}\cdot\frac{\texttt{CDF}[\lfloor1000s\rfloor-130]}{S}-\eta_X\qquad\text{for all }0.13\le s\le18.13 .$$
Moreover $c_{\min}:=\frac{199}{200}\texttt{CDF}[0]/S>0$ and `CDF` is non-decreasing.

*Proof.* Work with the jump sizes $v_\ell=36u_\ell\in(0,1]$; block $b$ is $v\in(q^{-b-1},q^{-b}]$ (possibly truncated below). Split $S_X=S^{\rm sm}+S^{\rm lg}$ according to $v_\ell\le\delta:=1/1000$ or $v_\ell>\delta$; the two parts are independent, so $F_X(s)\ge\Pr(S^{\rm sm}\le0.13)\cdot\Pr(S^{\rm lg}\le s-0.13)$.

*Stieltjes form of Mertens.* For $z\le Y^{a/36}<Y^{c/36}$ and $\phi$ monotone on $[a,c]$: $\sum_{a<v_\ell\le c}\phi(v_\ell)/(\ell-1)=\int_a^c\phi(v)\frac{dv}v+O(\max|\phi|\cdot L^5/\log X)$. (Write the sum as $\int\phi\,d\mathcal M$ with $\mathcal M(v)=\sum_{v_\ell\le v}\frac1{\ell-1}=\log v+{\rm const}+\epsilon(v)$, $|\epsilon|\ll1/\log z$ by (I2), and integrate by parts.)

*Small part.* $q^{-16}<\delta<q^{-15}$ (§7, h5), so the small jumps are: all of the blocks $b\ge16$ and the part $v\in(q^{-16},\delta]$ of block 15, where $m_{15}=40$ (§7, h5). With $m_b\le5g^b$ and the Stieltjes form (total error $O(B\cdot H\cdot L^5/\log X)=o(1)$), for $j=1,2$:
$$\sum_{v_\ell\le\delta}v_\ell^{\,j}g_\ell\ \le\ \frac1j\Big[40\big(\delta^j-q^{-16j}\big)+5\sum_{b\ge16}g^b\big(q^{-bj}-q^{-(b+1)j}\big)\Big]+o(1)=\texttt{moment}(j)+o(1).$$
The left side for $j=1$ is $\mathbb ES^{\rm sm}$ and for $j=2$ it bounds ${\rm Var}\,S^{\rm sm}=\sum v_\ell^2g_\ell(1-g_\ell)$. **VERIFIED (script l.70–75):** with $\bar m=$`mean`, $\bar v=$`var`: $\bar v/(\bar v+(0.13-\bar m)^2)<1/200$ (strictly). Cantelli's inequality and monotonicity of $v/(v+a^2)$ give $\Pr(S^{\rm sm}>0.13)\le\frac{1}{200}$ for large $X$.

*Large part.* For large $X$ the blocks $0\le b\le15$ are uncapped and lie above $z$. Round each large jump up to a multiple of $\delta$: $S^{\rm lg}\le S^{\uparrow}:=\delta\sum_{j=2}^{1000}j\,N_j$, $N_j=\sum_{b\le15}N_{j,b}$, $N_{j,b}=\sum\{B_\ell:\ \ell\in\mathcal P_b,\ (j-1)\delta<v_\ell\le j\delta\}$. So $\Pr(S^{\rm lg}\le s')\ge\Pr(\sum_jjN_j\le\lfloor1000s'\rfloor)$. The $N_{j,b}$ are independent sums of independent Bernoulli variables over disjoint cells, at most $1000+16$ cells being non-empty. By (I3) the joint law of $(N_{j,b})$ is within total variation
$$\sum_{v_\ell>\delta}g_\ell^2+\sum_{(j,b)}\big|\Lambda^X_{j,b}-\Lambda_{j,b}\big|=O\big(H^2Y^{-1/36000}\big)+O\big(H/\log X\big)=o(1)$$
of independent Poisson variables with parameters $\Lambda_{j,b}=m_b\log(y/x)$, where $(x,y]$ is the cell $((j-1)\delta,j\delta]\cap(q^{-b-1},q^{-b}]$ and $\Lambda^X_{j,b}=\sum_{\rm cell}g_\ell=\Lambda_{j,b}+O(H/\log X)$ by (I2). For independent $N_j\sim{\rm Po}(\lambda_j)$, $\lambda_j=\sum_b\Lambda_{j,b}$, the law $(P_i)$ of $\sum_jjN_j$ satisfies $P_0=e^{-\sum\lambda_j}$, $iP_i=\sum_jj\lambda_jP_{i-j}$ (Panjer, I3).

*The script computes lower bounds for this law.* In `poisson(False)` (l.81–130): `x`,`y` (l.88–95) are the cell end-points multiplied by $1000\cdot39^{b+1}$; `lam[j]` accumulates $m_b\cdot2\sum_{t\in\{1,3,..,11\}}\frac1t(\frac{y-x}{y+x})^t\le m_b\log(y/x)$, each term rounded down; `p0` is $S\prod(x/y)^{m_b}=S\,e^{-\sum\lambda_j}$ rounded down; the recurrence (l.121–127) is applied with integer division. All coefficients of the recurrence are non-negative and $P_i$ is $e^{-\sum\lambda}$ times a polynomial in the $\lambda_j$ with non-negative coefficients, so by induction `P[i]`$/S\le P_i$ and `CDF[i]`$/S\le\sum_{a\le i}P_a$. Also `CDF[0]`$=$`p0`$>0$ (the script divides by entries of `CDF` and ran; alternatively $e^{-\sum\lambda}\approx e^{-112}$ against $S=10^{55}$).

Combining: $F_X(s)\ge\frac{199}{200}\big(\texttt{CDF}[\lfloor1000(s-0.13)\rfloor]/S-o(1)\big)$, and $\lfloor1000(s-0.13)\rfloor=\lfloor1000s\rfloor-130$. $\square$

**Corollary 4.3′ (VERIFIED, script assertion `CDF[7934]*10000 > 8245*S`).** For large $X$: $F_X(8.064)\ge0.995\cdot0.8245-o(1)>0.77$. Since $18(0.998-0.55)=8.064$ and $F_X$ is non-decreasing, $F_X(18(0.998-t))>0.77$ for all $t\le0.55$.

### 4.4 The charge and its bound by the table `Q2`

**Proposition 4.4 (PROVED, GRH + VERIFIED).** Let $2\le k\le H$ with $b=b(k)\le11$, and $h=\min(h_k,64)$. Then
$$\#\{p\in\Pi:\ \text{shift }k\text{ violated}\}\ \le\ (1+o(1))\,\frac{\texttt{Q2}[(b,h)]}{U}\,M+X^{0.999+o(1)},\qquad U=10^{12}.$$

*Proof.* Fix an admissible pair: integers $1\le r\le13$ and $C\in\{6,12,\dots,3018\}$ with $Ch>2Nr$, $N=3600$; put $\rho=C/N\le0.8384$. Then $\rho h>2r$. By (4.1) and Lemma 4.1 (with $E=E_k$), for $p\in\Pi$ violating shift $k$ the sum of $(\rho-t_d)_+$ over squarefree $d\mid n-k$ with $\omega(d)=r$, $P^-(d)>Y^{E_k}$ ($t_d=\log d/\log Y$) is at least $\binom hr(\rho-2r/h)$. Summing over $p\in\Pi_{\mathfrak a}$, applying Prop. 4.2 to every $d$ with $t_d<\rho$, and summing over $\mathfrak a$:
$$\text{(4.4)}\quad\#\{\text{viol}_k\}\le\frac{(1+o(1))M}{\binom hr(\rho-\frac{2r}h)}\sum_{\substack{\omega(d)=r,\ P^-(d)>Y^{E_k}\\ t_d<\rho}}\frac{(\rho-t_d)}{\varphi(d)\,F_X(18(0.998-t_d))}+{\rm Rem}.$$
*Remainder.* $\binom hr(\rho-2r/h)\ge(Ch-2Nr)/(Nh)\ge1/(3600\cdot64)$; so ${\rm Rem}\ll X^{1/2+o(1)}\cdot X^{o(1)}\sum_{d\le Y}Y^{0.998}/d=X^{0.999+o(1)}$ (the first $X^{o(1)}$ is the number of assignments).

*Upper sum.* $\sum_{\omega(d)=r}=\frac1{r!}\sum$ over ordered $r$-tuples of distinct primes $\le\frac1{r!}\sum$ over all ordered $r$-tuples $(\ell_1,..,\ell_r)$ of primes $>Y^{E_k}$ with $\sum u_{\ell_i}<\rho$ (terms are $\ge0$; $\varphi(d)=\prod(\ell_i-1)$). Give each prime the cell index $i(\ell)=\lceil Nu_\ell\rceil-1$, so $u_\ell\in(i/N,(i+1)/N]$, and let $I=\sum_ji(\ell_j)$. Then $I/N<t_d\le(I+r)/N$, hence:
- $\rho-t_d\le(C-I)/N$, and only $I\le C-1\le3017$ occurs;
- $F_X(18(0.998-t_d))\ge F_X\big(18(0.998-\tfrac{I+r}N)\big)\ge\frac{199}{200}\frac{\texttt{CDF}[J]}{S}-\eta_X$ with $J=\lfloor1000\cdot18(0.998-\frac{I+r}{3600})\rfloor-130=17964-5(I+r)-130=17834-5(I+r)$ (Prop. 4.3; $J\ge17834-5\cdot3030>0$, and the script asserts $J\ge0$ on l.26). Since $\frac{199}{200}\texttt{CDF}[J]/S\ge c_{\min}>0$, $1/F_X(\cdot)\le(1+o(1))\frac{200\,S}{199\,\texttt{CDF}[J]}$ uniformly;
- the cell masses: $c_i:=\sum\{\frac1{\ell-1}:\ \ell>Y^{E_k},\ i(\ell)=i\}\le\log(y/x)+O(1/\log X)$ with $x=\max(i/N,E_k)$, $y=(i+1)/N$ (zero if $x\ge y$), by (I2) ($b\le11$, so $E_k\log Y\gg\log X$). The script's coefficient (l.20, `C.coefficients(b,3024,False)`, with `x`,`y` scaled by $N\cdot36\cdot39^b$) is $\texttt{a}[i]=\lceil T(y^2-x^2)/(2xy)\rceil\ge T\log(y/x)$ ($T=10^{18}$; $\log v\le(v-1/v)/2$ for $v\ge1$). There are finitely many pairs $(b,i)$, independent of $X$, and for those with $x<y$ the number $\log(y/x)$ is a fixed positive constant; so $c_i\le(1+o(1))\,\texttt{a}[i]/T$ uniformly.

Therefore the sum in (4.4) is at most $(1+o(1))\frac{1}{r!}\sum_{I<C}\frac{C-I}{N}\cdot\pi_r[I]\cdot\frac{200S}{199\,\texttt{CDF}[17834-5(I+r)]}$, where $\pi_r[I]=\sum_{i_1+\dots+i_r=I}\prod_j\texttt{a}[i_j]/T$.

*What the script computes (l.21–35).* After $r$ passes of l.23, `p[I]`$\ge T\,\pi_r[I]$ for $I<3024$ (exact product of packed integers, rounded up after division by $T$; truncation to length 3024 is harmless because $\pi_r[I]$ only involves indices $\le I$; the assertion on l.22 excludes carries). On l.27, `f`$_I=\lceil$`p[I]`$\cdot200S/(199\,$`CDF[J]`$)\rceil$. At $i=C$ (l.28 keeps multiples of 6), `num`$=U\sum_{I\le C}(C-I)\,$`f`$_I$ and `den`$=T(Ch-2Nr)\prod_{z=1}^{r-1}(h-z)$ (l.31–33; `H` there is our $h$). Since $\binom hr r!=h\prod_{z=1}^{r-1}(h-z)$ and $\rho-\frac{2r}h=\frac{Ch-2Nr}{Nh}$,
$$\frac{1}{\binom hr(\rho-\frac{2r}{h})}\cdot\frac1{r!}\sum_{I<C}\frac{C-I}N\,\pi_r[I]\,\frac{200S}{199\,\texttt{CDF}[J]}\ \le\ \frac{\sum_I(C-I)\texttt{f}_I}{T\,(Ch-2Nr)\prod_{z=1}^{r-1}(h-z)}=\frac{\texttt{num}}{U\cdot\texttt{den}}\le\frac{\texttt{val}}{U}.$$
(The condition on l.31 is exactly $Ch>2Nr$; it forces $h>2r$, so the product is positive.) `Q2[(b,h)]` is the minimum of `val` over admissible $(r,C)$; apply the above with a minimising pair. $\square$

Why each script constant is the right one: grid $1/3600$ is the $Y$-exponent cell; cell rounding is "numerator at the lower end $I/N$, denominator at the upper end $(I+r)/N$"; index $17834-5(i+r)=18\cdot998-5(i+r)-130$ (level $0.998$, factor $18=36/2$, Cantelli shift $0.13$); $200/199$ is the Cantelli factor; `2*N*r` is the constant 2 of Lemma 4.1; `HMAX=64` is the truncation of $h$ allowed by (4.1).

**Shifts $2..23$.** $b(k)\le b(23)=$`block(22)`$=11$ (hand: $\lfloor5g^{11}\rfloor=23\ge22$), so Prop. 4.4 applies, with $h_k=6,9,12,15,17,21,24,27,29,33,35,39,41,44,48,51,53,57,59,62,65,69$ for $k=2,\dots,23$ (the last two truncated to 64) and $b(k)=0,0,0,0,0,2,3,4,5,5,6,7,7,8,8,9,9,10,10,10,11,11$.
**VERIFIED (script; README and referee rerun):** $\sum_{k=2}^{23}\texttt{Q2}[(b(k),\min(h_k,64))]/U=0.889541$ (rounded; leading terms $0.7174,\,0.1580,\,0.0133,\,0.0008$).

---

## 5. Tail $24\le k\le H$, and the fixed term

For these shifts use $\rho=0.55$ and the factored bound.

**Lemma 5.0 (PROVED, GRH).** Let $24\le k\le H$, $h=h_k$, $r\ge1$ an integer with $40r<11h$. Then
$$\#\{\text{viol}_k\}\le\frac{1+o(1)}{0.77}\cdot\frac{\mu_k^{\,r}}{(h)_r\,(1-\frac{40r}{11h})}\,M+X^{0.999+o(1)},\qquad\mu_k:=2.037+0.445\,b(k),$$
$(h)_r=h(h-1)\cdots(h-r+1)$, uniformly in $k$ and $r$.

*Proof.* $\rho h>2r\iff40r<11h$. Start from (4.4) (its derivation did not use $r\le13$ or the grid). For $t_d<0.55$, $F_X(18(0.998-t_d))>0.77$ (Cor. 4.3′). Then use $(\rho-\sum_{i\le r}u_i)_+\le\rho\prod_{i\le r}(1-u_i/\rho)_+$ (if all $u_i<\rho$ this is $\prod(1-x_i)\ge1-\sum x_i$ for $x_i\in[0,1]$; otherwise the left side is $0$) and extend to all ordered $r$-tuples:
$$\sum_d\frac{(\rho-t_d)_+}{\varphi(d)}\le\frac{\rho}{r!}\Big(\sum_{Y^{E_k}<\ell<Y^{\rho}}\frac{1-u_\ell/\rho}{\ell-1}\Big)^r .$$
By the Stieltjes form of Mertens (error $O(L^5/\log X)$, as $Y^{E_k}>z$), the inner sum is $\int_{E_k}^{\rho}(1-\frac u\rho)\frac{du}u+o(1)=\log\frac{\rho}{E_k}-1+\frac{E_k}\rho+o(1)\le\log(19.8)-1+\frac1{19.8}+b(k)\log q+o(1)\le2.037+0.445\,b(k)$ for large $X$, since $\log19.8-1+1/19.8=2.03619$ and $\log q=0.444686$ (§7, h2, h3; fixed slack $0.0008$). Finally $\binom hr(\rho-\frac{2r}h)=\frac{(h)_r}{r!}\rho(1-\frac{40r}{11h})$. Remainder: $1-\frac{40r}{11h}\ge\frac1{11h}$, then as in Prop. 4.4. $\square$

**Proposition 5.1 (shifts $24..128$; VERIFIED (script) and hand bound).** $\sum_{k=24}^{128}\#\{\text{viol}_k\}\le(1+o(1))\frac{\texttt{tail2(3)}/U}{0.77}M+X^{0.999+o(1)}$, and `tail2(3)`$/U<5\cdot10^{-5}$ (script output: $0.000000$ to six decimals; referee's float value $3.8\cdot10^{-17}$).

*Proof.* `tail2` (l.43–51) computes, for $k=j+1$, $j=23..127$, with `H`$=h_k$ (untruncated) and `mu`$=\mu_k$ (`C.block(j)`$=b(k)$), the minimum `best` of $1$ and of $\mu_k^r/((h)_r(1-\frac{40r}{11h}))$ over $1\le r<h$, $40r<11h$, and adds $\lceil U\cdot$`best`$\rceil$. If `best` is attained at some $r$, Lemma 5.0 applies. *The value $1$* would correspond to the bound $\#\{\text{viol}_k\}\le|\Pi|$; this is also legitimate after the division by $0.77$, because Prop. 4.2 with $d=1$ gives $|\Pi|\le(1+o(1))M/F_X(17.964)\le M/0.77$. It is in fact never attained: for $24\le k\le128$, $\omega(k)\le3$ so $h_k\ge\min(70,105)=70$, and $b(k)\le24$ ($5g^{24}>127$) so $\mu_k\le12.72$; with $r=10$: $\mu^{10}/(h)_{10}\le(12.72/61)^{10}<1.6\cdot10^{-7}$ and $1-\frac{400}{770}>0.48$, so `best`$<3.4\cdot10^{-7}$, and the sum over 105 shifts is $<3.6\cdot10^{-5}$ (plus $105/U$ from rounding up). $\square$

**Proposition 5.2 (shifts $129\le k\le H$; PROVED, GRH — the repaired argument).** $\sum_{k=129}^{H}\#\{\text{viol}_k\}\le\frac{1+o(1)}{0.77}\cdot10^{-10}\cdot M+X^{0.999+o(1)}$; in particular the allowance $1/1000$ on l.56 of the script is valid.

*Proof.* (The old choice $r=\lfloor h/3\rfloor$ is inadmissible: $1-\frac{40}{33}<0$.) For $k\ge129$: $3k+1-\omega(k)\ge3k+1-\log_2k>101+\sqrt k$, so $h:=h_k=101+\lfloor\sqrt{k-2}\rfloor\ge112$. Take $r=\lfloor h/4\rfloor\ge28$. Then $1-\frac{40r}{11h}\ge1-\frac{10}{11}=\frac1{11}$.

*Claim: $\mu_k\le h_k/4$.* $b(k)\le1+\log(k/5)/\log g$ (if $b\ge\log(k/5)/\log g$ then $\lfloor5g^b\rfloor\ge k>k-1$), and $0.445/\log g<3.21$ (§7, h4), so $\mu_k\le2.482+3.21\log(k/5)$. With $\log x\le\frac4e x^{1/4}$ and $s=k^{1/4}$: $3.21\log(k/5)\le3.21\cdot\frac4e\cdot5^{-1/4}s<3.16\,s$. And $h_k/4\ge(100+\sqrt{k-2})/4\ge24.97+s^2/4$ (as $\sqrt k-\sqrt{k-2}<0.09$). The quadratic $s^2/4-3.16s+(24.97-2.482)$ has discriminant $3.16^2-22.488<0$, so it is positive for all $s$. This proves the claim.

Hence $\mu_k^r/(h)_r\le(\mu_k/(h-r+1))^r\le\big(\frac{h/4}{3h/4}\big)^r=3^{-r}$, and by Lemma 5.0 the relative charge of shift $k$ is at most $\frac{1+o(1)}{0.77}\cdot11\cdot3^{-\lfloor h_k/4\rfloor}$. There are $2s+1$ integers $k$ with $\lfloor\sqrt{k-2}\rfloor=s$, so
$$\sum_{k\ge129}11\cdot3^{-\lfloor h_k/4\rfloor}\le\sum_{s\ge11}11(2s+1)\,3^{-\lfloor(101+s)/4\rfloor}.$$
Hand evaluation: $s=11..14$ (exponent 28, $3^{-28}<4.38\cdot10^{-14}$): $11\cdot(23+25+27+29)\cdot4.38\cdot10^{-14}<5.02\cdot10^{-11}$; $s=15..18$ (exponent 29): $11\cdot136\cdot1.46\cdot10^{-14}<2.19\cdot10^{-11}$; $s=19..22$ (exponent 30): $11\cdot168\cdot4.86\cdot10^{-15}<0.90\cdot10^{-11}$; the groups $s=23+4j..26+4j$ (exponent $31+j$) are $11(200+32j)3^{-31-j}$, with ratio $<0.4$ and first term $<0.36\cdot10^{-11}$, total $<0.6\cdot10^{-11}$. Sum $<8.8\cdot10^{-11}<10^{-10}$. $\square$

**Fixed term (VERIFIED, script l.56).** `fixed`$=0.0244+(\texttt{tail2}/U+0.001)/0.77=0.025699$ (rounded). By Props. 5.1, 5.2 the true relative tail charge is at most $(1+o(1))(\texttt{tail2}/U+10^{-10})/0.77\le(1+o(1))(\texttt{tail2}/U+0.001)/0.77$.

---

## 6. Far range

**Proposition 6.1 ($H<k\le L^2$; PROVED, GRH; replaces C7 first part).** $\sum_{H<k\le L^2}\#\{p\in\Pi:\omega(n-k)\ge3k+1\}=o(M)+X^{0.999+o(1)}$.

*Proof.* Fix $\mathfrak a$, $p\in\Pi_{\mathfrak a}$, $H<k\le L^2$, and call a prime *free* if it is $>w$ and not in $\bigcup_jA_j$.

*Counting.* Primes $\le w$ dividing $n-k$: at most $\omega(k)\le\log_2k$ by (1.3). Assigned primes dividing $n-k$: if $\ell\in A_j$ divides $n-k$ then $\ell\mid k-j$, $0<k-j\le L^2$. If $k<w$ this is impossible ($k-j<w<\ell$). If $w\le k\le L^2$, then $k-j<w^2$ has at most one prime factor $>w$, so each $j$ contributes at most one prime: at most $H-1$ in total. So a violation forces at least
$$h':=\begin{cases}3k+1-\lfloor\log_2k\rfloor,&H<k<w\\ 3k+1-\lfloor\log_2k\rfloor-H,&w\le k\le L^2\end{cases}\ \ \ge\ 2.8k$$
free primes dividing $n-k$ (large $X$: in the first case $\log_2k\le0.2k$; in the second $H+\log_2k\le0.2k$ because $k\ge w=L^{3/2}$ and $H=O(L)$).

*Pointwise inequality.* $r=\lfloor0.3k\rfloor\ge1$, $\rho=0.55$: $\rho-2r/h'\ge0.55-0.6/2.8>0.33$. Lemma 4.1 (its proof with "free" in place of "$>Y^E$") gives $1[\text{viol}_k]\le\big[\binom{h'}r(\rho-\frac{2r}{h'})\big]^{-1}\sum_d(\rho-t_d)_+$ over squarefree $d\mid n-k$, $\omega(d)=r$, all primes free.

*Forced-divisor bound.* For such $d$ with $t_d<0.55$ we claim
$$\text{(6.1)}\qquad\#\{p\in\Pi_{\mathfrak a}:d\mid n-k\}\le\frac{(1+o(1))P_0\mu(\mathfrak a)}{0.77}\prod_{\ell\mid d}\frac1{\ell-H}+O(X^{1/2+o(1)}Y^{0.998-t_d}).$$
If for some $\ell\mid d$ the class $k-1\bmod\ell$ is forbidden by (P2)/(P3), or is $0$, the left side is $0$ (for the class $0$: $\ell\mid p$, $\ell<p$). Otherwise repeat the proof of Prop. 4.2 with $U_*$ replaced by the Bonferroni polynomial $U_*^{(d)}$ of $\mathcal Q_*(\mathfrak a)\setminus\{\ell\mid d\}$ and $\mathcal P'=\mathcal P\setminus\{\ell\mid d\}$ (dropping conditions gives an upper bound; all prime sets involved are again disjoint; the class $k-1$ is a unit). The model expectation divided by $\mu(\mathfrak a)$ is
$$\frac{\mathbb EU_*^{(d)}}{V_*^{(d)}}\cdot\prod_{\ell\mid d,\ \ell\le z}\frac{1/(\ell-1)}{1-\frac{H-1}{\ell-1}}\cdot\prod_{\ell\mid d,\ \ell>z}\frac{1/(\ell-1)}{1-\frac{m(\ell)}{\ell-1}}\cdot\frac1{V'G(R)}\ \le\ \frac{1+o(1)}{0.77}\prod_{\ell\mid d}\frac1{\ell-H},$$
using (3.6) (valid after removing primes), $m(\ell)\le H-1$ (primes of $d$ above $y_0$ have $m=0$), (4.3) and Cor. 4.3′. Level and mass are as in Prop. 4.2 ($d\le Y^{0.55}$ whatever the size of its prime factors).

*Summation.* Sum (6.1) against the weights, extend the $d$-sum to all squarefree $d$ with $r$ prime factors in $(w,Y^{0.55})$, bound $(\rho-t_d)_+\le\rho$, and sum over $\mathfrak a$:
$$\frac{\#\{\text{viol}_k\}}{M}\le\frac{1+o(1)}{0.77}\cdot\frac{\rho}{\binom{h'}r(\rho-\frac{2r}{h'})}\cdot\frac1{r!}\Big(\sum_{w<\ell\le Y^{0.55}}\frac1{\ell-H}\Big)^r+\frac{\rm Rem}{M}\le\frac{1.3}{0.6}\cdot\frac{L^r}{(h')_r}+\frac{\rm Rem}M .$$
Here $\sum_{w<\ell\le Y^{0.55}}\frac1{\ell-H}\le\log\log Y^{0.55}-\log\log w+O(1/\log w)+2H/w\le L$ for large $X$ ($\log\log Y^{0.55}=L+\log0.275$), and $1-\frac{2r}{\rho h'}\ge0.61$. Since $(h')_r\ge(h'-r)^r\ge(2.5k)^r$ and $k>10L$: $L^r/(h')_r\le25^{-\lfloor0.3k\rfloor}$. Thus $\sum_{k>H}\le2.2\sum_{k>10L}25^{-\lfloor0.3k\rfloor}=O(25^{-3L})=o(1)$. Remainder: as in §2 ($\le L^2$ shifts, $X^{o(1)}$ assignments, normalising factor $\le1/0.33$). $\square$

**Proposition 6.2 ($k>L^2$; PROVED, unconditional; replaces C7 second part).** $\#\{n\le X:\ \exists k>L^2,\ k<n,\ \omega(n-k)\ge3k+1\}\le X\exp(-(\log8)L^2+L+O(1))=o(M)$.

*Proof.* $\omega(n-k)\ge3k+1$ implies $2^{\omega(n-k)}\ge2\cdot8^k$. For fixed $k$, the number of $n\le X$ with this property is at most $\frac{1}{2\cdot8^{k}}\sum_{m\le X}2^{\omega(m)}\le\frac{X(1+\log X)}{2\cdot8^k}$, because $\sum_{m\le X}2^{\omega(m)}=\sum_{d\le X}\mu^2(d)\lfloor X/d\rfloor$. Sum over $k>L^2$: $\le X(1+\log X)8^{-L^2}$, and $\log X=e^L$. Since $\log8>\frac14$, this is $o(M)$ by Prop. 3.2. $\square$

---

## 7. Conclusion

**Proof of the Theorem.** Let $\mathcal G$ be the set of $p\in\Pi$ for which no shift $2\le k<n$ is violated. By Props. 3.1, 4.4 (shifts 2..23), 5.1, 5.2, 6.1, 6.2:
$$|\mathcal G|\ge M\Big[1-0.0244-\sum_{k=2}^{23}\frac{\texttt{Q2}}{U}-\frac{\texttt{tail2}/U+0.001}{0.77}-o(1)\Big]-X^{0.999+o(1)}=\big(1-0.915239-o(1)\big)M-X^{0.999+o(1)}$$
(**VERIFIED (script):** `TOTAL`$=0.025699+0.889541=0.915239<1$; consistency check by hand: $0.0244+0.001/0.77=0.0256987$). By Prop. 3.2, $M=X^{1-o(1)}$, so $|\mathcal G|\ge0.084\,M=X\exp(-(\frac14+o(1))L^2)$ for large $X$. For $p\in\mathcal G$, $n=p+1\in(X/2,X]$, $n-1$ is prime and $\omega(n-k)\le3k$ for all $2\le k<n$. $\blacksquare$

**REMARK (not part of the theorem, not refereed in detail): exponent $1/12$ — what the same argument would give.** Replace $a_k$ by $a_k'=\min(\lfloor L\rfloor,\,3k+1-\omega(k)-h_k)$. The numbers $a_k$ enter the proof only through: (1.1) $a_k+h_k\le3k+1-\omega(k)$ [used in (4.1)]; $0\le a_k\le L$ and $N=\sum a_k\le10L^2$ [used for the moduli, the number of assignments, and step (e) of Prop. 3.2]; and (1.2) [used only in the last two lines of Prop. 3.2]. The first two hold for $a_k'$. In place of (1.2), $a_k'=\min(3k,L)+O(\sqrt L)$, and the last step of Prop. 3.2 gives $\log(M/X)=-L^2\int_0^{1/3}I(3t)\,dt+o(L^2)=-(\frac1{12}+o(1))L^2$. The far range (§6) uses only that assigned primes lie in $(w,z]$ and that there are at most $H-1$ labels. So the same proof gives $X\exp(-(\frac1{12}+o(1))L^2)$ such $n$; I state it as a remark because the task fixes the theorem at $1/4$ and because $1/12$ has not been separately refereed. (It equals the heuristic $\varepsilon/4$ of the referee report, finding 6/9.)

### Honest list: what I did not verify, and what rests on what

1. **Scripts not executed by me** (tool refused). The numbers $0.0244$ (`loss`), $35.513$ (`budget`), the moment/Cantelli assertions, `CDF[7934]`, the 22 table entries summing to $0.889541$, `tail2`, `fixed`, `TOTAL` are taken from the README and the referee's rerun. What I did check by reading the code: that each of these quantities is an upper (resp. lower) bound for exactly the object the proof needs (§3.2, §4.3, §4.4, §5). I did **not** independently recompute any table entry; the referee's independent floating-point values ($0.7143/0.1515/0.0127/0.0007$; sum $0.8793$) are below the certified ones, as they must be.
2. **Hand checks** (not asserted in `cert_graded.py`/`cert_eps_grh.py`; done with a calculator-level computation, each with a margin far above the arithmetic precision used):
   - h1: $0.445e/1.822=0.66391<2/3$; $\log(q(2/3)^{1.822})=0.444686-0.738757=-0.294071<\log\frac34=-0.287682$; $5g^{20}=80.42$ (so `M(20)`$=80$). Needed for the term $4(3/4)^{80}$ on l.58, which the script adds without asserting these (they are asserted only in the 413-05 script, which its author reports not having executed).
   - h2: $\log q=\log1.5+\log1.04=0.405465+0.039221=0.444686<0.445$.
   - h3: $\log19.8-1+1/19.8=2.985682-1+0.050505=2.036187<2.037$.
   - h4: $\log g=\log1.149=0.138892$; $0.445/0.138892=3.2040<3.21$; $\log q/\log g=3.2017<5$ (coverage), $g^5=2.00263>q$.
   - h5: $q^{-16}=0.000813<0.001<q^{-15}=0.001268$; $5g^{15}=40.16$, so `M(15)`$=40$ (matches the constant 40 in `moment`).
   - h6: $5g^{11}=23.04$ (so $b(k)\le11$ for $k\le23$; also guaranteed by the script printing no "missing entries"); $5g^{24}>127$.
   - the sums in Props. 5.1 and 5.2.
   A 10-line exact-rational script would replace all of these; I recommend adding it.
3. **Imported without re-derivation:** Lemma 2.1 (GRH prime counts; textbook, and round 5 §1); Mertens with remainder, Chebyshev, Stirling; Le Cam's inequality and the Poisson–Poisson total variation bound; Cantelli; Panjer's recurrence.
4. **Asymptotic only.** No threshold $X_0$ is given; the argument needs at least $\log\log X>101$ and many "large $X$" steps (slacks $0.0003$ in h2 and $0.0008$ in h3 must dominate terms $O(L^6/\log X)$).
5. **Not claimed:** optimality of $1/4$ (see the Remark), any statement without GRH, or that $\varepsilon<1/3$ is out of reach in general (the README's limitation statement concerns this architecture only and is not used here).
6. No independent human or machine check of this file has been made.
