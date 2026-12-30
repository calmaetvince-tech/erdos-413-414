# Wider-margin witness for Theorem R' found by a review agent (30 Dec 2026); uses allocation.py's own functions.
# Importing allocation runs all of its checks first.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import allocation as al
assert __debug__, "do not run with -O: the checks are assert statements"
rr = range(1, 23)
def cost(cap, K, res):
    H = [k + 1 - al.small(k, res) + (cap if k < K else 0) for k in rr]
    assert 2 <= min(H) and max(H) <= 31
    c, p = al.match([[al.charge(i, h) for i in rr] for h in H])
    return al.total(c, res), p
# Theorem R: tolerance 10 for k <= 5, exact from k = 6, n = 0 mod W
v, p = cost(10, 6, ()); print("R ", v, p); assert v < 933 * 10**9
# Theorem R': tolerance 12 for k <= 4, exact from k = 5
v, p = cost(12, 5, (0, 1, 3, 2)); print("R' residues (0,1,3,2)", v, p); assert v < 979 * 10**9
v, p = cost(12, 5, (0, 1, 4, 3)); print("R' residues (0,1,4,3)", v, p); assert v < 918 * 10**9
# the same with the ORIGINAL block loss 0.0244 (independent of lower.py)
from fractions import Fraction as F
for K, res in ((6, ()), (5, (0, 1, 4, 3))):
    H = [k + 1 - al.small(k, res) + ((10 if K == 6 else 12) if k < K else 0) for k in rr]
    c, _ = al.match([[al.charge(i, h) for i in rr] for h in H])
    assert al.total(c, res, F(244, 10000)) < 10**12
print("Extra assertions passed.")
