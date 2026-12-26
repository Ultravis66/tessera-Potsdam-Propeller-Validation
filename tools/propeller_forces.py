#!/usr/bin/env python3
"""KT, 10KQ and efficiency of a propeller run from OpenFOAM's force file, against the measured open-water values
and against published results with the same turbulence model (reference/published_cfd.csv).

  python3 propeller_forces.py <case> [--last 200] [--json record.json]

The means are taken over the last iterations of postProcessing/forces; "swing" is the largest minus the smallest value
in that window, in per cent of the mean. Thrust is positive along +x, the axis of rotation (water comes from +x).
"""
import argparse
import csv
import json
import math
import re
from pathlib import Path

NUMBER = re.compile(r'[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?')


def read_forces(case):
    """{iteration: (thrust N, torque N m)}; a continued run has one folder per start, the later one counts."""
    rows = {}
    files = sorted((Path(case) / 'postProcessing' / 'forces').glob('*/forces.dat'), key=lambda f: float(f.parent.name))
    for f in files:
        for line in f.read_text().splitlines():
            if line.startswith('#') or not line.strip():
                continue
            v = [float(x) for x in NUMBER.findall(line)]
            if len(v) >= 13:
                rows[v[0]] = (v[1] + v[4], -(v[7] + v[10]))
    return rows


def reference_at(J, path):
    rows = [r for r in csv.DictReader(l for l in Path(path).read_text().splitlines() if not l.startswith('#'))]
    for r in rows:
        if abs(float(r['J']) - J) < 0.005:
            return float(r['KT']), float(r['10KQ'])
    return None


def published_at(J, model, path):
    """[lowest, highest] published difference from the measurement at this J, per cent: {'KT': [..], '10KQ': [..]}"""
    rows = [r for r in csv.DictReader(l for l in Path(path).read_text().splitlines() if not l.startswith('#'))
            if r['model'] == model and abs(float(r['J']) - J) < 0.005]
    return {k: [min(v), max(v)] for k in ('KT', '10KQ') for v in [[float(r[k + '_percent']) for r in rows]]} if rows else None


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('case')
    a.add_argument('--last', type=int, default=200, help='iterations to average over')
    a.add_argument('--speed', type=float, default=4.5, help='inflow, m/s')
    a.add_argument('--rpm', type=float, default=900.0)
    a.add_argument('--diameter', type=float, default=0.25, help='m')
    a.add_argument('--rho', type=float, default=998.67, help='kg/m3')
    a.add_argument('--reference', default=str(Path(__file__).resolve().parents[1] / 'reference' / 'pptc_open_water.csv'))
    a.add_argument('--model', default='kOmegaSST', help='turbulence model of the published results to compare with')
    a.add_argument('--json', help='write the record to this file')
    o = a.parse_args()

    rows = read_forces(o.case)
    if not rows:
        raise SystemExit('no forces in %s/postProcessing/forces' % o.case)
    its = sorted(rows)[-o.last:]
    T, Q = [rows[i][0] for i in its], [rows[i][1] for i in its]
    thrust, torque = sum(T) / len(T), sum(Q) / len(Q)
    n = o.rpm / 60.0
    J = o.speed / (n * o.diameter)
    kt = thrust / (o.rho * n**2 * o.diameter**4)
    kq = torque / (o.rho * n**2 * o.diameter**5)
    out = {
        'iterations': [int(its[0]), int(its[-1])], 'J': round(J, 4),
        'thrust_N': round(thrust, 2), 'torque_Nm': round(torque, 3), 'KT': round(kt, 4), '10KQ': round(10 * kq, 4),
        'eta0': round(J * kt / (2 * math.pi * kq), 4) if kq else None,
        'thrust_swing_percent': round(100 * (max(T) - min(T)) / abs(thrust), 2) if thrust else None,
        'torque_swing_percent': round(100 * (max(Q) - min(Q)) / abs(torque), 2) if torque else None,
    }
    ref = reference_at(J, o.reference)
    if ref:
        out['reference'] = {'KT': ref[0], '10KQ': ref[1]}
        out['difference_percent'] = {'KT': round(100 * (kt / ref[0] - 1), 2), '10KQ': round(100 * (10 * kq / ref[1] - 1), 2)}
    pub = published_at(J, o.model, Path(o.reference).with_name('published_cfd.csv'))
    if ref and pub:
        out['published_difference_percent'] = {'model': o.model, **pub}
        # points outside the published range (0: inside it)
        out['outside_published_range_points'] = {
            k: round(d - min(max(d, pub[k][0]), pub[k][1]), 2) for k, d in out['difference_percent'].items()}
    text = json.dumps(out, indent=2)
    print(text)
    if o.json:
        Path(o.json).write_text(text + '\n')


if __name__ == '__main__':
    main()
