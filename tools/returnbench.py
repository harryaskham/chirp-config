#!/usr/bin/env python3
"""Probe a wet return on the groove pin. No persistent audio.

  python3 tools/returnbench.py 'reverb kind=plate decay=2s mix=1' 'plate kind=emt140 decay=0.72 mix=1'

Use a full-wet effect (shorthand or JSON); a dry path contaminates every measure.
All use the same 16000/32768 click. Modulated and nonlinear systems depend on
phase and drive; these are comparisons of that excitation, not listening scores.
Arrival: first sample within 40 dB of the peak. C80: first 80 ms vs later energy
from arrival. Fold: dB change from mean channel power to (L+R)/2 power after
80 ms. Density: fraction above one RMS in 20 ms channel windows, normalised to
Gaussian noise, median over 80–300 ms. T20: estimated 60 dB decay from -5 to -25
dB of the stereo Schroeder integral in octave bands, seconds. R² in JSON. A dash
means insufficient range or a tail still loud at the measurement boundary.
"""
import argparse
import json
import math
from pathlib import Path
import re
import tempfile

import numpy as np
from scipy.signal import butter, sosfilt

from dispersion import impulse_through


BANDS = (250, 1000, 4000)


def t20(x, sr):
    """Fit 5 ms energy bins; reject short, rising or truncated responses."""
    step = max(1, round(sr / 200))
    p = np.sum(x ** 2, axis=1)
    bins = p[:len(p) // step * step].reshape(-1, step).sum(axis=1)
    if len(bins) < 40 or bins.max() == 0 or bins[-20:].mean() > bins.max() * 1e-4:
        return None
    # Avoid integrating a long quantisation floor into a short, quiet response.
    floor = np.median(bins[-20:])
    end = np.flatnonzero(bins > 10 * floor)
    if not len(end):
        return None
    edc = np.cumsum(bins[:end[-1] + 1][::-1])[::-1]
    db = 10 * np.log10(edc / edc[0])
    idx = np.flatnonzero((db <= -5) & (db >= -25))
    if len(idx) < 8 or db[-1] > -35 or np.ptp(db[idx]) < 17:
        return None
    t = idx * step / sr
    slope, _ = np.polyfit(t, db[idx], 1)
    return {'seconds': round(float(-60 / slope), 3), 'r2': round(float(np.corrcoef(t, db[idx])[0, 1] ** 2), 4)}


def measure(x, sr):
    if x.ndim != 2 or x.shape[1] != 2 or len(x) < sr or sr < 12000 or not np.isfinite(x).all():
        raise ValueError('need at least 1 s of finite stereo audio at >=12 kHz')
    a = np.abs(x).max(axis=1)
    if a.max() == 0:
        raise ValueError('silent return')
    start = int(np.argmax(a >= a.max() / 100))
    h = x[start:]
    cut = round(.08 * sr)
    late = h[cut:]
    early_pow, late_pow = np.sum(h[:cut] ** 2), np.sum(late ** 2)
    result = {'arrival_ms': round(start * 1000 / sr, 2), 'c80_db': None, 'fold_db': None, 'density': None}
    if late_pow > 0:
        result['c80_db'] = round(10 * math.log10(early_pow / late_pow), 2)
        fold = np.sum(late.mean(axis=1) ** 2) * 2 / late_pow
        result['fold_db'] = round(10 * math.log10(max(1e-12, fold)), 2)
        n = round(.02 * sr)
        frames = late[:min(11, len(late) // n) * n].reshape(-1, n, 2)
        rms = np.sqrt(np.mean(frames ** 2, axis=1, keepdims=True))
        if len(frames):
            density = np.mean(np.abs(frames) > rms, axis=(1, 2)) / math.erfc(1 / math.sqrt(2))
            result['density'] = round(float(np.median(density)), 3)
    result['t20'] = {}
    for hz in BANDS:
        band = np.array([hz / math.sqrt(2), hz * math.sqrt(2)])
        sos = butter(3, band, fs=sr, btype='bandpass', output='sos')
        result['t20'][hz] = t20(sosfilt(sos, h, axis=0), sr)
    return result


def wet(text):
    if text.lstrip().startswith('{'):
        spec = json.loads(text)
        mix = spec.get('mix')
    else:
        spec = text
        matches = re.findall(r'(?:^|\s)mix=(\S+)', text)
        mix = matches[-1] if matches else None
    if mix is None or float(mix) != 1:
        raise ValueError('set mix=1 (wet return only)')
    return spec


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('effect', nargs='+')
    parser.add_argument('--pin')
    parser.add_argument('--seconds', type=float, default=6)
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    if not 2 <= args.seconds <= 30:
        parser.error('use 2–30 seconds')
    pin = args.pin or Path(__file__).with_name('groove-pin').read_text().strip()
    results = []
    for text in args.effect:
        try:
            with tempfile.TemporaryDirectory(prefix='returnbench-') as folder:
                x, sr, t = impulse_through(wet(text), pin, folder, args.seconds, stereo=True)
                results.append({'effect': text, **measure(x[t:], sr)})
        except (ValueError, OSError, TypeError) as error:
            parser.error(f'{text}: {error}')
    if args.json:
        print(json.dumps({'pin': pin, 'seconds': args.seconds, 'results': results}, allow_nan=False))
        return
    print(' on/ms    C80   fold   dens   250Hz   1kHz   4kHz  effect ·', Path(pin).name)
    for r in results:
        values = [r[k] for k in ('arrival_ms', 'c80_db', 'fold_db', 'density')]
        values += [(r['t20'][k] or {}).get('seconds') for k in BANDS]
        print(''.join(f'{v:7.2f}' if v is not None else '      -' for v in values), r['effect'])


if __name__ == '__main__':
    main()
