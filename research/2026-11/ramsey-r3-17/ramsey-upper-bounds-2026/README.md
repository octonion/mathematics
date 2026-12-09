# Exact-Certified Upper Bounds Across the Classical Ramsey Table

**18 new undisputed, exact-rational world records** across the classical two-color Ramsey table $R(s, t)$ ($3 \le s \le 9$) — **every single entry strictly beating BOTH published Table Ia/IIa AND Angeltveit–McKay Table Ib** of Radziszowski's *Small Ramsey Numbers* (DS1.18, April 24, 2026) — led by **4 records completely independent of Ergodex Labs** (`R(3,17) <= 108`, `R(4,8) <= 78`, `R(4,9) <= 102`, `R(4,10) <= 130`) and **3 diagonal Ramsey numbers** (`R(7,7) <= 448` (vs Ia `540`, Ib `492`), `R(8,8) <= 1362` (vs Ia `1870`, Ib `1518`), `R(9,9) <= 4661` (vs Ia `6588`, Ib `4956`)).

Every bound is witnessed by a standalone zero-float rational Farkas dual certificate (`RAMSEY_DUAL_V1`, $\mu = 0$ strictly) verifiable with **pure Python 3 standard library only** (no SDP solver, no LP solver, no NumPy/SciPy, no internet connection).

Read [the paper (`proof.pdf`)](proof.pdf) (source: [`proof.tex`](proof.tex)) for the complete finite-$n$ localized flag-algebra formulation, exact integer PSD certification, strict topological DAG construction, and $m=8, 9$ calibration results.

---

## 18 New Undisputed World Records (vs. Radziszowski DS1.18, April 24, 2026)

All baselines are verbatim from Stanisław P. Radziszowski, *Small Ramsey Numbers*, Dynamic Survey DS1, Revision #18 (April 24, 2026):
- **Table Ia / IIa**: Published literature upper bounds (Table IIa for $R(3, 17)$).
- **Table Ib**: Angeltveit & McKay (2019–2024) computational upper bounds (which assume unpublished `R(4,6) <= 40` on row $s = 4$).
- **Tier A (`s = 3, 4`, 4 records)**: Uses **published Ramsey bounds only** (`R(3, 3..15)` + Goedgebeur–Radziszowski 2013 Tables 3–11 for $s = 3$, and `R(4,6) <= 41`, `R(4,5) = 25` + verified `(4,6)` ancestor bounds derived strictly from `R(4,6) <= 41` for $s = 4$). **Zero dependency on Ergodex's `R(5,6) <= 81`, `R(6,6) <= 144`, or unpublished Table Ib `R(4,6) <= 40`.**
- **Tier B (`s >= 5`, 14 records)**: Adds published `R(5,5) <= 46` (Angeltveit–McKay 2026) and the publicly released, independently verified exact certificates `R(5,6) <= 81` and `R(6,6) <= 144` of **Ergodex Labs** ([`Ergodex-Labs/Ramsey-6-6-result`](https://github.com/Ergodex-Labs/Ramsey-6-6-result)), whose standalone exact verifier we replayed and confirmed first.

Every row below strictly beats **both** Table Ia/IIa and Table Ib (**100% strictly negative deltas**):

| Target | Tier | Order | DS1.18 LB | Table Ia/IIa | Table Ib (AM) | **New UB** | $\Delta$ vs Ia | $\Delta$ vs Ib | Exact Gap ($\mu=0$) | Certificate |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`R(3, 17)`** *(Tier A)* | Tier A (Pub) | `m=8` | 92 | 109 | 109 | **`<= 108`** | **-1** | **-1** | `+4.10e-07` (117 PSD) | [`CERT_R317_le_108.dual`](certs/CERT_R317_le_108.dual) |
| `R(4, 8)` | Tier A (Pub) | `m=7` | 59 | 84 | 79 | **`<= 78`** | **-6** | **-1** | `+7.45e-04` (121 PSD) | [`CERT_R48_le_78.dual`](certs/CERT_R48_le_78.dual) |
| **`R(4, 9)`** *(Tier A)* | Tier A (Pub) | `m=8` *(upgraded)* | 73 | 115 | 105 | **`<= 102`** | **-13** | **-3** | `+1.94e-03` (258 PSD) | [`CERT_R49_le_102.dual`](certs_m8/CERT_R49_le_102.dual) |
| **`R(4, 10)`** *(Tier A)* | Tier A (Pub) | `m=8` *(upgraded)* | 92 | 149 | 135 | **`<= 130`** | **-19** | **-5** | `+1.70e-05` (268 PSD) | [`CERT_R410_le_130.dual`](certs_m8/CERT_R410_le_130.dual) |
| `R(5, 7)` | Tier B (Ergodex) | `m=7` | 80 | 143 | 133 | **`<= 128`** | **-15** | **-5** | `+1.33e-05` (144 PSD) | [`CERT_R57_le_128.dual`](certs/CERT_R57_le_128.dual) |
| `R(5, 8)` | Tier B (Ergodex) | `m=7` | 101 | 216 | 193 | **`<= 187`** | **-29** | **-6** | `+9.15e-07` (191 PSD) | [`CERT_R58_le_187.dual`](certs/CERT_R58_le_187.dual) |
| `R(5, 9)` | Tier B (Ergodex) | `m=7` | 133 | 316 | 282 | **`<= 273`** | **-43** | **-9** | `+1.20e-06` (235 PSD) | [`CERT_R59_le_273.dual`](certs/CERT_R59_le_273.dual) |
| `R(5, 10)` | Tier B (Ergodex) | `m=7` | 149 | 442 | 381 | **`<= 369`** | **-73** | **-12** | `+6.72e-07` (259 PSD) | [`CERT_R510_le_369.dual`](certs/CERT_R510_le_369.dual) |
| `R(6, 7)` | Tier B (Ergodex) | `m=7` | 115 | 298 | 270 | **`<= 255`** | **-43** | **-15** | `+2.31e-06` (243 PSD) | [`CERT_R67_le_255.dual`](certs/CERT_R67_le_255.dual) |
| `R(6, 8)` | Tier B (Ergodex) | `m=7` | 134 | 495 | 423 | **`<= 396`** | **-99** | **-27** | `+7.53e-07` (301 PSD) | [`CERT_R68_le_396.dual`](certs/CERT_R68_le_396.dual) |
| `R(6, 9)` | Tier B (Ergodex) | `m=7` | 183 | 780 | 651 | **`<= 608`** | **-172** | **-43** | `+5.37e-08` (311 PSD) | [`CERT_R69_le_608.dual`](certs/CERT_R69_le_608.dual) |
| `R(6, 10)` | Tier B (Ergodex) | `m=7` | 204 | 1171 | 944 | **`<= 909`** | **-262** | **-35** | `+5.35e-08` (299 PSD) | [`CERT_R610_le_909.dual`](certs/CERT_R610_le_909.dual) |
| **`R(7, 7)`** *(diag)* | Tier B (Ergodex) | `m=8` *(upgraded)* | 205 | 540 | 492 | **`<= 448`** | **-92** | **-44** | `+8.47e-06` (236 PSD) | [`CERT_R77_le_448.dual`](certs_m8/CERT_R77_le_448.dual) |
| `R(7, 8)` | Tier B (Ergodex) | `m=7` | 219 | 1031 | 832 | **`<= 755`** | **-276** | **-77** | `+3.14e-08` (374 PSD) | [`CERT_R78_le_755.dual`](certs/CERT_R78_le_755.dual) |
| `R(7, 9)` | Tier B (Ergodex) | `m=7` | 252 | 1713 | 1368 | **`<= 1260`** | **-453** | **-108** | `+2.23e-09` (338 PSD) | [`CERT_R79_le_1260.dual`](certs/CERT_R79_le_1260.dual) |
| **`R(8, 8)`** *(diag)* | Tier B (Ergodex) | `m=7` | 282 | 1870 | 1518 | **`<= 1362`** | **-508** | **-156** | `+1.17e-08` (229 PSD) | [`CERT_R88_le_1362.dual`](certs/CERT_R88_le_1362.dual) |
| `R(8, 9)` | Tier B (Ergodex) | `m=7` | 329 | 3583 | 2662 | **`<= 2452`** | **-1131** | **-210** | `+4.18e-08` (542 PSD) | [`CERT_R89_le_2452.dual`](certs/CERT_R89_le_2452.dual) |
| **`R(9, 9)`** *(diag)* | Tier B (Ergodex) | `m=7` | 565 | 6588 | 4956 | **`<= 4661`** | **-1927** | **-295** | `+1.37e-05` (507 PSD) | [`CERT_R99_le_4661.dual`](certs/CERT_R99_le_4661.dual) |

*Upgraded `m=8` records in [`certs_m8/`](certs_m8/) (`R(4,9) <= 102`, `R(4,10) <= 130`, `R(7,7) <= 448`) pass standalone zero-float verification (`python3 verify.py quick certs_m8`, $\mu=0$) and real-graph PSD eigenvalue audits on `8K_3`, `9K_3`, `6K_6` to machine epsilon ($\ge -1.7\times 10^{-16}$). Their `m=7` single-registry DAG counterparts (`R(4,9) <= 103`, `R(4,10) <= 135`, `R(7,7) <= 456`) are also bundled and byte-for-byte audited from scratch in [`certs/`](certs/).*

---

## Companion Published-Axiom & Stepping-Stone Certificates

Also bundled and exact-certified ($\mu=0$) using **published axioms only** (`R(4,6) <= 41` and GR13 Tables 3–11, ZERO Ergodex dependency):

| Target | Order | Table Ia (Pub) | **Certified UB** | Exact Gap ($\mu=0$) | Role | Certificate |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| `R(3, 16)` | `m=8` | 98 | **`<= 98`** | `+1.22e-01` (120 PSD) | Published-axiom `m=8` DAG prerequisite feeding `R(3,17) <= 108` | [`CERT_R316_le_98.dual`](certs/CERT_R316_le_98.dual) |
| `R(4, 7)` | `m=7` | 61 | **`<= 58`** | `+7.73e-03` (115 PSD) | Matches Table Ib `58` using published `R(4,6) <= 41` (`-3` vs Ia `61`) | [`CERT_R47_le_58.dual`](certs/CERT_R47_le_58.dual) |
| `R(4, 11)` | `m=8` | 191 | **`<= 171`** | `+2.03e+00` (264 PSD) | **`-20`** vs published Table Ia `191` using published `R(4,6) <= 41` only (Table Ib uses unpublished `R(4,6) <= 40`) | [`CERT_R411_le_171.dual`](certs_m8/CERT_R411_le_171.dual) |
| `R(4, 12)` | `m=7` | 238 | **`<= 214`** | `+1.13e-06` (173 PSD) | **`-24`** vs published Table Ia `238` using published `R(4,6) <= 41` only (Table Ib uses unpublished `R(4,6) <= 40`) | [`CERT_R412_le_214.dual`](certs/CERT_R412_le_214.dual) |

---

## Independent Zero-Trust Verification

No SDP solver, LP solver, or third-party Python package is required. All SHA-256 digests are recorded in [`certs/manifest.json`](certs/manifest.json) and [`certs_m8/manifest.json`](certs_m8/manifest.json).

### 1. Standalone Zero-Float Dual Verification (Pure Python 3 stdlib)
```bash
python3 verify.py quick certs      # all 22 unified DAG certs (4.85s)
python3 verify.py quick certs_m8   # all 4 audited m=8 upgrades (5.31s)
```
Verifies every `RAMSEY_DUAL_V1` certificate in exact arbitrary-precision `int` / `fractions.Fraction` arithmetic:
- Strictly proves every PSD matrix block $Z_b \succeq 0$ with $\mu = 0$ via exact integer dyadic Cholesky + Gershgorin diagonal dominance (`2^(2b) Z_int - D L_int L_int^T` diagonally dominant) or exact rational $LDL^\top$.
- Checks $y_{\mathrm{le}} \ge 0$ and confirms the strict rational Farkas contradiction $\beta - U > 0$.

### 2. Full From-Scratch Zero-Trust Audit (Python 3 stdlib + C++17 compiler, `~2.4m (2 workers)`)
```bash
python3 verify.py full certs --workers 4
```
Replays all 22/22 unified single-registry DAG certificates from scratch without trusting `SDP_SUM`, `EQ_ROWS`, or `LE_ROWS`:
1. Checks SHA-256 integrity of `certs/unified_registry.json.gz` and all 22 certificates.
2. Runs **Primal Graph Soundness Checks** constructing `Paley(101)` (50-regular, $(K_6, I_6)$-free, $e = 2525$) and `Clebsch(16)` (5-regular, $(K_3, I_6)$-free, $e = 40$) from scratch and verifying all primal constraints and PSD matrices hold on actual graphs.
3. Recompiles [`src/gen_flag_family.cpp`](src/gen_flag_family.cpp) from C++17 source into a fresh temporary binary (cross-platform deterministic canonical bitmask encoding — bit-identical across Apple Silicon `clang++` and Linux `g++`).
4. Regenerates every flag-algebra table from scratch, rebuilds every exact rational primal equation and inequality from `certs/unified_registry.json.gz`, independently recomputes every contraction $\sum_b \langle Z_b, F_b \rangle$ directly from the integer matrices $Z_{\mathrm{int}, b}$, and asserts **exact byte-for-byte equality** across all 22/22 certificates.

### 3. Adversarial / Negative Soundness Tests (9/9 PASS)
```bash
python3 tests/negative_tests.py
```
Confirms the verifier strictly refuses disabled assertions (`python3 -O`), negative inequality multipliers, tampered PSD diagonals/off-diagonals, perturbed `SDP_SUM` contractions, tampered `EQ_ROW` right-hand sides, zero denominators, and truncated files.

---

## Honest Calibration: $m=8$ and $m=9$ Saturation Floor

On tighter frontier targets, pure localized flag-algebra SDPs saturate and remain primal feasible ($t^* \to 0$):
- `R(5,5) <= 45` ($m=8$ full localized + 513-var gluing LP + 81 lifted cuts + 40 extra blocks): feasible ($t^* = -5.93 \times 10^{-10}$).
- `R(4,6) <= 39`, `R(4,7) <= 57`, `R(4,8) <= 77`, `R(5,6) <= 80` (both $m=7$ degree case-splits and full $m=8$ 5.3M-graph stack), and `R(6,6) <= 143` ($m=8$): all primal feasible ($t^* \to 0$).
- `R(3,10..14)` at standard $m=9$ without degree-splitting: feasible at current upper bounds (`40, 49, 58, 67, 76`).

## Credits & References

This work builds directly on decades of Ramsey theory and computational combinatorics:
- **Stanisław P. Radziszowski**, *Small Ramsey Numbers*, Electron. J. Combin., Dynamic Survey DS1, Revision #18 (April 24, 2026).
- **Brendan D. McKay & Stanisław P. Radziszowski**, *Subgraph counting identities and Ramsey numbers*, JCTB 69 (1997), and McKay's Ramsey graph catalogues.
- **Vigleik Angeltveit & Brendan D. McKay**, *$R(5,5) \le 46$* (J. Graph Theory, 2026), Angeltveit (2024) *$R(3,10) \le 41$*, and Table Ib bounds (2019–2024).
- **Jan Goedgebeur & Stanisław P. Radziszowski**, *New computational upper bounds for Ramsey numbers $R(3,k)$*, EJC 20 (2013).
- **Alexander A. Razborov**, *Flag algebras*, J. Symbolic Logic 72 (2007); **Daniel Brosch & Sven Polak** on finite flag-algebra SDP symmetry reduction.
- **Ergodex Labs (`EDexMath`)**, *Two finite Ramsey bounds from local graph counts: $R(5,6) \le 81$ and $R(6,6) \le 144$* ([`Ergodex-Labs/Ramsey-6-6-result`](https://github.com/Ergodex-Labs/Ramsey-6-6-result), 2026).

## Repository Layout
- [`proof.pdf`](proof.pdf) / [`proof.tex`](proof.tex) — Paper detailing the finite-$n$ model, exact certification, and zero-trust verification.
- [`verify.py`](verify.py) — Standalone zero-solver exact-rational verifier (`quick` and `full`).
- [`check_dual.py`](check_dual.py) — Minimal standalone single-certificate checker.
- [`src/gen_flag_family.cpp`](src/gen_flag_family.cpp) — C++17 zero-hash cross-platform deterministic canonicalizer and finite-$n$ flag-algebra generator.
- [`src/exact_model_stdlib.py`](src/exact_model_stdlib.py) — Pure Python stdlib exact `Fraction` finite-$n$ model & contraction engine.
- [`src/full_from_scratch_audit.py`](src/full_from_scratch_audit.py) — From-scratch recompile, contraction replay, and `Paley(101)` / `Clebsch(16)` soundness checks.
- [`tests/negative_tests.py`](tests/negative_tests.py) — 9-test adversarial soundness suite.
- [`certs/`](certs/) — All 22 single-registry DAG `.dual` certificates, `unified_registry.json.gz`, and `manifest.json`.
- [`certs_m8/`](certs_m8/) — Audited `m=8` super-record `.dual` certificates (`R(4,9)<=102`, `R(4,10)<=130`, `R(4,11)<=171`, `R(7,7)<=448`) and `manifest.json`.
