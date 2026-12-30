// "Memory" between shifts: actual conditional survival vs prediction from residue class mod M alone.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define K 7
#define M 30030
typedef unsigned long long u64;
int main(int argc,char**argv){
  u64 N=argc>1?strtoull(argv[1],0,10):100000000ULL;
  u64 lim=(u64)sqrt((double)N)+2; char*c=calloc(lim+1,1); int*pr=malloc(sizeof(int)*(lim/2+10)); int np=0;
  for(u64 i=2;i<=lim;i++){ if(!c[i]){pr[np++]=i; for(u64 j=i*i;j<=lim;j+=i)c[j]=1;} }
  const u64 S=1<<20; unsigned char*w=malloc(S); u64*rem=malloc(S*sizeof(u64));
  unsigned char hist[16]; memset(hist,0,16); // omega of the last 16 integers before segment
  static u64 tot[M], ev[K][M], sv[K][M]; // ev[k][c]: omega(n-k)<=k ; sv[k][c]: survive shifts 1..k
  u64 margin[K]={0}, surv[K]={0}, total=0;
  for(u64 lo=1;lo<=N;lo+=S){ u64 hi=lo+S-1; if(hi>N)hi=N; u64 len=hi-lo+1;
    for(u64 i=0;i<len;i++){w[i]=0;rem[i]=lo+i;}
    for(int a=0;a<np;a++){ u64 p=pr[a]; if(p*p>hi)break; u64 st=(lo+p-1)/p*p;
      for(u64 m=st;m<=hi;m+=p){ u64 i=m-lo; w[i]++; do rem[i]/=p; while(rem[i]%p==0);} }
    for(u64 i=0;i<len;i++) if(rem[i]>1) w[i]++;
    for(u64 i=0;i<len;i++){ u64 n=lo+i; if(n<20){continue;}
      int cls=n%M; tot[cls]++; total++; int alive=1;
      for(int k=1;k<K;k++){ unsigned char om = (i>=(u64)k)? w[i-k] : hist[16-(k-i)];
        int ok= om<=k; if(ok){ev[k][cls]++;margin[k]++;}
        if(alive&&ok){sv[k][cls]++;surv[k]++;} else alive=0; }
    }
    if(len>=16) memcpy(hist,w+len-16,16);
  }
  printf("N=%llu\n",N);
  printf("k  marginal  actual_cond  class_pred  memory_ratio\n");
  for(int k=1;k<K;k++){
    double prev = k==1? (double)total : (double)surv[k-1];
    double pred=0; // sum over classes: survivors(k-1) in class * P(E_k | class)
    for(int cl=0;cl<M;cl++){ double s = k==1? (double)tot[cl] : (double)sv[k-1][cl]; if(tot[cl]) pred += s*(double)ev[k][cl]/(double)tot[cl]; }
    double act=(double)surv[k]/prev, pr2=pred/prev;
    printf("%d  %.5f   %.5f      %.5f     %.4f   survivors=%llu\n",k,(double)margin[k]/total,act,pr2,act/pr2,surv[k]);
  }
  return 0;}
