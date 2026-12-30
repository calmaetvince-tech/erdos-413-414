from fractions import Fraction as F
from math import factorial

x = F(317,100)

upper = sum(x**j / factorial(j) for j in range(31))
upper += x**31 / factorial(31) / (1-x/32)

assert upper < 1 + F(36,5)*x

bounds = [
    x**r / (factorial(5)//factorial(5-r))
    for r in range(1,5)
]

assert min(bounds) == F(100489,200000)
assert 2*min(bounds) > 1
print("All assertions passed.")
