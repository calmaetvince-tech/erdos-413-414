# Erdős #414: orbits of n + τ(n)

$h(n)=n+\tau(n)$, where $\tau(n)$ is the number of divisors. Question: do any two orbits $n,h(n),h(h(n)),\dots$ eventually coincide? Open.

**Status of everything on this page: computed and cross-checked by AI systems; item 1 also reproduced by a third party. Nothing here is a proof of anything about the problem itself.**

## Background: Li's reduction

We work inside the framework of Eric Li, arXiv:2606.17926, as we read it. Since $\tau(n)$ is odd exactly when $n$ is a square, an orbit changes parity only at squares. Li cuts the integers into annuli $I_k=[k^2,(k+1)^2)$ and defines

- $E_k$: the set of offsets at which orbits coming from below first enter $I_k$,
- $U_k$: the set of offsets at which those orbits first enter $I_{k+1}$ (the "rivers" leaving $I_k$).

His Theorem 12.2 says that two hypotheses together imply that all orbits coalesce. The labels H1 and H2 are ours, not Li's:

- **H1.** $\lvert U_k\rvert\le2$, and when it is 2 the two rivers have opposite parity (for all large $k$).
- **H2.** $0\in U_k$ for infinitely many $k$ (a river lands exactly on a square, so the odd and even rivers can exchange).

Related public work: the repository [MARKUS-LEARNING/erdos-414-squares](https://github.com/MARKUS-LEARNING/erdos-414-squares), and the certificates of Mian–Siddique (arXiv:2609.22298).

## 1. H1, exhaustively for k ≤ 99,999

Data: [`data/erdos414_rivers_k3_to_99999.csv`](data/erdos414_rivers_k3_to_99999.csv), one row per $k$ from 3 to 99,999, produced by [`code/h1s.c`](code/h1s.c).

| $\lvert U_k\rvert$ | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| number of $k$ in $[3,99999]$ | 3 | 99,781 | 210 | 3 |

- $\lvert U_k\rvert\ge3$ for exactly 213 values of $k$; the largest is $k=2784$.
- $\lvert U_k\rvert=1$ only for $k=3,5,315$.
- $\lvert U_k\rvert=2$ with both rivers of the **same** parity only for $k=9$.
- Hence: **for every $2785\le k\le99{,}999$, $\lvert U_k\rvert=2$ with opposite parity.**

Small cases were known: per the MARKUS-LEARNING repository, the values of $k\le5000$ with $\lvert U_k\rvert=1$ are in Mian–Siddique, and $k=9$ is in Li's table.

Column note: when $\lvert U_k\rvert>2$ the two offset columns of the CSV hold the first two exits found, not the two smallest.

**Independent reproduction.** We reported this in [issue #49](https://github.com/MARKUS-LEARNING/erdos-414-squares/issues/49) of `MARKUS-LEARNING/erdos-414-squares`. The maintainers reproduced the table with two independent programs (C and Python) and extended the exhaustive check to $k\le200{,}000$ (we had only sampled that range); this is recorded in their repository (`predictions/RESULT_2026-12-30_p52_issue49.md`). For what they say about whether the statement was previously in the literature, see their own words in the issue and in that file; we do not paraphrase it here.

## 2. The hit law (towards H2)

A *gate* (or door) of an odd square $K^2$ is an even $j$ with $\tau(K^2-j)=j$, so that $K^2-j$ steps exactly onto $K^2$. A *feeder* of a gate $g$ is an $m$ in the same annulus with $h(m)=g$. The *odd river* is the common orbit that odd starting points have merged into by the time they reach the annulus.

Measurement ([`code/hc.c`](code/hc.c)): for each odd $K$ in a window, sieve the last 60,000 integers before $K^2$, run three odd starts, require them to have merged at least 2,000 before $K^2$, and record whether the merged orbit lands on $K^2$.

| $K$ from | odd squares | hits | hits / $\sum 1/\ln K^2$ (window average) |
| --- | --- | --- | --- |
| 30,001 | 35,000 | 4,424 | 2.785 |
| 100,001 | 40,000 | 4,891 | 2.894 |
| 300,001 | 40,000 | 4,423 | 2.816 |
| 1,000,001 | 40,000 | 4,030 | 2.792 |
| 3,000,001 | 40,000 | 3,867 | 2.886 |
| 10,000,001 | 40,000 | 3,595 | 2.898 |
| 30,000,001 | 22,000 | 1,759 | 2.753 |

Total: 26,989 hits in 257,000 odd squares. In every one of the 257,000 cases the three starts had merged. The first row agrees with the exhaustive data of item 1 ($K\le99{,}999$).

**Empirical statement.** The probability that the odd river lands on the odd square $K^2$ is about $2.83/\ln K^2$ over three orders of magnitude in $K$, with no visible drift. Codex reproduced all seven counts exactly with a different method (whole annulus or a 180,000 window, with a full merge check) and fitted $2.837\pm0.032$ with one free constant; allowing a second-order term widens the interval to about $[2.67,3.14]$, and Codex explicitly does not claim a first-principles derivation of the constant (`../codex-replies/413-04-relaxed-barriers-c6-and-414-verification.txt`, Part II). If a law of this shape held for all $K$, the sum over $K$ would diverge and one would expect H2; this is a heuristic, not a proof. The obstacle is the dependence between the orbit and the factorisations of the integers ahead of it.

**Where the constant comes from (heuristic).** Rate ≈ (gates per odd square) × (feeders per gate) × (density of the odd river among odd integers). Measured: 0.908 to 0.917 gates per odd square; river density falling slowly from 0.154 ($K\approx3\cdot10^4$) to 0.102 ($K\approx3\cdot10^7$). In the first window ($K\le10^5$), using the measured feeder counts and river density reproduces the rate to about 1.4%; treating a gate as a random odd number overshoots by about 10%. Feeders per gate depend on the gate step through a difference of squares: a feeder at step $t$ of the gate $K^2-j$ is $K^2-(j+t)$, which factors as $(K-a)(K+a)$ when $j+t=a^2$. Details: [`code/mdl.c`](code/mdl.c), [`code/rho2.c`](code/rho2.c) and `../codex-replies/414-*.txt`.

## 3. Things that are rediscoveries

- "Infinitely many odd squares have a gate" (a triple-divisor lemma via Goldston–Graham–Pintz–Yıldırım) is already in PR #31 of the MARKUS-LEARNING repository.

## Code

See [`code/`](code/). Plain C: `gcc -O2 -o NAME NAME.c -lm`.

| File | What it does | Usage |
| --- | --- | --- |
| `h1s.c` | Segmented divisor sieve per annulus; prints $k$, $\lvert E_k\rvert$, $\lvert U_k\rvert$, two exit offsets, gate flag for $(k+1)^2$, smallest gate step, whether $0\in U_k$, parity of $k+1$ | `./h1s LO HI` (rows for LO ≤ k < HI) |
| `h1d.c` | Same pass, listing every gate step of $(k+1)^2$ and which gate the river used | `./h1d LO HI` |
| `h1f.c` | Same, plus the number of feeders of each gate | `./h1f LO HI` |
| `hc.c` | Fast hit-rate measurement at large $K$ | `./hc K0 NSQUARES` |
| `mdl.c` | 100 consecutive annuli from $k$: gates, feeders with steps, river use, river density | `./mdl K` |
| `rho2.c` | River density among odd integers by residue class mod 15 | `./rho2 K` |
