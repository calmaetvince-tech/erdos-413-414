from cert6 import *
from math import comb
# K=18,19,20. use first adjacent edge
l=Q(23,10)
assert 2*sum(Q(9,11)**i/i for i in range(1,63,2))>l
assert Q(log(10),T)<Q(2303,1000)
loss=1000*Q(691,100)**28/factorial(28)
d=Q(24,100)
a=Q(72,1000)
print('extra block loss upper ppm',up(loss*10**6))
for name in 'PQRSTUVWXYZ':
 Y,_,_,_,D,_,_,L,E=schedule(name)
 assert 70*Q(10,Y)+d<=D
 L+=loss
 assert L<1
 P0=(B(d/a)-L*A(d/a)/(1-L))/d
 assert P0>1
 def bonus(h,k):
  assert 1<=h<=21 and 1<=k<=21
  # unordered sets and labeled choices with two colors
  assert Q(1,factorial(h)*factorial(k))==Q(comb(h+k,h),factorial(h+k))
  return Q(3,800)*P0*l**(h+k)/(factorial(h)*factorial(k))
 v=bonus(21,21)
 assert all(bonus(i,j)>=v for i in range(1,22) for j in range(1,22))
 print(name,'floor in 1e-32',int(v*10**32),'P0 floor ppm',int(P0*10**6))
 assert v>Q(1,10**28)
