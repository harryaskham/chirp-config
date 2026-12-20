"""Reproduce the late phasebank difference on Nothing Turns without a full print.

Run from the chirp config checkout under eco-run.sh. The pin check asserts the
observed signature; --compare reports the measurements on another binary.
Each old/new pair uses the SAME processing chain. Extending the processing
window can also change the old take's phase, so never compare across chains.
"""

import argparse
import copy
import json
from pathlib import Path
import subprocess
import tempfile
import wave

import numpy as np


RATE = 48000
LATE = 4 * RATE  # 205 s, relative to the 201 s slice


def render(binary, work, base, seed, chain, edit):
    score = copy.deepcopy(base)
    track, = [t for t in score['tracks'] if t['name'] == 'intake']
    if edit:
        # Only the intake change from v26 draft 1 (efb1429298104814), same next onset.
        tokens = track['score'].split()
        suffix = '^air=0>0.16>0.49>1^pull=-7>-4.2>-1>0'
        assert tokens[193:195] == ['Eb3/0.458333333b@0.910' + suffix, 'R/3.541666667b']
        tokens[193:195] = ['Eb3/0.375000000b@0.890' + suffix, 'R/3.625000000b']
        track['score'] = ' '.join(tokens)
    assert track['fx'][0]['type'] == 'phasebank'
    if chain == 'bypass':
        del track['fx'][0]
    elif chain == 'extended':
        track['fx'].append('delay time=750ms feedback=0.8 mix=0')
    assert (score != base) == (edit or chain != 'original')
    doc = work / f'{seed}-{chain}-{edit}.yaml'
    doc.write_text(json.dumps(score))
    wav = doc.with_suffix('.wav')
    subprocess.run([binary, 'render', '--threads', '2', '--seed', str(seed), '--solo', 'intake', '-f', doc,
                    '--from', '201s', '--to', '225s', '--preroll', '12', '-o', wav], check=True)
    with wave.open(str(wav)) as w:
        assert w.getparams()[:3] == (2, 2, RATE)
        x = np.frombuffer(w.readframes(24 * RATE), '<i2').reshape(-1, 2).astype(np.int32)
        assert len(x) == 24 * RATE and x[9 * RATE:10 * RATE].any(), 'missing return at 210 s'
        return x


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, help='report an alternate binary without requiring the old residual')
    args = parser.parse_args()
    binary = args.compare or Path(Path('tools/groove-pin').read_text().strip())
    if not args.compare and binary.name != 'chirp-2af04649':
        parser.error('expected the 2af04649 baseline; use --compare for a different binary')
    base = json.loads(subprocess.check_output(['git', 'show', '9c9b01999:songs/chirpers17-t8.yaml']))
    base['master'] = {'fx': ['gain gain=-3dB']}
    with tempfile.TemporaryDirectory(prefix='phasebank-tail-') as tmp:
        for seed in (0, 11):
            for chain in ('original', 'bypass', 'extended'):
                old, new = [render(binary, Path(tmp), base, seed, chain, edit) for edit in (False, True)]
                delta = np.abs(new - old).max(axis=1)
                assert delta[RATE:2 * RATE].any(), 'edit produced no change at 202 s'
                last = np.flatnonzero(delta)[-1]
                peak = delta[LATE:].max()
                count = np.count_nonzero(delta[LATE:])
                print(seed, chain, 'last difference', f'{201 + last / RATE:.6f}s', '205–225s peak', peak, 'frames', count, flush=True)
                if not args.compare:
                    if chain == 'original':
                        assert (last, peak, count) == {0: (1064486, 338, 169206), 11: (1064533, 340, 169232)}[seed]
                    else:
                        assert last < 2 * RATE, 'late residual survived control'


if __name__ == '__main__':
    main()
