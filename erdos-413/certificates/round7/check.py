"""Run in this directory with Python 3.10+ and assertions enabled."""
from fractions import Fraction as Q
import solve6 as s
import cert6 as c
from build6 import A,B,head,U,log,T
assert __debug__
for name,C,K,lo,hi in [('X',18,20,965,498),('V',20,19,962,499)]:
    z,R=s.read(name)
    v,r=min((s.val(R,[h for h,k in s.order(r,C,K)]),r) for r in s.rs)
    pairs=s.order(r,C,K)
    assert s.dual(R,pairs)==v
    Y,q,_,_,D,a,b,L,E=c.schedule(name)
    data=s.json.loads(s.Path('r6_'+name+'.json').read_text())
    assert int(head(D,a,b,L,E)*U)==data['G']==z+data['tail']
    margin=Q(z-v,U)
    bad=Q(v+data['tail'],U)
    low=(B(D/a)-L*E*A(D/a))/D
    high=E*A(D/a)/D
    assert a==Q(96,1000) and D==Q(486,1000) and b==Q(303,1000)
    print(name,C,K,r,'slots',[k for h,k in pairs])
    print('margin',margin,'tail',bad,'S bounds',int(low*U),c.up(high*U))
    def band(x,y):
        return E*Q(log(x,960),T)*A((D-a)/a)/(D-Q(x,10000)), E*Q(log(1000-y,y),T)/D
    def down(x):return (x*U)//1
    def up(x):return c.up(x*U)
    for x,y in [(lo,hi),(1000,480)]:
        l,h=band(x,y)
        print(x,y,'small large',up(l),up(h),'net',down(margin-l/2-h),'B slack',down(low-bad-l-h-Q(79,32)))
    assert low>Q('2.85') and high<Q('3.2') and bad<Q('.083')
    l,h=band(lo,hi)
    assert margin-l/2-h>Q(".0017")
    l,h=band(1000,480)
    assert low-bad-l-h-Q(79,32)>Q(".080")
assert Q(57,100)/Q('.096')/2-Q(1,2)==Q(79,32)
assert Q(log(100,57),T)<Q('.57')
print('a bins', [Q(1,2**j) for j in (1,2,3,3)])
