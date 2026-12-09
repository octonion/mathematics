#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <string>
#include <vector>
using u64=uint64_t;
u64 power(u64 a,u64 b,u64 n){u64 v=1;while(b){if(b&1)v=v*a%n;a=a*a%n;b>>=1;}return v;}
int main(int argc,char**argv){
 const bool high=argc>2 && std::string(argv[2])=="high";
 const int maxn=high?100000000:10000000; const int exhaustive=high?0:100000; const int sample=5000;
 std::vector<int> spf(maxn+1);for(int i=2;i<=maxn;++i)if(!spf[i]){spf[i]=i;if((u64)i*i<=maxn)for(int j=i*i;j<=maxn;j+=i)if(!spf[j])spf[j]=i;}
 std::mt19937_64 rng(2026111901ULL);
 std::vector<std::pair<int,int>> ns; for(int n=2;n<=exhaustive;++n)ns.emplace_back(0,n);
 std::vector<std::pair<int,int>> bins=high?std::vector<std::pair<int,int>>{{10000000,20000000},{20000000,50000000},{50000000,100000000}}:std::vector<std::pair<int,int>>{{100000,500000},{500000,1000000},{1000000,2000000},{5000000,10000000}};
 for(int b=0;b<(int)bins.size();++b){std::set<int>s;std::uniform_int_distribution<int>d(bins[b].first+1,bins[b].second);while((int)s.size()<sample)s.insert(d(rng));for(int n:s)ns.emplace_back(b+(high?5:1),n);}
 std::ofstream f(argc>1?argv[1]:"integers.csv");f<<"bin,n,q,numerator,t,phi,index,omega,prime,fold";for(int d=0;d<10;++d)f<<",N"<<d;f<<'\n';
 u64 work=0;auto begun=std::chrono::steady_clock::now();
 for(auto [bin,n]:ns){int q=n,aa=0,bb=0;while(q%2==0){q/=2;++aa;}while(q%5==0){q/=5;++bb;}if(q==1)continue;
  int h=std::max(aa,bb);u64 a=power(2,h-aa,q)*power(5,h-bb,q)%q;
  int phi=q,qq=q,omega=0;while(qq>1){int p=spf[qq];++omega;phi-=phi/p;while(qq%p==0)qq/=p;}
  int t=phi,pp=phi;while(pp>1){int p=spf[pp];while(t%p==0&&power(10,t/p,q)==1)t/=p;while(pp%p==0)pp/=p;}
  bool prime=spf[q]==q;bool fold=t%2==0&&power(10,t/2,q)==u64(q-1);
  std::array<int,10> c{};
  if(prime&&t==q-1){for(int d=0;d<10;++d){int lo=(d*q+9)/10;int hi=((d+1)*q+9)/10;lo=std::max(lo,1);hi=std::min(hi,q);c[d]=std::max(hi-lo,0);}}
  else{int loops=fold?t/2:t;u64 r=a;for(int j=0;j<loops;++j){u64 y=10*r;int d=y/q;r=y-u64(d)*q;++c[d];if(fold)++c[9-d];}work+=loops;}
  f<<bin<<','<<n<<','<<q<<','<<a<<','<<t<<','<<phi<<','<<phi/t<<','<<omega<<','<<prime<<','<<fold;for(int x:c)f<<','<<x;f<<'\n';
  if(n%1000000==1)std::cerr<<"n="<<n<<" steps="<<work<<'\n';
 }
 std::cerr<<"rows="<<ns.size()<<" full_division_steps="<<work<<" seconds="<<std::chrono::duration<double>(std::chrono::steady_clock::now()-begun).count()<<'\n';
}
