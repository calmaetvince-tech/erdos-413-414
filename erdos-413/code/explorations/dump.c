#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define X 400000000u
static uint8_t *comp; // odd-only sieve
static inline int isprime(uint32_t n){ if(n<2)return 0; if(n==2)return 1; if(!(n&1))return 0; return !(comp[n>>4]>>((n>>1)&7)&1); }
int main(){
  comp=calloc(X/16+2,1);
  for(uint32_t i=3;(uint64_t)i*i<=X;i+=2) if(isprime(i)) for(uint64_t j=(uint64_t)i*i;j<=X;j+=2*i) comp[j>>4]|=1<<((j>>1)&7);
  int sp[30],ns=0; for(int i=3;i<100;i+=2) if(isprime(i)) sp[ns++]=i;
  int pr[3000],np=0; for(int i=101;i<15000;i+=2) if(isprime(i)) pr[np++]=i;
  int Q[]={3,5,7,11,13,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,271,277,281,283,293,307,311,313,317,331,337,347,349,353,359,367,373,379,383,389,397,401,409,419,421,431,433,439,443,449,457,461,463,467,479,487,491,499};
  int nq=sizeof(Q)/sizeof(int);
  FILE*fo=fopen("pop.bin","wb"); static long cnt[2][80][500]; long tot[2]={0,0}, byom[8]={0};
  for(uint32_t m=101;m<=X/2-1;m+=2){            // m odd, n-2=2m, n-1=2m+1
    int ok=1; for(int i=0;i<ns;i++) if(m%sp[i]==0){ok=0;break;} if(!ok)continue;
    if(!isprime(2*m+1))continue;
    uint32_t r=m; int om=0; for(int i=0;i<np&&(uint32_t)pr[i]*pr[i]<=r;i++) while(r%pr[i]==0){r/=pr[i];om++;} if(r>1)om++;
    byom[om]++; fwrite(&m,4,1,fo); fputc(om,fo); int g=om&1; tot[g]++; uint32_t n=2*m+2;
    for(int i=0;i<nq;i++) cnt[g][i][n%Q[i]]++;
  }
  printf("Omega counts 1..4: %ld %ld %ld %ld\n",byom[1],byom[2],byom[3],byom[4]);
  printf("odd %ld even %ld\n",tot[1],tot[0]);
  double chis=0; int dof=0; double worst=0; int wq=0;
  for(int i=0;i<nq;i++){ double c=0; int d=0;
    for(int a=0;a<Q[i];a++){ double o=cnt[1][i][a],e=cnt[0][i][a],s=o+e; if(s<50||a==2%Q[i])continue; double eo=s*tot[1]/(double)(tot[0]+tot[1]),ee=s-eo; c+=(o-eo)*(o-eo)/eo+(e-ee)*(e-ee)/ee; d++; }
    d-=1; printf("q=%d chi2=%.1f dof=%d\n",Q[i],c,d); chis+=c; dof+=d; if(d>0&&c/d>worst){worst=c/d;wq=Q[i];} }
  printf("TOTAL chi2=%.1f dof=%d  worst ratio %.2f at q=%d\n",chis,dof,worst,wq);
}
