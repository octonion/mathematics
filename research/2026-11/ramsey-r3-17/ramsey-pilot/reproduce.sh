#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=8 OMP_NUM_THREADS=8
export LD_LIBRARY_PATH="/opt/copt80/lib/python/deps:/opt/copt80/lib:/opt/mosek/12.0/tools/platform/linux64x86/bin${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
g++ -O3 -std=c++17 -march=native -fopenmp ../ramsey-upper-bounds-2026/src/gen_flag_family.cpp -o gen_flag_family
./gen_flag_family 3 17 8 r3_17_m8.bin 0 1
./gen_flag_family 3 17 9 r3_17_m9.bin 0 1

# Fresh 108 certificates, including all reconstruction and full model checks.
python3 -u full_sdp.py --m 8 --n 108 --predecessor 98 --solver mosek --normalization beta --seconds 300
python3 -u certify_sdp.py mosek_m8_n108_r16_98_gpu0_beta.pkl
python3 -u verify_generated.py mosek_m8_n108_r16_98_gpu0_beta.dual --m 8 --n 108 --predecessor 98
python3 -u full_sdp.py --m 8 --n 108 --predecessor 98 --solver copt --normalization beta --seconds 300
python3 -u polish_eigen.py copt_m8_n108_r16_98_gpu0_beta.pkl
python3 -u verify_generated.py copt_m8_n108_r16_98_gpu0_beta_eigen.dual --m 8 --n 108 --predecessor 98
python3 -u checker_negative_controls.py

# Attempts at 107; an unsuccessful attempt writes a report, not a certificate.
for solver in copt mosek; do
    python3 -u full_sdp.py --m 8 --n 107 --predecessor 97 --solver "$solver" --normalization beta --seconds 300
    python3 -u certify_sdp.py "${solver}_m8_n107_r16_97_gpu0_beta.pkl"
done
python3 -u full_sdp.py --m 9 --n 107 --predecessor 97 --solver mosek --normalization beta --threads 16 --seconds 1200
python3 -u certify_sdp.py mosek_m9_n107_r16_97_gpu0_beta.pkl
