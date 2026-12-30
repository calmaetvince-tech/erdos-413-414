// Find integers n <= X whose first violated barrier shift is exactly K (default 8):
// omega(n-k) <= k for 1 <= k < K and omega(n-K) > K.  Enumerates all m = n-K with omega(m) >= K+1.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64; typedef __uint128_t u128;
static u64 X; static int K; static int pr[200000], np; static u64 cand=0, hits=0, firsthit=0; static u64 found[100000];
static u64 mulmod(u64 a,u64 b,u64 m){return (u128)a*b%m;}
static u64 powmod(u64 a,u64 e,u64 m){u64 r=1;a%=m;while(e){if(e&1)r=mulmod(r,a,m);a=mulmod(a,a,m);e>>=1;}return r;}
static int isprime(u64 n){ if(n<2)return 0; static const u64 B[]={2,3,5,7,11,13,17,19,23,29,31,37};
  for(int i=0;i<12;i++){ if(n%B[i]==0) return n==B[i]; }
  u64 d=n-1; int s=0; while(!(d&1)){d>>=1;s++;}
  for(int i=0;i<12;i++){ u64 x=powmod(B[i],d,n); if(x==1||x==n-1)continue; int c=0; for(int r=1;r<s;r++){x=mulmod(x,x,n); if(x==n-1){c=1;break;}} if(!c)return 0; } return 1; }
static int omega(u64 n){ int w=0; for(int i=0;i<np;i++){ u64 p=pr[i]; if(p*p>n)break; if(n%p==0){w++; do n/=p; while(n%p==0);} }
  if(n==1) return w; if(isprime(n)) return w+1;
  // n composite with all prime factors > pr[np-1] (~2e4*...); at most 2 prime factors if n < P^3
  u64 r=(u64)llround(sqrt((double)n)); while(r*r>n)r--; while((r+1)*(r+1)<=n)r++; if(r*r==n) return w+1; return w+2; }
static int ppow(u64 n){ if(isprime(n))return 1; for(int e=2;e<=40;e++){ u64 r=(u64)llround(pow((double)n,1.0/e)); for(u64 t=(r>1?r-1:1);t<=r+1;t++){ u64 v=1; int ok=1; for(int j=0;j<e;j++){ if((u128)v*t>n){ok=0;break;} v*=t; } if(ok&&v==n&&isprime(t)) return 1; } } return 0; }
static int omega_le(u64 n,int k){ int w=0; for(int i=0;i<168;i++){ u64 p=pr[i]; if(p*p>n)break; if(n%p==0){w++; do n/=p; while(n%p==0);} }
  if(w>k) return 0; if(n==1) return 1; if(isprime(n)) return w+1<=k;
  if(w+2>k){ return ppow(n) ? (w+1<=k) : 0; }
  return w+omega(n)<=k; }
static void test(u64 m){ cand++; u64 n=m+K; if(n>X) return;
  if(!ppow(n-1)) return;
  for(int k=2;k<K;k++){ if(!omega_le(n-k,k)) return; }
  found[hits++]=n; }
static void dfs(int idx,u64 m,int cnt){ // m = product so far using primes with index < idx
  if(cnt>=K+1) test(m);
  for(int i=idx;i<np;i++){ u64 p=pr[i]; if((u128)m*p>X) break;
    // need remaining distinct primes possible? prune: if cnt+1 < K+1, need product of next primes to fit
    u64 q=m*p; 
    if(cnt+1<K+1){ u128 t=q; int need=K+1-(cnt+1); int j=i+1; while(need>0&&j<np){t*=pr[j]; if(t>X)break; j++;need--;} if(need>0) { if(i==idx) ; break; } }
    while(1){ dfs(i+1,q,cnt+1); if((u128)q*p>X)break; q*=p; }
  } }
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){ X=strtoull(argv[1],0,10); K=argc>2?atoi(argv[2]):8;
  int L=3000000; char*c=calloc(L+1,1); for(int i=2;i<=L;i++){ if(!c[i]){ if(np<200000)pr[np++]=i; for(long long j=(long long)i*i;j<=L;j+=i)c[j]=1; } }
  dfs(0,1,0); qsort(found,hits,sizeof(u64),cmp);
  printf("X=%llu K=%d candidates(omega>=%d)=%llu hits=%llu\n",X,K,K+1,cand,hits);
  for(u64 i=0;i<hits&&i<5;i++) printf("  n=%llu\n",found[i]); return 0; }
