#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define K 12
#define SEG (1<<22)
#define NC (5*210*11*13)
typedef struct { uint32_t n, p[4], j34, all; } C;
static C *T; 
static void report(uint64_t dec){
  // levels: 0 global, 1 = a x mod210, 2 = full
  double N=0,all=0,p[4]={0},j34=0;
  static C L1[5*210]; memset(L1,0,sizeof L1);
  for(int c=0;c<NC;c++){ C*t=&T[c]; if(!t->n)continue; N+=t->n; all+=t->all; j34+=t->j34; for(int k=0;k<4;k++)p[k]+=t->p[k];
    C*u=&L1[c/(11*13)]; u->n+=t->n; u->all+=t->all; u->j34+=t->j34; for(int k=0;k<4;k++)u->p[k]+=t->p[k]; }
  double g=1; for(int k=0;k<4;k++) g*=p[k]/N;
  double s1=0,s2=0,q1=0,q2=0;
  for(int c=0;c<5*210;c++){ C*u=&L1[c]; if(!u->n)continue; double x=u->n; for(int k=0;k<4;k++)x*=(double)u->p[k]/u->n; s1+=x; q1+=(double)u->p[0]*u->p[1]/u->n; }
  for(int c=0;c<NC;c++){ C*u=&T[c]; if(!u->n)continue; double x=u->n; for(int k=0;k<4;k++)x*=(double)u->p[k]/u->n; s2+=x; q2+=(double)u->p[0]*u->p[1]/u->n; }
  printf("to %llu: pairs %.0f survive %.3f%% | indep global %.3f%% | indep within a,mod210 %.3f%% | within a,mod30030 %.3f%% | R34 global %.4f, within210 %.4f, within30030 %.4f | marg k3 %.3f k4 %.3f k5 %.3f k6 %.3f\n",
   (unsigned long long)dec,N,100*all/N,100*g,100*s1/N,100*s2/N, j34/(p[0]*p[1]/N), j34/q1, j34/q2, 100*p[0]/N,100*p[1]/N,100*p[2]/N,100*p[3]/N);
  memset(T,0,sizeof(C)*NC);
}
int main(int argc,char**argv){
  uint64_t N=strtoull(argv[1],0,10); T=calloc(NC,sizeof(C));
  uint32_t R=(uint32_t)sqrt((double)N)+2; char*c=calloc(R+1,1); uint32_t*P=malloc(sizeof(uint32_t)*(R/2+10)); int np=0;
  for(uint32_t i=2;i<=R;i++){ if(!c[i]){P[np++]=i; for(uint64_t j=(uint64_t)i*i;j<=R;j+=i)c[j]=1;} }
  uint8_t*om=malloc(SEG+K+1); uint64_t*rem=malloc(sizeof(uint64_t)*SEG); uint8_t tail[K+1]; memset(tail,0,sizeof tail);
  uint64_t dec=100000;
  for(uint64_t lo=1; lo<=N; lo+=SEG){
    uint64_t hi=lo+SEG-1; if(hi>N)hi=N; uint32_t len=hi-lo+1;
    memcpy(om,tail,K); uint8_t*o=om+K; memset(o,0,len);
    for(uint32_t i=0;i<len;i++)rem[i]=lo+i;
    for(int t=0;t<np;t++){ uint64_t p=P[t]; if(p*p>hi)break; uint64_t s=(lo+p-1)/p*p;
      for(uint64_t x=s;x<=hi;x+=p){ uint32_t i=x-lo; o[i]++; do rem[i]/=p; while(rem[i]%p==0);} }
    for(uint32_t i=0;i<len;i++) if(rem[i]>1)o[i]++;
    for(uint32_t i=0;i<len;i++){ uint64_t n=lo+i; 
      if(n>100000 && o[(int)i-1]<=1 && o[(int)i-2]<=2 && !(n&1)){
        int a=__builtin_ctzll(n-2); if(a>5)a=5;
        int cls=(((a-1)*210+(int)(n%210))*11+(int)(n%11))*13+(int)(n%13);
        C*t=&T[cls]; t->n++; int ok=1, e[4];
        for(int k=3;k<=6;k++){ e[k-3]=(o[(int)i-k]<=k); t->p[k-3]+=e[k-3]; ok&=e[k-3]; }
        for(int k=7;k<=9;k++) ok&=(o[(int)i-k]<=k);
        t->j34+=e[0]&e[1]; t->all+=ok; }
      if(n==dec){ if(dec>100000) report(dec); else memset(T,0,sizeof(C)*NC); dec*=10; }
    }
    memcpy(tail,o+len-K,K);
  }
  return 0; }
