# Round 15: the $\varepsilon=1/3$ theorem of round 14 under a zero-free half-plane $Z(7/8)$ instead of GRH — written proof

**Read this first.**

1. **The deduction does not fail.** I found no step where "$Z(7/8)\Rightarrow$ Theorem" breaks. It does **not** go through by substituting a new lemma for Lemma 2.1 of `proof14.md`: the per-modulus statements of proof14 (Lemma 2.1, Lemma 2.2, the $O$-terms of Prop. 4.2 and (6.1) "uniformly in $d$") are **not** available under $Z(7/8)$ and are not proved here. They are replaced by statements about remainders **summed** over all forced divisors, shifts and assignments (§3). That is all the proof ever used.
2. The shell tool worked in this session, but no numerics were needed and none were run. No script, table entry or numerical constant of the round-14 certificate is touched (§4).
3. $Z(7/8)$ is an **external hypothesis** (an unrefereed 2026 manuscript). It is not assessed here. Everything below has the form "$Z(7/8)\Rightarrow\dots$" and carries no more certainty than $Z(7/8)$.
4. Three classical theorems are imported and **cited from memory** (§0, §5). Only their shape matters; the powers of $\log$ do not.
5. Status: written by AI, not read by a mathematician.

---

## 0. Statement, hypothesis, and what is proved / imported / unchanged

**Hypothesis $Z(\theta_0)$** ($\tfrac12\le\theta_0<1$). The Riemann zeta function $\zeta(s)$ and every Dirichlet $L$-function $L(s,\chi)$ — every modulus $q\ge1$, every character $\chi$ modulo $q$, primitive or not, principal or not — have no zero with $\mathrm{Re}\,s>\theta_0$.

(It is equivalent to ask this for $\zeta$ and for primitive $\chi$ only: an imprimitive $L(s,\chi)$ is $L(s,\chi^*)$ times finitely many factors $1-\chi^*(p)p^{-s}$, whose zeros lie on $\mathrm{Re}\,s=0$. What must not be missing is $\zeta$, i.e. the principal characters, and "all moduli with no exception".)

**Theorem 15 (PROVED, under $Z(7/8)$).** Assume $Z(7/8)$. Let $L=\log\log X$. For $X\to\infty$ there are at least
$$X\exp\!\big(-(\tfrac14+o(1))L^2\big)$$
integers $X/2<n\le X$ such that $n-1$ is prime and $\omega(n-k)\le3k$ for every $2\le k<n$.

The same proof works under $Z(\theta_0)$ for any fixed $\theta_0<1$ (Remark 3.6); $7/8$ enters only through $23/24<0.999$.

**Labels.**
- **PROVED ($Z$)**: proved in this file; the hypothesis enters only through Lemma A.
- **IMPORTED**: classical theorem, quoted.
- **UNCHANGED FROM proof14**: statement and proof are those of `erdos-413/round14/proof14.md`, which does not use GRH at that place.

**PROVED ($Z$) here:** Lemma A (§1), Lemma B (§2), Lemma T (aggregated transfer, §3.1), the multiplicity bounds Lemmas M1, M2, M3 (§3.3–3.5), Prop. 3.1′, Prop. 4.2′, (6.1′) (the three restated places), and Theorem 15 (§4).

**IMPORTED (all cited from memory; see §5 for what exactly was not re-checked):**
- (J1) *Truncated explicit formula.* For a primitive character $\chi$ modulo $q\ge3$ and $2\le T\le x$:
 $$\psi(x,\chi)=-\sum_{|\gamma|<T}\frac{x^\rho}{\rho}+\sum_{|\gamma|<1}\frac1\rho+O\big(xT^{-1}\log^2(qx)+\log^2(qx)\big),$$
 the sums over non-trivial zeros $\rho=\beta+i\gamma$ of $L(s,\chi)$ ($0<\beta<1$), implied constant absolute. Davenport, *Multiplicative Number Theory* (3rd ed.), ch. 19 (the formula after the evaluation of $b(\chi)$). For $\zeta$: $\psi(x)=x-\sum_{|\gamma|<T}x^\rho/\rho+O(xT^{-1}\log^2x+\log x)$, Davenport ch. 17.
- (J2) *Zero counting.* For primitive $\chi$ mod $q$ (and for $\zeta$ with $q=1$) and real $t$: the number of non-trivial zeros with $|\gamma-t|\le1$ is $\ll\log(q(|t|+2))$. Davenport ch. 15–16 (consequence of $N(T,\chi)$). *Functional equation* (Davenport ch. 9): for primitive $\chi$ mod $q\ge3$, if $\rho$ is a non-trivial zero of $L(s,\chi)$ then $1-\rho$ is a non-trivial zero of $L(s,\bar\chi)$.
- (J3) *Large sieve for primes (Vaughan).* For $x\ge2$, $R\ge1$:
 $$\sum_{r\le R}\frac r{\varphi(r)}\ \sideset{}{^*}\sum_{\chi\bmod r}\ \max_{y\le x}|\psi(y,\chi)|\ \ll\ \big(x+x^{5/6}R+x^{1/2}R^2\big)\log^{4}(Rx),$$
 $\sum^*$ over primitive characters, implied constant absolute, unconditional. Davenport ch. 28 (the inequality from which Bombieri–Vinogradov is deduced); also Iwaniec–Kowalski, *Analytic Number Theory*, §17 (Thm 17.4 in my memory). Any fixed power of $\log$ in place of $4$ serves equally.
- (J4) Chebyshev: $\psi(x)\le2x$, $0\le\psi(x)-\theta(x)\le c_1x^{1/2}$ ($x\ge1$); $\varphi(ab)\ge\varphi(a)\varphi(b)$.
- (I2), (I3) of proof14 (Mertens, Stirling, Le Cam, Cantelli, Panjer): used only inside the unchanged sections.

(I1) of proof14 (GRH prime counts) is **not** used.

**UNCHANGED FROM proof14** (I read the whole file; GRH is invoked only in Lemma 2.1, which is invoked only in the proof of Lemma 2.2, which is invoked only in the last line of Prop. 3.1, the last line of Prop. 4.2, and through "repeat the proof of Prop. 4.2" in (6.1)):
- §1 entire (parameters, blocks, reserves, sequence $\mathcal A$, assignments, Lemma 1.1, model, $\mu(\mathfrak a)$, $M$);
- §2: the Definition of congruence polynomial, mass, level, $\mathbb Ef$ (the two Lemmas and the table are replaced);
- §3.1, §3.2, and in §3.3 everything up to and including "*Main term*" (pointwise inequality, level, model expectation);
- §3.4 (Prop. 3.2, size of $M$);
- §4.1 (Lemma 4.1); §4.2 up to and including "*Main term*" and the level computation; §4.3 (Prop. 4.3, Cor. 4.3′);
- §4.4, §5 (Prop. 4.4, Lemma 5.0, Props. 5.1, 5.2, fixed term) except the one line bounding "Rem" in each;
- §6: Prop. 6.1 except the $O$-term of (6.1) and the last line; Prop. 6.2 (unconditional);
- §7 except the attribution of the remainder; all scripts and certified numbers.

**Notation.** $\mathrm{li}(y)=\int_2^y dt/\log t$ for $y\ge2$ (the additive constant is irrelevant: proof14 uses only $P=\mathrm{li}(X-1)-\mathrm{li}(X/2-1)$). For $q\ge1$, $(a,q)=1$:
$$E(y;q,a)=\pi(y;q,a)-\frac{\mathrm{li}(y)}{\varphi(q)},\qquad E^*(x;q)=\max_{2\le y\le x}\ \max_{(a,q)=1}|E(y;q,a)|,\qquad \psi^*(x,\chi)=\max_{y\le x}|\psi(y,\chi)|.$$
All other notation ($L,H,w,W,z,Y,\mathcal A,\mathfrak a,N,R_*,R_b,B,\mathcal P,P_0,\mu(\mathfrak a),M,\mathbb E,\dots$) is that of proof14 §1–§2.

---

## 1. Lemma A (pointwise bounds under $Z(\theta_0)$)

**Lemma A (PROVED ($Z$)).** Assume $Z(\theta_0)$. There is $C_A=C_A(\theta_0)$ such that for all $x\ge2$:

(a) for every $q\ge3$ and every **primitive** $\chi$ mod $q$: $\psi^*(x,\chi)\le C_A\,x^{\theta_0}\log^2(qx)$;

(b) $\max_{y\le x}|\psi(y)-y|\le C_A\,x^{\theta_0}\log^2x$;

(c) for every $q\ge1$ and every $\chi$ mod $q$ induced by the primitive character $\chi^*$ (conductor $r\mid q$; $\chi^*=1$, $r=1$ if $\chi$ is principal): $\max_{y\le x}|\psi(y,\chi)-\psi(y,\chi^*)|\le\log q\,\log x/\log2$;

(d) for every $q\ge1$ (**no hypothesis used in (d)**):
$$E^*(x;q)\ \le\ \frac1{\log2}\Big[\frac1{\varphi(q)}\sum_{\chi\ne\chi_0\bmod q}\psi^*(x,\chi^*)+\frac{\max_{y\le x}|\psi(y)-y|}{\varphi(q)}+\frac{2\log q\log x}{\log 2}+c_1x^{1/2}\Big]+3;$$

(e) consequently, for $1\le q\le x$: $E^*(x;q)\ll_{\theta_0}x^{\theta_0}\log^2x$.

*Proof.* (a) *Location of zeros.* Let $\chi$ be primitive mod $q\ge3$ and $\rho=\beta+i\gamma$ a non-trivial zero of $L(s,\chi)$. By $Z(\theta_0)$ for $\chi$, $\beta\le\theta_0$. By (J2), $1-\rho$ is a zero of $L(s,\bar\chi)$, and $\bar\chi$ is a Dirichlet character, so $Z(\theta_0)$ gives $1-\beta\le\theta_0$. Hence
$$1-\theta_0\le\beta\le\theta_0,\qquad |\rho|\ge\beta\ge1-\theta_0>0 .$$
(This is where imprimitive characters would fail — they have zeros on $\mathrm{Re}\,s=0$ — and why (a) is stated for primitive $\chi$ only. There is no exceptional-zero term: a real zero near $1$ is excluded by $Z$, and its mirror image near $0$ by the display.)

*Sums over zeros.* By (J2), the zeros with $|\gamma|<1$ number $\ll\log q$ and each has $1/|\rho|\le(1-\theta_0)^{-1}$; for an integer $1\le j<T$, the zeros with $j\le|\gamma|<j+1$ number $\ll\log(q(j+2))$ and each has $1/|\rho|\le1/j$. So for $T\ge2$
$$\sum_{|\gamma|<T}\frac1{|\rho|}\ \ll\ \frac{\log q}{1-\theta_0}+\sum_{1\le j<T}\frac{\log(q(j+2))}{j}\ \ll_{\theta_0}\ \log^2(qT).$$

*Conclusion of (a).* Let $2\le y\le x$ and apply (J1) at the point $y$ with $T=y$. Since $|y^\rho|=y^\beta\le y^{\theta_0}$,
$$|\psi(y,\chi)|\le y^{\theta_0}\sum_{|\gamma|<y}\frac1{|\rho|}+\sum_{|\gamma|<1}\frac1{|\rho|}+O(\log^2(qy))\ \ll_{\theta_0}\ y^{\theta_0}\log^2(qy)\le x^{\theta_0}\log^2(qx).$$
For $y<2$, $\psi(y,\chi)=0$. (If (J1) is read for $\psi_0$ — half weight at a prime power $y$ — the difference is $\le\log y$.) The bound is uniform in $q$; no relation between $q$ and $x$ is assumed.

(b) The same with the formula for $\zeta$ in (J1): every zero has $\beta\le\theta_0$ by $Z(\theta_0)$ and $|\gamma|>14$, so $\sum_{|\gamma|<y}1/|\rho|\ll\log^2y$ by (J2), and $|\psi(y)-y|\ll y^{\theta_0}\log^2y+\log^2y$ for $2\le y\le x$. For $y<2$ the left side is $\le2$.

(c) $\chi(n)=\chi^*(n)$ when $(n,q)=1$ and $\chi(n)=0$ otherwise, so $|\psi(y,\chi)-\psi(y,\chi^*)|\le\sum_{p\mid q}\sum_{p^j\le y}\log p\le\omega(q)\log y\le\log q\log y/\log2$.

(d) Fix $q$, $(a,q)=1$, and put $\Delta(t)=\theta(t;q,a)-t/\varphi(q)$, $\theta(t;q,a)=\sum_{p\le t,\,p\equiv a(q)}\log p$. Partial summation gives, for $y\ge2$,
$$\pi(y;q,a)=\frac{\theta(y;q,a)}{\log y}+\int_2^y\frac{\theta(t;q,a)}{t\log^2t}\,dt,\qquad \mathrm{li}(y)=\frac y{\log y}-\frac2{\log2}+\int_2^y\frac{dt}{\log^2t},$$
hence
$$E(y;q,a)=\frac{\Delta(y)}{\log y}+\int_2^y\frac{\Delta(t)}{t\log^2t}\,dt+\frac{2}{\varphi(q)\log2},\qquad |E(y;q,a)|\le\frac{\sup_{2\le t\le y}|\Delta(t)|}{\log2}+3,$$
because $\frac1{\log y}+\int_2^y\frac{dt}{t\log^2t}=\frac1{\log2}$. This needs the bound for $\Delta$ at **every** $t\le y$; that is why all statements carry a maximum over $y\le x$.

Next, $0\le\psi(t;q,a)-\theta(t;q,a)\le\psi(t)-\theta(t)\le c_1t^{1/2}$ by (J4), and by orthogonality of characters
$$\psi(t;q,a)-\frac t{\varphi(q)}=\frac1{\varphi(q)}\sum_{\chi\ne\chi_0}\bar\chi(a)\psi(t,\chi)+\frac{\psi(t,\chi_0)-t}{\varphi(q)} .$$
By (c), $|\psi(t,\chi)|\le\psi^*(x,\chi^*)+\log q\log x/\log2$ for $\chi\ne\chi_0$ and $|\psi(t,\chi_0)-t|\le|\psi(t)-t|+\log q\log x/\log2$. There are $\varphi(q)-1$ non-principal characters. Collecting gives (d), uniformly in $a$ and in $2\le t\le y\le x$.

(e) Insert (a), (b) in (d) with $r\le q\le x$: each $\psi^*(x,\chi^*)\le C_Ax^{\theta_0}\log^2(x^2)$. $\square$

**Remark 1.1 (Lemma A alone is not enough).** Substituting (e) for Lemma 2.1 in Lemma 2.2 of proof14 would give the remainder $\|f\|\,X^{7/8+o(1)}$ with masses $\|f\|$ up to $X^{0.499}$: larger than $X$. Pointwise, $Z(7/8)$ is useful only for moduli below $X^{1/8}$. The transfer must rest on an average over moduli (Lemma B), and the proof must be arranged so that only averages are needed (§3).

---

## 2. Lemma B (level $1/2$ on average, with an extra fixed modulus $W$ and a power saving)

**Lemma B (PROVED ($Z$)).** Assume $Z(\theta_0)$, $\tfrac12\le\theta_0<1$, and put $\delta_0=(1-\theta_0)/3$. For all $x\ge2$ and all integers $W\ge1$, $Q\ge1$ with $WQ\le x$:
$$\sum_{m\le Q}E^*(x;Wm)=\sum_{m\le Q}\ \max_{y\le x}\ \max_{(a,Wm)=1}\Big|\pi(y;Wm,a)-\frac{\mathrm{li}(y)}{\varphi(Wm)}\Big|\ \ll_{\theta_0}\ \frac{W}{\varphi(W)}\Big(x^{1-\delta_0}+W\,Q\,x^{1/2}\Big)\log^6x .$$
For $\theta_0=7/8$: $\ \ll\frac W{\varphi(W)}\big(x^{23/24}+WQx^{1/2}\big)\log^6x$, implied constant absolute.

There is no restriction on the shape of $W$ and no condition $Q\le x^{1/2-\epsilon}$; the statement is simply useless unless $W^2Q\le x^{1/2-\epsilon}$. There is **no** saving $1/\varphi(W)$: the factor in front is $W/\varphi(W)\ge1$, and $W$ appears once more inside.

*Proof.* Sum Lemma A(d) over $q=Wm$, $m\le Q$ (so $q\le x$). Four contributions.

**(T0) The terms $c_1x^{1/2}$, $3$ and $2\log q\log x/\log2$.** Per modulus $\ll x^{1/2}$ (as $\log^2x\ll x^{1/2}$); in total $\ll Qx^{1/2}$. This is of the size of the final bound and cannot be dropped.

**(T1) The principal character.** By Lemma A(b) and $\varphi(Wm)\ge\varphi(W)\varphi(m)$ (J4):
$$\sum_{m\le Q}\frac{\max_{y\le x}|\psi(y)-y|}{\varphi(Wm)}\le\frac{C_Ax^{\theta_0}\log^2x}{\varphi(W)}\sum_{m\le Q}\frac1{\varphi(m)}\ \ll\ x^{\theta_0}\log^3x .$$
Here and below, $\sum_{m\le Q}1/\varphi(m)\le2(1+\log Q)$: indeed $\frac1{\varphi(m)}=\frac1m\sum_{d\mid m}\frac{\mu^2(d)}{\varphi(d)}$, so the sum is $\le\sum_d\frac{\mu^2(d)}{d\varphi(d)}\sum_{j\le Q/d}\frac1j\le(1+\log Q)\prod_p\big(1+\frac1{p(p-1)}\big)<2(1+\log Q)$.

**(T3) Non-principal characters, grouped by conductor.** Every non-principal $\chi$ mod $q$ is induced by exactly one primitive $\chi^*$ of conductor $r\mid q$, $r>1$, and each primitive character of conductor $r\mid q$ induces exactly one character mod $q$. So
$$\Sigma:=\sum_{m\le Q}\frac1{\varphi(Wm)}\sum_{\chi\ne\chi_0\bmod Wm}\psi^*(x,\chi^*)=\sum_{1<r\le WQ}\mathsf w(r)\ \sideset{}{^*}\sum_{\chi\bmod r}\psi^*(x,\chi),\qquad \mathsf w(r)=\sum_{\substack{m\le Q\\ r\mid Wm}}\frac1{\varphi(Wm)} .$$

*The weight.* Let $g=(r,W)$. Since $(r/g,W/g)=1$: $r\mid Wm\iff(r/g)\mid m$. Write $m=(r/g)n$, $n\le Q$. By (J4) twice, $\varphi(W\cdot(r/g)\cdot n)\ge\varphi(W)\varphi(r/g)\varphi(n)$, so
$$\mathsf w(r)\le\frac{1}{\varphi(W)\,\varphi(r/g)}\sum_{n\le Q}\frac1{\varphi(n)}\le\frac{2(1+\log x)}{\varphi(W)\,\varphi(r/g)} .\tag{2.1}$$
Two consequences. Trivially ($\varphi\ge1$): $\mathsf w(r)\le2(1+\log x)$. And, since $(r/g)\mid r$ implies $\frac{r/g}{\varphi(r/g)}\le\frac r{\varphi(r)}$, and $g\le W$:
$$\frac1{\varphi(r/g)}=\frac gr\cdot\frac{r/g}{\varphi(r/g)}\le\frac Wr\cdot\frac r{\varphi(r)},\qquad\text{so}\qquad \mathsf w(r)\le2(1+\log x)\,\frac W{\varphi(W)}\cdot\frac1r\cdot\frac r{\varphi(r)} .\tag{2.2}$$
(The factor $r/\varphi(r)$ cannot be omitted — take $r$ coprime to $W$ with many small prime factors — and it is exactly the weight carried by (J3). The factor $W$ is the price of $g$ being possibly as large as $W$.)

*Range (i): $1<r\le R_0:=x^{\delta_0}$.* There are at most $\sum_{r\le R_0}\varphi(r)\le R_0^2$ primitive characters. Each has $\psi^*(x,\chi)\le4C_Ax^{\theta_0}\log^2x$ by Lemma A(a) ($r\le x$), and weight $\le2(1+\log x)$. Contribution:
$$\ll R_0^2\,x^{\theta_0}\log^3x=x^{\theta_0+2\delta_0}\log^3x=x^{1-\delta_0}\log^3x .$$

*Range (ii): $R_0<r\le WQ$.* Cut into dyadic ranges $R<r\le2R$, $R=2^jR_0$, $j\ge0$, $R<WQ$; there are at most $1+\log x/\log2$ of them. On such a range (2.2) gives $\mathsf w(r)\le2(1+\log x)\frac W{\varphi(W)}\frac1R\frac r{\varphi(r)}$, and (J3) with $2R\le2x$ gives
$$\sum_{R<r\le2R}\mathsf w(r)\sideset{}{^*}\sum_{\chi\bmod r}\psi^*(x,\chi)\ \ll\ \frac W{\varphi(W)}\cdot\frac{\log x}{R}\big(x+x^{5/6}R+x^{1/2}R^2\big)\log^4x=\frac W{\varphi(W)}\Big(\frac xR+x^{5/6}+x^{1/2}R\Big)\log^5x .$$
Summing over $j$: $\sum x/R\le2x/R_0$; the middle term is multiplied by the number of ranges; $\sum R\le2WQ$. Contribution of range (ii):
$$\ll\frac W{\varphi(W)}\Big(x^{1-\delta_0}+x^{5/6}\log x+WQ\,x^{1/2}\Big)\log^5x .$$

**Collecting.** $\theta_0\ge\frac12$ gives $\delta_0\le\frac16$, i.e. $x^{5/6}\le x^{1-\delta_0}$; also $x^{\theta_0}\le x^{1-\delta_0}$ and $W/\varphi(W)\ge1$, $W\ge1$. So (T0)+(T1)+(T3) $\ll\frac W{\varphi(W)}(x^{1-\delta_0}+WQx^{1/2})\log^6x$. The choice $\delta_0=(1-\theta_0)/3$ balances $\theta_0+2\delta_0=1-\delta_0$; for $\theta_0=\frac78$, $\delta_0=\frac1{24}$. $\square$

**Remark 2.1 (what Lemma B gives that Bombieri–Vinogradov does not).** A fixed power of $x$ is saved, and $W$ may be as large as a small power of $x$. Both are needed: the main term $M$ of the theorem is only $X^{1-o(1)}$ (smaller than $X/\log^AX$ for every $A$), and $W=\exp((1+o(1))L^{3/2})$ exceeds every power of $\log X$.

---

## 3. The aggregated transfer lemma (replacement for Lemmas 2.1–2.2 of proof14) and its three uses

### 3.1 Lemma T

Recall (UNCHANGED FROM proof14 §2): a *congruence polynomial* is $f(p)=\sum_jc_j1[p\equiv r_j\ (\mathrm{mod}\ D_j)]$, $D_j$ squarefree with all prime factors $>w$ (so $(D_j,W)=1$); $\mathbb Ef=\sum_jc_j1[(r_j,D_j)=1]/\varphi(D_j)$; the level is $\max_jD_j$. The representation as a list of terms is part of the data: repeated pairs $(D_j,r_j)$ are allowed and counted separately.

**Definition (multiplicity).** Let $\mathcal F=(f_i)_{i\in\mathcal I}$ be a finite family of congruence polynomials, $f_i=\sum_jc_{ij}1[p\equiv r_{ij}\ (D_{ij})]$. For an integer $D$ put
$$c_{\mathcal F}(D)=\sum_{(i,j):\ D_{ij}=D}|c_{ij}|,\qquad c_{\mathcal F}=\max_Dc_{\mathcal F}(D),\qquad Q_{\mathcal F}=\max_{i,j}D_{ij}\ \ (\text{the level of the family}).$$

**Lemma T (aggregated transfer; PROVED ($Z$) — the first inequality is unconditional).** Let $\mathcal F$ be a finite family of congruence polynomials with $Q_{\mathcal F}<X/2-1$ and $WQ_{\mathcal F}\le X$. For $i\in\mathcal I$ put
$$\mathrm{Rem}(f_i)=\Big|\sum_{p\in\mathcal A}f_i(p)-P_0\,\mathbb Ef_i\Big| .$$
Then
$$\sum_{i\in\mathcal I}\mathrm{Rem}(f_i)\ \le\ 2\,c_{\mathcal F}\sum_{D\le Q_{\mathcal F}}E^*(X;WD),$$
and, under $Z(7/8)$,
$$\sum_{i\in\mathcal I}\mathrm{Rem}(f_i)\ \ll\ c_{\mathcal F}\cdot\frac W{\varphi(W)}\Big(X^{23/24}+W\,Q_{\mathcal F}\,X^{1/2}\Big)\log^6X .$$

*Proof.* $\mathcal A$ is the set of primes $p$ with $X/2-1<p\le X-1$ and $p\equiv-1\ (W)$. Take one term $1[p\equiv r\ (D)]$, $D\le Q_{\mathcal F}$. By the Chinese remainder theorem ($(W,D)=1$) the two congruences are one class $a$ modulo $q=WD$, so
$$\sum_{p\in\mathcal A}1[p\equiv r\ (D)]=\pi(X-1;q,a)-\pi(X/2-1;q,a).$$
If $(r,D)=1$ then $(a,q)=1$ ($-1$ is a unit mod $W$), $\varphi(q)=\varphi(W)\varphi(D)$, and the right side equals $\frac{P}{\varphi(W)\varphi(D)}+E(X-1;q,a)-E(X/2-1;q,a)$, where $\frac P{\varphi(W)\varphi(D)}=P_0\,\mathbb E\,1[p\equiv r\ (D)]$. So the term deviates from its model value by at most $2E^*(X;WD)$. If $(r,D)>1$, a prime in the class is divisible by a prime factor of $D$, hence is $\le D<X/2-1$ and not in $\mathcal A$: the count is $0$, and so is the model value; deviation $0$.

By the triangle inequality $\mathrm{Rem}(f_i)\le\sum_j|c_{ij}|\cdot2E^*(X;WD_{ij})$. Sum over $i$ and group the pairs $(i,j)$ by the value $D=D_{ij}$:
$$\sum_i\mathrm{Rem}(f_i)\le2\sum_{D\le Q_{\mathcal F}}c_{\mathcal F}(D)\,E^*(X;WD)\le2c_{\mathcal F}\sum_{D\le Q_{\mathcal F}}E^*(X;WD).$$
(Extending the sum to all $D\le Q_{\mathcal F}$ only adds non-negative terms.) The second claim is Lemma B with $x=X$, $Q=Q_{\mathcal F}$, $m=D$. $\square$

**Remarks 3.1.**
1. *Two endpoints, no short intervals.* The dyadic range of $p$ is a difference of two initial segments, $y=X-1$ and $y=X/2-1$; the maximum over $y\le X$ in Lemma B covers both.
2. *What is averaged.* The averaged variable $m$ of Lemma B is the **whole** modulus $D$ of a monomial: assigned primes, Bonferroni primes, the forced divisor $d$ and the Selberg modulus $[a,b]$. Only the fixed number $W=\prod_{\ell\le w}\ell$ plays the role of "$W$". **The forced divisor $d$ must never be put into $W$**: that would mean one application of Lemma B per $d$, each costing $X^{23/24}$, and there are up to $Y^{0.84}=X^{0.42}$ values of $d$.
3. *Assigned primes vary with the assignment.* This is harmless in Lemma T because the assigned primes are part of $D$ and the assignment is recovered from $D$ together with a bounded amount of extra data per prime (Lemmas M1–M3). (An alternative is to apply Lemma B once per assignment with $W'=W\prod_{\ell\in\cup A_k}\ell\le e^{2w}X^{10/L^3}$; Lemma B allows any $W'$ and this also works, costing $W'^2=X^{o(1)}$ and the number $X^{o(1)}$ of assignments. It is not used below.)
4. Lemma T gives no information about an individual $\mathrm{Rem}(f_i)$ beyond $\mathrm{Rem}(f_i)\le\sum_{i'}\mathrm{Rem}(f_{i'})$.

### 3.2 Standing estimates (all from proof14 §1–§2; UNCHANGED)

$\log X=e^L$. $W\le e^{2w}=e^{2L^{3/2}}$. $z=X^{1/L^5}$. $N=\sum_ka_k\le10L^2$, $R_*=2\lceil100L^2\rceil\le200L^2+2$, hence
$$z^{N+R_*}\le X^{(210L^2+2)/L^5}\le X^{211/L^3}.\tag{3.1}$$
A squarefree $D\le X$ has fewer than $L^5$ prime factors $>z$ (their product is $\le X=z^{L^5}$). $H=\lceil10L\rceil$, $B=O(\log L)$, $\sum_bR_b=O(HB)=O(L\log L)$, $|F_\ell|\le H-1$ and $m(\ell)\le H-1$ for every prime in play. Consequently any quantity of the form
$$L^{O(1)}\cdot(H+4)^{2(L^5+O(L^2))}=\exp\big(O(L^5\log L)\big)=X^{O(L^5\log L/e^{L})}\tag{3.2}$$
is $X^{o(1)}$, **uniformly** (it depends on $X$ only).

For an assignment $\mathfrak a$ write $P_{\mathfrak a}=\prod_{\ell\in\cup_kA_k}\ell$; it has exactly $N$ prime factors, all in $(w,z]$.

### 3.3 Use 1: the block Bonferroni lower bound (Prop. 3.1)

*The family.* $\mathcal F_1=(f_{\mathfrak a})_{\mathfrak a}$, one polynomial per assignment, where (proof14 §3.3)
$$f_{\mathfrak a}=J_{\mathfrak a}\Big(\prod_iU_i-\sum_iD_i\prod_{j\ne i}U_j\Big),\qquad i\in\{*\}\cup\{b\},$$
expanded as in proof14: a **monomial** of $f_{\mathfrak a}$ is given by
- a term index $\tau\in\{0\}\cup\{*\}\cup\{b\}$ ($\tau=0$ for $\prod_iU_i$, $\tau=i$ for $D_i\prod_{j\ne i}U_j$): at most $B+2$ values;
- for each index $i$ a set $T_i\subset\mathcal Q_i$ with $|T_i|\le R_i$ ($|T_i|=R_i$ if $i=\tau$);
- for each $\ell\in\bigcup_iT_i$ a class $c_\ell\in F_\ell$.

Its value is $\pm J_{\mathfrak a}\prod_{\ell\in\cup T_i}1[p\equiv c_\ell\ (\ell)]$, the indicator of a single residue class modulo
$$D=P_{\mathfrak a}\cdot\prod_{\ell\in\cup_iT_i}\ell ,$$
with coefficient $\pm1$. ($J_{\mathfrak a}$ is one congruence modulo $P_{\mathfrak a}$; the sets $\mathcal Q_*(\mathfrak a)$, $\mathcal P_b$, $\bigcup A_k$ are pairwise disjoint, so $D$ is squarefree with all prime factors $>w$.)

**Lemma M1 (PROVED, elementary).** (i) $Q_{\mathcal F_1}\le X^{0.49325+211/L^3}$. (ii) $c_{\mathcal F_1}\le(B+2)H^{2\cdot211L^2}=\exp(O(L^2\log L))=X^{o(1)}$ for large $X$.

*Proof.* (i) $D\le z^{N+R_*}\prod_by_b^{R_b}\le X^{211/L^3}X^{0.49325}$ by (3.1) and (3.7) of proof14.

(ii) Fix an integer $D$. We bound the number of pairs (assignment $\mathfrak a$, monomial of $f_{\mathfrak a}$) with modulus $D$; each has coefficient $\pm1$. Such a pair determines a *role map* $\sigma$ on the set of primes dividing $D$:
$$\sigma(\ell)=k\ \text{ if }\ell\in A_k\ (2\le k\le H),\qquad\sigma(\ell)=\mathrm{bon}\ \text{ if }\ell\in\textstyle\bigcup_iT_i .$$
Conversely the pair is determined by $(\sigma,\tau,(c_\ell)_{\sigma(\ell)=\mathrm{bon}})$:
- $A_k=\sigma^{-1}(k)$ for every $k$ — **the whole assignment**, because every assigned prime of $\mathfrak a$ divides $P_{\mathfrak a}\mid D$ and no other prime of $D$ is assigned;
- $T_i=\sigma^{-1}(\mathrm{bon})\cap\mathcal Q_i$ (the index $i$ of a Bonferroni prime is determined by the prime: $i=*$ if $\ell\le z$, $i=b$ if $\ell\in\mathcal P_b$);
- $\tau$ and the classes are given.

The number of triples is at most $H^{\omega(D)}\cdot(B+2)\cdot(H-1)^{\omega(D)}$ ($H-1$ labels plus "bon"; at most $H-1$ classes per prime). Finally $\omega(D)\le N+R_*+\sum_bR_b\le211L^2$ for large $X$. $\square$

**Proposition 3.1′ (PROVED ($Z(7/8)$); replaces Prop. 3.1).** $|\Pi|\ge(1-0.0244-o(1))M-X^{0.99325+o(1)}$.

*Proof.* UNCHANGED FROM proof14 up to the last line: for every $\mathfrak a$, pointwise on $\mathcal A$, $1_{\Pi_{\mathfrak a}}\ge f_{\mathfrak a}$, and $\mathbb Ef_{\mathfrak a}\ge(1-0.0244-o(1))\mu(\mathfrak a)$ uniformly in $\mathfrak a$. Hence
$$|\Pi_{\mathfrak a}|\ge\sum_{p\in\mathcal A}f_{\mathfrak a}(p)\ge P_0\,\mathbb Ef_{\mathfrak a}-\mathrm{Rem}(f_{\mathfrak a})\ge(1-0.0244-o(1))P_0\mu(\mathfrak a)-\mathrm{Rem}(f_{\mathfrak a}).$$
Sum over $\mathfrak a$ (the sets $\Pi_{\mathfrak a}$ are disjoint, $\sum_{\mathfrak a}P_0\mu(\mathfrak a)=M$): $|\Pi|\ge(1-0.0244-o(1))M-\sum_{\mathfrak a}\mathrm{Rem}(f_{\mathfrak a})$. By Lemma T and Lemma M1 (the conditions $Q_{\mathcal F_1}<X/2-1$, $WQ_{\mathcal F_1}\le X$ hold for large $X$):
$$\sum_{\mathfrak a}\mathrm{Rem}(f_{\mathfrak a})\ll X^{o(1)}\cdot e^{2L^{3/2}}\Big(X^{23/24}+e^{2L^{3/2}}X^{0.49325+211/L^3}X^{1/2}\Big)\log^6X=X^{0.99325+o(1)},$$
since $23/24=0.9583\ldots<0.99325$. $\square$

(The number of assignments does not appear as a separate factor: it is inside $c_{\mathcal F_1}$.)

### 3.4 Use 2: the Selberg bound with a forced divisor (Prop. 4.2), summed over $d$, $k$, $\mathfrak a$

*The index set.* $\mathcal I_2$ is the set of triples $(k,\mathfrak a,d)$ with $2\le k\le H$, $\mathfrak a$ an assignment, $d$ squarefree with all prime factors $>z$, $d=Y^{t}$ with $0\le t\le0.84$, and no prime factor of $d$ in a block $b\ge b(k)$. ($d=1$ is included. For the triples excluded by the last condition the left side of Prop. 4.2 is $0$ by (P3) and no polynomial is needed.)

*The family.* $\mathcal F_2=(f_{k,\mathfrak a,d})_{(k,\mathfrak a,d)\in\mathcal I_2}$ with (proof14 §4.2)
$$f_{k,\mathfrak a,d}=J_{\mathfrak a}\cdot U_*\cdot1[p\equiv k-1\ (d)]\cdot\Big(\sum_e\lambda_e\chi_e\Big)^2,$$
$\lambda=\lambda^{(d)}$ supported on squarefree $e\le R=Y^{(0.998-t)/2}$ composed of primes of $\mathcal P'=\mathcal P\setminus\{\ell\mid d\}$, $|\lambda_e|\le1$ (proved in proof14, (4.2) and the line after). Expansion: $(\sum\lambda_e\chi_e)^2=\sum_{a,b}\lambda_a\lambda_b\chi_{[a,b]}$ and $\chi_{[a,b]}=\prod_{\ell\mid[a,b]}\sum_{c=1}^{m(\ell)}1[p\equiv c\ (\ell)]$. A **monomial** of $f_{k,\mathfrak a,d}$ is given by
- $T\subset\mathcal Q_*(\mathfrak a)$, $|T|\le R_*$, and a class $c_\ell\in\{1,\dots,H-1\}$ for each $\ell\in T$;
- an ordered pair $(a,b)$ in the support of $\lambda$, and a class $c_\ell\in\{1,\dots,m(\ell)\}$ for each $\ell\mid[a,b]$.

It is $(-1)^{|T|}\lambda_a\lambda_b$ times the indicator of one residue class modulo
$$D=P_{\mathfrak a}\cdot\prod_{\ell\in T}\ell\cdot d\cdot[a,b],$$
squarefree with all prime factors $>w$ (the four factors involve pairwise disjoint sets of primes, as noted in proof14). The coefficient has absolute value $\le1$.

**Lemma M2 (PROVED, elementary).** (i) $Q_{\mathcal F_2}\le X^{0.499+211/L^3}$. (ii) $c_{\mathcal F_2}\le H\,(H+4)^{2(L^5+211L^2)}=\exp(O(L^5\log L))=X^{o(1)}$.

*Proof.* (i) $D\le z^{N+R_*}\cdot d\cdot R^2\le X^{211/L^3}\,Y^{t}\,Y^{0.998-t}=X^{211/L^3+0.499}$.

(ii) Fix $D$. A pair (index $(k,\mathfrak a,d)\in\mathcal I_2$, monomial) with modulus $D$ determines the shift $k$ and a role map $\sigma$ on the primes of $D$ with values in
$$\{2,\dots,H\}\ (\ell\in A_j),\quad\mathrm{bon}\ (\ell\in T),\quad\mathrm{forced}\ (\ell\mid d),\quad\mathrm{sa}\ (\ell\mid a,\ \ell\nmid b),\quad\mathrm{sb}\ (\ell\mid b,\ \ell\nmid a),\quad\mathrm{sab}\ (\ell\mid(a,b)),$$
that is $H+4$ roles, and a class $c_\ell$ for each prime with role bon, sa, sb or sab. Conversely $(k,\sigma,(c_\ell))$ determines everything: $A_j=\sigma^{-1}(j)$ (the whole assignment, as in Lemma M1), $T=\sigma^{-1}(\mathrm{bon})$, $d=\prod_{\sigma(\ell)=\mathrm{forced}}\ell$, $a=\prod_{\sigma(\ell)\in\{\mathrm{sa,sab}\}}\ell$, $b=\prod_{\sigma(\ell)\in\{\mathrm{sb,sab}\}}\ell$; then $R$, $\mathcal P'$ and the weights $\lambda^{(d)}$ are determined by $d$, so the coefficient is determined. Hence the number of pairs is at most
$$(H-1)\cdot(H+4)^{\omega(D)}\cdot(H-1)^{\omega(D)},$$
each with coefficient of absolute value $\le1$. Finally $\omega(D)<L^5+N+R_*\le L^5+211L^2$ (§3.2: fewer than $L^5$ primes above $z$; the primes $\le z$ of $D$ are those of $P_{\mathfrak a}$ and $T$). Apply (3.2). $\square$

**Proposition 4.2′ (PROVED ($Z(7/8)$); replaces Prop. 4.2).** For every $(k,\mathfrak a,d)\in\mathcal I_2$,
$$\#\{p\in\Pi_{\mathfrak a}:\ d\mid n-k\}\ \le\ \frac{(1+o(1))\,P_0\,\mu(\mathfrak a)}{\varphi(d)\,F_X\big(18(0.998-t)\big)}+\mathrm{Rem}_2(k,\mathfrak a,d),\qquad \mathrm{Rem}_2(k,\mathfrak a,d):=\mathrm{Rem}(f_{k,\mathfrak a,d})\ge0,$$
with the $o(1)$ uniform in $k,\mathfrak a,d$, and
$$\boxed{\ \sum_{(k,\mathfrak a,d)\in\mathcal I_2}\mathrm{Rem}_2(k,\mathfrak a,d)\ \le\ X^{0.999+o(1)}\ }\tag{3.3}$$
For $2\le k\le H$, $d$ squarefree with all prime factors $>z$, $d\le Y^{0.84}$ and $(k,\mathfrak a,d)\notin\mathcal I_2$, the left side is $0$; put $\mathrm{Rem}_2=0$ there.

*Proof.* UNCHANGED FROM proof14: the pointwise inequality $1_{\Pi_{\mathfrak a}}1[d\mid n-k]\le f_{k,\mathfrak a,d}$ on $\mathcal A$ and the bound $\mathbb Ef_{k,\mathfrak a,d}\le\frac{(1+o(1))\mu(\mathfrak a)}{\varphi(d)F_X(18(0.998-t))}$. Hence the left side is $\le\sum_{p\in\mathcal A}f\le P_0\mathbb Ef+\mathrm{Rem}(f)$. For (3.3), Lemma T and Lemma M2:
$$\sum_{\mathcal I_2}\mathrm{Rem}_2\ll X^{o(1)}e^{2L^{3/2}}\Big(X^{23/24}+e^{2L^{3/2}}X^{0.499+211/L^3}X^{1/2}\Big)\log^6X=X^{0.999+o(1)}.\qquad\square$$

Nothing is claimed about an individual $\mathrm{Rem}_2(k,\mathfrak a,d)$. (Under GRH proof14 had $\mathrm{Rem}_2\ll X^{1/2+o(1)}Y^{0.998-t}$ for each $d$ and then summed $\sum_{d\le Y}Y^{0.998}/d$; the total is the same $X^{0.999+o(1)}$.)

### 3.5 Use 3: the far range, (6.1)

*The index set.* $\mathcal I_3$ is the set of triples $(k,\mathfrak a,d)$ with $H<k\le L^2$, $\mathfrak a$ an assignment, $d$ squarefree with $\omega(d)=\lfloor0.3k\rfloor$, every prime factor of $d$ free (i.e. $>w$ and not in $\bigcup_jA_j$), $d=Y^{t_d}$ with $t_d<0.55$, and such that for every $\ell\mid d$ the class $k-1\bmod\ell$ is non-zero and not forbidden by (P2)/(P3). (For the other $d$ the left side of (6.1) is $0$, as shown in proof14.)

*The family.* $\mathcal F_3=(f^{\rm far}_{k,\mathfrak a,d})_{\mathcal I_3}$,
$$f^{\rm far}_{k,\mathfrak a,d}=J_{\mathfrak a}\cdot U_*^{(d)}\cdot1[p\equiv k-1\ (d)]\cdot\Big(\sum_e\lambda_e\chi_e\Big)^2,$$
$U_*^{(d)}$ the Bonferroni polynomial (even order $R_*$) of $\mathcal Q_*(\mathfrak a)\setminus\{\ell\mid d\}$, $\lambda$ as before with $\mathcal P'=\mathcal P\setminus\{\ell\mid d\}$, $R=Y^{(0.998-t_d)/2}$. Monomials and moduli $D=P_{\mathfrak a}\prod_{T}\ell\cdot d\cdot[a,b]$ exactly as in §3.4. The only differences: $d$ may now contain primes $\le z$ (free primes in $(w,z]$), at most $\omega(d)\le0.3L^2$ of them, and the shift ranges up to $L^2$.

**Lemma M3 (PROVED, elementary).** (i) $Q_{\mathcal F_3}\le X^{0.499+211/L^3}$. (ii) $c_{\mathcal F_3}\le L^2(H+4)^{2(L^5+212L^2)}=X^{o(1)}$.

*Proof.* (i) $D\le z^{N+R_*}\cdot d\cdot R^2\le X^{211/L^3}Y^{t_d}Y^{0.998-t_d}$ (the whole of $d$ is counted as $Y^{t_d}$, whatever the size of its prime factors). (ii) As in Lemma M2: $(k,\sigma,(c_\ell))$ determines the index and the monomial; $k$ has at most $L^2$ values; the roles are the same $H+4$; classes $\le H-1$ per prime. $\omega(D)<L^5+N+R_*+0.3L^2\le L^5+212L^2$. Apply (3.2). $\square$

**(6.1′) (PROVED ($Z(7/8)$); replaces (6.1)).** For $(k,\mathfrak a,d)\in\mathcal I_3$:
$$\#\{p\in\Pi_{\mathfrak a}:d\mid n-k\}\le\frac{(1+o(1))P_0\mu(\mathfrak a)}{0.77}\prod_{\ell\mid d}\frac1{\ell-H}+\mathrm{Rem}_3(k,\mathfrak a,d),\qquad \sum_{(k,\mathfrak a,d)\in\mathcal I_3}\mathrm{Rem}_3(k,\mathfrak a,d)\le X^{0.999+o(1)},\tag{3.4}$$
where $\mathrm{Rem}_3=\mathrm{Rem}(f^{\rm far}_{k,\mathfrak a,d})$. *Proof.* Pointwise inequality and model expectation UNCHANGED FROM proof14 §6; the sum of remainders by Lemma T and Lemma M3, computed as in (3.3). $\square$

**Remark 3.6 (one family; other $\theta_0$).** $\mathcal F=\mathcal F_1\cup\mathcal F_2\cup\mathcal F_3$ is the family of **all** polynomials used in the proof; $c_{\mathcal F}\le c_{\mathcal F_1}+c_{\mathcal F_2}+c_{\mathcal F_3}=X^{o(1)}$, $Q_{\mathcal F}\le X^{0.499+211/L^3}$, and one application of Lemma T gives the total $X^{0.999+o(1)}$. Under $Z(\theta_0)$ with a different fixed $\theta_0<1$ the total is $X^{\max(0.999,\,1-(1-\theta_0)/3)+o(1)}$, still a power saving, and everything below is unchanged.

---

## 4. Conclusion: the changes to proof14.md, and why no constant changes

### 4.1 List of changes

1. **Title, Theorem, labels.** "conditional on GRH" $\to$ "conditional on $Z(7/8)$"; "PROVED (GRH)" $\to$ "PROVED ($Z(7/8)$)". Import (I1) is deleted; (J1)–(J4) are added.
2. **§2.** Delete Lemma 2.1 and the parenthesis after it (in particular the sentence "we need each individual modulus" — the proof does not). Replace Lemma 2.2 by Lemma T (with Lemmas A, B). In the remainder table delete the column "mass" and the per-object entries; the three rows become: $\sum_{\mathfrak a}\mathrm{Rem}(f_{\mathfrak a})\le X^{0.99325+o(1)}$ (Lemma M1); $\sum_{\mathcal I_2}\mathrm{Rem}_2\le X^{0.999+o(1)}$ (Lemma M2); $\sum_{\mathcal I_3}\mathrm{Rem}_3\le X^{0.999+o(1)}$ (Lemma M3). The last paragraph of §2 (list of absorbed $X^{o(1)}$ factors) is replaced by §3.2 above; it now bounds multiplicities per modulus, not masses.
3. **Prop. 3.1.** Statement unchanged. Last line of the proof: "per $\mathfrak a$ remainder $X^{0.99325+o(1)}$, then sum over $X^{o(1)}$ assignments" $\to$ Prop. 3.1′ (remainder **summed over $\mathfrak a$**). The paragraph "*Mass*" is no longer needed.
4. **Prop. 4.2.** The displayed remainder "$O(X^{1/2+o(1)}Y^{0.998-t})$, uniformly in $k,\mathfrak a,d$" changes from **per $d$** to **summed over $(k,\mathfrak a,d)$**: Prop. 4.2′ with (3.3). The main term remains uniform in $k,\mathfrak a,d$. The paragraph "*Remainder*" (mass) is replaced by Lemma M2.
5. **Prop. 4.4, (4.4).** In the derivation of (4.4) one multiplies Prop. 4.2′ by $(\rho-t_d)\in[0,1]$, sums over $d$ (with $\omega(d)=r$, $P^-(d)>Y^{E_k}$, $t_d<\rho\le0.8384$; all such $(k,\mathfrak a,d)$ have $d\le Y^{0.84}$ with prime factors $>z$) and over $\mathfrak a$, and divides by $\binom hr(\rho-\frac{2r}h)\ge\frac1{3600\cdot64}$. So
 $$\mathrm{Rem}\ \text{in (4.4) for shift }k\ \le\ 230400\sum_{\mathfrak a}\sum_d\mathrm{Rem}_2(k,\mathfrak a,d),$$
 and the line "${\rm Rem}\ll X^{1/2+o(1)}X^{o(1)}\sum_{d\le Y}Y^{0.998}/d$" is replaced by: "by (3.3), $\le X^{0.999+o(1)}$, even after summing over all $k\le H$". For each $k$ one fixed pair $(r,C)$ is used, so each triple $(k,\mathfrak a,d)$ occurs at most once.
6. **Lemma 5.0, Props. 5.1, 5.2.** Same change. The normalising factor is $\big[\binom hr\rho(1-\frac{40r}{11h})\big]^{-1}\le\frac{11h}{\rho}=20h\le20(101+\sqrt H)$ (since $11h-40r\ge1$), times the weight $\le\rho$: $\mathrm{Rem}\le11h_k\sum_{\mathfrak a}\sum_d\mathrm{Rem}_2(k,\mathfrak a,d)$ with $t_d<0.55$. Summed over $24\le k\le H$: $\le O(\sqrt L)\cdot X^{0.999+o(1)}$ by (3.3). In Prop. 5.1 the justification of the value $1$ ("Prop. 4.2 with $d=1$") now reads: $\sum_{\mathfrak a}|\Pi_{\mathfrak a}|\le(1+o(1))M/F_X(17.964)+\sum_{\mathfrak a}\mathrm{Rem}_2(k,\mathfrak a,1)$, and $(k,\mathfrak a,1)\in\mathcal I_2$.
7. **(6.1) and Prop. 6.1.** The $O$-term of (6.1) changes from **per $d$** to **summed over $(k,\mathfrak a,d)$**: (6.1′) with (3.4). In the summation the weight is $(\rho-t_d)_+\le\rho$ and the normalising factor is $\le1/0.33$, so the total remainder of Prop. 6.1 is $\le\frac{0.55}{0.33}\sum_{\mathcal I_3}\mathrm{Rem}_3\le X^{0.999+o(1)}$. Statement of Prop. 6.1 unchanged.
8. **Prop. 6.2.** No change (unconditional).
9. **§7.** The final display
 $$|\mathcal G|\ge\big(1-0.915239-o(1)\big)M-X^{0.999+o(1)}$$
 is unchanged; the term $X^{0.999+o(1)}$ is now $\sum_{\mathcal F_1}\mathrm{Rem}+O(L)\big(\sum_{\mathcal I_2}\mathrm{Rem}_2+\sum_{\mathcal I_3}\mathrm{Rem}_3\big)$. By Prop. 3.2 (UNCHANGED), $M=X\exp(-(\frac14+o(1))L^2)=X^{1-o(1)}$ because $L^2=o(\log X)$; so $X^{0.999+o(1)}/M\le X^{-0.001+o(1)}\to0$ and $|\mathcal G|\ge0.084\,M=X\exp(-(\frac14+o(1))L^2)$. This proves Theorem 15. $\blacksquare$

**Displayed remainders that change from "per object" to "summed":** Lemma 2.2 (per polynomial $\to$ family); Prop. 3.1 proof (per $\mathfrak a\to$ over $\mathfrak a$); Prop. 4.2 (per $(k,\mathfrak a,d)\to$ over all); (6.1) (per $(k,\mathfrak a,d)\to$ over all). **Displayed remainders that do not change** (they were already sums): Prop. 3.1 statement, Prop. 4.4, Lemma 5.0, Props. 5.1, 5.2, Prop. 6.1, §7.

### 4.2 Why no numerical constant of the certificate changes

- The sieve parameters are untouched: block structure ($q,g,m_b,R_b$), the Selberg support $R=Y^{(0.998-t)/2}$ (level $0.998$ in $Y$-units, i.e. $X^{0.499}$), $\rho$, the grid $1/3600$, the Cantelli shift $0.13$. Lemma B reaches level $X^{1/2-\epsilon}$ for every $\epsilon>0$ (given $W=X^{o(1)}$), so the level $X^{0.499+o(1)}$ that GRH was used for is still available — on average, which suffices.
- Every certified number is a statement about the **unit model** or about real-variable inequalities: `loss` $<0.0244$ and `budget` $<35.513$ (§3.2), the moment/Cantelli assertions and the `CDF` table (Prop. 4.3), `Q2` (Prop. 4.4), `tail2`, `fixed`, `TOTAL` $=0.915239$. None involves the distribution of primes in progressions; they are reached before any remainder is estimated. The model expectations $\mathbb Ef$ and the density $1/(\ell-1)$ on unit classes are the same, because the main term of Lemma T is the same $P_0\,\mathbb Ef$ as in Lemma 2.2.
- The hypothesis enters only through the total remainder, which is $X^{0.999+o(1)}=o(M)$ in both versions and is absorbed by the $o(1)$ in $(1-0.915239-o(1))M$.
- The hand checks h1–h6 and the sums of Props. 5.1–5.2 are untouched for the same reason.

So `cert_graded.py`, `cert_eps_grh.py`, `check_extra_round14.py` certify Theorem 15 exactly as they certify the GRH theorem. The Remark on exponent $1/12$ in proof14 §7 transfers in the same way (same families, same multiplicity bounds: only $0\le a_k\le L$, $N\le10L^2$ were used); like there, it is not claimed as a theorem.

---

## 5. Honest list

**Hypothesis.**
1. $Z(7/8)$ is assumed, not examined. I did not see the manuscript. The deduction needs it in full generality: $\zeta$ **and** all primitive characters of **all** moduli, no exceptional characters, no restriction on the modulus or on the height of zeros. If the manuscript proves less (e.g. excludes $\zeta$, or real characters, or has a $q$-dependent region), Lemma A fails at the corresponding place and the deduction is not established.

**Citations from memory (not re-checked against the books in this session).**
2. (J1): the exact form of Davenport's ch. 19 formula, in particular that after evaluating $b(\chi)$ the only non-negligible extra term is $\sum_{|\gamma|<1}1/\rho$, with error $O(xT^{-1}\log^2(qx)+\log^2(qx))$ uniform in $q$, for $2\le T\le x$ and all real $x\ge2$ (Davenport treats non-integer $x$ with an extra term involving the distance to the nearest prime power; I use the formula at $\lfloor y\rfloor$ or absorb $O(\log y)$). Chapter number for $\zeta$ (17).
3. (J2): the local zero count $\ll\log(q(|t|+2))$ and the chapter numbers (15/16); the functional-equation symmetry $\rho\mapsto1-\rho$ between $\chi$ and $\bar\chi$ (ch. 9). Also the fact, used implicitly, that for primitive $\chi$ the non-trivial zeros are exactly the zeros in $0<\mathrm{Re}\,s<1$.
4. (J3): the statement with weight $r/\varphi(r)$, with $\max_{y\le x}$ **inside** the character sum, valid for all $R\ge1$, and the exponent $4$ of the logarithm ($\log^3$ or $\log^4$; irrelevant). The theorem number 17.4 in Iwaniec–Kowalski is from memory and may be wrong; the attribution to Vaughan and Davenport ch. 28 I am confident of.
5. (J4): $\psi(x)-\theta(x)\ll x^{1/2}$ and $\varphi(ab)\ge\varphi(a)\varphi(b)$ are elementary; not re-derived.

**Not re-verified here.**
6. Everything labelled UNCHANGED FROM proof14: I read the whole of proof14.md to locate every use of Lemma 2.1/2.2 (confirmed also by a text search: only the proof of Lemma 2.2, the last line of Prop. 3.1, the last line of Prop. 4.2, and (6.1)), but I did not re-referee §3.4, §4.3, §4.4, §5 or rerun any script. Their correctness is inherited from proof14 and its two AI referee reports.
7. The pointwise sieve inequalities and model expectations in Prop. 3.1, Prop. 4.2 and (6.1) are taken from proof14 as written; I checked only that they are statements about $\mathcal A$ pointwise / about the unit model and so do not depend on the hypothesis.

**Points a reader should look at (no gap found, but these carry the argument).**
8. The recovery of the **whole assignment** from the modulus $D$ and the role map (Lemmas M1–M3) uses that $J_{\mathfrak a}$ contributes **all** $N$ assigned primes to every monomial. If one preferred not to use it, the number of assignments $\le X^{10/L^3}$ could be taken as an extra factor; the conclusion is the same.
9. The bound $\exp(O(L^5\log L))=X^{o(1)}$ for the multiplicities is what makes the aggregation work; it uses $\log X=e^L$ and $z=X^{1/L^5}$ (fewer than $L^5$ primes above $z$ in any modulus). It is far from a power of $\log X$, so a $\log$-power saving (classical Bombieri–Vinogradov) would not suffice even apart from the size of $W$ and Siegel zeros.
10. Lemma B's factor $W^2/\varphi(W)$ is harmless only because $W=e^{O(L^{3/2})}=X^{o(1)}$.
11. Individual statements that proof14 asserts and that are **not** proved under $Z(7/8)$: Lemma 2.1; Lemma 2.2 for a single polynomial; the per-$d$ $O$-terms of Prop. 4.2 and (6.1). They are not needed.
12. The result is purely asymptotic (no $X_0$), as in proof14.
13. Not covered: the GRH-conditional results of rounds 5–10 (product sequences); Lemma B is about primes only.
14. Written by AI in one session; no independent check of this file has been made.
