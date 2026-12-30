> Written by Codex (OpenAI), 30 December 2026, round 3. Reformatted only (display-math delimiters). Status: the arithmetic script `certificates/round3/round3_checks.py` was re-run and passes; Claude read the main steps without finding an error; **no adversarial review yet, and no human review**. It replaces the sketch in section 2.3 of `codex-replies/413-07-…`.

# An explicit logarithmic bound for distinct prime factors

**PROVED — analytic argument.** This is a replacement proof of the round-2 logarithmic claim. It uses a different block schedule. It does not depend on the round-2 Selberg probability computation or on any conjectural parity estimate.

**Theorem.** For all sufficiently large real $X$, there are at least $X^{1-o(1)}$ integers $X/2<n\le X$ for which

$$
  \omega(n-k)\le 16\log(k+1)\qquad(1\le k<n).
$$

Here and throughout, logarithms are natural. Only distinct prime divisors are counted.

## 1. Sieve population

Put $Y=\log X$, $L=\log Y$, $H=\lfloor Y^{3/10}\rfloor$, $w=H^{3/2}$, $W=\prod_{p\le w}p$, and $z=X^{H^{-3}}$. Restrict to $W\mid n$. Then $W=X^{o(1)}$, even by bounding $\log W$ by $w\log w$. For every $k$, including $k>H$, the number of primes at most $w$ dividing $n-k$ is exactly $\omega_{\le w}(k)$.

On $(w,z]$ exclude all residues $1,\ldots,H$ modulo each prime. Use parameters

$$
  A=72,\quad g=13/10,\quad y_b=X^{1/(72\,2^b)},\quad
  m_b=\min(H,\lfloor 2g^b\rfloor),\qquad R_b=4m_b+4.
$$

Use the nonempty blocks $(\max(z,y_{b+1}),y_b]$ for $b\ge0$, excluding residues $1,\ldots,m_b$. The number of blocks is $O(L)$. If $b(k)$ is the least $b$ with $m_b\ge k$, then $b(k)=0$ for $k\le2$, and for $3\le k\le H$ it is $\lceil\log(k/2)/\log g\rceil$. Since $g^3>2$, $72\,2^{b(H)}=o(H^3)$. Thus each $k\le H$ has all primes in $(w,y_{b(k)}]$ excluded at that shift.

Let $\nu_p$ be the number of excluded residues, zero outside $(w,y_0]$. Define

$$
 M=\frac X{2W}\prod_{p>w}(1-\nu_p/p).
$$

As $\nu_p/p\le H/w=o(1)$ and $\sum \nu_p/p=O(HL)$ by Mertens, $M=X^{1-o(1)}$.

## 2. Simultaneous lower and upper estimates

For squarefree $d$ supported on primes $>w$, impose $d\mid n-k$. If $k$ is excluded at any prime dividing $d$, the intersection is empty. Otherwise remove the primes of $d$ from the sieve. The independent-residue main term becomes

$$
 M_d=M\prod_{p\mid d}\frac1{p-\nu_p}.
$$

This follows by replacing $1-\nu_p/p$ by $1/p$ at each forced prime. No assertion of statistical independence for integers is needed.

For a block, write $Z$ for the number of violated local conditions in it, and take $U=\sum_{i=0}^R(-1)^i\binom Zi$, $D=\binom ZR$ for even $R$. With $I=1_{Z=0}$ the Bonferroni inequalities give $0\le I\le U$ and $U-I\le D$. For all blocks together, including $(w,z]$, one has

$$
 \prod U_i-\sum_iD_i\prod_{j\ne i}U_j\le\prod I_i\le\prod U_i
$$

by telescoping. In the independent-residue model let $V_i$ be the exact avoidance probability in block $i$, and put $\delta_i=\mathbb E D_i/V_i$. For $\lambda_i=\sum_{p\text{ in }i}\nu_p/p$, excluding forced primes, one has

$$
 \delta_i\le V_i^{-1}\lambda_i^{R_i}/R_i!,\qquad
 1\le\mathbb E U_i/V_i\le1+\delta_i .
$$

Removing primes only decreases the bound. If $\Delta=\sum_i\delta_i<1$, the normalized upper main term is at most $e^\Delta$ and the lower main term is at least $1-\Delta$. For the lower bound factor the expectation of the lower polynomial as $\prod_i\mathbb E U_i$ times $1-\sum_i\mathbb E D_i/\mathbb E U_i$.

On $(w,z]$ use $R_*=2\lceil100HL\rceil$. Here $\lambda_*\le2HL$ and $-\log V_*\le 2\lambda_*$ eventually. The bound $R!\ge (R/e)^R$ gives $\delta_*=o(1)$.

For the other blocks, partial summation of the classical prime number theorem with de la Vallée Poussin error gives, uniformly for $v\ge u\ge z$,

$$
 \sum_{u<p\le v}p^{-1}
 =\log\frac{\log v}{\log u}+O(\exp(-c\sqrt{\log u})).
$$

Indeed insert $\pi(t)=\operatorname{Li}(t)+O(t\exp(-c_0\sqrt{\log t}))$ in partial summation, and integrate the error using $s=\sqrt{\log t}$, decreasing $c_0$ if necessary. Since $\log z\asymp Y^{1/10}$, multiplication by any fixed power of $Y$ preserves an $o(1)$ error. Also $\sum_{p>z}(\nu_p/p)^2=O(H^2/z)$. Consequently, uniformly in the block index and any removal of primes,

$$
 \lambda_b\le 0.7m_b,\quad -\log V_b\le m_b\log 2+o(1),\quad V_b^{-1}\le3^{m_b}
$$

eventually. Thus

$$
 \delta_b\le3^{m_b}(0.7e/4)^{4m_b+4}
 \le \frac1{16}(3/16)^{m_b}.
$$

For every active block $b=O(L)$, $m_b\ge2+\lfloor b/2\rfloor$ eventually by Bernoulli's inequality and $H\gg L$. Summing gives $\sum_b\delta_b\le (2/16)(3/16)^2/(1-3/16)<0.006$. Therefore $\Delta<0.007$ and $e^\Delta<1.01$ for large $X$.

**Uniform CRT remainders.** An expanded monomial selects a squarefree product $e'$ of sieve primes. Its size is at most

$$
 z^{R_*}\prod_b y_b^{R_b}
 \le X^{\beta+o(1)},\qquad
 \beta=\frac{8/(1-g/2)+8}{72}.
$$

Here $R_*H^{-3}=O(L/H^2)=o(1)$ and $R_b\le8g^b+8$. For fixed $e'$ the block assignment is unique, and in the combined lower polynomial there are at most $O(L+1)$ occurrences. The number of residue choices is at most $H^{R_*+\sum R_b}=X^{o(1)}$ since $R_*+\sum R_b=O(HL)$ and $HL\log H=o(Y)$. Each individual choice, together with $W\mid n$ and the forced divisor, determines one class modulo $Wde'$ and has counting error at most a constant independent of $d,k$. The number of possible $e'$ is bounded by $X^{\beta+o(1)}$. This proves a uniform error $O(X^{\beta+o(1)})$ per forced divisor, including $d=1$.

Writing $\mathcal P$ for the sifted population gives

$$
 |\mathcal P|\ge 0.993M-O(X^{\beta+o(1)}),\qquad
 \#\{n\in\mathcal P:d\mid n-k\}
 \le 1.01 M_d+O(X^{\beta+o(1)}).
$$

The latter inequality also holds for incompatible $d$ with the displayed positive right side.

## 3. Violations at every shift

For $k\ge1$ put

$$
 h=\lfloor16\log(k+1)\rfloor+1-\omega_{\le w}(k),\quad r=\lfloor h/3\rfloor,\quad \rho=11/20.
$$

Then $h>(29/2)\log(k+1)$ by $\log2>2/3$, and $h=12$ for $k=1$. Put $B_k=y_{b(k)}$ for $k\le H$ and $B_k=w$ otherwise. A violating integer has at least $h$ distinct prime divisors of $n-k$ above $B_k$.

For $u_p=\log p/\log X$ take a set of $h$ such primes. Its exponent sum is at most 1. The sum over its $r$-subsets of $(1-\sum u_p/\rho)_+$ is at least $\binom hr(1-r/(\rho h))$ by counting appearances of each prime. Only squarefree products $d\le X^\rho$ contribute. After division by this lower bound, every divisor weight is at most 3. Also

$$
 (1-\sum u_p/\rho)_+\le \prod_p (1-u_p/\rho)_+.
$$

Applying the preceding upper estimate and dropping distinctness in the resulting ordered prime sums gives a violation count at most

$$
 1.01M\,\frac{\mu_k^r}{(h)_r(1-r/(\rho h))}
   +O(X^{\beta+\rho+o(1)}),\quad
 \mu_k=\sum_{B_k<p\le X^\rho}\frac{1-u_p/\rho}{p-\nu_p}.
$$

Here $(h)_r=h(h-1)\cdots(h-r+1)$. There are at most $X^\rho$ possible products per shift, regardless of $r$, and each squarefree product determines its subset uniquely. This is why the error remains uniform even for large $r$.

For $k\le H$, partial summation of the same PNT estimate, now with the bounded monotone weight $1-u_p/\rho$, and the $O(H/w)$ total correction from replacing $1/p$ by $1/(p-\nu_p)$ give uniformly

$$
 \mu_k\le \log(72\rho\,2^{b(k)})-1+(72\rho\,2^{b(k)})^{-1}+o(1)
 \le 2.71+0.694b(k).
$$

For $k=1,2$ this is below $h/4$. For $k\ge3$ it is bounded by $3.404+2.7\log(k/2)<(29/8)\log(k+1)$. The last comparison holds at $k=3$ (the simpler bound $3.404<(29/8)\log 3$ starts at 2, and the difference is increasing for real $k\ge3$). At $3$ one may check directly $3.404+2.7\log(3/2)<(29/8)\log4$.

For $k>H$ one has uniformly $\mu_k\le L+O(1)+O(H/w)$ by Mertens and $\nu_p\le H$. Meanwhile $h/4>(29/8)\log(k+1)\ge (87/80)L+o(1)$. This proves $\mu_k\le h/4$ in all cases. Therefore the normalized charge is bounded by

$$
 3(3/8)^{\lfloor h/3\rfloor}\le8(k+1)^{-9/2}
$$

since $(h)_r\ge(2h/3)^r$, $(1-1/(3\rho))^{-1}<3$ and $(29/6)\log(8/3)>9/2$. The sum over $k\ge1$ is at most $8(2^{-9/2}+(2/7)2^{-7/2})<0.57$.

Finally $\omega(m)\le O(Y/L)$ for every $m\le X$, because $s=\omega(m)$ implies $s!\le m$. Thus violations can occur only for $k\le\exp(O(Y/L))=X^{o(1)}$. For large $X$ these shifts are all below $X/2$, so there is no issue with a nonpositive argument. Since $\beta+\rho<0.98$, the total CRT error is $O(X^{0.98})=o(M)$. At least $(0.993-1.01\cdot0.57-o(1))M$ integers survive. This proves the theorem.

**PROVED — conversion.** The function $16\log(k+1)-k$ is maximized at 15 with value below 30. At 67 it is below 1 and decreases thereafter. Integrality therefore gives additive tolerance 29 everywhere and zero tolerance from 67. The theorem concerns $\omega$ only. It does not assert the sharper graded counting exponent.

**VERIFIED — finite arithmetic.** See round3_checks.py. The script checks rational constant inequalities, not the analytic proof.
