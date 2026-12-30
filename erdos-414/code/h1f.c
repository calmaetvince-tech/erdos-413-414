// Exhaustive H1 / gate check with a segmented divisor sieve per annulus.
// For each k: E_k = { tau(k^2-j)-j : 1<=j<=2k+2, tau(k^2-j)>=j } (entry offsets into I_k),
// U_k = offsets where those orbits first enter I_{k+1}. Output one CSV line per k.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int *pr; static int npr=0;
static void primes(int L){ char*s=calloc(L+1,1); pr=malloc(sizeof(int)*(L/2+10));
  for(int i=2;i<=L;i++){ if(!s[i]){pr[npr++]=i; for(long j=(long)i*i;j<=L;j+=i)s[j]=1;} } free(s); }
int main(int c,char**v){
  long lo=atol(v[1]),hi=atol(v[2]); primes((int)(hi+10));
  long Wmax=6*hi+20+2700; long *rem=malloc(sizeof(long)*Wmax); int *tau=malloc(sizeof(int)*Wmax);
  for(long k=lo;k<hi;k++){
    long sq=k*k, nx=(k+1)*(k+1); long a=sq-(2*k+2)-2600, b=nx+2*k+6; long W=b-a;
    for(long i=0;i<W;i++){rem[i]=a+i; tau[i]=1;}
    for(int q=0;q<npr;q++){ long p=pr[q]; if(p*p>b) break;
      long st=((a+p-1)/p)*p;
      for(long m=st;m<b;m+=p){ long i=m-a; int e=0; while(rem[i]%p==0){rem[i]/=p;e++;} tau[i]*=e+1; } }
    for(long i=0;i<W;i++) if(rem[i]>1) tau[i]*=2;
    #define T(n) tau[(n)-a]
    long E[8192]; int ne=0; int gs_k=0;
    for(long j=1;j<=2*k+2;j++){ long t=T(sq-j); if(t>=j){ long r=t-j; if(r==0) gs_k=1; int d=0; for(int q=0;q<ne;q++) if(E[q]==r){d=1;break;} if(!d&&ne<8192)E[ne++]=r; } }
    int gs_next=0; long gj=0; for(long j=1;j<=2*k+4;j++) if(T(nx-j)==j){gs_next=1; if(!gj) gj=j;}
    long U[8192]; int nu=0;
    for(int q=0;q<ne;q++){ long n=sq+E[q]; while(n<nx) n+=T(n); long r=n-nx; int d=0; for(int w=0;w<nu;w++) if(U[w]==r){d=1;break;} if(!d)U[nu++]=r; }
    int onpath=0; long hitj=0; for(int w=0;w<nu;w++) if(U[w]==0) onpath=1;
    if(onpath){ for(int q=0;q<ne;q++){ long n=sq+E[q], prev=n; while(n<nx){prev=n; n+=T(n);} if(n==nx){ hitj=nx-prev; break; } } }
    long u0=nu>0?U[0]:-1, u1=nu>1?U[1]:-1; if(u1>=0&&u1<u0){long t=u0;u0=u1;u1=t;}
    // k, |E_k|, |U_k|, U offsets (2 smallest), static door at (k+1)^2, smallest door step j, door on path, parity of (k+1)^2
    printf("%ld,%d,%ld,",k,onpath,hitj); int nd=0; for(long j=1;j<=2*k+4;j++) if(T(nx-j)==j){ long dn=nx-j; int indeg=0; for(long t=1;t<=2600;t++){ long m=dn-t; if(m>=a && T(m)==t) indeg++; } printf("%s%ld:%d",nd?";":"",j,indeg); nd++; } printf(",%d\n",nd);
  }
}
