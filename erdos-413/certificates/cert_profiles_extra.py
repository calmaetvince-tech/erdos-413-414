# Extra profiles checked with the cost table of cert_graded.py (run from this folder).
# Importing cert_graded executes all of its assertions first (about one to two minutes).
# Found by an AI review agent on 30 December 2026; not part of Codex's certificate.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from cert_graded import charge, fixed, U

def total(profile):
    first22 = sum(charge(k, profile[k-1] if k <= len(profile) else 0) for k in range(1, 23))
    return fixed + F(first22, U)

# tolerance 5 for k <= 10, exact barrier inequalities from k = 11
assert total([5]*10) < F(757, 1000)
# tolerance 6 for k <= 9, exact from k = 10
assert total([6]*9) < F(881, 1000)
# total tolerance 37, exact from k = 13
assert total([5,5,5,4,3,4,3,2,2,2,1,1]) < F(937, 1000)
# the neighbours fail the certificate: 5 for k <= 9, 6 for k <= 8
assert total([5]*9) > 1 and total([6]*8) > 1
print("Extra profile assertions passed.")
