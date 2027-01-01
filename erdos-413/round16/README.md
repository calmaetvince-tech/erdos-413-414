# Round 16 — scouting: uniform tolerance 3 (NOT a theorem, floating point only)

**Status: scouting. Nothing here is certified or refereed. Written and run by an AI (Claude); not read by a mathematician.**

Question: can the unconditional graded certificate prove `omega(n-k) <= k+3` for all `k` (tolerance `c = 3`)?
Known before this round: `c = 4` on shifts 1..12 with the exact rule after (certified, cost 0.946).

`fcert.py` is a floating-point model of `cert_graded.py` for an arbitrary block schedule
(first-block exponent `d0`, ratio `q`, shifts per block, Bonferroni orders). On the reference schedule it
reproduces the certified numbers: budget 0.9865, block loss 0.0241 (cert 0.0243), block-0 charges within 0.5%,
tolerance-4 total 0.9465 (cert 0.946).

Random search over schedules with budget <= 0.9865 (`search2.py`, `search3.py`, `search4.py`; total must be < 1):

| profile | best total found | verdict |
|---|---|---|
| +3 on every shift | 1.77 (3916 schedules) | fails; shifts 1 and 2 alone cost 0.55 each at roughness X^(1/36) |
| +4 on shifts 1-2, +3 after | 1.17 | fails |
| +4 on shifts 1-3, +3 after | 1.01 | fails (borderline) |
| +4 on shifts 1-4, +3 after | 0.94 (1/d0 = 32, q = 1.45, blocks 2,5,6,7, growth 1.1) | candidate only, 6% margin, model error ~0.5%, shifts > 30 not summed |
| +4 on shifts 1-6, +3 after | 0.80 | candidate only |
| +4 on every shift | 0.72 | consistent with the certified result |
| +4 on shifts 1-4, then +2 / +1 / +0 | 1.37 / 2.23 / 3.45 | fail |

Reading: uniform tolerance 3 is out of reach of this architecture (union bound + charges). A rougher first block
lowers the charges at shifts 1-2 but the sieve budget is already saturated, so the cost moves to the next shifts.
Consistent with the earlier remark (413-06, sec. 9.3) that tolerance three at shifts 1-2 is impossible at A = 36.
The line "+4 on shifts 1-4, +3 after" is a float indication, not a result; it would need an exact certificate.
It is neither implied by nor stronger than the two certified statements (tolerance 4 below 13 / exact from 5 with +12 below).
