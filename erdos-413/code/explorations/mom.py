# Masses N_j of rough numbers with exactly j prime factors (roughness exponent a = 0.096), moment equations, and what they pin down
import numpy as np
from scipy.optimize import linprog
a=0.096; u=1/a; h=1e-4; n=int(round(u/h))+1; U=np.arange(n)*h
D=[None,np.where(U>=1,1.0,0.0)]
for j in range(2,11):
    prev=D[j-1]; d=np.zeros(n); sh=int(round(1/h))
    f=np.zeros(n); idx=np.arange(n); ok=(idx-sh>=0)&(U>1+1e-12)
    f[ok]=prev[idx[ok]-sh]/(U[ok]-1)
    d[1:]=np.cumsum((f[1:]+f[:-1])/2)*h; d[U<j]=0; D.append(d)
N=np.array([D[j][-1]/2 for j in range(1,11)]); J=np.arange(1,11)
print("masses N_j, j=1..8:",np.round(N[:8],4)," total",round(N.sum(),4)," 1/(2 e^gamma a) =",round(1/(2*np.exp(0.5772156649)*a),4))
print("\nk | moment sum k^j N_j | same with signs (-1)^j (the 'twin' difference) | relative")
for k in range(1,7):
    M=(k**J*N).sum(); T=(((-k)**J)*N).sum(); print(k, round(M,3), f"{T:+.5f}", f"{abs(T)/M:.1e}")
print("\nIf the first K moment equations were known EXACTLY: range allowed for the prime mass N_1 (truth 0.5)")
for K in range(1,8):
    A=np.array([[float(k)**j for j in J] for k in range(1,K+1)]); b=A@N
    sc=A.max(axis=1,keepdims=True); A/=sc; b/=sc[:,0]
    c=np.zeros(10); c[0]=1
    lo=linprog(c,A_eq=A,b_eq=b,bounds=[(0,None)]*10,method="highs"); hi=linprog(-c,A_eq=A,b_eq=b,bounds=[(0,None)]*10,method="highs")
    print(K, "min %.4f  max %.4f"%(lo.fun,-hi.fun) if lo.success and hi.success else "solver failed")
