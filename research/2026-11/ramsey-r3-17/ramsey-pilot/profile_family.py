"""Bounded, read-only-to-upstream flag-family sizing experiment."""
import argparse
import json
import mmap
import os
from pathlib import Path
import struct
import subprocess
import time


def inspect(path):
    with path.open('rb') as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data:
        pos = 0

        def integer(fmt='<i'):
            nonlocal pos
            value = struct.unpack_from(fmt, data, pos)[0]
            pos += struct.calcsize(fmt)
            return value

        def name():
            nonlocal pos
            size = integer()
            value = data[pos:pos + size].decode('ascii')
            pos += size
            return value

        def records(width):
            nonlocal pos
            qmin, qmax = integer(), integer()
            total = 0
            for _ in range(qmin, qmax + 1):
                count = integer('<q')
                total += count
                pos += count * width
            return total

        assert integer() == 0x4D384647
        s, t, m = integer(), integer(), integer()
        counts = []
        for q in range(m + 1):
            count = integer()
            counts.append(count)
            pos += count * 4 * (q + 1)
        pos += counts[m] * 4
        containment_entries = 0
        for q in range(1, m):
            for _ in range(counts[q]):
                count = integer()
                containment_entries += count
                pos += count * 8
        standard = []
        for _ in range(integer()):
            label = name()
            k, ell, nf = integer(), integer(), integer()
            standard.append(dict(name=label, roots=k, flag_order=ell,
                                 dimension=nf, records=records(20)))
        localized = []
        for _ in range(integer()):
            label = name()
            k, ell_w, ell, nwf, nf = [integer() for _ in range(5)]
            pos += nwf * ell_w * 4
            localized.append(dict(name=label, roots=k, flag_order=ell,
                                  dimension=nf, weight_flags=nwf,
                                  base_records=records(20), weighted_records=records(24)))
        assert pos == len(data), (pos, len(data))
    return dict(s=s, t=t, m=m, graph_counts=counts,
                containment_entries=containment_entries, file_bytes=path.stat().st_size,
                standard_blocks=standard, localized_families=localized,
                maximum_block_dimension=max(b['dimension'] for b in standard + localized))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('s', type=int)
    ap.add_argument('t', type=int)
    ap.add_argument('m', type=int)
    ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--timeout', type=int, default=180)
    args = ap.parse_args()
    root = Path(__file__).resolve().parent
    stem = f'r{args.s}_{args.t}_m{args.m}'
    output = root / (stem + '.bin')
    env = dict(os.environ, OMP_NUM_THREADS=str(args.threads))
    start = time.perf_counter()
    with (root / (stem + '.log')).open('w') as log:
        try:
            run = subprocess.run(['timeout', '--kill-after=5s', str(args.timeout),
                                  '/usr/bin/time', '-f', '%e %M', '-o', str(root / (stem + '.time')),
                                  str(root / 'gen_flag_family'), str(args.s), str(args.t),
                                  str(args.m), str(output), str(int(args.s == args.t)), '1'],
                                 stdout=log, stderr=subprocess.STDOUT, env=env)
            result = dict(status='ok' if run.returncode == 0 else ('timeout' if run.returncode == 124 else 'failed'), returncode=run.returncode)
        except subprocess.TimeoutExpired:
            result = dict(status='timeout')
    result.update(s=args.s, t=args.t, m=args.m, threads=args.threads,
                  wall_seconds=time.perf_counter() - start)
    if result['status'] == 'ok':
        result.update(inspect(output))
        elapsed, peak_rss = (root / (stem + '.time')).read_text().split()
        result['generation_peak_rss_kib'] = int(peak_rss)
    (root / (stem + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('standard_blocks', 'localized_families')}, indent=2))
