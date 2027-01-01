// omega(n-k), k=1..K, for n = 60060*m, m=1..M; output rows for which n-1 is prime
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#define M 10000000
#define K 22
#define W 60060ULL
static uint8_t *cnt[K+1]; static float *lr[K+1];
static uint64_t inv(uint64_t a, uint64_t q){ __int128 t=0,nt=1; __int128 r=q,nr=a%q; while(nr){ __int128 qq=r/nr; __int128 x=t-qq*nt; t=nt; nt=x; x=r-qq*nr; r=nr; nr=x;} if(t<0)t+=q; return (uint64_t)t; }
int main(){
  uint64_t maxv=W*M; uint32_t L=(uint32_t)sqrt((double)maxv)+2;
  uint8_t *sv=calloc(L+1,1);
  for(int k=1;k<=K;k++){ cnt[k]=calloc(M+1,1); lr[k]=malloc(sizeof(float)*(M+1)); for(uint64_t m=1;m<=M;m++) lr[k][m]=(float)log((double)(W*m-k)); }
  for(uint32_t p=2;p<=L;p++){ if(sv[p])continue; for(uint64_t j=(uint64_t)p*p;j<=L;j+=p)sv[j]=1;
    float lp=(float)log((double)p);
    if(W%p==0){ for(int k=1;k<=K;k++) if(k%p==0) for(uint64_t m=1;m<=M;m++){ uint64_t v=W*m-k; cnt[k][m]++; while(v%p==0){v/=p; lr[k][m]-=lp;} } continue; }
    for(uint64_t q=p, e=1; q<=maxv; q*=p, e++){
      uint64_t iv=inv(W%q,q);
      for(int k=1;k<=K;k++){ uint64_t m0=(uint64_t)(((__int128)(k%q)*iv)%q); if(m0==0)m0=q;
        for(uint64_t m=m0;m<=M;m+=q){ if(e==1)cnt[k][m]++; lr[k][m]-=lp; } }
      if(q>maxv/p)break; }
  }
  FILE*f=fopen("om.bin","wb"); long rows=0; uint8_t row[K+1];
  for(uint64_t m=1;m<=M;m++){ if(cnt[1][m]!=0) continue;          // n-1 prime (no prime <= sqrt divides; n-1>L)
    for(int k=2;k<=K;k++) row[k]=cnt[k][m]+(lr[k][m]>0.5f?1:0);
    fwrite(row+2,1,K-1,f); rows++; }
  fclose(f); printf("rows %ld\n",rows); return 0;
}
