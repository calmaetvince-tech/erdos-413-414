#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int pr[4000],np=0;
static int omega(uint32_t m){int w=0;for(int i=0;i<np&&(uint32_t)pr[i]*pr[i]<=m;i++){if(m%pr[i]==0){w++;do m/=pr[i];while(m%pr[i]==0);}}if(m>1)w++;return w;}
int main(){
  for(int i=2;i<31700;i++){int ok=1;for(int d=2;d*d<=i;d++)if(i%d==0){ok=0;break;}if(ok)pr[np++]=i;}
  static long B[14][16],U[14][16]; long nb=0,nu=0;
  FILE*f=fopen("barriers_all.txt","r"); long n;
  while(fscanf(f,"%ld",&n)==1){ if(n<=100000000||n%6)continue; nb++; for(int k=0;k<=12;k++)B[k][omega(n-k)]++; }
  uint64_t s=88172645463325252ULL;
  for(long t=0;t<3000000;t++){ s^=s<<13;s^=s>>7;s^=s<<17; long m=100000000+ (long)(s%900000000ULL); m-=m%6; if(m<=100000000)continue; nu++; for(int k=0;k<=12;k++)U[k][omega(m-k)]++; }
  printf("%ld %ld\n",nb,nu);
  for(int k=0;k<=12;k++){for(int j=0;j<12;j++)printf("%ld ",B[k][j]);printf("\n");}
  for(int k=0;k<=12;k++){for(int j=0;j<12;j++)printf("%ld ",U[k][j]);printf("\n");}
}
