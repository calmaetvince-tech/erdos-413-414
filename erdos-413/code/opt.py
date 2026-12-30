import math, random
def omega(k):
    w=0;p=2
    while p*p<=k:
        if k%p==0:
            w+=1
            while k%p==0:k//=p
        p+=1
    return w+(1 if k>1 else 0)
OM=[0]+[omega(k) for k in range(1,400)]
def evaluate(c,rho,q,m0,g,kappa,detail=False):
    # blocks: m_b=floor(m0*g^b), R_b=2*ceil(kappa*m_b/2); budget sum R_b/(A q^b) = 1-rho-0.008  -> A
    ms=[];b=0
    while True:
        m=math.floor(m0*g**b); ms.append(m); b+=1
        if m>4000 or b>400: break
    S=sum(2*math.ceil(kappa*m/2)/q**i for i,m in enumerate(ms))
    # tail bound of the series (geometric) – require g<q
    if g>=q*0.98: return 9e9
    A=S/(1-rho-0.008)
    lq=math.log(q)
    loss=0.0
    for m in ms[:80]:
        R=2*math.ceil(kappa*m/2); x=1.01*lq*m
        e=1.02*lq*m+R*math.log(x)-math.lgamma(R+1)
        if e>0: return 9e9
        loss+=math.exp(e)
    if loss>0.5: return 9e9
    tot=0.0; per=[]
    for k in range(1,128):
        b=0
        while ms[b]<k: b+=1
        h=min(k+c+1-OM[k],100+math.ceil(math.sqrt(k)))
        a=A*rho*q**b; mu=math.log(a)-1+1/a+0.005
        v=1.0;best=1.0
        for r in range(1,h):
            if r>=rho*h: break
            v*=mu/(h+1-r); best=min(best,v/(1-r/(rho*h)))
        tot+=best; per.append(best)
    total=loss+(1+loss)*tot+0.001
    if detail: return total,loss,tot,A,per[:6]
    return total
if __name__=="__main__":
    print('Codex parameters, c=6:',evaluate(6,0.55,2,4,1.3,3,True))
    random.seed(3)
    for c in (6,5,4,3):
        best=(9e9,None)
        for it in range(25000):
            p=(random.uniform(0.3,0.8),random.uniform(1.3,4),random.choice([1,2,3,4,5,6]),random.uniform(1.05,2.5),random.uniform(1.5,4))
            t=evaluate(c,*p)
            if t<best[0]: best=(t,p)
        # local refine
        t,p=best
        for it in range(15000):
            s=0.05
            pp=(min(0.9,max(0.2,p[0]+random.gauss(0,s*0.3))),max(1.2,p[1]+random.gauss(0,s)),p[2],max(1.02,p[3]+random.gauss(0,s)),max(1.2,p[4]+random.gauss(0,s)))
            tt=evaluate(c,*pp)
            if tt<t: t,p=tt,pp
        d=evaluate(c,*p,True)
        print('c=%d best total %.4f  rho=%.3f q=%.3f m0=%d g=%.3f kappa=%.3f | loss %.4f viol %.4f A=%.1f first Q_k %s'%(c,t,*p,d[1],d[2],d[3],[round(x,3) for x in d[4]]))
