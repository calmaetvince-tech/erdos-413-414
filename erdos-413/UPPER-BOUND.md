# Upper bound for the number of ω-barriers (Erdős #413)

**Status.** Written by Codex (OpenAI) on 30 December 2026 in reply to a prompt prepared with Claude (Anthropic); read line by line by Claude; audited again by Codex in a later round (see `codex-replies/413-03-priority-and-proof-audit.txt`). **Not checked by a mathematician.** The text below is Codex's proof, reformatted only (math delimiters and headings).

**What is and is not new.** The heuristic prediction $B(X)=X\exp(-(\tfrac14+o(1))(\log\log X)^2)$ and the bound $B(X)\ll_A X/(\log X)^A$ are **not ours**: both are in jartox11's write-up of 23 December 2026 (see the main README for references), which also says that its theorem "is uniform only for fixed K, so it does not reach this". The statement below is the upper-bound half of that prediction. Codex's audit (`codex-replies/413-03-priority-and-proof-audit.txt`) judged it a short corollary of existing quantitative sieve estimates, and lists sources that already imply it or come close after a short deduction: Ford's *Sieve Methods* lecture notes (Theorem 1.7); Elliott's probabilistic sieve as restated by Gorodetsky (arXiv:2608.14190, Theorem 1.1); the growing-window incidence estimate in the "solved-conjectures" Pomerance–Sárközy fluctuation proof; a general comparison estimate in Ruiz Hortal's survey of #647 (December 2026); and Hughes's growing-window bound for #647 (June 2026), whose single common weight gives a constant about 0.2036 where shift-dependent weights give $\tfrac14$. A specialist would probably regard the argument as routine; the problem-specific point is the choice of a different weight for each shift. We found no place where this exact statement is written down, and we claim nothing beyond that. A review agent re-derived every step on 30 December 2026 and judged the proof sound as written (`verification/review-proofs.md`).

A positive integer $n$ is a *barrier* (for $\omega$) if $\omega(n-k)\le k$ for every $1\le k<n$, where $\omega(m)$ is the number of distinct prime factors of $m$.

## Theorem

Let

$$
B(X)=\#\{n\le X:\omega(n-k)\le k
\text{ for every }1\le k<n\}.
$$

Then

$$
\boxed{
B(X)\le
X\exp\left(
-\frac14(\log\log X)^2
+O\bigl((\log\log X)\log\log\log X\bigr)
\right).
}
$$

In particular, for every fixed $A>0$,

$$
\boxed{B(X)\ll_A\frac{X}{(\log X)^A}.}
$$

The proof uses an elementary weighted sieve and a finite Bonferroni truncation. It requires no prime-tuples conjecture. (In the proof the letter $A$ denotes $\sum_k(1-t_k)$, not the exponent of the corollary above.)

## Proof

Throughout the proof let

$$
L=\log\log X,\qquad K=\lfloor L\rfloor.
$$

We may assume $X$ is sufficiently large, and discard $n\le K$ at a cost of $O(K)$.

### Step 1. Keep only a restricted set of prime divisors

Choose an even integer

$$
R=2\lceil10L^2\rceil
$$

and put

$$
z=X^{1/(4R)}.
$$

For each $1\le k\le K$, define

$$
W_k(n)=\sum_{K<p\le z}\mathbf1_{p\mid n-k}.
$$

Every barrier satisfies

$$
W_k(n)\le\omega(n-k)\le k.
$$

For arbitrary $0<t_k\le1$,

$$
\mathbf1_{\{W_k(n)\le k\ \forall k\}}
\le\prod_{k=1}^K t_k^{W_k(n)-k}.
$$

Indeed, if all the inequalities hold, every factor on the right is at least 1. Otherwise the left side vanishes.

Consequently,

$$
B(X)\le K+
\left(\prod_{k=1}^Kt_k^{-k}\right)
\sum_{n\le X}\prod_{k=1}^Kt_k^{W_k(n)}.
$$

The extension of the last sum to all positive $n\le X$ is harmless, with $W_k$ defined by its divisibility indicators.

### Step 2. Exploit the exclusion between shifts

For each prime $K<p\le z$, define

$$
u_p(n)=\sum_{k=1}^K
(1-t_k)\mathbf1_{p\mid n-k}.
$$

Because $p>K$, at most one of the shifts is divisible by $p$. Hence

$$
0\le u_p(n)\le1
$$

and

$$
\prod_{k=1}^Kt_k^{W_k(n)}
=
\prod_{K<p\le z}(1-u_p(n)).
$$

Write

$$
A=\sum_{k=1}^K(1-t_k),
\qquad
\mu=\sum_{K<p\le z}\frac1p.
$$

For distinct primes $p_1,\ldots,p_j$, the Chinese remainder theorem gives

$$
\sum_{n\le X}\prod_{i=1}^ju_{p_i}(n)
=
X\prod_{i=1}^j\frac A{p_i}
+O(A^j).
$$

To see this explicitly, expand the product over all choices of shifts $k_1,\ldots,k_j$. Each choice determines exactly one residue class modulo $p_1\cdots p_j$, containing

$$
\frac{X}{p_1\cdots p_j}+O(1)
$$

integers in the interval. The sum of the coefficients is $A^j$.

### Step 3. Apply Bonferroni

Since $R$ is even, the Bonferroni inequality yields

$$
\prod_p(1-u_p(n))
\le
\sum_{j=0}^R(-1)^j
\sum_{p_1<\cdots<p_j}
\prod_{i=1}^ju_{p_i}(n).
$$

Summing over $n\le X$ and applying Step 2 gives

$$
\begin{aligned}
\sum_{n\le X}\prod_p(1-u_p(n))
&\le
X\sum_{j=0}^R(-1)^j
\sum_{p_1<\cdots<p_j}
\frac{A^j}{p_1\cdots p_j}\\
&\quad+
O\left(\sum_{j=0}^R(Az)^j\right).
\end{aligned}
$$

The error is at most $X^{1/3}$ for sufficiently large $X$, since

$$
R\log z=\frac14\log X,
\qquad
R\log(K+1)=o(\log X).
$$

The truncated main term differs from the full Euler product by at most

$$
\sum_{j>R}\frac{(A\mu)^j}{j!}.
$$

By Mertens' estimate for reciprocal primes,

$$
\mu
=
\log\log z-\log\log K+O(1)
=
L+O(\log L).
$$

In particular, $A\mu\le2L^2$ for sufficiently large $X$.

Since $R\ge20L^2$, the factorial bound $j!\ge(j/e)^j$ shows that the omitted tail is

$$
O(e^{-10L^2}).
$$

The full Euler product satisfies

$$
\prod_{K<p\le z}\left(1-\frac A p\right)
\le e^{-A\mu}.
$$

We therefore obtain

$$
\sum_{n\le X}\prod_{k=1}^Kt_k^{W_k(n)}
\le
Xe^{-A\mu}
+O(Xe^{-10L^2}+X^{1/3}).
$$


### Step 4. Optimize the weights

Choose

$$
\boxed{t_k=\frac{k}{L}.}
$$

These weights belong to $(0,1]$.

We have

$$
A=\sum_{k=1}^K\left(1-\frac{k}{L}\right)
=\frac L2+O(1).
$$

Consequently,

$$
-A\mu=-\frac12L^2+O(L\log L).
$$

The logarithm of the prefactor from Step 1 is

$$
\begin{aligned}
\log\prod_{k=1}^Kt_k^{-k}
&=\sum_{k=1}^K k\log\frac Lk\\
&=L^2\int_0^1x\log(1/x)\,dx
+O(L\log L)\\
&=\frac14L^2+O(L\log L).
\end{aligned}
$$

Combining these estimates gives

$$
\begin{aligned}
B(X)
&\le
X\exp\left(
-\frac12L^2+\frac14L^2+O(L\log L)
\right)\\
&\quad+
O\left(
e^{L^2/4+O(L\log L)}
(Xe^{-10L^2}+X^{1/3})
+K\right).
\end{aligned}
$$

The last error is negligible compared with the first term.

Thus

$$
\boxed{
B(X)\le
X\exp\left(-\frac14L^2+O(L\log L)\right).
}
$$

This proves the theorem. $\square$

## Remark: relaxed barriers

For a fixed integer $c\ge0$ call $n$ *$c$-relaxed* if $\omega(n-k)\le k+c$ for every $1\le k<n$, and let $B_c(X)$ count them. The same proof with $t_k^{W_k(n)-k-c}$ in Step 1 multiplies the prefactor by $\prod_{k\le K}t_k^{-c}=\exp\bigl(c\sum_{k\le K}\log(L/k)\bigr)=\exp(O(cL))$, so

$$
B_c(X)\le X\exp\left(-\tfrac14L^2+O_c(L\log L)\right).
$$

## Notes from the line-by-line reading (Claude)

- Step 3 applies the Bonferroni inequality to real numbers $u_p\in[0,1]$, not to indicators. This is legitimate: both sides are affine in each $u_p$ separately, so the difference is extremal at the vertices of the cube, where it is the usual Bonferroni inequality.
- $A/p<1$ for every prime $p>K$ because $A\le K$, so the Euler product in Step 3 is positive.
- For $n\le K$ some $n-k$ are $\le 0$; all terms stay non-negative and the residue-class count is unaffected, so extending the sum to all $n\le X$ is harmless, as stated.
