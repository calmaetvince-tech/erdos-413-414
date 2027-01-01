# Second question of Erdős #413: eps = 1/4 from the unconditional graded certificate, using only reserves h <= 16
# (the range already exercised by the reviewed profiles). Profile: c_1 = 3, c_k = 5 for 2 <= k <= 12, c_k = 0 for k >= 13.
# Then k + c_k <= 4k for every k >= 1, so omega(n-k) <= 4k, i.e. m + omega(m)/4 <= n for all m < n.
# Run WITHOUT -O (assertions are the check). Suggested by the round-11 referee (verification/review-round11-eps-quarter.md).
from fractions import Fraction as Fr
import cert_graded as C
prof = {1: 3, **{k: 5 for k in range(2, 13)}}
assert all(k + c <= 4 * k for k, c in prof.items())
tot = Fr(C.fixed) if not isinstance(C.fixed, Fr) else C.fixed
for k in range(1, 23):
    tot += Fr(C.charge(k, prof.get(k, 0))) / C.U
print("profile", prof); print("total cost", float(tot))
assert tot < 1
