"""Classify open arcs of a fixed orbital great circle in Roman's B1875 table."""
from importlib.resources import files
import json
from math import acos, atan2, cos, degrees, hypot, pi, radians, sin, tau
from pathlib import Path

import erfa
import numpy as np


def boundaries():
    data = files("astropy.coordinates").joinpath("data/constellation_data_roman87.dat")
    rows = []
    for line in data.read_text().splitlines():
        if line and not line.startswith("#"):
            lo, hi, dec, label = line.split()
            rows.append((float(lo), float(hi), float(dec), label))
    return rows


def orbital_basis(inclination, node):
    i, n = map(radians, (inclination, node))
    basis = np.array([[cos(n), -sin(n)*cos(i)], [sin(n), cos(n)*cos(i)], [0, sin(i)]])
    e = radians(84381.448/3600)
    tilt = np.array([[1, 0, 0], [0, cos(e), -sin(e)], [0, sin(e), cos(e)]])
    return erfa.pmat76(*erfa.epb2jd(1875.0)) @ tilt @ basis


def constellation_set(inclination, node, rows):
    basis = orbital_basis(inclination, node)
    angles = {0.0, tau}
    for ra in {limit for lo, hi, _, _ in rows for limit in (lo, hi)}:
        a = ra*pi/12
        u, v = -sin(a)*basis[0] + cos(a)*basis[1]
        crossing = atan2(-u, v)
        angles.update((crossing % tau, (crossing + pi) % tau))
    u, v = basis[2]
    for dec in {d for _, _, d, _ in rows}:
        ratio = sin(radians(dec)) / hypot(u, v)
        if abs(ratio) <= 1:
            phase, offset = atan2(v, u), acos(ratio)
            angles.update(((phase-offset) % tau, (phase+offset) % tau))
    labels = set()
    points = sorted(angles)
    for start, end in zip(points, points[1:]):
        if end - start < 1e-12:
            continue
        middle = (start + end) / 2
        x, y, z = basis @ [cos(middle), sin(middle)]
        ra = (atan2(y, x) % tau) * 12/pi
        dec = degrees(atan2(z, hypot(x, y)))
        labels.add(next(name for lo, hi, d, name in rows if lo <= ra < hi and dec >= d))
    return sorted(labels)


def compute():
    base = Path(__file__).resolve().parent
    rows = boundaries()
    result = {entry["name"]: constellation_set(entry["inclination_deg"], entry["node_deg"], rows)
              for entry in json.loads((base/"orbital-planes.json").read_text())}
    result["Eris (angles quoted in October)"] = constellation_set(44.1442, 35.9046, rows)
    return result


if __name__ == "__main__":
    actual = compute()
    expected = json.loads(Path(__file__).with_name("constellations.json").read_text())
    if actual != expected:
        raise ValueError("Recomputed constellation sets differ from the reference")
    for world, labels in actual.items():
        print(f"{world}: {len(labels)}")
