// (1) writes all barriers <= N to barriers_all.txt ; (2) conditional mutual information
// I( omega(n-1) ; omega(n-2) | n mod M ) in bits, for M = 210 and 2310, at checkpoints.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
#define C 10
static unsigned int ja[210][C][C], jb[2310][C][C];
static double mi(unsigned int*t,int M,u64*cells){ double I=0; u64 tot=0; u64 nz=0,nzr=0,nzc=0; 
  for(int m=0;m<M;m++){ double r[C]={0},c[C]={0},s=0; unsigned int*a=t+(size_t)m*C*C;
    for(int x=0;x<C;x++)for(int y=0;y<C;y++){double v=a[x*C+y]; r[x]+=v;c[y]+=v;s+=v; if(v>0)nz++;}
    for(int x=0;x<C;x++){ if(r[x]>0)nzr++; if(c[x]>0)nzc++; }
    if(s==0)continue; tot+=(u64)s;
    for(int x=0;x<C;x++)for(int y=0;y<C;y++){double v=a[x*C+y]; if(v>0) I+=v*log2(v*s/(r[x]*c[y]));} }
  *cells = nz - nzr - nzc + (u64)M; // Miller-Madow degrees of freedom (approx.)
  return I/(double)tot; }
int main(int argc,char**argv){ u64 N=strtoull(argv[1],0,10);
  u64 lim=(u64)sqrt((double)N)+2; char*c=calloc(lim+1,1); int*pr=malloc(sizeof(int)*(lim/2+10)); int np=0;
  for(u64 i=2;i<=lim;i++){ if(!c[i]){pr[np++]=i; for(u64 j=i*i;j<=lim;j+=i)c[j]=1;} }
  const u64 S=1<<20; unsigned char*w=malloc(S); u64*rem=malloc(S*sizeof(u64)); unsigned char hist[16]; memset(hist,0,16);
  FILE*f=fopen("barriers_all.txt","w"); u64 nb=0, next=10000000ULL, cnt=0;
  for(u64 lo=1;lo<=N;lo+=S){ u64 hi=lo+S-1; if(hi>N)hi=N; u64 len=hi-lo+1;
    for(u64 i=0;i<len;i++){w[i]=0;rem[i]=lo+i;}
    for(int a=0;a<np;a++){ u64 p=pr[a]; if(p*p>hi)break; u64 st=(lo+p-1)/p*p; for(u64 m=st;m<=hi;m+=p){ u64 i=m-lo; w[i]++; do rem[i]/=p; while(rem[i]%p==0);} }
    for(u64 i=0;i<len;i++) if(rem[i]>1) w[i]++;
    for(u64 i=0;i<len;i++){ u64 n=lo+i; if(n<20) continue;
      int o[13]; int ok=1; for(int k=1;k<=12;k++){ o[k]=(i>=(u64)k)? w[i-k] : hist[16-(k-i)]; if(o[k]>k) ok=0; }
      if(ok){ fprintf(f,"%llu\n",n); nb++; }
      int x=o[1]<C?o[1]:C-1, y=o[2]<C?o[2]:C-1; ja[n%210][x][y]++; jb[n%2310][x][y]++; cnt++;
      if(n==next||n==N){ u64 d1,d2; double a=mi(&ja[0][0][0],210,&d1), b=mi(&jb[0][0][0],2310,&d2);
        printf("n<=%llu  I|mod210 = %.6f bits (bias ~%.6f)   I|mod2310 = %.6f bits (bias ~%.6f)\n",n,a,d1/(2.0*cnt*log(2.0)),b,d2/(2.0*cnt*log(2.0))); fflush(stdout); if(n==next) next*=10; }
    }
    if(len>=16) memcpy(hist,w+len-16,16);
  }
  fclose(f); printf("barriers written: %llu\n",nb); return 0; }
