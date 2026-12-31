# Round 7 · Exactness at shift 2

**PROVED conditional on Dirichlet GRH.** On each of the two indicated Round 6b populations, a positive fraction have prime odd part of $n-2$ or a semiprime with the smaller factor in the specified strict band. No lower bound is obtained for either case separately.

**PROVED.** H4 cannot charge exact shift 2. Arbitrary exact AP data permit reconstruction. A Selberg witness on the actual support needs additional assumptions.

**OPEN.** Exact shift 2, the requisite sparse bilinear upper estimate, removal of the middle tolerances under that estimate, and the original problem.

## Reading order

1. [Setup, A and E](round7.md) defines the population and proves the refined alternative.
2. [B](bilinear.md) gives sufficient bilinear ranges and two conditional reductions.
3. [C and D](sources.md) covers powers of two, special families and source access.
4. [F](full-barriers.md) gives the exponent under a separate uniform growing-tuple assumption.
5. [Revised Round 5](round5-revised.md) and [corrected Round 6b](round6-proof.md) supply the inherited analytic arguments. Historical references in those files to other schedules and scripts concern the earlier packages. Only X and V are included here.

## VERIFIED · Reproduction

In this directory run with ordinary Python 3.10+ and assertions enabled, no packages required.

    python replay.py
    python check.py
    python regression.py
    python paired.py

These four programs were executed. They import the included build6.py, cert6.py and solve6.py as applicable. Output files are in logs/ under the corresponding names. The regeneration test compares raw bytes of each JSON. The checker recomputes the dual assignment, the Chen head and the new rational inequalities using the directed Round 6b log and delay enclosures. Its first cut column uses units of $10^{-4}$ and the second $10^{-3}$. Its cost and slack integers use units of $10^{-12}$. The 1000/480 lines concern B. Their negative net under the E test is intentional. During development a .097/.498 low/high test failed for X. Its small-band charge exceeded .03096 before halving, so I narrowed that band. This was a failed choice of parameters.

**VERIFIED.** The independent integer test regression.py counts sorted prime lists with least factor at least $s^a$ for $20\,000\,000<s\le40\,000\,000$, including multiplicities. This moving cutoff has the same limiting integral since $\log s/\log Y\to1$ uniformly on a dyadic interval. The last prime is counted by bisection. The comparison integral uses the $j-1$ variable formula in B. On each cell $[i/N,(i+1)/N]$ the logarithmic mass lies between $1/(i+1)$ and $1/i$. Include cells wholly inside for a lower sum, or touching for an upper sum. Integer convolution uses radix $2^{480}$ with no carry by the checked power bound. The two-factor case independently checks the log series. Its finite 20 percent regression threshold is only a smoke test. At .096 the observed two-factor ratio is 1.919136 to six places down versus the limiting 2.24248 approximately. The three-factor ratio is 1.235960 versus a limiting integral between 1.798572 and 1.804121. The nine- and ten-factor bins are empty. The tiny finite cutoff skips directly from prime 5 to 7, so this is not a high-precision asymptotic check.

**VERIFIED.** The separate paired.py test counts prime $2s+1$ in $(20\,000\,000,40\,000\,000]$ with $s=5\bmod6$ by a prime bitmap and a loop over smaller primes. There are 46741 prime pairs. The semiprime counts are 103067, 26458 and 9061 at the three moving cuts. The prime-pair count agrees with the first independent valuation bin. These tests check ordering, density ratios and the factor of two convention. They cannot validate the post-sieve prime probability, the asymptotic errors or GRH.

## OPEN · Limits of this audit

I did not replicate the supplied Walsh, chi-square, barrier-residue or billion-scale statistics. I did not verify a GRH proof, survey every preprint, prove a converse to any distribution conjecture, compare historical theorem priority, check the latest GitHub commit, or repeat the independent reviews of Round 5 and all twelve Round 6b tables. The earlier conditional proofs are inputs. The exact numerical checks here are for X and V. The asymptotic deductions are human-readable mathematics, without proof-assistant verification. See sources.md for source-specific access limitations.
