#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
static int cls(int t){ switch(t){case 2:return 0;case 4:return 1;case 6:return 2;case 8:return 3;case 12:return 4;case 16:return 5;case 24:return 6;case 32:return 7;case 48:return 8;case 64:return 9;default:return 10;} }
int main(int argc,char**argv){
  uint64_t k=strtoull(argv[1],0,10), A=k*k, W=(k+100)*(k+100)-A+10;
  uint32_t R=(uint32_t)sqrt((double)(A+W))+2; char*c=calloc(R+1,1);
  uint16_t*t=malloc(sizeof(uint16_t)*W); uint64_t*rem=malloc(sizeof(uint64_t)*W);
  for(uint64_t i=0;i<W;i++){t[i]=1;rem[i]=A+i;}
  for(uint32_t p=2;p<=R;p++){ if(c[p])continue; for(uint64_t j=(uint64_t)p*p;j<=R;j+=p)c[j]=1;
    for(uint64_t x=(A+p-1)/p*p;x<A+W;x+=p){ uint64_t i=x-A; int e=0; while(rem[i]%p==0){rem[i]/=p;e++;} t[i]*=(e+1);} }
  for(uint64_t i=0;i<W;i++) if(rem[i]>1)t[i]*=2;
  char*on=calloc(W,1); double vis[11][2]={{0}},tot[11][2]={{0}};
  for(uint64_t K=k;K<k+100;K++){ uint64_t a=K*K-A, b=(K+1)*(K+1)-A, mid=(a+b)/2;
    uint64_t x=a+1; if(((A+x)&1)==0)x++; uint64_t x0=x;
    while(x<b){ on[x]=1; x+=t[x]; } int hit=(x==b);
    uint64_t y=x0+600; while(y<mid) y+=t[y]; while(y<b && !on[y] && y<mid+2000) y+=t[y];
    if(y<b && on[y] && y<mid+2000){
      for(uint64_t i=mid+2000;i<b;i++){ if(((A+i)&1)==0)continue; int cl=cls(t[i]), m3=((A+i)%3==0); tot[cl][m3]++; if(on[i])vis[cl][m3]++; }
      if(((A+b)&1)==1){ printf("S %llu %d\n",(unsigned long long)(K+1),hit);
        for(uint64_t j=2;j<=1000;j+=2) if(t[b-j]==j){ uint64_t m=b-j; printf("D %llu %llu %d %d",(unsigned long long)(K+1),(unsigned long long)j,(int)on[m],(int)((A+m)%3==0));
          for(uint64_t tt=2;tt<=1000;tt+=2) if(m-tt>mid+2000 && t[m-tt]==tt) printf(" %llu:%d",(unsigned long long)tt,(int)((A+m-tt)%3==0));
          printf("\n"); } } }
    x=x0; while(x<b){ on[x]=0; x+=t[x]; } }
  printf("G %llu",(unsigned long long)k); for(int i=0;i<11;i++)for(int m=0;m<2;m++)printf(" %.0f %.0f",vis[i][m],tot[i][m]); printf("\n");
  return 0; }
