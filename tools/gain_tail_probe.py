"""Reproduce the Bell Foundry gain residual without a candidate, playlist edit or full print.

Run from the chirp config checkout under eco-run.sh. No output survives the run.
Default: assert the observed 2af04649 signature. Pass a comparison binary to
measure another revision without imposing the old residual as a requirement.
"""

import argparse
import copy
import json
from pathlib import Path
import subprocess
import tempfile
import wave

import numpy as np


def control():
    score = json.loads(subprocess.check_output(['git', 'show', 'a306a4ec0:songs/chirpers17-t4.yaml']))
    score['master'] = {'fx': ['gain gain=-3dB']}
    return score


def render(binary, work, base, seed, hotcut, extend):
    score = copy.deepcopy(base)
    track, = [t for t in score['tracks'] if t['name'] == 'weight']
    if hotcut:
        assert 'hotcut' not in track['auto']
        # Only the gain change on weight, copied from v26 pre3 (c5d792e0999e8528).
        track['auto']['hotcut'] = {'points': [['0b', 0], ['311.96b', 0], ['312b', 1], ['319.82b', 1], ['319.99b', 0]]}
        track['fx'].append({'type': 'gain', 'gain': {'value': '0dB', 'mod': [{'src': 'auto.hotcut', 'amount': -11}]}})
    if extend:
        track['fx'].append('delay time=750ms feedback=0.1 mix=0')
    assert (score != base) == (hotcut or extend)
    doc = work / f'{seed}-{hotcut}-{extend}.yaml'
    doc.write_text(json.dumps(score))
    wav = doc.with_suffix('.wav')
    subprocess.run([binary, 'render', '--threads', '2', '--seed', str(seed), '--solo', 'weight', '-f', doc,
                    '--from', '167s', '--to', '169s', '--preroll', '16', '-o', wav], check=True)
    with wave.open(str(wav)) as w:
        assert w.getparams()[:3] == (2, 2, 48000)
        x = np.frombuffer(w.readframes(96000), '<i2').reshape(-1, 2).astype(np.int32)
        assert len(x) == 96000 and x[48000:].any()
        return x


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, help='alternate binary; report instead of asserting the old signature')
    args = parser.parse_args()
    binary = args.compare or Path(Path('tools/groove-pin').read_text().strip())
    if not args.compare and binary.name != 'chirp-2af04649':
        parser.error('expected the 2af04649 baseline; use --compare for a different binary')
    base = control()
    with tempfile.TemporaryDirectory(prefix='gain-tail-') as tmp:
        for seed in (0, 11):
            old, new, old_ext, new_ext = [render(binary, Path(tmp), base, seed, hot, ext)
                                          for ext in (False, True) for hot in (False, True)]
            delta = np.abs(new - old).max(axis=1)
            frames = np.flatnonzero(delta) - 48000
            print('seed', seed, 'changed frames', len(frames), 'bounds relative to 168s', frames[:1], frames[-1:],
                  'peak', delta.max(), 'extended peak', np.abs(old_ext - new_ext).max(), flush=True)
            assert np.array_equal(old, old_ext), 'zero-mix delay changed the baseline'
            if not args.compare:
                assert delta.max() == 18 and np.array_equal(frames, np.arange(74, 103))
                assert np.array_equal(old_ext, new_ext), 'residual survived the longer FX tail'


if __name__ == '__main__':
    main()
