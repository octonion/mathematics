// Universal Fast C++17+OpenMP Exact Finite-n Flag-Algebra Engine (m <= 9!)
// Builds from first principles for ANY (s, t, m):
//   - All canonical unlabeled (K_s, I_t)-free graphs G_0 .. G_m (zero-hash BnB canonicalizer)
//   - Optional complement-orbit involution comp_map (when s == t)
//   - Exact sparse containment matrices C_q (q = 1..m-1)
//   - ALL standard flag moment blocks M^{sigma, ell} with 2*ell - k <= m (maximal ell per k),
//     retaining ALL exact finite-n overlap orders q = ell .. 2*ell - k!
//   - Localized vertex/pair/triple/quad/quint blocks: K1_lin, K1_quad, K2_lin, I2_lin,
//     plus optional higher anchors K3_lin, I3_lin, K4_lin, I4_lin, I5_lin, I6_lin!
//
// Compile: g++ -O3 -std=c++17 -march=native -fopenmp gen_flag_family.cpp -o gen_flag_family
// Usage:   gen_flag_family <s> <t> <m> <out.bin> [fold_comp=0|1] [extra_loc=0|1]

#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <tuple>
#include <unordered_map>
#include <vector>
#ifdef _OPENMP
#include <omp.h>
#endif

using namespace std;

static constexpr int MAXN = 10;

struct SmallGraph {
    int n = 0;
    array<uint16_t, MAXN> adj{};
    int ne = 0;
    uint64_t canon = 0;
};

static inline int popc(uint16_t x) { return __builtin_popcount(x); }

// 100% EXACT column-major BnB canonicalizer over (n-k)! permutations (handles n <= 9, 36 bits <= uint64_t)
struct ExactCanonBnB {
    const array<uint16_t, MAXN>& adj;
    int n, k, tot_bits;
    uint64_t best;
    int perm[MAXN];

    void dfs(int pos, uint16_t used, uint64_t cur, int bits_so_far) {
        if (pos == n) {
            if (cur < best) best = cur;
            return;
        }
        int rem_after = tot_bits - (bits_so_far + pos);
        for (int v = k; v < n; ++v) {
            if ((used >> v) & 1u) continue;
            uint16_t av = adj[v];
            uint64_t nxt = cur;
            for (int r = 0; r < pos; ++r)
                nxt = (nxt << 1) | ((av >> perm[r]) & 1u);
            if (nxt > (best >> rem_after)) continue;
            perm[pos] = v;
            dfs(pos + 1, used | (uint16_t)(1u << v), nxt, bits_so_far + pos);
        }
    }

    uint64_t run() {
        tot_bits = n * (n - 1) / 2;
        if (tot_bits == 0) return 0;
        best = ~0ULL;
        uint64_t init_code = 0;
        int init_bits = 0;
        uint16_t used = 0;
        for (int c = 0; c < k; ++c) {
            perm[c] = c;
            used |= (uint16_t)(1u << c);
            uint16_t ac = adj[c];
            for (int r = 0; r < c; ++r) {
                init_code = (init_code << 1) | ((ac >> r) & 1u);
                ++init_bits;
            }
        }
        dfs(k, used, init_code, init_bits);
        return best;
    }
};

static inline uint64_t exact_canon(const array<uint16_t, MAXN>& adj, int n, int k = 0) {
    ExactCanonBnB b{adj, n, k, 0, ~0ULL, {}};
    return b.run();
}

static inline array<uint16_t, MAXN> decode_canon(uint64_t code, int n) {
    array<uint16_t, MAXN> adj{};
    int bit = n * (n - 1) / 2;
    for (int c = 0; c < n; ++c) {
        for (int r = 0; r < c; ++r) {
            --bit;
            if ((code >> bit) & 1ULL) {
                adj[c] |= (uint16_t)(1u << r);
                adj[r] |= (uint16_t)(1u << c);
            }
        }
    }
    return adj;
}

static inline array<uint16_t, MAXN> induced_sub(const array<uint16_t, MAXN>& adj, const int* verts, int k) {
    array<uint16_t, MAXN> out{};
    for (int a = 0; a < k; ++a) {
        uint16_t ma = adj[verts[a]];
        for (int b = a + 1; b < k; ++b) {
            if ((ma >> verts[b]) & 1u) {
                out[a] |= (uint16_t)(1u << b);
                out[b] |= (uint16_t)(1u << a);
            }
        }
    }
    return out;
}

static bool has_clique_mask(const array<uint16_t, MAXN>& adj, int n, uint16_t cand, int rem, bool comp) {
    if (rem == 0) return true;
    if (popc(cand) < rem) return false;
    uint16_t full = (uint16_t)((1u << n) - 1u);
    while (cand) {
        int v = __builtin_ctz(cand);
        cand &= (uint16_t)(cand - 1u);
        uint16_t av = comp ? (uint16_t)((full ^ adj[v]) & ~(1u << v)) : adj[v];
        if (has_clique_mask(adj, n, (uint16_t)(cand & av), rem - 1, comp)) return true;
    }
    return false;
}

static bool is_free(const array<uint16_t, MAXN>& adj, int n, int s, int t) {
    uint16_t full = (uint16_t)((1u << n) - 1u);
    if (has_clique_mask(adj, n, full, s, false)) return false;
    if (has_clique_mask(adj, n, full, t, true)) return false;
    return true;
}

static bool find_one_iso(const array<uint16_t, MAXN>& adjJ, const int* S, const SmallGraph& sig, int* out_phi) {
    int k = sig.n;
    int p[MAXN];
    for (int i = 0; i < k; ++i) p[i] = i;
    do {
        bool ok = true;
        for (int a = 0; a < k && ok; ++a) {
            for (int b = a + 1; b < k; ++b) {
                bool e1 = ((adjJ[S[p[a]]] >> S[p[b]]) & 1u) != 0;
                bool e2 = ((sig.adj[a] >> b) & 1u) != 0;
                if (e1 != e2) { ok = false; break; }
            }
        }
        if (ok) {
            for (int i = 0; i < k; ++i) out_phi[i] = S[p[i]];
            return true;
        }
    } while (next_permutation(p, p + k));
    return false;
}

static vector<array<int, MAXN>> get_auts(const SmallGraph& sig) {
    int k = sig.n;
    vector<array<int, MAXN>> auts;
    int p[MAXN];
    for (int i = 0; i < k; ++i) p[i] = i;
    do {
        bool ok = true;
        for (int a = 0; a < k && ok; ++a)
            for (int b = a + 1; b < k; ++b)
                if (((sig.adj[p[a]] >> p[b]) & 1u) != ((sig.adj[a] >> b) & 1u)) { ok = false; break; }
        if (ok) {
            array<int, MAXN> a{};
            for (int i = 0; i < k; ++i) a[i] = p[i];
            auts.push_back(a);
        }
    } while (next_permutation(p, p + k));
    return auts;
}

struct RecStd { int32_t j, f1, f2; int64_t cnt; };
struct RecLoc { int32_t j, w, f1, f2; int64_t cnt; };

struct StdBlock {
    string name;
    int k, ell, nf;
    SmallGraph sigma;
    vector<array<int, MAXN>> sigma_auts;
    unordered_map<uint64_t, int> f2id;
    vector<array<uint16_t, MAXN>> fmasks;
    map<int, vector<RecStd>> N_by_q;
};

struct LocBlock {
    string name;
    int k, ell_w, ell, nwf, nf;
    SmallGraph sigma;
    vector<array<int, MAXN>> sigma_auts;
    unordered_map<uint64_t, int> w2id, f2id;
    vector<array<uint16_t, MAXN>> wfmasks, fmasks;
    map<int, vector<RecStd>> N_by_q;
    map<int, vector<RecLoc>> T_by_q;
};

static vector<array<uint16_t, MAXN>> gen_rooted_flags(const SmallGraph& sig, int ell, int s, int t) {
    int k = sig.n;
    vector<array<uint16_t, MAXN>> cur(1);
    cur[0] = sig.adj;
    for (int q = k + 1; q <= ell; ++q) {
        unordered_map<uint64_t, array<uint16_t, MAXN>> seen;
        vector<array<uint16_t, MAXN>> nxt;
        uint16_t full_prev = (uint16_t)((1u << (q - 1)) - 1u);
        for (const auto& g : cur) {
            for (uint16_t sub = 0; sub < (1u << (q - 1)); ++sub) {
                if (has_clique_mask(g, q - 1, sub, s - 1, false)) continue;
                uint16_t nsub = full_prev ^ sub;
                if (has_clique_mask(g, q - 1, nsub, t - 1, true)) continue;
                array<uint16_t, MAXN> h = g;
                h[q - 1] = sub;
                for (int i = 0; i < q - 1; ++i)
                    if ((sub >> i) & 1u) h[i] |= (uint16_t)(1u << (q - 1));
                uint64_t c = exact_canon(h, q, k);
                if (seen.emplace(c, decode_canon(c, q)).second) nxt.push_back(decode_canon(c, q));
            }
        }
        sort(nxt.begin(), nxt.end(), [&](const auto& a, const auto& b) {
            return exact_canon(a, q, k) < exact_canon(b, q, k);
        });
        cur.swap(nxt);
    }
    return cur;
}

static void w32(ofstream& f, int32_t v) { f.write((const char*)&v, 4); }
static void w64(ofstream& f, int64_t v) { f.write((const char*)&v, 8); }

int main(int argc, char** argv) {
    if (argc < 5) {
        fprintf(stderr, "Usage: %s <s> <t> <m> <out.bin> [fold_comp=0|1] [extra_loc=0|1]\n", argv[0]);
        return 1;
    }
    int s = atoi(argv[1]);
    int t = atoi(argv[2]);
    int m = atoi(argv[3]);
    string out_path = argv[4];
    int fold_comp = (argc > 5) ? atoi(argv[5]) : 0;
    int extra_loc = (argc > 6) ? atoi(argv[6]) : 1;
    assert(m >= 4 && m <= 9);
    if (fold_comp) assert(s == t);

    auto t0 = chrono::steady_clock::now();
    auto sec = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };

    // 1. Generate G_0 .. G_m
    vector<vector<SmallGraph>> gq(m + 1);
    { SmallGraph g0; g0.n = 0; g0.ne = 0; g0.canon = 0; gq[0].push_back(g0); }
    { SmallGraph g1; g1.n = 1; g1.ne = 0; g1.canon = 0; gq[1].push_back(g1); }
    for (int q = 2; q <= m; ++q) {
        const auto& prev = gq[q - 1];
        uint16_t full_prev = (uint16_t)((1u << (q - 1)) - 1u);
        int np = (int)prev.size();
        int nthr = 1;
        #ifdef _OPENMP
        nthr = omp_get_max_threads();
        #endif
        vector<unordered_map<uint64_t, SmallGraph>> local_seen(nthr);
        #pragma omp parallel for schedule(dynamic, 4)
        for (int idx = 0; idx < np; ++idx) {
            int tid = 0;
            #ifdef _OPENMP
            tid = omp_get_thread_num();
            #endif
            const auto& g = prev[idx];
            for (uint16_t sub = 0; sub < (1u << (q - 1)); ++sub) {
                if (has_clique_mask(g.adj, q - 1, sub, s - 1, false)) continue;
                uint16_t nsub = full_prev ^ sub;
                if (has_clique_mask(g.adj, q - 1, nsub, t - 1, true)) continue;
                SmallGraph h;
                h.n = q; h.adj = g.adj; h.ne = g.ne + popc(sub);
                h.adj[q - 1] = sub;
                for (int i = 0; i < q - 1; ++i)
                    if ((sub >> i) & 1u) h.adj[i] |= (uint16_t)(1u << (q - 1));
                h.canon = exact_canon(h.adj, q, 0);
                h.adj = decode_canon(h.canon, q);
                local_seen[tid].emplace(h.canon, h);
            }
        }
        unordered_map<uint64_t, SmallGraph> merged;
        for (auto& mp : local_seen)
            for (auto& kv : mp) merged.emplace(kv.first, kv.second);
        gq[q].reserve(merged.size());
        for (auto& kv : merged) gq[q].push_back(kv.second);
        sort(gq[q].begin(), gq[q].end(), [](const SmallGraph& a, const SmallGraph& b) {
            if (a.ne != b.ne) return a.ne < b.ne;
            return a.canon < b.canon;
        });
    }
    int nm = (int)gq[m].size();
    printf("[1] R(%d,%d) m=%d: |G_q| =", s, t, m);
    for (int q = 0; q <= m; ++q) printf(" %d", (int)gq[q].size());
    printf(" (%.2fs)\n", sec()); fflush(stdout);

    // 2. Complement involution on G_m (and G_q for folding std blocks)
    vector<int32_t> comp_map(nm, -1);
    int n_self_comp = 0;
    if (s == t) {
        unordered_map<uint64_t, int> c2i;
        for (int i = 0; i < nm; ++i) c2i[gq[m][i].canon] = i;
        uint16_t full = (uint16_t)((1u << m) - 1u);
        for (int i = 0; i < nm; ++i) {
            array<uint16_t, MAXN> cadj{};
            for (int v = 0; v < m; ++v) cadj[v] = (uint16_t)((full ^ gq[m][i].adj[v]) & ~(1u << v));
            int ci = c2i.at(exact_canon(cadj, m, 0));
            comp_map[i] = ci;
            if (ci == i) n_self_comp++;
        }
    }

    // 3. Containment matrices nz_rows[q][j] = vector<(h, cnt)> for q = 1..m-1
    vector<vector<vector<pair<int32_t, int32_t>>>> nz_rows(m);
    for (int q = 1; q < m; ++q) {
        int nq = (int)gq[q].size();
        unordered_map<uint64_t, int> c2j;
        for (int j = 0; j < nq; ++j) c2j[gq[q][j].canon] = j;
        vector<array<int, MAXN>> subs;
        vector<int> sel(m, 0); fill(sel.begin(), sel.begin() + q, 1);
        do {
            array<int, MAXN> a{}; int c = 0;
            for (int i = 0; i < m; ++i) if (sel[i]) a[c++] = i;
            subs.push_back(a);
        } while (prev_permutation(sel.begin(), sel.end()));

        vector<vector<pair<int32_t, int32_t>>> by_h(nm);
        #pragma omp parallel for schedule(dynamic, 32)
        for (int h = 0; h < nm; ++h) {
            map<int, int> cnt;
            for (const auto& sub : subs) {
                uint64_t c = exact_canon(induced_sub(gq[m][h].adj, sub.data(), q), q, 0);
                cnt[c2j.at(c)]++;
            }
            for (auto& kv : cnt) by_h[h].push_back({kv.first, kv.second});
        }
        nz_rows[q].resize(nq);
        for (int h = 0; h < nm; ++h)
            for (auto& kv : by_h[h]) nz_rows[q][kv.first].push_back({h, kv.second});
    }
    printf("[2] Containment matrices C_1..C_%d built (%.2fs)\n", m - 1, sec()); fflush(stdout);

    // 4. Build Standard Flag Moment Blocks: for each k = 0..m-2, ell = (m + k) / 2
    vector<StdBlock> std_blocks;
    for (int k = 0; k <= m - 2; ++k) {
        int ell = (m + k) / 2;
        if (ell <= k) continue;
        // Deduplicate complement pairs when fold_comp == 1
        set<uint64_t> seen_sig;
        uint16_t full_k = (k == 0) ? 0 : (uint16_t)((1u << k) - 1u);
        for (int si = 0; si < (int)gq[k].size(); ++si) {
            const auto& sig = gq[k][si];
            if (fold_comp && k >= 2) {
                array<uint16_t, MAXN> cadj{};
                for (int v = 0; v < k; ++v) cadj[v] = (uint16_t)((full_k ^ sig.adj[v]) & ~(1u << v));
                uint64_t cc = exact_canon(cadj, k, 0);
                if (seen_sig.count(cc)) continue;
                seen_sig.insert(sig.canon);
            }
            StdBlock B;
            B.name = "std_k" + to_string(k) + "_s" + to_string(si) + "_l" + to_string(ell);
            B.k = k; B.ell = ell; B.sigma = sig;
            B.sigma_auts = get_auts(sig);
            B.fmasks = gen_rooted_flags(sig, ell, s, t);
            B.nf = (int)B.fmasks.size();
            if (B.nf <= 1) continue;
            for (int fi = 0; fi < B.nf; ++fi)
                B.f2id[exact_canon(B.fmasks[fi], ell, k)] = fi;
            std_blocks.push_back(std::move(B));
        }
    }

    // Compute exact finite-n N_by_q for every standard block!
    for (auto& B : std_blocks) {
        int k = B.k, ell = B.ell, df = ell - k;
        for (int q = ell; q <= 2 * ell - k; ++q) {
            int nq = (int)gq[q].size();
            int rc = q - k;
            // All k-subsets of 0..q-1 and complement
            vector<pair<array<int, MAXN>, array<int, MAXN>>> ksplits;
            vector<int> sel(q, 0); fill(sel.begin(), sel.begin() + k, 1);
            do {
                array<int, MAXN> a{}, b{}; int ca = 0, cb = 0;
                for (int i = 0; i < q; ++i) { if (sel[i]) a[ca++] = i; else b[cb++] = i; }
                ksplits.push_back({a, b});
            } while (prev_permutation(sel.begin(), sel.end()));

            // All df-subsets of 0..rc-1
            vector<array<int, MAXN>> dsubs;
            vector<uint16_t> dmasks;
            vector<int> s1(rc, 0); fill(s1.begin(), s1.begin() + df, 1);
            do {
                array<int, MAXN> a{}; uint16_t msk = 0; int c = 0;
                for (int i = 0; i < rc; ++i) if (s1[i]) { a[c++] = i; msk |= (uint16_t)(1u << i); }
                dsubs.push_back(a); dmasks.push_back(msk);
            } while (prev_permutation(s1.begin(), s1.end()));

            uint16_t full_rem = (uint16_t)((1u << rc) - 1u);
            vector<pair<int, int>> cover_pairs;
            for (int i1 = 0; i1 < (int)dsubs.size(); ++i1)
                for (int i2 = 0; i2 < (int)dsubs.size(); ++i2)
                    if ((dmasks[i1] | dmasks[i2]) == full_rem)
                        cover_pairs.push_back({i1, i2});

            vector<vector<RecStd>> by_j(nq);
            #pragma omp parallel for schedule(dynamic, 16)
            for (int j = 0; j < nq; ++j) {
                const auto& J = gq[q][j];
                map<pair<int, int>, int64_t> acc;
                for (const auto& sp : ksplits) {
                    if (k > 0 && exact_canon(induced_sub(J.adj, sp.first.data(), k), k, 0) != B.sigma.canon) continue;
                    int phi[MAXN];
                    if (k > 0) { assert(find_one_iso(J.adj, sp.first.data(), B.sigma, phi)); }
                    vector<int> fids(dsubs.size());
                    for (const auto& aut : B.sigma_auts) {
                        int theta[MAXN];
                        for (int r = 0; r < k; ++r) theta[r] = phi[aut[r]];
                        for (size_t si = 0; si < dsubs.size(); ++si) {
                            int verts[MAXN];
                            for (int r = 0; r < k; ++r) verts[r] = theta[r];
                            for (int r = 0; r < df; ++r) verts[k + r] = sp.second[dsubs[si][r]];
                            fids[si] = B.f2id.at(exact_canon(induced_sub(J.adj, verts, ell), ell, k));
                        }
                        for (const auto& cp : cover_pairs) {
                            int f1 = fids[cp.first], f2 = fids[cp.second];
                            if (f1 <= f2) acc[{f1, f2}] += 1;
                        }
                    }
                }
                for (const auto& kv : acc)
                    by_j[j].push_back({j, kv.first.first, kv.first.second, kv.second});
            }
            auto& dst = B.N_by_q[q];
            for (int j = 0; j < nq; ++j) dst.insert(dst.end(), by_j[j].begin(), by_j[j].end());
        }
    }
    printf("[3] %zu standard flag blocks built (%.2fs)\n", std_blocks.size(), sec()); fflush(stdout);

    // 5. Build Localized Moment Blocks
    auto make_clique_sig = [&](int k, bool is_red) -> SmallGraph {
        SmallGraph g; g.n = k; g.adj.fill(0); g.ne = 0;
        if (is_red) {
            for (int i = 0; i < k; ++i)
                for (int j = i + 1; j < k; ++j) {
                    g.adj[i] |= (uint16_t)(1u << j);
                    g.adj[j] |= (uint16_t)(1u << i);
                    g.ne++;
                }
        }
        g.canon = exact_canon(g.adj, k, 0);
        return g;
    };

    vector<LocBlock> loc_blocks;
    auto add_loc = [&](const string& name, const SmallGraph& sig, int ell_w, int ell) {
        if (!is_free(sig.adj, sig.n, s, t)) return;
        int k = sig.n;
        if (2 * ell + ell_w - 2 * k > m) return;
        if (ell <= k || ell_w <= k) return;
        LocBlock L;
        L.name = name; L.k = k; L.ell_w = ell_w; L.ell = ell; L.sigma = sig;
        L.sigma_auts = get_auts(sig);
        L.wfmasks = gen_rooted_flags(sig, ell_w, s, t);
        L.fmasks = gen_rooted_flags(sig, ell, s, t);
        L.nwf = (int)L.wfmasks.size();
        L.nf = (int)L.fmasks.size();
        if (L.nf <= 1 || L.nwf == 0) return;
        for (int i = 0; i < L.nwf; ++i) L.w2id[exact_canon(L.wfmasks[i], ell_w, k)] = i;
        for (int i = 0; i < L.nf; ++i) L.f2id[exact_canon(L.fmasks[i], ell, k)] = i;
        loc_blocks.push_back(std::move(L));
    };

    // Standard vertex & pair localized blocks (same as Ergodex!)
    // K1_lin: k=1, ell_w=2, 2*ell <= m
    add_loc("K1_lin", make_clique_sig(1, true), 2, m / 2);
    // K1_quad: k=1, ell_w=3, 2*ell + 1 <= m
    add_loc("K1_quad", make_clique_sig(1, true), 3, (m - 1) / 2);
    // K2_lin: k=2, ell_w=3, 2*ell - 1 <= m
    add_loc("K2_lin", make_clique_sig(2, true), 3, (m + 1) / 2);
    // I2_lin (skip if fold_comp)
    if (!fold_comp)
        add_loc("I2_lin", make_clique_sig(2, false), 3, (m + 1) / 2);

    if (extra_loc) {
        // K2_quad & I2_quad: k=2, ell_w=4, 2*ell <= m (for m>=8: ell=4! gives quadratic pair weights & edge envelopes!)
        if (m >= 6) {
            add_loc("K2_quad", make_clique_sig(2, true), 4, m / 2);
            if (!fold_comp) add_loc("I2_quad", make_clique_sig(2, false), 4, m / 2);
        }
        // K3_lin & I3_lin: k=3, ell_w=4, 2*ell - 2 <= m (m=7: ell=4; m=8,9: ell=5!)
        add_loc("K3_lin", make_clique_sig(3, true), 4, min(m - 1, (m + 2) / 2));
        if (!fold_comp) add_loc("I3_lin", make_clique_sig(3, false), 4, min(m - 1, (m + 2) / 2));
        // K3_quad & I3_quad: k=3, ell_w=5, 2*ell - 1 <= m (m=7,8: ell=4; m=9: ell=5!)
        add_loc("K3_quad", make_clique_sig(3, true), 5, (m + 1) / 2);
        if (!fold_comp) add_loc("I3_quad", make_clique_sig(3, false), 5, (m + 1) / 2);
        // K4_lin & I4_lin: k=4, ell_w=5, 2*ell - 3 <= m (m=7,8: ell=5; m=9: ell=6!)
        add_loc("K4_lin", make_clique_sig(4, true), 5, (m + 3) / 2);
        if (!fold_comp) add_loc("I4_lin", make_clique_sig(4, false), 5, (m + 3) / 2);
        // K4_quad & I4_quad: k=4, ell_w=6, 2*ell - 2 <= m (m=8,9: ell=5!)
        add_loc("K4_quad", make_clique_sig(4, true), 6, (m + 2) / 2);
        if (!fold_comp) add_loc("I4_quad", make_clique_sig(4, false), 6, (m + 2) / 2);
        // I5_lin, I6_lin, I7_lin (crucial for R(3,t) and R(4,t)!)
        if (!fold_comp) {
            add_loc("I5_lin", make_clique_sig(5, false), 6, (m + 4) / 2);
            add_loc("I6_lin", make_clique_sig(6, false), 7, (m + 5) / 2);
            add_loc("I7_lin", make_clique_sig(7, false), 8, (m + 6) / 2);
        }
        // K5_lin (crucial for R(6,6) and R(5,t)?)
        add_loc("K5_lin", make_clique_sig(5, true), 6, (m + 4) / 2);
    }

    for (auto& L : loc_blocks) {
        int k = L.k, ell = L.ell, ell_w = L.ell_w;
        int df = ell - k, dw = ell_w - k;
        // N_by_q (unweighted)
        for (int q = ell; q <= min(m, 2 * ell - k); ++q) {
            int nq = (int)gq[q].size();
            int rc = q - k;
            vector<pair<array<int, MAXN>, array<int, MAXN>>> ksplits;
            vector<int> sel(q, 0); fill(sel.begin(), sel.begin() + k, 1);
            do {
                array<int, MAXN> a{}, b{}; int ca = 0, cb = 0;
                for (int i = 0; i < q; ++i) { if (sel[i]) a[ca++] = i; else b[cb++] = i; }
                ksplits.push_back({a, b});
            } while (prev_permutation(sel.begin(), sel.end()));

            vector<array<int, MAXN>> dsubs;
            vector<uint16_t> dmasks;
            vector<int> s1(rc, 0); fill(s1.begin(), s1.begin() + df, 1);
            do {
                array<int, MAXN> a{}; uint16_t msk = 0; int c = 0;
                for (int i = 0; i < rc; ++i) if (s1[i]) { a[c++] = i; msk |= (uint16_t)(1u << i); }
                dsubs.push_back(a); dmasks.push_back(msk);
            } while (prev_permutation(s1.begin(), s1.end()));

            uint16_t full_rem = (uint16_t)((1u << rc) - 1u);
            vector<pair<int, int>> cover_pairs;
            for (int i1 = 0; i1 < (int)dsubs.size(); ++i1)
                for (int i2 = 0; i2 < (int)dsubs.size(); ++i2)
                    if ((dmasks[i1] | dmasks[i2]) == full_rem)
                        cover_pairs.push_back({i1, i2});

            vector<vector<RecStd>> by_j(nq);
            #pragma omp parallel for schedule(dynamic, 16)
            for (int j = 0; j < nq; ++j) {
                const auto& J = gq[q][j];
                map<pair<int, int>, int64_t> acc;
                for (const auto& sp : ksplits) {
                    if (exact_canon(induced_sub(J.adj, sp.first.data(), k), k, 0) != L.sigma.canon) continue;
                    int phi[MAXN]; assert(find_one_iso(J.adj, sp.first.data(), L.sigma, phi));
                    vector<int> fids(dsubs.size());
                    for (const auto& aut : L.sigma_auts) {
                        int theta[MAXN];
                        for (int r = 0; r < k; ++r) theta[r] = phi[aut[r]];
                        for (size_t si = 0; si < dsubs.size(); ++si) {
                            int verts[MAXN];
                            for (int r = 0; r < k; ++r) verts[r] = theta[r];
                            for (int r = 0; r < df; ++r) verts[k + r] = sp.second[dsubs[si][r]];
                            fids[si] = L.f2id.at(exact_canon(induced_sub(J.adj, verts, ell), ell, k));
                        }
                        for (const auto& cp : cover_pairs) {
                            int f1 = fids[cp.first], f2 = fids[cp.second];
                            if (f1 <= f2) acc[{f1, f2}] += 1;
                        }
                    }
                }
                for (const auto& kv : acc)
                    by_j[j].push_back({j, kv.first.first, kv.first.second, kv.second});
            }
            auto& dst = L.N_by_q[q];
            for (int j = 0; j < nq; ++j) dst.insert(dst.end(), by_j[j].begin(), by_j[j].end());
        }

        // T_by_q (weighted by ell_w-flags!)
        int t_min_q = max(ell, ell_w), t_max_q = min(m, 2 * ell + ell_w - 2 * k);
        for (int q = t_min_q; q <= t_max_q; ++q) {
            int nq = (int)gq[q].size();
            int rc = q - k;
            vector<pair<array<int, MAXN>, array<int, MAXN>>> ksplits;
            vector<int> sel(q, 0); fill(sel.begin(), sel.begin() + k, 1);
            do {
                array<int, MAXN> a{}, b{}; int ca = 0, cb = 0;
                for (int i = 0; i < q; ++i) { if (sel[i]) a[ca++] = i; else b[cb++] = i; }
                ksplits.push_back({a, b});
            } while (prev_permutation(sel.begin(), sel.end()));

            vector<array<int, MAXN>> dsubs, wsubs;
            vector<uint16_t> dmasks, wmasks;
            {
                vector<int> s1(rc, 0); fill(s1.begin(), s1.begin() + df, 1);
                do {
                    array<int, MAXN> a{}; uint16_t msk = 0; int c = 0;
                    for (int i = 0; i < rc; ++i) if (s1[i]) { a[c++] = i; msk |= (uint16_t)(1u << i); }
                    dsubs.push_back(a); dmasks.push_back(msk);
                } while (prev_permutation(s1.begin(), s1.end()));
            }
            {
                vector<int> s2(rc, 0); fill(s2.begin(), s2.begin() + dw, 1);
                do {
                    array<int, MAXN> a{}; uint16_t msk = 0; int c = 0;
                    for (int i = 0; i < rc; ++i) if (s2[i]) { a[c++] = i; msk |= (uint16_t)(1u << i); }
                    wsubs.push_back(a); wmasks.push_back(msk);
                } while (prev_permutation(s2.begin(), s2.end()));
            }
            uint16_t full_rem = (uint16_t)((1u << rc) - 1u);
            vector<tuple<int, int, int>> cover_triples;
            for (int iw = 0; iw < (int)wsubs.size(); ++iw)
                for (int i1 = 0; i1 < (int)dsubs.size(); ++i1)
                    for (int i2 = 0; i2 < (int)dsubs.size(); ++i2)
                        if ((wmasks[iw] | dmasks[i1] | dmasks[i2]) == full_rem)
                            cover_triples.push_back({iw, i1, i2});

            vector<vector<RecLoc>> by_j(nq);
            #pragma omp parallel for schedule(dynamic, 16)
            for (int j = 0; j < nq; ++j) {
                const auto& J = gq[q][j];
                map<tuple<int, int, int>, int64_t> acc;
                for (const auto& sp : ksplits) {
                    if (exact_canon(induced_sub(J.adj, sp.first.data(), k), k, 0) != L.sigma.canon) continue;
                    int phi[MAXN]; assert(find_one_iso(J.adj, sp.first.data(), L.sigma, phi));
                    vector<int> fids(dsubs.size()), wids(wsubs.size());
                    for (const auto& aut : L.sigma_auts) {
                        int theta[MAXN];
                        for (int r = 0; r < k; ++r) theta[r] = phi[aut[r]];
                        for (size_t si = 0; si < wsubs.size(); ++si) {
                            int verts[MAXN];
                            for (int r = 0; r < k; ++r) verts[r] = theta[r];
                            for (int r = 0; r < dw; ++r) verts[k + r] = sp.second[wsubs[si][r]];
                            wids[si] = L.w2id.at(exact_canon(induced_sub(J.adj, verts, ell_w), ell_w, k));
                        }
                        for (size_t si = 0; si < dsubs.size(); ++si) {
                            int verts[MAXN];
                            for (int r = 0; r < k; ++r) verts[r] = theta[r];
                            for (int r = 0; r < df; ++r) verts[k + r] = sp.second[dsubs[si][r]];
                            fids[si] = L.f2id.at(exact_canon(induced_sub(J.adj, verts, ell), ell, k));
                        }
                        for (const auto& ct : cover_triples) {
                            int f1 = fids[get<1>(ct)], f2 = fids[get<2>(ct)];
                            if (f1 <= f2) acc[{wids[get<0>(ct)], f1, f2}] += 1;
                        }
                    }
                }
                for (const auto& kv : acc)
                    by_j[j].push_back({j, get<0>(kv.first), get<1>(kv.first), get<2>(kv.first), kv.second});
            }
            auto& dst = L.T_by_q[q];
            for (int j = 0; j < nq; ++j) dst.insert(dst.end(), by_j[j].begin(), by_j[j].end());
        }
        printf("   loc %-8s k=%d ell_w=%d ell=%d nwf=%d nf=%d (%.2fs)\n",
               L.name.c_str(), L.k, L.ell_w, L.ell, L.nwf, L.nf, sec());
        fflush(stdout);
    }

    // 6. Write compact binary format (compatible with M8FG!)
    ofstream out(out_path, ios::binary);
    assert(out.good());
    w32(out, 0x4D384647);
    w32(out, s); w32(out, t); w32(out, m);
    for (int q = 0; q <= m; ++q) {
        w32(out, (int32_t)gq[q].size());
        for (const auto& g : gq[q]) {
            w32(out, g.ne);
            for (int v = 0; v < q; ++v) w32(out, (int32_t)g.adj[v]);
        }
    }
    out.write((const char*)comp_map.data(), (size_t)nm * 4);
    for (int q = 1; q < m; ++q) {
        int nq = (int)gq[q].size();
        for (int j = 0; j < nq; ++j) {
            const auto& row = nz_rows[q][j];
            w32(out, (int32_t)row.size());
            for (const auto& kv : row) { w32(out, kv.first); w32(out, kv.second); }
        }
    }
    w32(out, (int32_t)std_blocks.size());
    for (const auto& B : std_blocks) {
        w32(out, (int32_t)B.name.size()); out.write(B.name.data(), B.name.size());
        w32(out, B.k); w32(out, B.ell); w32(out, B.nf);
        w32(out, B.ell); w32(out, 2 * B.ell - B.k);
        for (int q = B.ell; q <= 2 * B.ell - B.k; ++q) {
            const auto& rv = B.N_by_q.at(q);
            w64(out, (int64_t)rv.size());
            for (const auto& r : rv) { w32(out, r.j); w32(out, r.f1); w32(out, r.f2); w64(out, r.cnt); }
        }
    }
    w32(out, (int32_t)loc_blocks.size());
    for (const auto& L : loc_blocks) {
        w32(out, (int32_t)L.name.size()); out.write(L.name.data(), L.name.size());
        w32(out, L.k); w32(out, L.ell_w); w32(out, L.ell); w32(out, L.nwf); w32(out, L.nf);
        for (int i = 0; i < L.nwf; ++i)
            for (int v = 0; v < L.ell_w; ++v) w32(out, (int32_t)L.wfmasks[i][v]);
        int n_min_q = L.ell, n_max_q = min(m, 2 * L.ell - L.k);
        w32(out, n_min_q); w32(out, n_max_q);
        for (int q = n_min_q; q <= n_max_q; ++q) {
            const auto& rv = L.N_by_q.at(q);
            w64(out, (int64_t)rv.size());
            for (const auto& r : rv) { w32(out, r.j); w32(out, r.f1); w32(out, r.f2); w64(out, r.cnt); }
        }
        int t_min_q = max(L.ell, L.ell_w), t_max_q = min(m, 2 * L.ell + L.ell_w - 2 * L.k);
        w32(out, t_min_q); w32(out, t_max_q);
        for (int q = t_min_q; q <= t_max_q; ++q) {
            const auto& rv = L.T_by_q.at(q);
            w64(out, (int64_t)rv.size());
            for (const auto& r : rv) { w32(out, r.j); w32(out, r.w); w32(out, r.f1); w32(out, r.f2); w64(out, r.cnt); }
        }
    }
    out.close();
    printf("[DONE] Wrote %s: R(%d,%d) m=%d |G_m|=%d std=%zu loc=%zu (%.2fs)\n",
           out_path.c_str(), s, t, m, nm, std_blocks.size(), loc_blocks.size(), sec());
    return 0;
}
