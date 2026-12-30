#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define W 60000
int main(int argc,char**argv){
  uint64_t k0=strtoull(argv[1],0,10); int NS=atoi(argv[2]);
  uint64_t top=(k0+2*(uint64_t)NS+4); uint32_t R=(uint32_t)top+2; char*c=calloc(R+1,1); uint32_t*P=malloc(sizeof(uint32_t)*(R/8+1000)); int np=0;
  for(uint32_t i=2;i<=R;i++){ if(!c[i]){P[np++]=i; for(uint64_t j=(uint64_t)i*i;j<=R;j+=i)c[j]=1;} }
  static uint16_t t[W+1]; static uint64_t rem[W+1]; static char on[W+1];
  uint64_t sq=0,merged=0,hits=0,doors=0,d2=0,used=0; double sl=0, vis=0, tot=0; uint64_t stepsum=0,steps=0;
  uint64_t K0=(k0%2==0)?k0+1:k0; // odd roots
  for(int s=0;s<NS;s++){ uint64_t K=K0+2*(uint64_t)s, N=K*K, A=N-W;
    for(int i=0;i<=W;i++){t[i]=1;rem[i]=A+i;}
    for(int q=0;q<np;q++){ uint64_t p=P[q]; if(p*p>N)break; uint64_t x=(A+p-1)/p*p;
      for(;x<=N;x+=p){ int i=x-A; int e=0; do{rem[i]/=p;e++;}while(rem[i]%p==0); t[i]*=(e+1);} }
    for(int i=0;i<=W;i++) if(rem[i]>1)t[i]*=2;
    // three odd starts
    int st[3]={1,1001,30001}; for(int a=0;a<3;a++) if(((A+st[a])&1)==0) st[a]++;
    memset(on,0,sizeof on); int x=st[0]; while(x<W){ on[x]=1; x+=t[x]; } int hit=(x==W);
    int ok=1; for(int a=1;a<3;a++){ int y=st[a]; while(y<W-2000 && !(on[y]&&y>=st[a])) y+=t[y]; if(!(y<W-2000 && on[y])) ok=0; }
    sq++; if(!ok) continue; merged++; hits+=hit; sl+=1/log((double)N);
    for(int i=W-20000;i<W;i++){ if(((A+i)&1)==0)continue; tot++; if(on[i]){vis++; steps++; stepsum+=t[i];} }
    for(int j=2;j<=2000;j+=2) if(t[W-j]==j){ doors++; if(j==2)d2++; if(on[W-j])used++; }
  }
  printf("k0=%llu squares=%llu merged=%llu hits=%llu rate=%.4f hit*ln=%.3f (+-%.1f%%) doors/sq=%.3f doors*ln=%.2f j2*ln=%.3f use/door=%.4f density=%.4f meanstep=%.2f ln(k^2)=%.2f\n",
    (unsigned long long)k0,(unsigned long long)sq,(unsigned long long)merged,(unsigned long long)hits,(double)hits/merged,hits/sl,100/sqrt((double)hits),(double)doors/merged,doors/sl,d2/sl,(double)used/doors,vis/tot,(double)stepsum/steps,2*log((double)k0));
  return 0; }
