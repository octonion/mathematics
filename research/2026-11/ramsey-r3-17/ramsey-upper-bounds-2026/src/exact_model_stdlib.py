#!/usr/bin/env python3
"""
Pure Python 3 Standard-Library Exact Finite-n Flag-Algebra Model (`exact_model_stdlib.py`).

ZERO external dependencies (only `fractions`, `gzip`, `json`, `math`, `struct`).
Used by `verify.py full` (`full_from_scratch_audit.py`) to independently:
  1. Parse freshly compiled `M8FG` binaries produced by `src/gen_flag_family.cpp`.
  2. Compute exact arbitrary-precision `Fraction` finite-n linear coupling vectors.
  3. Build exact arbitrary-precision `Fraction` bounds, equalities, inequalities, and
     localized PSD block specifications directly from a frozen registry snapshot.
  4. Compute exact arbitrary-precision `<Z_b, F_b>` contractions from integer PSD matrices `Z_b`.
"""
from fractions import Fraction
import gzip
import json
import math
from math import comb
import struct
from typing import Dict, List, Optional, Tuple


# Published exact/lower bounds on e(3, k, n) from Goedgebeur-Radziszowski (2013) Tables 3-11
R3_PUBLISHED_UP = {
    2: 3, 3: 6, 4: 9, 5: 14, 6: 18, 7: 23, 8: 28, 9: 36,
    10: 41,  # Angeltveit (2024)
    11: 50, 12: 59, 13: 68, 14: 77, 15: 87,  # Goedgebeur-Radziszowski (2013)
}

E3_LB_TABLE = {
    3: {3: 1, 4: 2, 5: 5},
    4: {4: 1, 5: 2, 6: 3, 7: 6, 8: 10},
    5: {5: 1, 6: 2, 7: 3, 8: 4, 9: 7, 10: 10, 11: 15, 12: 20, 13: 26},
    6: {6: 1, 7: 2, 8: 3, 9: 4, 10: 5, 11: 8, 12: 11, 13: 15, 14: 20, 15: 25, 16: 32, 17: 40},
    7: {7: 1, 8: 2, 9: 3, 10: 4, 11: 5, 12: 6, 13: 9, 14: 12, 15: 15, 16: 20, 17: 25, 18: 30, 19: 37, 20: 44, 21: 51, 22: 60},
    8: {8: 1, 9: 2, 10: 3, 11: 4, 12: 5, 13: 6, 14: 7, 15: 10, 16: 13, 17: 16, 18: 20, 19: 25, 20: 30, 21: 35, 22: 42, 23: 49, 24: 56, 25: 65, 26: 73, 27: 85},
    9: {9: 1, 10: 2, 11: 3, 12: 4, 13: 5, 14: 6, 15: 7, 16: 8, 17: 11, 18: 14, 19: 17, 20: 20, 21: 25, 22: 30, 23: 35, 24: 40, 25: 46, 26: 52, 27: 61, 28: 68, 29: 77, 30: 86, 31: 95, 32: 104, 33: 118, 34: 129, 35: 140},
    10: {10: 1, 11: 2, 12: 3, 13: 4, 14: 5, 15: 6, 16: 7, 17: 8, 18: 9, 19: 12, 20: 15, 21: 18, 22: 21, 23: 25, 24: 30, 25: 35, 26: 40, 27: 45, 28: 51, 29: 58, 30: 66, 31: 73, 32: 81, 33: 90, 34: 99, 35: 107, 36: 117, 37: 128, 38: 139, 39: 151, 40: 161},
    11: {11: 1, 12: 2, 13: 3, 14: 4, 15: 5, 16: 6, 17: 7, 18: 8, 19: 9, 20: 10, 21: 13, 22: 16, 23: 19, 24: 22, 25: 25, 26: 30, 27: 35, 28: 40, 29: 45, 30: 50, 31: 56,
         32: 62, 33: 68, 34: 75, 35: 83, 36: 92, 37: 100, 38: 109, 39: 117, 40: 128, 41: 138, 42: 149, 43: 159, 44: 170, 45: 182, 46: 195, 47: 209, 48: 222, 49: 237},
    12: {12: 1, 13: 2, 14: 3, 15: 4, 16: 5, 17: 6, 18: 7, 19: 8, 20: 9, 21: 10, 22: 11, 23: 14, 24: 17, 25: 20, 26: 23, 27: 26, 28: 30, 29: 35, 30: 40, 31: 45,
         35: 67, 36: 73, 37: 79, 38: 86, 39: 93, 40: 100, 41: 109, 42: 119, 43: 128, 44: 138, 45: 148, 46: 158, 47: 167, 48: 179, 49: 191, 50: 203,
         51: 216, 52: 229, 53: 241, 54: 255, 55: 269, 56: 283, 57: 299, 58: 316},
    13: {13: 1, 14: 2, 15: 3, 16: 4, 17: 5, 18: 6, 19: 7, 20: 8, 21: 9, 22: 10, 23: 11, 24: 12, 25: 15, 26: 18, 27: 21, 28: 24, 29: 27, 30: 30, 31: 35,
         40: 84, 41: 91, 42: 97, 43: 104, 44: 112, 45: 120, 46: 128, 47: 136, 48: 146, 49: 157, 50: 167, 51: 177, 52: 189, 53: 200, 54: 212, 55: 223,
         56: 234, 57: 247, 58: 260, 59: 275, 60: 289, 61: 303, 62: 319, 63: 334, 64: 350, 65: 365, 66: 381, 67: 398},
    14: {66: 321, 67: 334, 68: 350, 69: 365, 70: 381, 71: 398, 72: 415, 73: 432, 74: 449, 75: 468, 76: 486},
    15: {81: 497, 82: 515, 83: 533, 84: 552, 85: 572, 86: 592},
}


def e3_lb(k: int, n: int) -> int:
    if n < k:
        return 0
    if k == 2:
        return 0 if n <= 1 else (1 if n == 2 else 999999)
    if k in E3_LB_TABLE and n in E3_LB_TABLE[k]:
        return E3_LB_TABLE[k][n]
    q, rem = divmod(n, k - 1)
    return rem * comb(q + 1, 2) + (k - 1 - rem) * comb(q, 2)


def e3_ub(k: int, n: int) -> int:
    if n <= 1:
        return 0
    return min((n * (k - 1)) // 2, (n * n) // 4)


def load_registry_gz(path: str):
    reg = json.load(gzip.open(path, 'rt'))
    R_up = {}
    for k, v in reg['R_up'].items():
        s, t = map(int, k.split(','))
        R_up[(s, t)] = int(v)
    eb = {}
    for k, v in reg['eb'].items():
        s, t, n = map(int, k.split(','))
        eb[(s, t, n)] = (int(v[0]), int(v[1]))
    hulls = {}
    for k, v in reg.get('hulls', {}).items():
        s, t, n = map(int, k.split(','))
        hulls[(s, t, n)] = [tuple(int(x) for x in row) for row in v]
    for k, rup in [(7, 23), (8, 28), (9, 36), (10, 41), (11, 50), (12, 59)]:
        R_up[(3, k)] = R_up[(k, 3)] = rup
        for c in range(rup):
            lo, hi = e3_lb(k, c), e3_ub(k, c)
            if k == 9 and c == 35:
                lo = hi = 140
            c2 = comb(c, 2)
            olo, ohi = eb.get((3, k, c), (0, c2))
            eb[(3, k, c)] = (max(lo, olo), min(hi, ohi))
            eb[(k, 3, c)] = (c2 - min(hi, ohi), c2 - max(lo, olo))
    return R_up, eb, hulls


def get_eb(eb: dict, s: int, t: int, c: int) -> Tuple[int, int]:
    if c <= 1:
        return (0, 0)
    if (s, t, c) in eb:
        return eb[(s, t, c)]
    if (t, s, c) in eb:
        lo, hi = eb[(t, s, c)]
        c2 = comb(c, 2)
        return (c2 - hi, c2 - lo)
    def turan(n, r):
        if r <= 0: return 0
        q, rem = divmod(n, r)
        return comb(n, 2) - (rem * comb(q + 1, 2) + (r - rem) * comb(q, 2))
    return (comb(c, 2) - turan(c, t - 1), turan(c, s - 1))


def get_hulls(hulls: dict, s: int, t: int, c: int) -> List[Tuple[int, int, int, int]]:
    if (s, t, c) in hulls:
        return hulls[(s, t, c)]
    if (t, s, c) in hulls:
        c2 = comb(c, 2)
        return [(-a, g, b, rhs - a * c2) for (a, b, g, rhs) in hulls[(t, s, c)]]
    return []


def lower_hull_envelopes(pts: List[Tuple[int, int]]) -> List[Tuple[Fraction, Fraction]]:
    hull = []
    for p in pts:
        while len(hull) >= 2:
            x1, y1 = hull[-2]; x2, y2 = hull[-1]; x3, y3 = p
            if (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1) <= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    envs = []
    for i in range(len(hull) - 1):
        x1, y1 = hull[i]; x2, y2 = hull[i + 1]
        a = Fraction(y2 - y1, x2 - x1)
        b = Fraction(y1) - a * x1
        envs.append((a, b))
    return envs


def upper_hull_envelopes(pts: List[Tuple[int, int]]) -> List[Tuple[Fraction, Fraction]]:
    hull = []
    for p in pts:
        while len(hull) >= 2:
            x1, y1 = hull[-2]; x2, y2 = hull[-1]; x3, y3 = p
            if (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1) >= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    envs = []
    for i in range(len(hull) - 1):
        x1, y1 = hull[i]; x2, y2 = hull[i + 1]
        a = Fraction(y2 - y1, x2 - x1)
        b = Fraction(y1) - a * x1
        envs.append((a, b))
    return envs


def load_flag_bin(path: str) -> dict:
    with open(path, 'rb') as f:
        data = f.read()
    pos = 0
    def r32():
        nonlocal pos
        v = struct.unpack_from('<i', data, pos)[0]; pos += 4; return v
    def r64():
        nonlocal pos
        v = struct.unpack_from('<q', data, pos)[0]; pos += 8; return v

    magic = r32()
    assert magic == 0x4D384647, f"Bad magic {hex(magic)}"
    s, t, m = r32(), r32(), r32()
    gq = []
    for q in range(m + 1):
        nq = r32()
        lst = []
        for idx in range(nq):
            ne = r32()
            mask = [r32() for _ in range(q)]
            lst.append({'id': idx, 'num_edges': ne, 'mask': mask})
        gq.append(lst)
    nm = len(gq[m])
    comp_map = list(struct.unpack_from(f'<{nm}i', data, pos))
    pos += 4 * nm

    nz_rows = [None]
    for q in range(1, m):
        nq = len(gq[q])
        rows = []
        for j in range(nq):
            k = r32()
            arr = struct.unpack_from(f'<{2*k}i', data, pos)
            pos += 8 * k
            rows.append([(arr[2*i], arr[2*i+1]) for i in range(k)])
        nz_rows.append(rows)

    nstd = r32()
    std_blocks = []
    for _ in range(nstd):
        nlen = r32()
        name = data[pos:pos+nlen].decode('ascii'); pos += nlen
        k, ell, nf, qmin, qmax = r32(), r32(), r32(), r32(), r32()
        N_by_q = {}
        for q in range(qmin, qmax + 1):
            cnt = r64()
            recs = []
            for _ in range(cnt):
                j, f1, f2, c = struct.unpack_from('<iiiq', data, pos)
                pos += 20
                recs.append((j, f1, f2, c))
            N_by_q[q] = recs
        std_blocks.append({'name': name, 'k': k, 'ell': ell, 'nf': nf, 'N_by_q': N_by_q})

    nloc = r32()
    loc_blocks = []
    for _ in range(nloc):
        nlen = r32()
        name = data[pos:pos+nlen].decode('ascii'); pos += nlen
        k, ell_w, ell, nwf, nf = r32(), r32(), r32(), r32(), r32()
        wfmasks = []
        for _ in range(nwf):
            wfmasks.append([r32() for _ in range(ell_w)])
        nmin, nmax = r32(), r32()
        N_by_q = {}
        for q in range(nmin, nmax + 1):
            cnt = r64()
            recs = []
            for _ in range(cnt):
                j, f1, f2, c = struct.unpack_from('<iiiq', data, pos)
                pos += 20
                recs.append((j, f1, f2, c))
            N_by_q[q] = recs
        tmin, tmax = r32(), r32()
        T_by_q = {}
        for q in range(tmin, tmax + 1):
            cnt = r64()
            recs = []
            for _ in range(cnt):
                j, w, f1, f2, c = struct.unpack_from('<iiiiq', data, pos)
                pos += 24
                recs.append((j, w, f1, f2, c))
            T_by_q[q] = recs
        loc_blocks.append({
            'name': name, 'k': k, 'ell_w': ell_w, 'ell': ell, 'nwf': nwf, 'nf': nf,
            'wfmasks': wfmasks, 'N_by_q': N_by_q, 'T_by_q': T_by_q,
        })
    assert pos == len(data), f"Trailing bytes: {pos} != {len(data)}"
    return {
        's': s, 't': t, 'm': m, 'gq': gq, 'comp_map': comp_map,
        'nz_rows': nz_rows, 'std_blocks': std_blocks, 'loc_blocks': loc_blocks,
    }


def compute_couplings(fam: dict) -> dict:
    m = fam['m']; gq = fam['gq']; nz_rows = fam['nz_rows']; nm = len(gq[m])

    def lift_q_fn(q: int, fn) -> List[Fraction]:
        cmq = comb(m, q)
        vec = [0] * nm
        if q == m:
            for h, H in enumerate(gq[m]):
                v = fn(H['mask'], q)
                if v: vec[h] = v
            return [Fraction(v, 1) for v in vec]
        for j, J in enumerate(gq[q]):
            v = fn(J['mask'], q)
            if not v: continue
            for h, cnt in nz_rows[q][j]:
                vec[h] += v * cnt
        return [Fraction(v, cmq) for v in vec]

    coup = {'deg_star': {}, 'T_plus': {}, 'T_minus': {}, 'v_t3_p': {}, 'v_t0_p': {}, 'v_ch_p': {},
            'v_t3_m': {}, 'v_t0_m': {}, 'v_ch_m': {},
            'edge_plus': {}, 'U_plus': {}, 'edge_minus': {}, 'U_minus': {},
            'mp_red': {}, 'Up_red': {}, 'mp_blue': {}, 'Up_blue': {},
            'tri_plus': {}, 'U_tri_plus': {}, 'tri_minus': {}, 'U_tri_minus': {},
            'k4_minus': {}, 'U_k4_minus': {}}

    for r in range(m):
        q = r + 1
        coup['deg_star'][r] = (q, lift_q_fn(q, lambda mk, q_, r_=r: sum(1 for v in range(q_) if mk[v].bit_count() == r_)))
    for r in range(m - 2):
        q = r + 3
        def f_tp(mask, q_):
            tot = 0
            for v in range(q_):
                mv = mask[v]
                if mv.bit_count() == q_ - 1:
                    tot += sum((mask[u] & mv).bit_count() for u in range(q_) if (mv >> u) & 1) // 2
            return tot
        def f_tm(mask, q_):
            tot = 0
            for v in range(q_):
                if mask[v] == 0:
                    tot += sum(mask[u].bit_count() for u in range(q_) if u != v) // 2
            return tot
        coup['T_plus'][r] = (q, lift_q_fn(q, f_tp))
        coup['T_minus'][r] = (q, lift_q_fn(q, f_tm))

    for r in range(max(0, m - 3)):
        q = r + 4
        def f_v_sub(mask, q_, want_blue, mode):
            tot = 0
            for v in range(q_):
                if want_blue:
                    if mask[v] != 0: continue
                else:
                    if mask[v].bit_count() != q_ - 1: continue
                others = [u for u in range(q_) if u != v]
                n_o = len(others)
                for i in range(n_o):
                    ai = others[i]; mai = mask[ai]
                    for j in range(i + 1, n_o):
                        aj = others[j]; maj = mask[aj]
                        eij = (mai >> aj) & 1
                        for k in range(j + 1, n_o):
                            ak = others[k]
                            h = eij + ((mai >> ak) & 1) + ((maj >> ak) & 1)
                            if mode == 't3' and h == 3: tot += 1
                            elif mode == 't0' and h == 0: tot += 1
                            elif mode == 'ch': tot += (h * (h - 1)) // 2
            return tot
        coup['v_t3_p'][r] = (q, lift_q_fn(q, lambda mk, q_: f_v_sub(mk, q_, False, 't3')))
        coup['v_t0_p'][r] = (q, lift_q_fn(q, lambda mk, q_: f_v_sub(mk, q_, False, 't0')))
        coup['v_ch_p'][r] = (q, lift_q_fn(q, lambda mk, q_: f_v_sub(mk, q_, False, 'ch')))
        coup['v_t3_m'][r] = (q, lift_q_fn(q, lambda mk, q_: f_v_sub(mk, q_, True, 't3')))
        coup['v_t0_m'][r] = (q, lift_q_fn(q, lambda mk, q_: f_v_sub(mk, q_, True, 't0')))
        coup['v_ch_m'][r] = (q, lift_q_fn(q, lambda mk, q_: f_v_sub(mk, q_, True, 'ch')))

    for r in range(m - 1):
        q = r + 2
        def f_pair(mask, q_, pair_red, cond_u, cond_v, ordered):
            tot = 0; full = (1 << q_) - 1
            for u in range(q_):
                for v in range(0 if ordered else u + 1, q_):
                    if u == v or (((mask[u] >> v) & 1) == 1) != pair_red: continue
                    rem = full ^ (1 << u) ^ (1 << v)
                    if ((mask[u] & rem) == rem if cond_u else (mask[u] & rem) == 0) and \
                       ((mask[v] & rem) == rem if cond_v else (mask[v] & rem) == 0):
                        tot += 1
            return tot
        coup['edge_plus'][r] = (q, lift_q_fn(q, lambda mk, q_: f_pair(mk, q_, True, True, True, False)))
        coup['edge_minus'][r] = (q, lift_q_fn(q, lambda mk, q_: f_pair(mk, q_, False, False, False, False)))
        coup['mp_red'][r] = (q, lift_q_fn(q, lambda mk, q_: f_pair(mk, q_, True, True, False, True)))
        coup['mp_blue'][r] = (q, lift_q_fn(q, lambda mk, q_: f_pair(mk, q_, False, True, False, True)))

    for r in range(m - 3):
        q = r + 4
        def f_pair_u(mask, q_, pair_red, cond_u, cond_v, ordered):
            tot = 0; full = (1 << q_) - 1
            for u in range(q_):
                for v in range(0 if ordered else u + 1, q_):
                    if u == v or (((mask[u] >> v) & 1) == 1) != pair_red: continue
                    rem = full ^ (1 << u) ^ (1 << v)
                    if ((mask[u] & rem) == rem if cond_u else (mask[u] & rem) == 0) and \
                       ((mask[v] & rem) == rem if cond_v else (mask[v] & rem) == 0):
                        tot += sum((mask[w] & rem).bit_count() for w in range(q_) if (rem >> w) & 1) // 2
            return tot
        coup['U_plus'][r] = (q, lift_q_fn(q, lambda mk, q_: f_pair_u(mk, q_, True, True, True, False)))
        coup['U_minus'][r] = (q, lift_q_fn(q, lambda mk, q_: f_pair_u(mk, q_, False, False, False, False)))
        coup['Up_red'][r] = (q, lift_q_fn(q, lambda mk, q_: f_pair_u(mk, q_, True, True, False, True)))
        coup['Up_blue'][r] = (q, lift_q_fn(q, lambda mk, q_: f_pair_u(mk, q_, False, True, False, True)))

    for r in range(m - 2):
        q = r + 3
        def f_tri(mask, q_, is_red):
            tot = 0; full = (1 << q_) - 1
            for a in range(q_):
                for b in range(a + 1, q_):
                    if (((mask[a] >> b) & 1) == 1) != is_red: continue
                    for c in range(b + 1, q_):
                        if (((mask[a] >> c) & 1) == 1) != is_red or (((mask[b] >> c) & 1) == 1) != is_red: continue
                        rem = full ^ (1 << a) ^ (1 << b) ^ (1 << c)
                        ok = ((mask[a] & rem) == rem and (mask[b] & rem) == rem and (mask[c] & rem) == rem) if is_red \
                             else ((mask[a] & rem) == 0 and (mask[b] & rem) == 0 and (mask[c] & rem) == 0)
                        if ok: tot += 1
            return tot
        coup['tri_plus'][r] = (q, lift_q_fn(q, lambda mk, q_: f_tri(mk, q_, True)))
        coup['tri_minus'][r] = (q, lift_q_fn(q, lambda mk, q_: f_tri(mk, q_, False)))

    for r in range(max(0, m - 4)):
        q = r + 5
        def f_tri_u(mask, q_, is_red):
            tot = 0; full = (1 << q_) - 1
            for a in range(q_):
                for b in range(a + 1, q_):
                    if (((mask[a] >> b) & 1) == 1) != is_red: continue
                    for c in range(b + 1, q_):
                        if (((mask[a] >> c) & 1) == 1) != is_red or (((mask[b] >> c) & 1) == 1) != is_red: continue
                        rem = full ^ (1 << a) ^ (1 << b) ^ (1 << c)
                        ok = ((mask[a] & rem) == rem and (mask[b] & rem) == rem and (mask[c] & rem) == rem) if is_red \
                             else ((mask[a] & rem) == 0 and (mask[b] & rem) == 0 and (mask[c] & rem) == 0)
                        if ok:
                            tot += sum((mask[w] & rem).bit_count() for w in range(q_) if (rem >> w) & 1) // 2
            return tot
        coup['U_tri_plus'][r] = (q, lift_q_fn(q, lambda mk, q_: f_tri_u(mk, q_, True)))
        coup['U_tri_minus'][r] = (q, lift_q_fn(q, lambda mk, q_: f_tri_u(mk, q_, False)))

    # Blue 4-clique (I_4) common blue neighborhood counts & edges (for R(3, t) at m >= 6)
    if fam['s'] == 3 and m >= 6:
        for r in range(max(0, m - 3)):
            q = r + 4
            def f_i4(mask, q_):
                tot = 0; full = (1 << q_) - 1
                for a in range(q_):
                    for b in range(a + 1, q_):
                        if (mask[a] >> b) & 1: continue
                        for c in range(b + 1, q_):
                            if ((mask[a] | mask[b]) >> c) & 1: continue
                            for d in range(c + 1, q_):
                                if ((mask[a] | mask[b] | mask[c]) >> d) & 1: continue
                                rem = full ^ (1 << a) ^ (1 << b) ^ (1 << c) ^ (1 << d)
                                if ((mask[a] | mask[b] | mask[c] | mask[d]) & rem) == 0:
                                    tot += 1
                return tot
            coup['k4_minus'][r] = (q, lift_q_fn(q, f_i4))
        for r in range(max(0, m - 5)):
            q = r + 6
            def f_i4_u(mask, q_):
                tot = 0; full = (1 << q_) - 1
                for a in range(q_):
                    for b in range(a + 1, q_):
                        if (mask[a] >> b) & 1: continue
                        for c in range(b + 1, q_):
                            if ((mask[a] | mask[b]) >> c) & 1: continue
                            for d in range(c + 1, q_):
                                if ((mask[a] | mask[b] | mask[c]) >> d) & 1: continue
                                rem = full ^ (1 << a) ^ (1 << b) ^ (1 << c) ^ (1 << d)
                                if ((mask[a] | mask[b] | mask[c] | mask[d]) & rem) == 0:
                                    tot += sum((mask[w] & rem).bit_count() for w in range(q_) if (rem >> w) & 1) // 2
                return tot
            coup['U_k4_minus'][r] = (q, lift_q_fn(q, f_i4_u))
    return coup


def build_general_spec_exact(fam: dict, coup: dict, n: int, R_up: dict, eb: dict, hulls: dict,
                             fold: bool = False, use_hulls: bool = True,
                             use_self_hulls: bool = False, include_big_loc: bool = True):
    s, t, m = fam['s'], fam['t'], fam['m']
    nm_raw = len(fam['gq'][m])
    if fold:
        cmap = fam['comp_map']
        orb_of = [-1] * nm_raw; orb_sz = []; oid = 0
        for h in range(nm_raw):
            if orb_of[h] != -1: continue
            ch = cmap[h]
            if ch == h: orb_of[h] = oid; orb_sz.append(1)
            else: orb_of[h] = oid; orb_of[ch] = oid; orb_sz.append(2)
            oid += 1
        nm = oid
        fold_map = [(orb_of[h], orb_sz[orb_of[h]]) for h in range(nm_raw)]
    else:
        nm, fold_map = nm_raw, None

    def fold_vec(vec):
        if not fold:
            return {h: v for h, v in enumerate(vec) if v != 0}
        out = {}
        for h, v in enumerate(vec):
            if v != 0:
                o, sz = fold_map[h]
                out[o] = out.get(o, Fraction(0)) + v / sz
        return {o: v for o, v in out.items() if v != 0}

    d_max = min(n - 1, R_up[(s - 1, t)] - 1)
    d_min = max(0, n - R_up[(s, t - 1)])
    ds = list(range(d_min, d_max + 1))
    nd = len(ds)

    nvars = nm
    ubs = [Fraction(1)] * nm
    def alloc(cnt, ub_val):
        nonlocal nvars
        st = nvars; ubs.extend([Fraction(ub_val)] * cnt); nvars += cnt; return st

    eq_rows, b_eq, le_rows, b_le = [], [], [], []
    def add_eq(rd, rhs=Fraction(0)):
        eq_rows.append({c: v for c, v in rd.items() if v != 0}); b_eq.append(Fraction(rhs))
    def add_le(rd, rhs=Fraction(0)):
        le_rows.append({c: v for c, v in rd.items() if v != 0}); b_le.append(Fraction(rhs))
    def add_mom_eq(st, lhs_f, vec):
        rd = {}
        for i, v in enumerate(lhs_f):
            if v != 0: rd[st + i] = v
        for col, v in fold_vec(vec).items():
            rd[col] = rd.get(col, Fraction(0)) - v
        add_eq(rd, Fraction(0))

    add_eq({i: Fraction(1) for i in range(nm)}, Fraction(1))
    st_nd = alloc(nd, 1); st_Tp = alloc(nd, 3); st_Tm = alloc(nd, 3)
    sc_nd = Fraction(n); sc_T = Fraction(comb(n, 3)); sc_4 = Fraction(comb(n, 4))

    for r, (q, vec) in coup['deg_star'].items():
        add_mom_eq(st_nd, [Fraction(comb(d, r)) * sc_nd / comb(n, q) for d in ds], vec)
    for a, (q, vec) in coup['T_plus'].items():
        add_mom_eq(st_Tp, [Fraction(comb(d - 2, a) if d >= 2 else 0) * sc_T / comb(n, q) for d in ds], vec)
    for b, (q, vec) in coup['T_minus'].items():
        add_mom_eq(st_Tm, [Fraction(comb(n - 3 - d, b) if n - 3 - d >= 0 else 0) * sc_T / comb(n, q) for d in ds], vec)

    for side in ('plus', 'minus'):
        sub_s, sub_t = (s - 1, t) if side == 'plus' else (s, t - 1)
        sizes = ds if side == 'plus' else [n - 1 - d for d in ds]
        st_Tv = st_Tp if side == 'plus' else st_Tm
        st_K = alloc(nd, 4); st_I = alloc(nd, 4); st_Ch = alloc(nd, 12)
        suf = 'p' if side == 'plus' else 'm'
        for r in range(max(0, m - 3)):
            q_k, vk = coup[f'v_t3_{suf}'][r]; _, vi = coup[f'v_t0_{suf}'][r]; _, vc = coup[f'v_ch_{suf}'][r]
            lhs_c = [Fraction(comb(sz - 3, r) if sz >= 3 else 0) * sc_4 / comb(n, q_k) for sz in sizes]
            add_mom_eq(st_K, lhs_c, vk); add_mom_eq(st_I, lhs_c, vi); add_mom_eq(st_Ch, lhs_c, vc)
        for idx, sz in enumerate(sizes):
            elo, ehi = get_eb(eb, sub_s, sub_t, sz)
            add_le({st_Tv + idx: Fraction(-1), st_nd + idx: Fraction(elo) * sc_nd / sc_T}, Fraction(0))
            add_le({st_Tv + idx: Fraction(1), st_nd + idx: -Fraction(ehi) * sc_nd / sc_T}, Fraction(0))
            if sz < 3:
                add_eq({st_K + idx: Fraction(1)}); add_eq({st_I + idx: Fraction(1)}); add_eq({st_Ch + idx: Fraction(1)})
                continue
            add_eq({st_Ch + idx: Fraction(1), st_K + idx: Fraction(-1), st_I + idx: Fraction(-1),
                    st_Tv + idx: -Fraction(sz - 2) * sc_T / sc_4,
                    st_nd + idx: Fraction(comb(sz, 3)) * sc_nd / sc_4}, Fraction(0))
            if sub_s <= 3: add_eq({st_K + idx: Fraction(1)})
            if sub_t <= 3: add_eq({st_I + idx: Fraction(1)})
            add_le({st_K + idx: Fraction(3), st_Ch + idx: Fraction(-1)}, Fraction(0))
            add_le({st_Ch + idx: Fraction(1), st_I + idx: Fraction(1), st_K + idx: Fraction(-2),
                    st_nd + idx: -Fraction(comb(sz, 3)) * sc_nd / sc_4}, Fraction(0))
            if sub_s == 3:
                add_le({st_Ch + idx: Fraction(1), st_Tv + idx: -Fraction(sub_t - 2) * sc_T / sc_4}, Fraction(0))
                for kd in range(1, sub_t - 1):
                    add_le({st_Ch + idx: Fraction(-1), st_Tv + idx: Fraction(2 * kd) * sc_T / sc_4,
                            st_nd + idx: -Fraction(comb(kd + 1, 2) * sz) * sc_nd / sc_4}, Fraction(0))
            if use_hulls:
                for (a, b, g, rhs) in get_hulls(hulls, sub_s, sub_t, sz):
                    rd = {}
                    if a != 0: rd[st_Tv + idx] = Fraction(a) * sc_T / sc_4
                    if b != 0: rd[st_K + idx] = Fraction(b)
                    if g != 0: rd[st_I + idx] = Fraction(g)
                    if rhs != 0: rd[st_nd + idx] = -Fraction(rhs) * sc_nd / sc_4
                    add_le(rd, Fraction(0))

    def add_common(c_max, sub_s, sub_t, m_mom, u_mom, q_bm, q_bu, ub_m, ub_u):
        cs = list(range(0, c_max + 1))
        st_m = alloc(len(cs), ub_m); st_u = alloc(len(cs), ub_u)
        sc_m = Fraction(comb(n, q_bm)); sc_u = Fraction(comb(n, q_bu))
        for r, (q, vec) in m_mom.items():
            add_mom_eq(st_m, [Fraction(comb(c, r)) * sc_m / comb(n, q) for c in cs], vec)
        for r, (q, vec) in u_mom.items():
            add_mom_eq(st_u, [Fraction(comb(c - 2, r) if c >= 2 else 0) * sc_u / comb(n, q) for c in cs], vec)
        for idx, c in enumerate(cs):
            elo, ehi = get_eb(eb, sub_s, sub_t, c)
            add_le({st_u + idx: Fraction(-1), st_m + idx: Fraction(elo) * sc_m / sc_u}, Fraction(0))
            add_le({st_u + idx: Fraction(1), st_m + idx: -Fraction(ehi) * sc_m / sc_u}, Fraction(0))

    if (s - 2, t) in R_up:
        add_common(min(n - 2, R_up[(s - 2, t)] - 1), s - 2, t, coup['edge_plus'], coup['U_plus'], 2, 4, 1, 6)
    if (s, t - 2) in R_up and not fold:
        add_common(min(n - 2, R_up[(s, t - 2)] - 1), s, t - 2, coup['edge_minus'], coup['U_minus'], 2, 4, 1, 6)
    if (s - 1, t - 1) in R_up:
        c_pm = min(n - 2, R_up[(s - 1, t - 1)] - 1)
        add_common(c_pm, s - 1, t - 1, coup['mp_red'], coup['Up_red'], 2, 4, 2, 12)
        if not fold:
            add_common(c_pm, s - 1, t - 1, coup['mp_blue'], coup['Up_blue'], 2, 4, 2, 12)
    if (s - 3, t) in R_up and s >= 4:
        add_common(min(n - 3, R_up[(s - 3, t)] - 1), s - 3, t, coup['tri_plus'], coup['U_tri_plus'], 3, 5, 1, 10)
    if (s, t - 3) in R_up and t >= 4 and not fold:
        add_common(min(n - 3, R_up[(s, t - 3)] - 1), s, t - 3, coup['tri_minus'], coup['U_tri_minus'], 3, 5, 1, 10)

    loc_by_name = {L['name']: L for L in fam['loc_blocks']}
    loc_specs = []
    def add_loc(lname, c0, wv):
        if lname in loc_by_name:
            loc_specs.append((lname, Fraction(c0), [Fraction(x) for x in wv]))

    if 'K1_lin' in loc_by_name:
        L = loc_by_name['K1_lin']
        w_dR = [Fraction(1) if (mk[0] >> 1) & 1 else Fraction(0) for mk in L['wfmasks']]
        add_loc('K1_lin', d_max, [-x for x in w_dR])
        if d_min > 0: add_loc('K1_lin', -d_min, w_dR)
    if 'K1_quad' in loc_by_name:
        L = loc_by_name['K1_quad']
        w_c2d, w_d, w_eNR, w_eNB = [], [], [], []
        for mk in L['wfmasks']:
            r1 = (mk[0] >> 1) & 1; r2 = (mk[0] >> 2) & 1; e12 = (mk[1] >> 2) & 1
            w_c2d.append(Fraction(1 if (r1 == 1 and r2 == 1) else 0))
            w_d.append(Fraction(r1 + r2, n - 2))
            w_eNR.append(Fraction(1 if (r1 == 1 and r2 == 1 and e12 == 1) else 0))
            w_eNB.append(Fraction(1 if (r1 == 0 and r2 == 0 and e12 == 1) else 0))
        if d_min > 0:
            add_loc('K1_quad', -d_max * d_min, [-2 * w_c2d[i] + (d_max + d_min - 1) * w_d[i] for i in range(L['nwf'])])
        for a, b in lower_hull_envelopes([(d, get_eb(eb, s - 1, t, d)[0]) for d in ds]):
            add_loc('K1_quad', -b, [w_eNR[i] - a * w_d[i] for i in range(L['nwf'])])
        for a, b in upper_hull_envelopes([(d, get_eb(eb, s - 1, t, d)[1]) for d in ds]):
            add_loc('K1_quad', b, [a * w_d[i] - w_eNR[i] for i in range(L['nwf'])])
        if not fold:
            for a, b in lower_hull_envelopes([(d, get_eb(eb, s, t - 1, n - 1 - d)[0]) for d in ds]):
                add_loc('K1_quad', -b, [w_eNB[i] - a * w_d[i] for i in range(L['nwf'])])
            for a, b in upper_hull_envelopes([(d, get_eb(eb, s, t - 1, n - 1 - d)[1]) for d in ds]):
                add_loc('K1_quad', b, [a * w_d[i] - w_eNB[i] for i in range(L['nwf'])])

    cpp_max = min(n - 2, R_up[(s - 2, t)] - 1) if (s - 2, t) in R_up else n - 2
    cmm_max = min(n - 2, R_up[(s, t - 2)] - 1) if (s, t - 2) in R_up else n - 2
    cpm_max = min(n - 2, R_up[(s - 1, t - 1)] - 1) if (s - 1, t - 1) in R_up else n - 2

    if 'K2_lin' in loc_by_name:
        L = loc_by_name['K2_lin']
        w_pp = [Fraction(1 if ((mk[0] >> 2) & 1) == 1 and ((mk[1] >> 2) & 1) == 1 else 0) for mk in L['wfmasks']]
        w_pm = [Fraction(1 if ((mk[0] >> 2) & 1) == 1 and ((mk[1] >> 2) & 1) == 0 else 0) for mk in L['wfmasks']]
        w_mp = [Fraction(1 if ((mk[0] >> 2) & 1) == 0 and ((mk[1] >> 2) & 1) == 1 else 0) for mk in L['wfmasks']]
        w_d0 = [w_pp[i] + w_pm[i] for i in range(L['nwf'])]
        w_d1 = [w_pp[i] + w_mp[i] for i in range(L['nwf'])]
        add_loc('K2_lin', cpp_max, [-x for x in w_pp])
        add_loc('K2_lin', cpm_max, [-x for x in w_pm])
        add_loc('K2_lin', 2 * cpm_max, [-(w_pm[i] + w_mp[i]) for i in range(L['nwf'])])
        add_loc('K2_lin', d_max - 1, [-x for x in w_d0])
        add_loc('K2_lin', 2 * (d_max - 1), [-(w_d0[i] + w_d1[i]) for i in range(L['nwf'])])
        if d_min > 1:
            add_loc('K2_lin', -(d_min - 1), w_d0)
            add_loc('K2_lin', -2 * (d_min - 1), [w_d0[i] + w_d1[i] for i in range(L['nwf'])])

    if 'I2_lin' in loc_by_name and not fold:
        L = loc_by_name['I2_lin']
        w_mm = [Fraction(1 if ((mk[0] >> 2) & 1) == 0 and ((mk[1] >> 2) & 1) == 0 else 0) for mk in L['wfmasks']]
        w_pm = [Fraction(1 if ((mk[0] >> 2) & 1) == 1 and ((mk[1] >> 2) & 1) == 0 else 0) for mk in L['wfmasks']]
        w_mp = [Fraction(1 if ((mk[0] >> 2) & 1) == 0 and ((mk[1] >> 2) & 1) == 1 else 0) for mk in L['wfmasks']]
        w_d0 = [Fraction(1 if ((mk[0] >> 2) & 1) == 1 else 0) for mk in L['wfmasks']]
        add_loc('I2_lin', cmm_max, [-x for x in w_mm])
        add_loc('I2_lin', cpm_max, [-x for x in w_pm])
        add_loc('I2_lin', 2 * cpm_max, [-(w_pm[i] + w_mp[i]) for i in range(L['nwf'])])
        add_loc('I2_lin', d_max, [-x for x in w_d0])
        if d_min > 0: add_loc('I2_lin', -d_min, w_d0)

    if include_big_loc:
        if 'K2_quad' in loc_by_name:
            L = loc_by_name['K2_quad']
            w_c2pp, w_cpp, w_epp, w_c2pm, w_cpm, w_epm, w_pp_pm = [], [], [], [], [], [], []
            for mk in L['wfmasks']:
                pp2 = (((mk[0] >> 2) & 1) == 1 and ((mk[1] >> 2) & 1) == 1)
                pp3 = (((mk[0] >> 3) & 1) == 1 and ((mk[1] >> 3) & 1) == 1)
                pm2 = (((mk[0] >> 2) & 1) == 1 and ((mk[1] >> 2) & 1) == 0)
                pm3 = (((mk[0] >> 3) & 1) == 1 and ((mk[1] >> 3) & 1) == 0)
                e23 = (mk[2] >> 3) & 1
                w_c2pp.append(Fraction(1 if (pp2 and pp3) else 0))
                w_cpp.append(Fraction((1 if pp2 else 0) + (1 if pp3 else 0), n - 3))
                w_epp.append(Fraction(1 if (pp2 and pp3 and e23 == 1) else 0))
                w_c2pm.append(Fraction(1 if (pm2 and pm3) else 0))
                w_cpm.append(Fraction((1 if pm2 else 0) + (1 if pm3 else 0), n - 3))
                w_epm.append(Fraction(1 if (pm2 and pm3 and e23 == 1) else 0))
                w_pp_pm.append(Fraction(1 if ((pp2 and pm3) or (pm2 and pp3)) else 0))
            add_loc('K2_quad', 0, [-2 * w_c2pp[i] + (cpp_max - 1) * w_cpp[i] for i in range(L['nwf'])])
            add_loc('K2_quad', 0, [-2 * w_c2pm[i] + (cpm_max - 1) * w_cpm[i] for i in range(L['nwf'])])
            add_loc('K2_quad', cpp_max * cpm_max, [w_pp_pm[i] - cpm_max * w_cpp[i] - cpp_max * w_cpm[i] for i in range(L['nwf'])])
            if s >= 4:
                for a, b in lower_hull_envelopes([(c, get_eb(eb, s - 2, t, c)[0]) for c in range(cpp_max + 1)]):
                    add_loc('K2_quad', -b, [w_epp[i] - a * w_cpp[i] for i in range(L['nwf'])])
                for a, b in upper_hull_envelopes([(c, get_eb(eb, s - 2, t, c)[1]) for c in range(cpp_max + 1)]):
                    add_loc('K2_quad', b, [a * w_cpp[i] - w_epp[i] for i in range(L['nwf'])])
            for a, b in lower_hull_envelopes([(c, get_eb(eb, s - 1, t - 1, c)[0]) for c in range(cpm_max + 1)]):
                add_loc('K2_quad', -b, [w_epm[i] - a * w_cpm[i] for i in range(L['nwf'])])
            for a, b in upper_hull_envelopes([(c, get_eb(eb, s - 1, t - 1, c)[1]) for c in range(cpm_max + 1)]):
                add_loc('K2_quad', b, [a * w_cpm[i] - w_epm[i] for i in range(L['nwf'])])

        if 'I2_quad' in loc_by_name and not fold:
            L = loc_by_name['I2_quad']
            w_c2mm, w_cmm, w_emm, w_c2pm, w_cpm, w_mm_pm = [], [], [], [], [], []
            for mk in L['wfmasks']:
                mm2 = (((mk[0] >> 2) & 1) == 0 and ((mk[1] >> 2) & 1) == 0)
                mm3 = (((mk[0] >> 3) & 1) == 0 and ((mk[1] >> 3) & 1) == 0)
                pm2 = (((mk[0] >> 2) & 1) == 1 and ((mk[1] >> 2) & 1) == 0)
                pm3 = (((mk[0] >> 3) & 1) == 1 and ((mk[1] >> 3) & 1) == 0)
                e23 = (mk[2] >> 3) & 1
                w_c2mm.append(Fraction(1 if (mm2 and mm3) else 0))
                w_cmm.append(Fraction((1 if mm2 else 0) + (1 if mm3 else 0), n - 3))
                w_emm.append(Fraction(1 if (mm2 and mm3 and e23 == 1) else 0))
                w_c2pm.append(Fraction(1 if (pm2 and pm3) else 0))
                w_cpm.append(Fraction((1 if pm2 else 0) + (1 if pm3 else 0), n - 3))
                w_mm_pm.append(Fraction(1 if ((mm2 and pm3) or (pm2 and mm3)) else 0))
            add_loc('I2_quad', 0, [-2 * w_c2mm[i] + (cmm_max - 1) * w_cmm[i] for i in range(L['nwf'])])
            add_loc('I2_quad', 0, [-2 * w_c2pm[i] + (cpm_max - 1) * w_cpm[i] for i in range(L['nwf'])])
            add_loc('I2_quad', cmm_max * cpm_max, [w_mm_pm[i] - cpm_max * w_cmm[i] - cmm_max * w_cpm[i] for i in range(L['nwf'])])
            for a, b in lower_hull_envelopes([(c, get_eb(eb, s, t - 2, c)[0]) for c in range(cmm_max + 1)]):
                add_loc('I2_quad', -b, [w_emm[i] - a * w_cmm[i] for i in range(L['nwf'])])
            for a, b in upper_hull_envelopes([(c, get_eb(eb, s, t - 2, c)[1]) for c in range(cmm_max + 1)]):
                add_loc('I2_quad', b, [a * w_cmm[i] - w_emm[i] for i in range(L['nwf'])])

        for kk in (3, 4, 5):
            if f'K{kk}_lin' in loc_by_name and (s - kk, t) in R_up and s > kk:
                L = loc_by_name[f'K{kk}_lin']
                cmax = min(n - kk, R_up[(s - kk, t)] - 1)
                rmask = (1 << kk) - 1
                add_loc(f'K{kk}_lin', cmax, [Fraction(-1 if (mk[kk] & rmask) == rmask else 0) for mk in L['wfmasks']])
                if kk == s - 1:
                    add_loc(f'K{kk}_lin', kk * (t - 2), [Fraction(-1 if (mk[kk] & rmask).bit_count() == kk - 1 else 0) for mk in L['wfmasks']])
                    add_loc(f'K{kk}_lin', t - 2, [Fraction(-1 if (mk[kk] & rmask) == (rmask ^ 1) else 0) for mk in L['wfmasks']])
            if f'K{kk}_quad' in loc_by_name and (s - kk, t) in R_up and s > kk:
                L = loc_by_name[f'K{kk}_quad']
                cmax = min(n - kk, R_up[(s - kk, t)] - 1)
                rmask = (1 << kk) - 1
                w_c2, w_c1, w_e = [], [], []
                for mk in L['wfmasks']:
                    r1 = ((mk[kk] & rmask) == rmask); r2 = ((mk[kk + 1] & rmask) == rmask); ee = (mk[kk] >> (kk + 1)) & 1
                    w_c2.append(Fraction(1 if (r1 and r2) else 0))
                    w_c1.append(Fraction((1 if r1 else 0) + (1 if r2 else 0), n - kk - 1))
                    w_e.append(Fraction(1 if (r1 and r2 and ee == 1) else 0))
                add_loc(f'K{kk}_quad', 0, [-2 * w_c2[i] + (cmax - 1) * w_c1[i] for i in range(L['nwf'])])
                if s - kk >= 3:
                    for a, b in lower_hull_envelopes([(c, get_eb(eb, s - kk, t, c)[0]) for c in range(cmax + 1)]):
                        add_loc(f'K{kk}_quad', -b, [w_e[i] - a * w_c1[i] for i in range(L['nwf'])])
                    for a, b in upper_hull_envelopes([(c, get_eb(eb, s - kk, t, c)[1]) for c in range(cmax + 1)]):
                        add_loc(f'K{kk}_quad', b, [a * w_c1[i] - w_e[i] for i in range(L['nwf'])])
            if not fold and f'I{kk}_lin' in loc_by_name and (s, t - kk) in R_up and t > kk:
                L = loc_by_name[f'I{kk}_lin']
                cmax = min(n - kk, R_up[(s, t - kk)] - 1)
                rmask = (1 << kk) - 1
                add_loc(f'I{kk}_lin', cmax, [Fraction(-1 if (mk[kk] & rmask) == 0 else 0) for mk in L['wfmasks']])
                if kk == t - 1:
                    add_loc(f'I{kk}_lin', kk * (s - 2), [Fraction(-1 if (mk[kk] & rmask).bit_count() == 1 else 0) for mk in L['wfmasks']])
                    add_loc(f'I{kk}_lin', s - 2, [Fraction(-1 if (mk[kk] & rmask) == 1 else 0) for mk in L['wfmasks']])
            if not fold and f'I{kk}_quad' in loc_by_name and (s, t - kk) in R_up and t > kk:
                L = loc_by_name[f'I{kk}_quad']
                cmax = min(n - kk, R_up[(s, t - kk)] - 1)
                rmask = (1 << kk) - 1
                w_c2, w_c1, w_e = [], [], []
                for mk in L['wfmasks']:
                    b1 = ((mk[kk] & rmask) == 0); b2 = ((mk[kk + 1] & rmask) == 0); ee = (mk[kk] >> (kk + 1)) & 1
                    w_c2.append(Fraction(1 if (b1 and b2) else 0))
                    w_c1.append(Fraction((1 if b1 else 0) + (1 if b2 else 0), n - kk - 1))
                    w_e.append(Fraction(1 if (b1 and b2 and ee == 1) else 0))
                add_loc(f'I{kk}_quad', 0, [-2 * w_c2[i] + (cmax - 1) * w_c1[i] for i in range(L['nwf'])])
                if t - kk >= 3:
                    for a, b in lower_hull_envelopes([(c, get_eb(eb, s, t - kk, c)[0]) for c in range(cmax + 1)]):
                        add_loc(f'I{kk}_quad', -b, [w_e[i] - a * w_c1[i] for i in range(L['nwf'])])
                    for a, b in upper_hull_envelopes([(c, get_eb(eb, s, t - kk, c)[1]) for c in range(cmax + 1)]):
                        add_loc(f'I{kk}_quad', b, [a * w_c1[i] - w_e[i] for i in range(L['nwf'])])

    return nvars, ubs, eq_rows, b_eq, le_rows, b_le, loc_specs


_G_FAM = None
_G_N = None
_G_FOLD_MAP = None
_G_NCOLS = None


def init_contract_worker(fam, n, fold_map, ncols):
    global _G_FAM, _G_N, _G_FOLD_MAP, _G_NCOLS
    _G_FAM = fam; _G_N = n; _G_FOLD_MAP = fold_map; _G_NCOLS = ncols


def contract_one_block(task):
    kind, blk_idx, c0_frac, w_fracs, den, Z_int = task
    fam = _G_FAM; n = _G_N; fold_map = _G_FOLD_MAP
    m = fam['m']; nz_rows = fam['nz_rows']
    d = len(Z_int)
    Z_wt = [[Z_int[i][j] if i == j else 2 * Z_int[i][j] for j in range(d)] for i in range(d)]
    out_h = {}
    if kind == 'std':
        B = fam['std_blocks'][blk_idx]
        cn_top = comb(n, 2 * B['ell'] - B['k'])
        for q, recs in B['N_by_q'].items():
            sc = Fraction(comb(n, q), comb(m, q) * cn_top * den)
            acc_j = {}
            for j, f1, f2, c in recs:
                z = Z_wt[f1][f2]
                if z: acc_j[j] = acc_j.get(j, 0) + c * z
            if q == m:
                for j, tot in acc_j.items():
                    if tot: out_h[j] = out_h.get(j, Fraction(0)) + sc * tot
            else:
                rq = nz_rows[q]
                for j, tot in acc_j.items():
                    if not tot: continue
                    val = sc * tot
                    for h, cnt in rq[j]:
                        out_h[h] = out_h.get(h, Fraction(0)) + val * cnt
    else:
        L = fam['loc_blocks'][blk_idx]
        q_top = min(m, 2 * L['ell'] + L['ell_w'] - 2 * L['k'])
        cn_top = comb(n, q_top)
        if c0_frac != 0:
            for q, recs in L['N_by_q'].items():
                sc = c0_frac * Fraction(comb(n, q), comb(m, q) * cn_top * den)
                acc_j = {}
                for j, f1, f2, c in recs:
                    z = Z_wt[f1][f2]
                    if z: acc_j[j] = acc_j.get(j, 0) + c * z
                if q == m:
                    for j, tot in acc_j.items():
                        if tot: out_h[j] = out_h.get(j, Fraction(0)) + sc * tot
                else:
                    rq = nz_rows[q]
                    for j, tot in acc_j.items():
                        if not tot: continue
                        val = sc * tot
                        for h, cnt in rq[j]:
                            out_h[h] = out_h.get(h, Fraction(0)) + val * cnt
        w_lcm = 1
        for wf in w_fracs:
            w_lcm = math.lcm(w_lcm, wf.denominator)
        w_ints = [int(wf * w_lcm) for wf in w_fracs]
        for q, recs in L['T_by_q'].items():
            sc = Fraction(comb(n, q), comb(m, q) * cn_top * den * w_lcm)
            acc_j = {}
            for j, w, f1, f2, c in recs:
                wi = w_ints[w]
                if wi == 0: continue
                z = Z_wt[f1][f2]
                if z: acc_j[j] = acc_j.get(j, 0) + c * wi * z
            if q == m:
                for j, tot in acc_j.items():
                    if tot: out_h[j] = out_h.get(j, Fraction(0)) + sc * tot
            else:
                rq = nz_rows[q]
                for j, tot in acc_j.items():
                    if not tot: continue
                    val = sc * tot
                    for h, cnt in rq[j]:
                        out_h[h] = out_h.get(h, Fraction(0)) + val * cnt

    if fold_map is None:
        return {h: v for h, v in out_h.items() if v != 0}
    out_col = {}
    for h, v in out_h.items():
        if v != 0:
            col, sz = fold_map[h]
            out_col[col] = out_col.get(col, Fraction(0)) + v / sz
    return {c: v for c, v in out_col.items() if v != 0}


def build_r3t_spec_exact(fam: dict, coup: dict, t: int, n: int, r3_up: Optional[dict] = None):
    """Exact Fraction primal model for triangle-free Ramsey families R(3, t; n) at order m=8."""
    R3U = dict(R3_PUBLISHED_UP)
    if r3_up:
        R3U.update(r3_up)
    m = fam['m']
    nm = len(fam['gq'][m])
    d_max = min(n - 1, t - 1)
    d_min = max(0, n - R3U[t - 1])
    ds = list(range(d_min, d_max + 1))
    nd = len(ds)
    nvars = nm
    ubs = [Fraction(1)] * nm
    if m >= t:
        for h, H in enumerate(fam['gq'][m]):
            if H['num_edges'] == 0 and m == t:
                ubs[h] = Fraction(0)

    def alloc(cnt, ub_val):
        nonlocal nvars
        st = nvars; ubs.extend([Fraction(ub_val)] * cnt); nvars += cnt; return st

    eq_rows, b_eq, le_rows, b_le = [], [], [], []
    def add_eq(rd, rhs=Fraction(0)):
        eq_rows.append({c: v for c, v in rd.items() if v != 0}); b_eq.append(Fraction(rhs))
    def add_le(rd, rhs=Fraction(0)):
        le_rows.append({c: v for c, v in rd.items() if v != 0}); b_le.append(Fraction(rhs))
    def add_mom_eq(st, lhs_f, vec):
        rd = {}
        for i, v in enumerate(lhs_f):
            if v != 0: rd[st + i] = v
        for h, v in enumerate(vec):
            if v != 0: rd[h] = rd.get(h, Fraction(0)) - v
        add_eq(rd, Fraction(0))

    add_eq({h: Fraction(1) for h in range(nm)}, Fraction(1))
    st_nd = alloc(nd, 1); st_Tm = alloc(nd, 3); st_vIm = alloc(nd, 4); st_vChm = alloc(nd, 12)
    sc_nd = Fraction(n); sc_T = Fraction(comb(n, 3)); sc_4 = Fraction(comb(n, 4))

    for r, (q, vec) in coup['deg_star'].items():
        add_mom_eq(st_nd, [Fraction(comb(d, r)) * sc_nd / comb(n, q) for d in ds], vec)
    for b, (q, vec) in coup['T_minus'].items():
        add_mom_eq(st_Tm, [Fraction(comb(n - 3 - d, b) if n - 3 - d >= 0 else 0) * sc_T / comb(n, q) for d in ds], vec)
    for r in range(max(0, m - 3)):
        q, vi = coup['v_t0_m'][r]; _, vc = coup['v_ch_m'][r]
        lhs_c = [Fraction(comb(n - 1 - d - 3, r) if n - 1 - d >= 3 else 0) * sc_4 / comb(n, q) for d in ds]
        add_mom_eq(st_vIm, lhs_c, vi); add_mom_eq(st_vChm, lhs_c, vc)

    for idx, d in enumerate(ds):
        sz = n - 1 - d
        elo, ehi = e3_lb(t - 1, sz), e3_ub(t - 1, sz)
        add_le({st_Tm + idx: Fraction(-1), st_nd + idx: Fraction(elo) * sc_nd / sc_T}, Fraction(0))
        add_le({st_Tm + idx: Fraction(1), st_nd + idx: -Fraction(ehi) * sc_nd / sc_T}, Fraction(0))
        if sz >= 3:
            add_eq({st_vChm + idx: Fraction(1), st_vIm + idx: Fraction(-1),
                    st_Tm + idx: -Fraction(sz - 2) * sc_T / sc_4,
                    st_nd + idx: Fraction(comb(sz, 3)) * sc_nd / sc_4}, Fraction(0))
            add_le({st_vChm + idx: Fraction(1), st_vIm + idx: Fraction(1),
                    st_nd + idx: -Fraction(comb(sz, 3)) * sc_nd / sc_4}, Fraction(0))
            add_le({st_vChm + idx: Fraction(1), st_Tm + idx: -Fraction(t - 3) * sc_T / sc_4}, Fraction(0))
            for kd in range(1, t - 2):
                add_le({st_vChm + idx: Fraction(-1), st_Tm + idx: Fraction(2 * kd) * sc_T / sc_4,
                        st_nd + idx: -Fraction(comb(kd + 1, 2) * sz) * sc_nd / sc_4}, Fraction(0))

    def add_common(c_max, sub_t, m_mom, u_mom, q_bm, q_bu, ub_m, ub_u):
        cs = list(range(0, c_max + 1))
        st_m = alloc(len(cs), ub_m); st_u = alloc(len(cs), ub_u)
        sc_m = Fraction(comb(n, q_bm)); sc_u = Fraction(comb(n, q_bu))
        for r, (q, vec) in m_mom.items():
            add_mom_eq(st_m, [Fraction(comb(c, r)) * sc_m / comb(n, q) for c in cs], vec)
        for r, (q, vec) in u_mom.items():
            add_mom_eq(st_u, [Fraction(comb(c - 2, r) if c >= 2 else 0) * sc_u / comb(n, q) for c in cs], vec)
        for idx, c in enumerate(cs):
            elo, ehi = e3_lb(sub_t, c), e3_ub(sub_t, c)
            add_le({st_u + idx: Fraction(-1), st_m + idx: Fraction(elo) * sc_m / sc_u}, Fraction(0))
            add_le({st_u + idx: Fraction(1), st_m + idx: -Fraction(ehi) * sc_m / sc_u}, Fraction(0))

    if (t - 2) in R3U:
        add_common(min(n - 2, R3U[t - 2] - 1), t - 2, coup['edge_minus'], coup['U_minus'], 2, 4, 1, 6)
    if (t - 3) in R3U:
        add_common(min(n - 3, R3U[t - 3] - 1), t - 3, coup['tri_minus'], coup['U_tri_minus'], 3, 5, 1, 10)
    if m >= 6 and (t - 4) in R3U:
        add_common(min(n - 4, R3U[t - 4] - 1), t - 4, coup['k4_minus'], coup['U_k4_minus'], 4, 6, 1, 15)

    loc_by_name = {L['name']: L for L in fam['loc_blocks']}
    loc_specs = []
    def add_loc(lname, c0, wv):
        if lname in loc_by_name:
            loc_specs.append((lname, Fraction(c0), [Fraction(x) for x in wv]))

    if 'K1_lin' in loc_by_name:
        L = loc_by_name['K1_lin']
        w_dR = [Fraction(1) if (mk[0] >> 1) & 1 else Fraction(0) for mk in L['wfmasks']]
        add_loc('K1_lin', d_max, [-x for x in w_dR])
        if d_min > 0: add_loc('K1_lin', -d_min, w_dR)
    if 'K1_quad' in loc_by_name:
        L = loc_by_name['K1_quad']
        w_c2d, w_d, w_eNB = [], [], []
        for mk in L['wfmasks']:
            r1 = (mk[0] >> 1) & 1; r2 = (mk[0] >> 2) & 1; e12 = (mk[1] >> 2) & 1
            w_c2d.append(Fraction(1) if (r1 == 1 and r2 == 1) else Fraction(0))
            w_d.append(Fraction(r1 + r2, n - 2))
            w_eNB.append(Fraction(1) if (r1 == 0 and r2 == 0 and e12 == 1) else Fraction(0))
        if d_min > 0:
            add_loc('K1_quad', -d_max * d_min, [-2 * w_c2d[i] + (d_max + d_min - 1) * w_d[i] for i in range(L['nwf'])])
        for a in range(max(1, d_min), d_max):
            add_loc('K1_quad', a * (a + 1), [2 * w_c2d[i] - 2 * a * w_d[i] for i in range(L['nwf'])])
        pts_nb = [(d, e3_lb(t - 1, n - 1 - d)) for d in ds]
        for a, b in lower_hull_envelopes(pts_nb):
            add_loc('K1_quad', -b, [w_eNB[i] - a * w_d[i] for i in range(L['nwf'])])
    if 'K2_lin' in loc_by_name:
        L = loc_by_name['K2_lin']
        w_pm = [Fraction(1) if ((mk[0] >> 2) & 1) == 1 and ((mk[1] >> 2) & 1) == 0 else Fraction(0) for mk in L['wfmasks']]
        w_mp = [Fraction(1) if ((mk[0] >> 2) & 1) == 0 and ((mk[1] >> 2) & 1) == 1 else Fraction(0) for mk in L['wfmasks']]
        add_loc('K2_lin', d_max - 1, [-x for x in w_pm])
        add_loc('K2_lin', 2 * (d_max - 1), [-(w_pm[i] + w_mp[i]) for i in range(L['nwf'])])
        if d_min > 1:
            add_loc('K2_lin', -(d_min - 1), w_pm)
            add_loc('K2_lin', -2 * (d_min - 1), [w_pm[i] + w_mp[i] for i in range(L['nwf'])])
    if 'I2_lin' in loc_by_name and (t - 2) in R3U:
        L = loc_by_name['I2_lin']
        cmm_max = min(n - 2, R3U[t - 2] - 1)
        w_mm = [Fraction(1) if ((mk[0] >> 2) & 1) == 0 and ((mk[1] >> 2) & 1) == 0 else Fraction(0) for mk in L['wfmasks']]
        w_d0 = [Fraction(1) if ((mk[0] >> 2) & 1) == 1 else Fraction(0) for mk in L['wfmasks']]
        add_loc('I2_lin', cmm_max, [-x for x in w_mm])
        add_loc('I2_lin', d_max, [-x for x in w_d0])
        if d_min > 0: add_loc('I2_lin', -d_min, w_d0)
    if 'I2_quad' in loc_by_name and (t - 2) in R3U:
        L = loc_by_name['I2_quad']
        cmm_max = min(n - 2, R3U[t - 2] - 1)
        w_c2, w_c1, w_e = [], [], []
        for mk in L['wfmasks']:
            m2 = (((mk[0] >> 2) & 1) == 0 and ((mk[1] >> 2) & 1) == 0)
            m3 = (((mk[0] >> 3) & 1) == 0 and ((mk[1] >> 3) & 1) == 0)
            e23 = (mk[2] >> 3) & 1
            w_c2.append(Fraction(1) if (m2 and m3) else Fraction(0))
            w_c1.append(Fraction((1 if m2 else 0) + (1 if m3 else 0), n - 3))
            w_e.append(Fraction(1) if (m2 and m3 and e23 == 1) else Fraction(0))
        add_loc('I2_quad', 0, [-2 * w_c2[i] + (cmm_max - 1) * w_c1[i] for i in range(L['nwf'])])
        for a in range(max(0, cmm_max - 4), cmm_max):
            add_loc('I2_quad', a * (a + 1), [2 * w_c2[i] - 2 * a * w_c1[i] for i in range(L['nwf'])])
        pts = [(c, e3_lb(t - 2, c)) for c in range(0, cmm_max + 1)]
        for a, b in lower_hull_envelopes(pts):
            add_loc('I2_quad', -b, [w_e[i] - a * w_c1[i] for i in range(L['nwf'])])
    for kk in (3, 4, 5, 6):
        lname = f'I{kk}_lin'
        if lname in loc_by_name and (t - kk) in R3U:
            L = loc_by_name[lname]
            cmax = min(n - kk, R3U[t - kk] - 1)
            add_loc(lname, cmax, [Fraction(-1) if mk[kk] == 0 else Fraction(0) for mk in L['wfmasks']])
        qname = f'I{kk}_quad'
        if qname in loc_by_name and (t - kk) in R3U:
            L = loc_by_name[qname]
            cmax = min(n - kk, R3U[t - kk] - 1)
            rmask = (1 << kk) - 1
            w_c2, w_c1, w_e = [], [], []
            for mk in L['wfmasks']:
                b1 = ((mk[kk] & rmask) == 0); b2 = ((mk[kk + 1] & rmask) == 0); ee = (mk[kk] >> (kk + 1)) & 1
                w_c2.append(Fraction(1) if (b1 and b2) else Fraction(0))
                w_c1.append(Fraction((1 if b1 else 0) + (1 if b2 else 0), n - kk - 1))
                w_e.append(Fraction(1) if (b1 and b2 and ee == 1) else Fraction(0))
            add_loc(qname, 0, [-2 * w_c2[i] + (cmax - 1) * w_c1[i] for i in range(L['nwf'])])
            pts = [(c, e3_lb(t - kk, c)) for c in range(0, cmax + 1)]
            for a, b in lower_hull_envelopes(pts):
                add_loc(qname, -b, [w_e[i] - a * w_c1[i] for i in range(L['nwf'])])
    return nvars, ubs, eq_rows, b_eq, le_rows, b_le, loc_specs
