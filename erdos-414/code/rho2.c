#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
// tau on window [A, A+W), follow odd orbits, stats of river after burn-in
int main(int argc,char**argv){
  uint64_t k=strtoull(argv[1],0,10), A=k*k, W=20000000;
  uint32_t R=(uint32_t)sqrt((double)(A+W))+2; char*c=calloc(R+1,1);
  uint16_t*t=malloc(sizeof(uint16_t)*W); uint64_t*rem=malloc(sizeof(uint64_t)*W);
  for(uint64_t i=0;i<W;i++){t[i]=1;rem[i]=A+i;}
  for(uint32_t p=2;p<=R;p++){ if(c[p])continue; for(uint64_t j=(uint64_t)p*p;j<=R;j+=p)c[j]=1;
    for(uint64_t x=(A+p-1)/p*p;x<A+W;x+=p){ uint64_t i=x-A; int e=0; while(rem[i]%p==0){rem[i]/=p;e++;} t[i]*=(e+1);} }
  for(uint64_t i=0;i<W;i++) if(rem[i]>1)t[i]*=2;
  char*on=calloc(W,1); double vis[15]={0},tot[15]={0}; uint64_t steps=0,sum=0; int good=0,bad=0;
  for(uint64_t K=k;K<k+100;K++){ uint64_t a=K*K-A, b=(K+1)*(K+1)-A, mid=(a+b)/2;
    uint64_t x=(a+1)|1; if(((A+x)&1)==0)x++; uint64_t x0=x; 
    while(x<b){ on[x]=1; x+=t[x]; }
    uint64_t y=x0+600; while(y<mid) y+=t[y]; while(y<b && !on[y] && y<mid+2000) y+=t[y];
    if(y<b && on[y] && y<mid+2000){ good++; 
      for(uint64_t i=(mid+2000)|1;i<b;i++){ if(((A+i)&1)==0)continue; uint64_t n=A+i; int r=n%15; tot[r]++; if(on[i]){vis[r]++; steps++; sum+=t[i];} } }
    else bad++;
    x=x0; while(x<b){ on[x]=0; x+=t[x]; } }
  double T=0,V=0; for(int r=0;r<15;r++){T+=tot[r];V+=vis[r];}
  printf("k=%llu annuli ok=%d bad=%d meanstep=%.3f rho=%.5f |",(unsigned long long)k,good,bad,(double)sum/steps,V/T);
  double v[4]={0},u[4]={0}; for(int r=0;r<15;r++){int cl=(r%3==0)*2+(r%5==0); v[cl]+=vis[r];u[cl]+=tot[r];}
  printf(" rho[none]=%.5f rho[5]=%.5f rho[3]=%.5f rho[15]=%.5f\n",v[0]/u[0],v[1]/u[1],v[2]/u[2],v[3]/u[3]);
  return 0; }
