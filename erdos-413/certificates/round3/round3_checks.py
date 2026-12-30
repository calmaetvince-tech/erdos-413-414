"""Rational checks for the logarithmic proof and elementary affine reductions.
Standard Python. No network or third-party packages."""
from fractions import Fraction as F
from math import factorial, gcd

def log_bounds(q):
    t=(F(q)-1)/(F(q)+1)
    assert 0<=t<1
    lo=2*sum(t**i/i for i in range(1,400,2))
    return lo,lo+2*t**401/(401*(1-t*t))

g=F(13,10)
rho=F(11,20)
A=72
assert g**3>2
assert rho+(8/(1-g/2)+8)/A < F(98,100)
assert log_bounds(2)[0]>F(11,16)
assert log_bounds(2)[1]<F(694,1000)
assert log_bounds(2)[1]/log_bounds(g)[0]<F(27,10)
assert log_bounds(A*rho)[1]-1+1/(A*rho)<F(271,100)
assert F(271,100)+F(694,1000)<F(29,8)*log_bounds(3)[0]
assert F(29,8)*3>F(27,10)*4
assert F(3404,1000)+F(27,10)*log_bounds(F(3,2))[1]<F(29,8)*log_bounds(4)[0]
assert 16*log_bounds(2)[1]<12
assert F(11,20)+(8/(1-g/2)+8)/A < F(98,100)
assert F(29,8)*F(3,10)>1
assert 1/(1-1/(3*rho)) < 3
assert F(29,6)*log_bounds(F(8,3))[0]>F(9,2)
assert 8*(F(1,16)+F(1,8)*F(2,7))/F(7,5)<F(57,100)
assert sum(F(1,factorial(i)) for i in range(10))+F(11,10*factorial(10))<F(272,100)
assert log_bounds(3)[1]<F(11,10)
assert log_bounds(2)[1]<F(7,10)
assert F(272,100)*F(7,10)/4<F(1,2)
# m_b >= 2+floor(b/2), since 2*g^b >= 2+0.6*b
# bound the relative block errors by 3^m / 2^(4m+4)
delta=F(2,16)*F(3,16)**2/(1-F(3,16))
assert delta<F(6,1000)
assert (1-F(7,1000))**2>F(98,100)
assert F(57,100)/(1-F(7,1000))<F(58,100)
assert 16*log_bounds(16)[1]-15<30
assert 16*log_bounds(68)[1]<68
assert 16*log_bounds(67)[0]>67
print("Logarithmic proof: budget, mass, block losses and summability passed.")

def check(forms):
    assert all(gcd(a,b)==1 for a,b in forms)
    assert all(a*d!=b*c for i,(a,b) in enumerate(forms)
               for c,d in forms[:i])
    for p in (2,3):
        assert any(all((a*t+b)%p for a,b in forms) for t in range(p))
check([(3,1),(10,3),(4,1)])
for j in (0,1):
    a,b,c=3*j+1,10*j+3,4*j+1
    assert 10*a-3*b==4*a-3*c==2*b-5*c==1
print('GGPY triple: admissibility and three affine identities passed.')
