#include <array>
#include <chrono>
#include <cmath>
#include <complex>
#include <fstream>
#include <iostream>
#include <random>
#include <string>
#include <vector>
// Root-owned companion model; exact-index Chebotarev local model,
// not fitted to any observed digit counts. psi(2)=i modulo 5.
int main(int argc,char**argv){
 int bound=argc>2?std::stoi(argv[2]):10000;
 int samples=argc>3?std::stoi(argv[3]):30000;
 bool biased=argc>4?std::stoi(argv[4]):1;
 std::vector<int>primes;std::vector<bool>comp(bound+1);for(int i=2;i<=bound;++i)if(!comp[i]){if(i!=2&&i!=5)primes.push_back(i);for(int j=2*i;j<=bound;j+=i)comp[j]=true;}
 std::mt19937_64 rng(2026111902ULL);std::uniform_real_distribution<double>unif(0,1);
 std::ofstream f(argc>1?argv[1]:"euler_model.csv");f<<"epsilon,s";for(int d=0;d<10;++d)f<<",Z"<<d;f<<'\n';
 const double pi=acos(-1.0);std::array<int,4>rr={1,3,7,9};std::array<std::complex<double>,5>psi={0.,1.,std::complex<double>(0,1),std::complex<double>(0,-1),-1.};
 for(int eps:{1,-1})for(int s:{1,-1}){
  double C[10][4]{};for(int d=0;d<10;++d)for(int j=0;j<4;++j){
   auto a=[&](int r){return eps==1?sin(2*pi*r*(d+1)/10)-sin(2*pi*r*d/10):cos(2*pi*r*d/10)-cos(2*pi*r*(d+1)/10);};
   C[d][j]=a(rr[j]);int twopow=1;for(int k=1;k<=4;++k){twopow*=2;C[d][j]+=pow(s/2.0,k)*a((twopow*rr[j])%10)/(1-1./16);}
   C[d][j]+=s/(5.0-s)*a(5);C[d][j]/=pi*sqrt(2.0);
  }
  for(int it=0;it<samples;++it){
   double L0=1,L2=1;std::complex<double>L1=1.;
   for(int q:primes){double mean=biased?-(eps==-1&&q%4==3?-1.:1.)/(double(q)*(q-1)-1):0.;double x=unif(rng)<(1+mean)/2?1.:-1.;double v=x/q;
    L0/=1-v;int a=q%5;double chi5=(a==1||a==4)?1.:-1.;L2/=1-v*chi5;L1/=1.-v*psi[a];
   }
   double V[4];for(int j=0;j<4;++j){auto p=psi[rr[j]%5];V[j]=(L0+std::real(p*p)*L2+2*std::real(std::conj(p)*L1))/4;}
   f<<eps<<','<<s;for(int d=0;d<10;++d){double z=0;for(int j=0;j<4;++j)z+=C[d][j]*V[j];if(std::abs(z)<1e-13)z=0;f<<','<<z;}f<<'\n';
  }
  std::cerr<<"finished epsilon="<<eps<<" s="<<s<<" bound="<<bound<<" biased="<<biased<<'\n';
 }
}
