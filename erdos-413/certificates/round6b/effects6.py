from build6 import *
for d in [4800,4830,4850,4870,4889,4900]:
 D=Q(d,10000)
 for l,b in [(105,Q(1,4)),(105,Q(29,100)),(105,Q(1,3)),(105,Q(35,100)),(94,Q(303,1000)),(94,Q(305,1000)),(94,Q(29,100)),(94,Q(1,3))]:
  a=Q(l,1000)
  f,J,I,K=parts(D,a,b)
  print(d,l,b,'ideal G floor',head(D,a,b,0,1)*U//1,'J,I3,I4 upper',*[up(w*U) for w in (J,I,K)])
# Regression independent of counting code. Reject even if the 1/3 weight appears only in the quadrature.
D=Q(48,100);a=Q(105,1000);b=Q(1,4)
f,J,I,K=parts(D,a,b)
assert Q(1171,1000)<I<Q(1174,1000) and Q(26,1000)<K<Q(27,1000)
assert parts(D,a,Q(35,100))[3]==0
