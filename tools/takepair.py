#!/usr/bin/env python3
"""Make a blind, level-matched A/B from two original stereo prints, never the reference records.

    python3 tools/takepair.py kept.flac experiment.wav /tmp/pair --at 176 --seconds 12
    python3 tools/listen.py ask ... --ab 'A|B=/tmp/pair/stereo.wav'

One constant trim per excerpt; no limiter, EQ or per-section riding. The same A/B order and trims
carry over to mono.wav and small.wav (a band-limited mono check, not a phone model). Open key.json
AFTER comparing. Numbers describe just this window, not the whole master. --b-at aligns a moved cue.
"""
import argparse
import json
import math
from pathlib import Path
import secrets
import subprocess
import tempfile

import numpy as np
from scipy import signal
from scipy.io import wavfile

import levels

SR = 48000
GAP = SR // 2


def excerpt(path, at, seconds):
    path = Path(path).resolve(strict=True)
    if path.is_relative_to(Path(__file__).resolve().parents[1] / 'ref'):
        raise ValueError('use original prints only; reference audio stays out of audition files')
    if not math.isfinite(at) or at < 0 or not 1 <= seconds <= 60:
        raise ValueError('use a non-negative cue and 1–60 seconds')
    count = round(seconds * SR)
    data = subprocess.check_output(['ffmpeg', '-v', 'error', '-nostdin', '-ss', str(at), '-i', str(path),
                                    '-map', '0:a:0', '-t', str(seconds), '-ac', '2', '-ar', str(SR),
                                    '-f', 'f32le', '-'], timeout=90)
    x = np.frombuffer(data, dtype='<f4').reshape(-1, 2).astype(np.float64)
    if len(x) < count or not np.isfinite(x).all():
        raise ValueError(f'{path.name}: incomplete or invalid window at {at:g}s; check both cues')
    x = x[:count]
    ramp = np.sin(np.linspace(0, np.pi / 2, SR // 200))[:, None] ** 2
    x[:len(ramp)] *= ramp
    x[-len(ramp):] *= ramp[::-1]
    return x


def fold_loss(x):
    """Power of (L+R)/2 vs mean channel power. 0 dB for centred material; null if no input."""
    power = np.mean(x ** 2)
    if power < 1e-12:
        return None
    return round(10 * math.log10(max(1e-12, np.mean(x.mean(axis=1) ** 2) / power)), 2)


def views(x):
    mono = x.mean(axis=1, keepdims=True)
    small = signal.sosfilt(signal.butter(2, [250, 6000], 'bandpass', fs=SR, output='sos'), mono, axis=0)
    return {'stereo': x, 'mono': mono, 'small': small}


def match(left, right):
    """Match integrated LUFS, taking both down together for intersample headroom in every view."""
    if left.shape != right.shape or left.ndim != 2 or left.shape[1] != 2:
        raise ValueError('need equal-length stereo excerpts')
    prints = [views(x) for x in (left, right)]
    rows = []
    for v in prints:
        x = v['stereo']
        loud, short = levels.loudness(x, SR)
        if not math.isfinite(loud) or loud <= -70:
            raise ValueError('no measurable programme in this window')
        tp = 20 * math.log10(levels.true_peak(x))
        low = signal.sosfilt(signal.butter(4, 120, 'lowpass', fs=SR, output='sos'), x, axis=0)
        rows.append(dict(lufs=loud, max_3s_lufs=short if len(x) >= 3 * SR else None, dbtp=tp, peak_to_loudness_db=tp - loud,
                         mono_fold_db=fold_loss(x), below_120hz_fold_db=fold_loss(low)))
    target = min(r['lufs'] for r in rows)
    for v, r in zip(prints, rows):
        peak = max(levels.true_peak(a) for a in v.values())
        target = min(target, r['lufs'] - 1.1 - 20 * math.log10(peak))
    for v, r in zip(prints, rows):
        trim = target - r['lufs']
        for name in v:
            v[name] = np.rint(v[name] * (32767 * 10 ** (trim / 20))).astype('<i2')
        r['trim_db'] = trim
        r['matched_lufs'] = levels.loudness(v['stereo'].astype(float) / 32768, SR)[0]
    if min(r['matched_lufs'] for r in rows) <= -70 or abs(rows[0]['matched_lufs'] - rows[1]['matched_lufs']) > 0.1:
        raise ValueError('gating or quantization changed the match by >0.1 LU; choose a louder or longer passage')
    return prints, rows


def make(paths, starts, seconds, out):
    out = Path(out)
    if out.exists():
        raise ValueError('pick a fresh directory so existing pairs and their keys stay together')
    takes = list(zip(paths, starts))
    if secrets.randbelow(2):
        takes.reverse()
    prints, rows = match(*(excerpt(path, at, seconds) for path, at in takes))
    key = {}
    for letter, (path, at), row in zip('AB', takes, rows):
        key[letter] = dict(source=str(Path(path).resolve()), at=at, seconds=seconds,
                           **{k: round(v, 3) if v is not None else None for k, v in row.items()})
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        for name, a in prints[0].items():
            pair = np.concatenate((a, np.zeros((GAP, a.shape[1]), dtype='<i2'), prints[1][name]))
            wavfile.write(Path(tmp) / (name + '.wav'), SR, pair)
        (Path(tmp) / 'key.json').write_text(json.dumps(key, indent=2, allow_nan=False) + '\n')
        Path(tmp).rename(out)
    return key


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('prints', type=Path, nargs=2)
    parser.add_argument('out', type=Path)
    parser.add_argument('--at', type=float, default=0.0, help='start in seconds on both prints')
    parser.add_argument('--b-at', type=float, help='override start on the second input, before shuffling')
    parser.add_argument('--seconds', type=float, default=12.0)
    a = parser.parse_args()
    try:
        key = make(a.prints, [a.at, a.at if a.b_at is None else a.b_at], a.seconds, a.out)
    except (ValueError, OSError, subprocess.SubprocessError) as e:
        parser.error(str(e))
    print(f"{a.out}: A then B, {a.seconds:g}s each, 0.5s gap. Stereo {key['A']['matched_lufs']:.1f} / "
          f"{key['B']['matched_lufs']:.1f} LUFS. Same trims in mono and small. Reveal: key.json")


if __name__ == '__main__':
    main()
