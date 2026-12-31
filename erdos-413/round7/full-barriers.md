# F · A separate sufficient hypothesis for full barriers

**OPEN.** BI on X or V only addresses shift 2. It has no estimates for removing the positive tolerances at shifts $3,\ldots,K-1$. Neither the exact second shift nor a power-saving progression theorem for just the pair automatically completes those shifts by the argument here. I cannot give the requested full conclusion under BI alone. Here is a different sufficient hypothesis in the Hardy–Littlewood family. It can be restricted to two aggregate inequalities below.

**PROVED conditional on uniform growing-tuple Hardy–Littlewood as specified here.** Put $L=\log\log X$. Then the number of actual barriers in $(X/2,X]$ and also up to $X$ is
$$
X\exp(-(1/4+o(1))L^2).
$$

**Definition (OPEN hypothesis).** Put $H=\lceil10L\rceil$, $w=L^{3/2}$, $z=X^{L^{-5}}$ and
$$
W_*=\prod_{\ell\le w,\ \ell\ {\rm prime}}\ell^{1+\lfloor\log_\ell H\rfloor},\qquad
r_i=\min(\lfloor L\rfloor,i-1-\omega(i)),\quad 1\le i\le H.
$$
Assign disjoint unordered sets of $r_i$ primes in $(w,z]$ to each label $i$, with products $d_i$, and $P=\prod d_i$. In the dyadic interval take $n=0\bmod W_*$ and $n=i\bmod d_i$. On this progression of modulus $Q=W_*P$ in the free integer parameter use the integral linear forms
$$F_i=(n-i)/(i d_i).$$
For each assignment and also its refinements $n=k\bmod d$ with $H<k\le\log X/\log 2$, squarefree $d\le X^{1/2}$ supported above $w$, use modulus $Q'=[Q,d]$. Write
$$
J=\frac{X}{2 Q'(\log X)^H}\prod_\ell
\frac{1-\nu_\ell/\ell}{(1-1/\ell)^H},
$$
where $\nu_\ell$ counts parameter classes killing any form. Use zero for inconsistent progressions or local obstructions. Assume for all large $X$ at least $J/2$ simultaneous prime values on each base progression and at most $2J$ on each refinement. This constant-factor version is assumed only for these forms. All $F_i=X^{1-o(1)}$ uniformly and the product of the $H$ logarithm corrections tends to one, since $\log Q=O(w\log H+L^2\log z)$ and $H\log Q=o(\log X)$. This is a uniformity demand beyond the usual fixed-tuple conjecture.

**PROVED (deduction).** All $r_i$ are nonnegative by $\omega(i)\le i-1$. Each prime tuple gives $\omega(n-i)\le\omega(i)+r_i+1\le i$, and the assignment is recoverable since all residual primes exceed $z$. The base progression has no roots at $\ell\le w$ since $n/i=0\bmod\ell$ and $d_i$ is invertible. At an assigned prime only the assigned form has a root and its slope there is invertible. Otherwise there are $H$ distinct roots since $w>H$ eventually. Thus relative to the empty-assignment expression each selected prime contributes
$$g(\ell)=(1-1/\ell)/(\ell-H).$$
The empty mass is $X\exp(-HL+o(L^2))$ by $\log W_*=o(L^2)$, the small-prime log correction $O(H\log\log w)$ and $O(H^2/w)$ for all larger primes by Taylor expansion. The available sum of $g$ is $L+O(\log L)$ by Mertens. Removing $O(L^2)$ primes loses $O(L^2/w)=o(L)$. Filling slots in order and dividing by $\prod r_i!$ gives total base mass $J_0$ with
$$
\log(J_0/X)=-HL+\sum_i r_i(1+\log(L/r_i))+o(L^2)
=-(1/4+o(1))L^2.
$$
Zero terms are zero. Indeed Stirling errors total $O(H\log L)$, $\omega(i)=O(\log H)$ uniformly, and the Riemann sum uses $1-t+t\log t$ on $[0,1]$ and zero beyond, of integral $1/4$.

For a fixed refinement divisor $d$, consider the sum of refined masses over assignments. Each unassigned forced prime costs $1/(\ell-H)$ or kills a form identically modulo $\ell$, in which case its value exceeds $\ell$ and primality is impossible. A forced prime already assigned must have the unique label $i\equiv k\bmod\ell$ and adds no new condition. To sum the latter possibility for $\ell\le z$, the unassigned alternative is impossible whenever this label exists, as then $F_i$ would vanish. Thus the set $T$ of compulsory assignments is determined by $d,k$. Above $z$ one can only use the unassigned case. Remove $T$, losing the factor $\prod_T g(\ell)$ in the mass representation. From each remaining assignment, avoid $T$ and refill the missing slots with any fresh primes in fixed label order. Each step has mass at least $L-o(L)$ uniformly. Each completed assignment arises at most $\prod_i(r_i)_{t_i}\le L^{|T|}$ ways, where $t_i$ counts missing slots and parentheses denote falling factorials. This bounds the ratio of reduced to full assignment sums by $1.1^{|T|}$ eventually. Consequently the sum of refined masses is at most
$$J_0\prod_{\ell\mid d}\frac{1.1}{\ell-H}.$$

A violation beyond $H$ requires $h=\lfloor k/2\rfloor$ factors above $w$ eventually, since the smaller factors divide $k$ and $\omega(k)\le\log k/\log2$. Larger $k$ than the stated range cannot violate. Among any $h$ such factors take subsets of size $r=\lfloor h/3\rfloor$. The mean log product is at most $(r/h)\log X$, so at least a third of subsets have product at most $\sqrt X$. Count these subsets and use the refined upper bound. The violation cost for this $k$ is at most
$$
6J_0\frac{(1.2L)^r}{(h)_r}
\le6J_0\left(\frac{1.2L}{h-r+1}\right)^r
$$
by Mertens and $H/w=o(1)$. The ratio in parentheses is eventually below $.4$ and $r\ge k/6-2$, so the sum is $o(J_0)$. This leaves at least $(1/2-o(1))J_0$ barriers. The argument only needs an aggregate base lower bound and a bound on the sum of all the refined counts weighted by $3/\binom hr$ that is smaller by a fixed fraction of $J_0$. In particular no pointwise lower asymptotic is needed.

**PROVED (unconditional upper bound).** Ignore $n\le\sqrt X$, put $K=\lfloor L\rfloor$, $t_i=i/L$ and use primes $K<\ell\le Z=X^{L^{-4}}$. On a barrier $\prod_\ell(1-u_\ell(n))\ge\prod_{i\le K} t_i^i$, with $u_\ell=\sum_{i\le K}(1-t_i)1_{\ell\mid n-i}\in[0,1]$ since a prime hits at most one label. Truncate expansion at the least even $R\ge100L^2$ for an upper bound by inclusion-exclusion on independent Bernoulli events of probabilities $u_\ell$. Summing over $\sqrt X<n\le X$ and using CRT costs $O(\sum_{j\le R}(KZ)^j)=X^{o(1)}$ in remainders. The main terms are the interval length times the same truncated product with $u_\ell$ replaced by $\sum(1-t_i)/\ell$. Their sum of probabilities is $\mu=L^2/2+O(L\log L)$ by Mertens. The truncated product is at most $e^{-\mu}+\mu^{R+1}/(R+1)!$ by the adjacent odd truncation. The latter error is below $e^{-2L^2}$ eventually by Stirling. Finally $\sum i\log(L/i)=(1/4+o(1))L^2$ by integration. This proves the matching upper exponent.

**OPEN (comparison).** This is a prime-tuples route with explicit growing dimension and refinement conditions, logically separate from the graded BI test. The sharp exponent uses prescribed factors rather than demanding all quotients with no assignments prime. I do not claim a weaker hypothesis than every earlier version or a priority result.
