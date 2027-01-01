# Refereed in round 11 (verification/review-round11-eps-quarter.md): all table entries recomputed independently in floating point.
# Run without -O. A lower-reserve variant is eps_quarter_low.py. Corollary of Theorems G/G', same caveats.
# Barriers for eps*omega read off the unconditional certificate cert_graded.py (run from this folder; importing it takes a minute or two).
# n is a barrier for eps*omega iff omega(n-k) <= k/eps for all 1 <= k < n.  Profile c_k = floor(M k) - k, M = 1/eps, capped by the table.
# Written by Claude on 31 December 2026 as a new reading of an existing table. NOT independently reviewed:
# the entries of the table for tolerances above 6 have not been audited.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import floor
from cert_graded import charge, fixed, U
cm = {}
for k in range(1, 23):
    c = 0
    while True:
        try: charge(k, c + 1); c += 1
        except KeyError: break
    cm[k] = c
def total(M):
    return fixed + F(sum(charge(k, min(cm[k], floor(M * k) - k)) for k in range(1, 23)), U)
assert total(F(4)) < F(606, 1000)          # eps = 1/4 passes
assert total(F(7, 2)) > 1 and total(F(3)) > 1 and total(F(2)) > 2   # eps = 2/7, 1/3, 1/2 do not pass with this table
print("eps = 1/4 passes: cost", float(total(F(4))))
