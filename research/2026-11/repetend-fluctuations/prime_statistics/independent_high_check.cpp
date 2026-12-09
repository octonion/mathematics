// Separate direct full-orbit verifier: no order factoring, primitive-root
// formulas, folding, or consecutive-digit pair accumulation.
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
#include <algorithm>
#include <random>
#include <omp.h>
using namespace std;
int main(){ifstream f("prime_statistics/prime_counts.csv");string line;getline(f,line);vector<vector<int64_t>> rows;while(getline(f,line)){replace(line.begin(),line.end(),',',' ');istringstream in(line);vector<int64_t>r;int64_t v;while(in>>v)r.push_back(v);if(r[0]>10000000)rows.push_back(r);}mt19937_64 rng(20261121);shuffle(rows.begin(),rows.end(),rng);rows.resize(32);int failures=0;omp_set_num_threads(4);
#pragma omp parallel for reduction(+:failures) schedule(dynamic,1)
for(int i=0;i<32;i++){const auto&r=rows[i];uint64_t p=r[0],v=1,t=0;array<int64_t,10>c{};array<int64_t,100>b{};do{c[(10*v)/p]++;b[(100*v)/p]++;v=(10*v)%p;t++;}while(v!=1);bool ok=t==uint64_t(r[1]);for(int j=0;j<10;j++)ok&=c[j]==r[5+j];for(int j=0;j<100;j++)ok&=b[j]==r[15+j];if(!ok){failures++;}
}
cout<<"Direct full-orbit checks for 32 random primes >10m: "<<(failures?"FAILED":"PASSED")<<" (seed 20261121).\n";return failures?1:0;}
