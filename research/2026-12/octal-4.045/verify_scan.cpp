#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <vector>

static bool chi(unsigned v){return __builtin_parity(v & ~32u);}
static void require(bool ok,const char* message){if(!ok)throw std::runtime_error(message);}
int main(int argc,char**argv){
 require(argc==2,"usage: verify_scan prefix.u16");
 std::ifstream in(argv[1],std::ios::binary);
 std::vector<unsigned char> bytes((std::istreambuf_iterator<char>(in)),{});
 require(bytes.size()%2==0 && bytes.size()>2000,"bad data size");
 std::vector<unsigned> g(bytes.size()/2);
 for(size_t i=0;i<g.size();++i)g[i]=bytes[2*i]+256u*bytes[2*i+1];
 require(g[0]==0,"bad empty heap");
 const int N=(int)g.size()-1;
 std::vector<int> R;
 for(int n=1;n<=N;++n)if(!chi(g[n]))R.push_back(n);
 require(R.size()==33 && R.back()==497,"unexpected rare set");
 for(int n=1;n<=997;++n){
  std::vector<bool> options(65536,false);if(n==3)options[0]=true;
  for(int d:{0,2,3})for(int a=1;a<=n-d-1;++a)options[g[a]^g[n-d-a]]=true;
  unsigned m=0;while(options[m])++m;require(m==g[n],"initial full mex mismatch");
 }
 int max_radius=0,max_C=-100,max_C_n=0,max_low_rare=0;
 unsigned max_g=0;
 std::vector<int> seen(65536,0);
 for(int n=998;n<=N;++n){
  const unsigned v=g[n]; require(chi(v),"noncommon late value");max_g=std::max(max_g,v);
  int A=0,B=0;
  // Every common-valued option has exactly one rare endpoint, so this
  // proves absence from the FULL option set, including all central splits.
  for(int r:R)for(int d:{0,2,3}){
   unsigned option=g[r]^g[n-r-d];require(option!=v,"excluded value is an option");
   const unsigned w=g[r]/2, child=g[n-r-d]/2;
   if(w<32)A+=(child>=32);else B+=(child>=32);
  }
  if(A-B>max_C){max_C=A-B;max_C_n=n;}
  unsigned remaining=v;int depth=0;
  for(int a=1;remaining && a<=2115 && 2*a<=n;++a){
   depth=a;
   for(int d:{0,2,3}){
    const int b=n-d-a;if(b<a)continue;
    unsigned option=g[a]^g[b];
    if(option<v && seen[option]!=n){seen[option]=n;--remaining;if(!chi(option)&&option<64)max_low_rare=std::max(max_low_rare,a);}
   }
  }
  require(!remaining,"a smaller value lacks a certified witness");
  max_radius=std::max(max_radius,depth);
 }
 require(max_radius==2115,"unexpected radius");require(max_low_rare==294,"unexpected low rare depth");
 require(max_C==16 && max_C_n==631006,"unexpected crowding maximum");
 require(g[922651]==64,"regeneration mismatch");
 for(int n=922081;n<=922650;++n)require(g[n]<64,"low run mismatch");
 unsigned long long lo=0,hi=0;
 for(int r:R)for(int d:{0,2,3}){
  unsigned option=(g[r]/2)^(g[922651-r-d]/2);
  if(option<32)lo|=1ull<<option;else if(option<64)hi|=1ull<<(option-32);
 }
 require(lo==0xffffffffull,"lower block is not full");
 require(hi==((1ull<<2)|(1ull<<7)|(1ull<<13)|(1ull<<21)),"upper mask mismatch");
 std::cout<<"Verified all full SG recurrences through "<<N
 <<"; rare indices:33, last497; max_g="<<max_g
 <<"; max_radius="<<max_radius<<"; low_rare_radius="<<max_low_rare
 <<"; max(A-B)="<<max_C<<" at "<<max_C_n
 <<"; regeneration and both block masks verified.\n";
}
