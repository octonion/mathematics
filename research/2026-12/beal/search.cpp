// Section 2 of Yao, Hexagon 2612.00786v1. All root decisions are integer comparisons.
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using Integer = __uint128_t;
using Count = std::uint64_t;

Integer power(unsigned base, unsigned exponent) {
    Integer x = 1;
    while (exponent--) x *= base; // input bounds guarantee the result fits
    return x;
}

bool exact_power(Integer value, unsigned exponent, unsigned max_root) {
    unsigned low = 2, high = max_root;
    while (low <= high) {
        unsigned mid = low + (high - low) / 2;
        // mid <= floor(B^(1/i)); computed from B below.
        Integer test = power(mid, exponent);
        if (test == value) return true;
        if (test < value) low = mid + 1;
        else high = mid - 1;
    }
    return false;
}

struct Filter {
    unsigned mod;
    std::vector<bool> residues;
    explicit Filter(unsigned m, unsigned exp): mod(m), residues(m) {
        for (unsigned r = 0; r < m; ++r) {
            unsigned long long x = 1;
            for (unsigned e = 0; e < exp; ++e) x = x * r % m;
            residues[x] = true;
        }
    }
    bool allows(unsigned a, unsigned b, bool sum) const {
        unsigned r = sum ? a+b : a+mod-b;
        return residues[r >= mod ? r-mod : r];
    }
};

struct Term { Integer value; unsigned r1, r2; };

std::vector<Term> terms(unsigned n, unsigned exp, const Filter& a, const Filter& b) {
    std::vector<Term> out(n+1);
    for (unsigned t=2; t<=n; ++t) {
        Integer x=power(t,exp);
        out[t]={x, unsigned(x%a.mod), unsigned(x%b.mod)};
    }
    return out;
}

int main() {
    unsigned i,j,k,n,m,boxes=0,hits=0,primitive=0;
    Count pairs=0;
    std::string decimal;
    while (std::cin >> i >> j >> k >> decimal >> n >> m) {
        Integer bound=0;
        for (char c:decimal) bound=bound*10+(c-'0');
        unsigned root=1;
        // n can reach millions; use doubling, then binary search with overflow guard.
        auto admissible=[&](unsigned r) {
            Integer x=1;
            for (unsigned e=0;e<i;++e) { if (x>bound/r) return false; x*=r; }
            return true;
        };
        while (admissible(root*2)) root*=2;
        unsigned lo=root, hi=root*2-1;
        while (lo<hi) { unsigned mid=lo+(hi-lo+1)/2; if (admissible(mid)) lo=mid; else hi=mid-1; }
        root=lo;
        Filter a(i==3 ? 7*13*19*37 : 16*5*13*17, i);
        Filter b(i==3 ? 9*31*43 : 7*11*19*31, i);
        auto ys=terms(n,j,a,b), zs=terms(m,k,a,b);
        for (unsigned y=2;y<=n;++y) {
            for (unsigned z=(j==k ? y+1 : 2);z<=m;++z) {
                ++pairs;
                const Term &u=ys[y], &v=zs[z];
                auto test=[&](const Term& big,const Term& small,bool sum) {
                    if (!a.allows(big.r1,small.r1,sum) || !b.allows(big.r2,small.r2,sum)) return;
                    Integer x=sum ? big.value+small.value : big.value-small.value;
                    if (x<=bound && exact_power(x,i,root)) {
                        ++hits; primitive += std::gcd(y,z)==1;
                        std::cout << i << ' ' << j << ' ' << k << " y=" << y << " z=" << z
                                  << (sum ? " sum" : " difference") << '\n';
                    }
                };
                test(u,v,true);
                if (u.value>=v.value) test(u,v,false); else test(v,u,false);
            }
        }
        ++boxes;
    }
    std::cout << "boxes=" << boxes << " pairs=" << pairs << " hits=" << hits
              << " primitive=" << primitive << '\n';
    return !(boxes==117 && pairs==1464290732 && hits==44 && primitive==0);
}
