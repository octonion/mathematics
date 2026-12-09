#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

// Exact sparse-space evaluation: all common options are found using the
// current rare indices. Every lower rare option is then verified by a legal
// split. No extinction assumption is used.
static bool chi(unsigned v) { return __builtin_parity(v & ~32u); }
struct Record { int n,g,target,a,b,d,ga,gb; };
struct Block { long long count=0, high=0, scan_sum=0; int max_g=0,max_depth=0,record_n=0; };

int main(int argc,char**argv) {
  const int limit=argc>1?std::atoi(argv[1]):1048576;
  const std::string base=argc>2?argv[2]:"scan";
  constexpr int capacity=65536;
  std::vector<std::uint16_t> g(limit+1,0);
  std::vector<int> rare;
  std::array<int,capacity> stamp{},depth{},wit_d{},wit_b{};
  std::array<bool,capacity> character{};
  for(int v=0;v<capacity;++v)character[v]=chi(v);
  std::vector<Record> records;
  std::array<Record,capacity> rare_target_records{};
  std::array<Block,32> blocks{};
  int maximum=0,global_depth=0,low_run=0,longest_low=0,longest_low_end=0;
  std::array<int,capacity> frequencies{};
  std::vector<int> low_run_records;
  auto set_value=[&](int v,int n,int a,int b,int d) {
    if(v>=capacity){std::cerr<<"capacity exceeded\n";std::exit(2);}
    if(stamp[v]!=n||a<depth[v]){stamp[v]=n;depth[v]=a;wit_b[v]=b;wit_d[v]=d;}
  };
  for(int n=1;n<=limit;++n) {
    // First pass: only common-valued options, plus the terminal option.
    if(n==3)set_value(0,n,0,0,3);
    for(int a:rare) {
      if(a>=n)break;
      for(int d:{0,2,3}) {
        const int b=n-d-a;
        if(b<1)continue;
        const int v=g[a]^g[b];
        if(character[v])set_value(v,n,std::min(a,b),std::max(a,b),d);
      }
    }
    int candidate=0;
    while(!character[candidate]||stamp[candidate]==n)++candidate;
    if(candidate>=capacity){std::cerr<<"capacity exceeded\n";return 2;}
    int remaining=0;
    for(int v=0;v<candidate;++v) if(!character[v]&&stamp[v]!=n)++remaining;
    int scanned=0;
    for(int a=1;remaining&&a<=n/2;++a) {
      scanned=a;
      for(int d:{0,2,3}) {
        const int b=n-d-a;
        if(b<a)continue;
        const int v=g[a]^g[b];
        if(v<candidate&&!character[v]&&stamp[v]!=n) {
          set_value(v,n,a,b,d);--remaining;
        }
      }
    }
    int value=0;
    while(stamp[value]==n)++value;
    g[n]=value;++frequencies[value];
    maximum=std::max(maximum,value);
    if(!character[value])rare.push_back(n);
    int full_depth=0,target=0;
    for(int v=0;v<value;++v) if(depth[v]>full_depth){full_depth=depth[v];target=v;}
    if(n>=998) for(int v=0;v<value;++v) if(!character[v] && depth[v]>rare_target_records[v].a)
      rare_target_records[v]={n,value,v,depth[v],wit_b[v],wit_d[v],g[depth[v]],g[wit_b[v]]};
    if(full_depth>global_depth) {
      global_depth=full_depth;
      records.push_back({n,value,target,full_depth,wit_b[target],wit_d[target],g[full_depth],g[wit_b[target]]});
    }
    int j=31-__builtin_clz((unsigned)n);
    auto& block=blocks[j]; ++block.count;block.high+=(value>=64);block.scan_sum+=scanned;
    block.max_g=std::max(block.max_g,value);
    if(full_depth>block.max_depth){block.max_depth=full_depth;block.record_n=n;}
    if(n>=498) {
      if(value<64)++low_run;else low_run=0;
      if(low_run>longest_low){longest_low=low_run;longest_low_end=n;}
    }
  }
  std::ofstream raw(base+".u16",std::ios::binary);
  raw.write(reinterpret_cast<const char*>(g.data()),g.size()*sizeof(g[0]));
  std::ofstream out(base+".json");
  out<<"{\n\"limit\":"<<limit<<",\"max_g\":"<<maximum<<",\"max_witness_radius\":"<<global_depth
     <<",\"longest_run_below_64_after_497\":"<<longest_low<<",\"longest_run_end\":"<<longest_low_end<<",\n\"rare\":[";
  for(size_t i=0;i<rare.size();++i){if(i)out<<',';out<<'['<<rare[i]<<','<<g[rare[i]]<<']';}
  out<<"],\n\"frontier_records\":[";
  for(size_t i=0;i<records.size();++i){auto r=records[i];if(i)out<<',';out<<"{\"n\":"<<r.n<<",\"g\":"<<r.g<<",\"target\":"<<r.target<<",\"a\":"<<r.a<<",\"b\":"<<r.b<<",\"d\":"<<r.d<<",\"ga\":"<<r.ga<<",\"gb\":"<<r.gb<<'}';}
  out<<"],\n\"rare_target_records\":[";
  bool target_first=true;
  for(auto r:rare_target_records) if(r.n){if(!target_first)out<<',';target_first=false;out<<"{\"n\":"<<r.n<<",\"g\":"<<r.g<<",\"target\":"<<r.target<<",\"a\":"<<r.a<<",\"b\":"<<r.b<<",\"d\":"<<r.d<<",\"ga\":"<<r.ga<<",\"gb\":"<<r.gb<<'}';}
  out<<"],\n\"dyadic_blocks\":[";
  bool first=true;
  for(int j=0;j<32;++j)if(blocks[j].count){auto b=blocks[j];if(!first)out<<',';first=false;out<<"{\"start\":"<<(1ull<<j)<<",\"count\":"<<b.count<<",\"high_count\":"<<b.high<<",\"max_g\":"<<b.max_g<<",\"max_radius\":"<<b.max_depth<<",\"record_n\":"<<b.record_n<<",\"total_scan_depth\":"<<b.scan_sum<<'}';}
  out<<"],\n\"frequencies\":{";
  first=true;for(int v=0;v<capacity;++v)if(frequencies[v]){if(!first)out<<',';first=false;out<<'"'<<v<<"\":"<<frequencies[v];}
  out<<"}\n}\n";
  std::cout<<"limit="<<limit<<" max_g="<<maximum<<" rare_count="<<rare.size()<<" last_rare="<<rare.back()<<" max_radius="<<global_depth<<" longest_low_run="<<longest_low<<" end="<<longest_low_end<<'\n';
}
