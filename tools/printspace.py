#!/usr/bin/env python3
"""Find production habits across a set of finished prints. No renders or reference audio output.

    python3 tools/printspace.py take*.wav --against ref/{flim,xtal}.wav

Use comparable material; listen where it differs. No overall score. Contrast is P90-P10 of active
3 s K-weighted loudness, not a standard LRA. Width is side/mid power in dB, not a pan percentage.
`attack` is a sample peak to RMS ratio within each 3 s (median across the song), not a limiter meter.
All percentiles use non-overlapping 3 s windows within 20 LU of the loudest, skipping a short tail.
"""
import argparse
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy import signal

import levels

SR = 48000
WINDOW = SR * 3
BANDS = {'bass': (35, 120), 'body': (120, 1800), 'air': (1800, 16000)}


def db(power):
    return 10 * np.log10(np.maximum(power, 1e-16))


def window_metrics(x):
    mid = x.mean(axis=1)
    side = (x[:, 0] - x[:, 1]) * 0.5
    loud = -0.691 + db(np.sum(np.mean(levels.k_weight(x, SR) ** 2, axis=0)))
    attack = db(np.max(x ** 2)) - db(np.mean(x ** 2))
    f, psd = signal.welch(np.stack((mid, side)), SR, nperseg=8192)
    powers = [psd.sum(axis=1)]
    for lo, hi in BANDS.values():
        powers.append(psd[:, (f >= lo) & (f < hi)].sum(axis=1))
    return loud, attack, np.array(powers)


def describe(windows):
    if not windows:
        raise ValueError('need at least three seconds')
    loud, attack, power = map(np.array, zip(*windows))
    live = loud >= max(-70, loud.max() - 20)
    if not live.any():
        raise ValueError('no active audio')
    total = power[live].sum(axis=0)
    widths = db(total[:, 1]) - db(total[:, 0])
    movement = db(power[live, 0, 1]) - db(power[live, 0, 0])
    active = np.flatnonzero(live)
    return {'active': int(live.sum()), 'windows': len(windows),
            'contrast': float(np.ptp(np.percentile(loud[live], [10, 90]))), 'attack': float(np.median(attack[live])),
            **{name: float(w) if p.sum() > 1e-12 else None for name, w, p in zip(['width', *BANDS], widths, total)},
            'motion': float(np.ptp(np.percentile(movement, [10, 90]))),
            'narrow_s': int(3 * active[movement.argmin()]), 'wide_s': int(3 * active[movement.argmax()])}


def measure(path):
    cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-i', str(Path(path).resolve(strict=True)), '-map', '0:a:0',
           '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    windows = []
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        while len(buf := proc.stdout.read(WINDOW * 8)) == WINDOW * 8:
            x = np.frombuffer(buf, dtype='<f4').reshape(-1, 2).astype(float)
            if not np.isfinite(x).all():
                raise ValueError(f'{path}: non-finite audio')
            windows.append(window_metrics(x))
    if proc.returncode:
        raise subprocess.CalledProcessError(proc.returncode, cmd)
    return describe(windows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('prints', nargs='+', type=Path)
    ap.add_argument('--against', nargs='+', type=Path, default=[])
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    groups = {name: [{'file': str(p), **measure(p)} for p in paths] for name, paths in [('prints', a.prints), ('against', a.against)]}
    if a.json:
        print(json.dumps(groups, indent=2, allow_nan=False))
        return
    keys = ['contrast', 'attack', 'width', *BANDS, 'motion']

    def show(label, row, extra=''):
        print(f'{label:<27.27} ' + ' '.join(f'{row[k]:8.1f}' if row[k] is not None else '       —' for k in keys) + extra)

    for group, rows in groups.items():
        if not rows:
            continue
        print(f'{group:<27} ' + ' '.join(f'{k:>8}' for k in keys) + '  narrow/wide (s)')
        for r in rows:
            show(Path(r['file']).stem, r, f"  {r['narrow_s']:4d}/{r['wide_s']:<4d}")
        show('median', {k: float(np.median(v)) if (v := [r[k] for r in rows if r[k] is not None]) else None for k in keys})


if __name__ == '__main__':
    main()
