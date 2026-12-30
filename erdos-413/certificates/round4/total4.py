"""Round 4. Exact copy of round 2 table plus the assignment routine. No imports from other files needed."""
from fractions import Fraction as F
import sys
from itertools import product
U=10**12
A=[[3363809412991,1434773777613,894785752075,551670401372,253896143571,91910254275,27216122386,6785847067,1300963688,210478389,29107052,3452941,350497,30251,2201,134,7,1,1,1,1,1,1,1,1,1,1,1,1,1],[3925073448918,1689069004559,1060192009242,764920367116,436918309839,196494017747,72072329658,22161121887,5839357539,1341623054,272349534,49286459,7989734,1111784,133347,14354,1387,166,26,5,2,1,1,1,1,1,1,1,1,1],[4486772960200,1943720021546,1225256644439,888114239480,600035717875,324810990025,145753483409,55661884606,18475283839,5421537204,1425807788,318790283,64149689,11749318,1969453,303266,42982,6169,1152,258,67,19,6,2,1,1,1,1,1,1],[5047879195006,2198323347258,1390022017675,1010506472282,786420149790,495883618037,260923080260,116081274590,44770300414,15210774687,4613754984,1263477452,315326079,72273596,15307347,3009959,545381,88070,18149,4470,1256,391,132,48,19,8,4,2,1,1],[5607896575595,2452671151760,1554495706636,1132382961385,887363362138,634598601567,379456837504,194317295077,86849583741,34404782783,12235984729,3949379825,1167545359,318551202,77827584,17528936,3684629,725999,159226,41532,12327,4046,1440,548,221,93,41,19,9,5],[6166805556272,2706722257666,1718707989916,1253902579726,984124882182,785563566738,527329443480,304731644118,154406624978,69632300898,27871258543,10058350577,3315855206,1006188765,282913100,74131385,18191950,4198637,961164,260553,80159,27228,10018,3938,1637,714,325,153,75,38],[6724620487644,2960617201718,1882795489885,1375238366555,1080582493868,888101880876,659841106273,421742550518,236070151247,117397758236,52488840389,21311429131,7925393378,2719523994,866675430,257957374,72059670,18625498,4481341,1248689,393981,137053,51601,20746,8817,3930,1826,880,438,225],[7282061019332,3214511870610,2046879607865,1496514073066,1176896072825,968149545446,787055503758,552260569672,340377957548,186881768507,92470502031,41640352640,17207961818,6509222924,2266452915,735686758,223713494,64002666,17294361,4919574,1581411,559775,214295,87564,37810,17121,8080,3955,1999,1041],[7842534124677,3470007072002,2212009188966,1618516760552,1273731281742,1048543059069,889896512510,680016299739,456258589666,272529008479,146571934638,71654871057,32101422784,13271183216,5094106167,1825324296,613479939,194215186,58135701,16805148,5480325,1965888,762133,315237,137757,63118,30138,14924,7633,4019],[8409964499113,3728213912759,2378917404516,1741824561889,1371560058300,1129704269432,959344239833,792142173098,575516060976,372943937764,217974637859,115984401618,56634022716,25551089323,10715360658,4199218331,1534884707,523695753,168735555,51511554,16992621,6159776,2411753,1007074,444191,205388,98965,49451,25520,13557],[8995521499151,3994155301069,2550820953071,1868806940937,1472276887995,1213220687692,1030753857566,895260052897,701656960618,490399052367,309031660934,177204138933,93185589833,45242166202,20398185313,8584907611,3388172800,1259034110,442144322,147225078,49030450,17927610,7076152,2977695,1323212,616363,299165,150573,78272,41883],[9592618225165,4264757263011,2725807164905,1998054831085,1574770688745,1298183145728,1103361138066,958714151861,805925775820,605026888429,410060141374,253193622041,143524232345,75186290589,36609626800,16653124629,7108754329,2859146214,1087421575,388840326,131703657,48503264,19272108,8160892,3648686,1709755,834758,422611,220972,118936]]
def block(k):
    b=0
    while 5*1149**b<k*1000**b:b+=1
    return b
def om(k):
    s=0
    for p in range(2,k+1):
        if k%p==0:
            s+=1
            while k%p==0:k//=p
    return s
def small(k,res):
    return om(k)+sum(int(k%p==r)-int(k%p==0) for p,r in zip((2,3,5,7),res))
def tail(res):
    s=0
    for k in range(23,128):
        H=k+1-small(k,res)
        a=best=F(1)
        for r in range(1,H):
            if 20*r>=11*H:break
            a*=F(2037+445*block(k),1000*(H-r+1))
            best=min(best,a/(1-F(20*r,11*H)))
        s+=-(-U*best.numerator//best.denominator)
    return F(s+10**9,U)*100/77
def charge(pos,H):
    if H<2:return 10*U
    return A[block(pos)][H-2] if H<=31 else 0
def total(prefix,res=(),loss=F(21756,10**6)):
    return -(-10**12*(F(prefix,U)+loss+tail(res))//1)
# Minimum-cost matching between exponents and shifts by primal-dual augmentations.
def match(a):
    n=len(a)
    u=[0]*(n+1);v=u.copy();p=u.copy();way=u.copy()
    for i in range(1,n+1):
        p[0]=i;j=0;d=[10**30]*(n+1);seen=set()
        while p[j]:
            seen.add(j);k=p[j]
            for l in range(1,n+1):
                if l in seen:continue
                x=a[k-1][l-1]-u[k]-v[l]
                if x<d[l]:d[l]=x;way[l]=j
            delta,nextj=min((d[l],l) for l in range(1,n+1) if l not in seen)
            for l in range(n+1):
                if l in seen:u[p[l]]+=delta;v[l]-=delta
                else:d[l]-=delta
            j=nextj
        while j:
            k=way[j];p[j]=p[k];j=k
    assert sorted(p[1:])==list(range(1,n+1))
    assert all(u[i+1]+v[j+1]<=a[i][j] for i in range(n) for j in range(n))
    cost=sum(a[p[j]-1][j-1] for j in range(1,n+1))
    assert cost==sum(u[1:])+sum(v[1:])
    return cost,p[1:]
rr=range(1,23)

from functools import cache
block=cache(block)
small=cache(small)
tail=cache(tail)
residues=list(product(range(2),range(3),range(5),range(7)))
def eligible(res,mode):
    a,b=small(1,res),small(2,res)
    return [True,a==0,a==0 and b==1,a+b==1,a==1 and b==0][mode]

# Lagrange multiplier for total tolerance. h>31 given free cost for the dual.
@cache
def entry(b,l,H):
    return min(((U if x<=1 else A[b][x-2] if x<=31 else 0)+l*(x-H),x-H) for x in range(H,33))
def solve(res):
    hs=[k+1-small(k,res) for k in rr]
    lo=0;hi=U
    lower=0; best=(100,)
    for _ in range(15):
        l=(lo+hi)//2
        a=[[entry(block(i),l,H) for i in rr] for H in hs]
        val,p=match([[x[0] for x in row] for row in a])
        allowance=U-total(0,res)
        lower=max(lower,(val-allowance-1)//l+1)
        c=[0]*22
        for i,k in enumerate(p):c[k-1]=a[k-1][i][1]
        q=val-l*sum(c)
        if q>=allowance:hi=l
        else:lo=l
        if max(x+y for x,y in zip(c,hs))>31:continue
        pos=[p.index(k)+1 for k in rr]
        def val0(j,t):
            H=hs[j]+t
            return U if H<=1 else charge(pos[j],H)
        while q>=allowance:
            gain,j=max((val0(j,t)-val0(j,t+1),j) for j,t in enumerate(c) if hs[j]+t<31)
            if gain==0:break
            c[j]+=1;q-=gain
        while q<allowance:
            assert q==sum(val0(j,t) for j,t in enumerate(c))
            best=min(best,(sum(c),total(q,res),res,c[:],p))
            loss,j=min((val0(j,t-1)-val0(j,t),j) for j,t in enumerate(c) if t)
            c[j]-=1;q+=loss
        if lower==best[0]:break
    return lower,best
results={r:solve(r) for r in residues if eligible(r,1) or eligible(r,3)}
for mode in (1,2,3,4):
    a=[v for r,v in results.items() if eligible(r,mode)]
    print(mode,min(x for x,y in a),min(y for x,y in a))
