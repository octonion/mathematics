// Exact decimal full-period counts. C++17; no external dependencies.
// Sampling: std::mt19937_64 seed 20261119, uniform without replacement
// in each stated disjoint prime interval using shuffle.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>
#include <omp.h>
using namespace std;
uint64_t modpow(uint64_t a,uint64_t e,uint64_t n){uint64_t v=1;while(e){if(e&1)v=v*a%n;a=a*a%n;e>>=1;}return v;}
uint32_t order10(uint32_t p,const vector<int>&spf){uint32_t t=p-1,x=t;while(x>1){uint32_t q=spf[x];while(x%q==0)x/=q;while(t%q==0&&modpow(10,t/q,p)==1)t/=q;}return t;}
struct Row{int p,t,m,band;array<int,10> c{};array<int,100> b{};};
void counts(Row&v){int p=v.p,t=v.t;
 if(v.m==1){ // Each nonzero residue once; exact interval counts.
  for(int r=0;r<10;r++){int lo=max(int64_t(1),(int64_t(r)*p+9)/10),hi=min(int64_t(p-1),(int64_t(r+1)*p-1)/10);v.c[r]=max(0,hi-lo+1);}
  for(int r=0;r<100;r++){int lo=max(int64_t(1),(int64_t(r)*p+99)/100),hi=min(int64_t(p-1),(int64_t(r+1)*p-1)/100);v.b[r]=max(0,hi-lo+1);}
  return;
 }
 bool fold=(t%2==0);int L=fold?t/2:t;
 uint32_t rem=1;int first=-1,last=-1;
 for(int i=0;i<L;i++){
   uint32_t a=10*rem;int d=a/p;rem=a-d*p;
   v.c[d]++;if(fold)v.c[9-d]++;
   if(last>=0){v.b[last*10+d]++;if(fold)v.b[(9-last)*10+(9-d)]++;}
   else first=d;
   last=d;
 }
 if(fold){v.b[last*10+(9-first)]++;v.b[(9-last)*10+first]++;}
 else v.b[last*10+first]++;
 if((fold&&rem!=uint32_t(p-1))||(!fold&&rem!=1)){cerr<<"Orbit error "<<p<<"\n";exit(2);}
}
int main(int argc,char**argv){int maxN=100000000;vector<int>spf(maxN+1);vector<int>primes;for(int i=2;i<=maxN;i++){if(!spf[i]){spf[i]=i;primes.push_back(i);}for(int p:primes){if(p>spf[i]||int64_t(p)*i>maxN)break;spf[p*i]=p;}}
 mt19937_64 gen(20261119);vector<Row>rows;vector<pair<int,int>> bands={{2,100000},{100000,200000},{200000,500000},{500000,1000000},{1000000,2000000},{2000000,5000000},{5000000,10000000},{10000000,20000000},{20000000,50000000},{50000000,100000000}};
 for(int j=0;j<int(bands.size());j++) {auto [lo,hi]=bands[j];vector<int>sel;for(int p:primes)if(p>lo&&p<=hi&&p!=5)sel.push_back(p);int population=sel.size();if(j>=3&&sel.size()>4096){shuffle(sel.begin(),sel.end(),gen);sel.resize(4096);sort(sel.begin(),sel.end());}for(int p:sel)rows.push_back(Row{p,0,0,j});cerr<<"band "<<j<<" ("<<lo<<","<<hi<<"] population="<<population<<" sample="<<sel.size()<<"\n";}
 auto start=chrono::steady_clock::now();omp_set_num_threads(4);
 #pragma omp parallel for schedule(dynamic,32)
 for(size_t i=0;i<rows.size();i++){auto&v=rows[i];v.t=order10(v.p,spf);v.m=(v.p-1)/v.t;counts(v);}
 ofstream o("prime_statistics/prime_counts.csv");o<<"p,t,index,band,fold";for(int d=0;d<10;d++)o<<",n"<<d;for(int d=0;d<100;d++)o<<",b"<<d;o<<"\n";for(auto&v:rows){o<<v.p<<","<<v.t<<","<<v.m<<","<<v.band<<","<<(v.t%2==0);for(int n:v.c)o<<","<<n;for(int n:v.b)o<<","<<n;o<<"\n";}
 cerr<<"Rows "<<rows.size()<<" seconds "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"\n";
}
