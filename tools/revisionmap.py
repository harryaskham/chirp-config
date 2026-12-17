#!/usr/bin/env python3
"""Where did a revision land? Compare aligned full prints, not just the demo cut.

    python3 tools/revisionmap.py before.flac after.flac
    python3 tools/revisionmap.py ~/.local/state/chirper-zero/c16/archive/t8-v{7,8} --json

Two archive folders use their song.yaml, s0.flac and title FLAC (seed 11, checked
against the archived WAV hashes). Otherwise supply same-seed files. No alignment,
normalisation or resampling: a time shift, phase change or gain ride can create a
large difference without changing the writing. A short edit can transform a song.
This is a map for choosing listening passages, never a quality or novelty score.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np


def read(path, receipt=None):
    info = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries',
        'stream=channels,sample_rate,bits_per_raw_sample', '-of', 'json', str(path)]))['streams'][0]
    sr, channels = int(info['sample_rate']), info['channels']
    if channels not in (1, 2):
        raise ValueError(f'{path}: expected mono or stereo')
    raw = subprocess.check_output(['ffmpeg', '-nostdin', '-v', 'error', '-xerror', '-i', str(path),
                                   '-map', '0:a:0', '-f', 'f32le' if receipt is None else 's16le', '-'])
    if receipt is not None:
        if int(info['bits_per_raw_sample']) != 16 or receipt.read_text().strip() != 'SHA256=' + hashlib.sha256(raw).hexdigest():
            raise ValueError(f'{path}: not the archived 16-bit print for {receipt.name}')
        x = np.frombuffer(raw, '<i2').astype(np.float32) / 32768
    else:
        x = np.frombuffer(raw, '<f4')
    return sr, x.reshape(-1, channels)


def spans(mask):
    """Half-open runs of whole seconds."""
    return np.flatnonzero(np.diff(np.r_[False, mask, False])).reshape(-1, 2).tolist()


def compare(a, b, sr):
    if a.shape[1:] != b.shape[1:]:
        raise ValueError('channel layout changed')
    n = min(len(a), len(b)) // sr
    if not n:
        raise ValueError('no full second in common')
    old, new, delta = [], [], []
    for i in range(0, n * sr, sr):
        x, y = (z[i:i + sr].astype(float) for z in (a, b))
        old.append(np.mean(x * x))
        new.append(np.mean(y * y))
        delta.append(np.mean((y - x)**2))
    old, new, delta = map(np.asarray, (old, new, delta))
    power = np.maximum(old, new)
    if not np.isfinite(power + delta).all():
        raise ValueError('non-finite audio')
    live = power >= 1e-6  # -60 dBFS stereo RMS in either print; exclude silence and very quiet tails
    if not live.any():
        raise ValueError('no active audio')
    same = (delta == 0) & live
    # Raw stereo null relative to the louder print, NOT a model of audibility.
    ratio = delta / np.maximum(power, 1e-20)
    moves = spans(live & (ratio >= .01))
    longest = max(spans(same), key=lambda p: p[1] - p[0], default=None)
    return {'lengths_s': [len(a) / sr, len(b) / sr], 'common_s': n, 'active_s': int(live.sum()),
            'identical_s': int(same.sum()), 'longest_identical': longest, 'changed': spans(delta > 0),
            'below_minus40_s': int((live & (ratio < .0001)).sum()), 'at_least_minus20': moves,
            'at_least_minus20_s': sum(b - a for a, b in moves)}


def prints(before, after, seed=None):
    def load(path):
        if seed is None:
            return read(path)
        title = json.loads((path / 'song.yaml').read_text())['meta']['title']
        if Path(title).name != title:
            raise ValueError('expected a title without path components')
        return read(path / ('s0.flac' if seed == 0 else title + '.flac'), path / f's{seed}.wav.hash')
    sr, a = load(before)
    rate, b = load(after)
    if rate != sr:
        raise ValueError('sample rate changed')
    return compare(a, b, sr)


def scores(a, b):
    """Compare literal top-level score fields. Effects, sub-songs and automation can change what plays."""
    def tracks(song):
        out = {t['name']: t.get('score') for t in song['tracks']}
        if len(out) != len(song['tracks']):
            raise ValueError('ambiguous track names')
        return out
    old, new = tracks(a), tracks(b)
    written = {k for k in old if old[k] is not None}
    return {'old_scores': len(written), 'identical_scores': sum(old[k] == new.get(k) for k in written),
            'added': sorted(new.keys() - old.keys()), 'removed': sorted(old.keys() - new.keys()),
            'same_tempo_map': a.get('tempo') == b.get('tempo')}


def report(a, b):
    if a.is_dir() and b.is_dir():
        return {'writing': scores(*(json.loads((d / 'song.yaml').read_text()) for d in (a, b))),
                'prints': {f'seed {s}': prints(a, b, s) for s in (0, 11)}}
    return {'prints': {'audio': prints(a, b)}}


def cue(pair):
    return '–'.join(f'{t // 60}:{t % 60:02d}' for t in pair) if pair else 'none'


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('before', type=Path)
    p.add_argument('after', type=Path)
    p.add_argument('--json', action='store_true')
    args = p.parse_args()
    result = report(args.before, args.after)
    if args.json:
        print(json.dumps(result))
        return
    if 'writing' in result:
        w = result['writing']
        print(f"Top-level score text unchanged for {w['identical_scores']} of {w['old_scores']} old parts; "
              f"added {w['added']}, removed {w['removed']}; same tempo map: {w['same_tempo_map']}")
    for label, r in result['prints'].items():
        print(f"{label}: {r['lengths_s']} s; comparing {r['common_s']} whole seconds, {r['active_s']} active. "
              f"Identical: {r['identical_s']} active seconds; longest {cue(r['longest_identical'])}.")
        print(f"  Difference below −40 dB vs louder mix: {r['below_minus40_s']} active seconds (including identical).")
        print(f"  Difference ≥ −20 dB ({r['at_least_minus20_s']} s): " + (', '.join(map(cue, r['at_least_minus20'])) or 'none'))
    print('Listen before, through and after the edit. More changed audio does not mean better music.')


if __name__ == '__main__':
    main()
