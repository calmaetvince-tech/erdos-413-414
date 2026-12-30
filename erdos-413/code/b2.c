#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
// omega via segmented sieve; barrier n: omega(n-k)<=k for all k>=1 (only k<=K matter)
#define K 12
#define SEG (1<<22)
int main(int argc,char**argv){
  uint64_t N=strtoull(argv[1],0,10);
  uint32_t R=(uint32_t)sqrt((double)N)+2; char*c=calloc(R+1,1); uint32_t*P=malloc(sizeof(uint32_t)*(R/2+10)); int np=0;
  for(uint32_t i=2;i<=R;i++){ if(!c[i]){P[np++]=i; for(uint64_t j=(uint64_t)i*i;j<=R;j+=i)c[j]=1;} }
  uint8_t*om=malloc(SEG+K+1); uint64_t*rem=malloc(sizeof(uint64_t)*SEG);
  uint8_t tail[K+1]; memset(tail,0,sizeof tail);
  uint64_t nb=0, dec=10, decc=0, cand=0;
  uint64_t firstkill[K+2]={0}, firstkill_c[K+2]={0}, nviol_c[K+2]={0}, solo[K+2]={0};
  uint64_t mod30[30]={0}, last=0, maxgap=0, gapat=0;
  uint64_t shape[4]={0}; // barrier n>.. : n-1 prime? n-2 = 2^a q^b?
  FILE*f=fopen("barriers.txt","w"); FILE*g=fopen("near.txt","w");
  for(uint64_t lo=1; lo<=N; lo+=SEG){
    uint64_t hi=lo+SEG-1; if(hi>N)hi=N; uint32_t len=hi-lo+1;
    memcpy(om,tail,K); uint8_t*o=om+K; memset(o,0,len);
    for(uint32_t i=0;i<len;i++)rem[i]=lo+i;
    for(int t=0;t<np;t++){ uint64_t p=P[t]; if(p*p>hi)break; uint64_t s=(lo+p-1)/p*p;
      for(uint64_t x=s;x<=hi;x+=p){ uint32_t i=x-lo; o[i]++; do rem[i]/=p; while(rem[i]%p==0);} }
    for(uint32_t i=0;i<len;i++) if(rem[i]>1)o[i]++;
    for(uint32_t i=0;i<len;i++){ uint64_t n=lo+i; if(n<3)continue;
      // o[i-k] = omega(n-k)
      int nv=0, fk=0, vk=0;
      for(int k=1;k<=K && (uint64_t)k<n;k++){ if(o[(int)i-k]>k){ nv++; if(!fk)fk=k; vk=k; } }
      int pp = (o[(int)i-1]<=1);
      if(fk) firstkill[fk]++;
      if(pp){ cand++; nviol_c[nv>K?K:nv]++; if(fk)firstkill_c[fk]++; if(nv==1){ solo[vk]++; if(n>N-N/10 && solo[vk]<4) fprintf(g,"%llu k=%d omega=%d\n",(unsigned long long)n,vk,o[(int)i-vk]); } }
      if(nv==0){ nb++; decc++; mod30[n%30]++; if(n<2000||n>N-N/1000) fprintf(f,"%llu\n",(unsigned long long)n);
        if(last && n-last>maxgap){maxgap=n-last;gapat=last;} last=n; }
      if(n==dec){ printf("  snap cand %llu k2 %llu k3 %llu k4 %llu k5 %llu k6 %llu\n",(unsigned long long)cand,(unsigned long long)firstkill_c[2],(unsigned long long)firstkill_c[3],(unsigned long long)firstkill_c[4],(unsigned long long)firstkill_c[5],(unsigned long long)firstkill_c[6]); printf("upto %llu: barriers %llu (this decade %llu)\n",(unsigned long long)dec,(unsigned long long)nb,(unsigned long long)decc); decc=0; dec*=10; }
    }
    memcpy(tail,o+len-K,K);
  }
  printf("total barriers (n>=3) %llu, candidates (n-1 prime power) %llu\n",(unsigned long long)nb,(unsigned long long)cand);
  printf("maxgap %llu after %llu\n",(unsigned long long)maxgap,(unsigned long long)gapat);
  printf("first killer distance, all n:"); for(int k=1;k<=K;k++)printf(" %d:%llu",k,(unsigned long long)firstkill[k]); puts("");
  printf("first killer distance, candidates:"); for(int k=1;k<=K;k++)printf(" %d:%llu",k,(unsigned long long)firstkill_c[k]); puts("");
  printf("number of violations among candidates:"); for(int k=0;k<=K;k++)printf(" %d:%llu",k,(unsigned long long)nviol_c[k]); puts("");
  printf("solo killer distance (exactly one violation):"); for(int k=1;k<=K;k++)printf(" %d:%llu",k,(unsigned long long)solo[k]); puts("");
  printf("barriers mod 30:"); for(int r=0;r<30;r++) if(mod30[r]) printf(" %d:%llu",r,(unsigned long long)mod30[r]); puts("");
  return 0; }
