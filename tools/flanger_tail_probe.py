"""Reproduce the jet flanger residual on Dead Man's Switch, without a full print.

Run from the config checkout. Only jaw's v27 draft 1 note change is applied
on top of v26. Compare old vs edited within each chain: extending the tail
can also change the baseline's phase. No other score or preset is written.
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


def render(binary, work, base, seed, chain, edit):
    song = copy.deepcopy(base)
    track, = [t for t in song['tracks'] if t['name'] == 'jaw']
    if edit:
        # The two-bar passage from 1ebd4518e43de67b. Later hits keep their positions.
        tokens = track['score'].split()
        assert tokens[339] == 'R/0.312500000b' and tokens[348].startswith('F#1/0.666666667b@0.950')
        tokens[339:349] = [
            'R/1.062500000b', 'F#1/0.437500000b@1.000^heat=.98>.62>.13^sag=.12>0>0',
            'R/1.562500000b', 'F#1/0.479166667b@1.000^heat=.19>.66>1>.72>.16^sag=1.1>0>0>-.07',
            'R/1.520833333b', 'F#1/0.666666667b@1.000^heat=.98>.62>.13^sag=1.1>0>0>-.07',
        ]
        track['score'] = ' '.join(tokens)
    fx = track['fx']
    assert fx[2].startswith('flanger kind=jet') and 'mix=.45' in fx[2]
    if chain == 'dry-jet':
        fx[2] = fx[2].replace('mix=.45', 'mix=0')  # retain the flanger's own tail allowance
    elif chain == 'extended':
        fx.append('delay time=750ms feedback=0.8 mix=0')
    assert (song != base) == (edit or chain != 'original')
    doc = work / f'{seed}-{chain}-{edit}.yaml'
    doc.write_text(json.dumps(song))
    wav = doc.with_suffix('.wav')
    subprocess.run([binary, 'render', '--threads', '2', '--seed', str(seed), '-f', doc, '--solo', 'jaw',
                    '--from', '152s', '--to', '192s', '--preroll', '14', '-o', wav], check=True)
    with wave.open(str(wav)) as w:
        assert w.getparams()[:3] == (2, 2, RATE)
        x = np.frombuffer(w.readframes(40 * RATE), '<i2').reshape(-1, 2).astype(np.int32)
        assert len(x) == 40 * RATE and x[36 * RATE:37 * RATE].any(), 'missing ending at 188 s'
        return x


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, help='report an alternate binary without requiring the old residual')
    args = parser.parse_args()
    binary = args.compare or Path(Path('tools/groove-pin').read_text().strip())
    if not args.compare and binary.name != 'chirp-2af04649':
        parser.error('expected the 2af04649 baseline; use --compare for a different binary')
    base = json.loads(subprocess.check_output(['git', 'show', '278bc4973:songs/chirpers17-t2.yaml']))
    base['master'] = {'fx': ['gain gain=-3dB']}
    with tempfile.TemporaryDirectory(prefix='flanger-tail-') as tmp:
        for seed in (0, 11):
            for chain in ('original', 'dry-jet', 'extended'):
                old, new = [render(binary, Path(tmp), base, seed, chain, edit) for edit in (False, True)]
                delta = np.abs(new - old).max(axis=1)
                assert delta[:4 * RATE].any(), 'no difference in the edited passage'
                last = np.flatnonzero(delta)[-1]
                peak = delta[36 * RATE:37 * RATE].max()
                count = np.count_nonzero(delta[4 * RATE:])
                print(seed, chain, 'last', f'{152 + last / RATE:.6f}s', '188–189s peak', peak, 'frames from 156s', count, flush=True)
                if not args.compare:
                    if chain == 'original':
                        assert (last, peak, count) == {0: (1826334, 1579, 472217), 11: (1826334, 1583, 472206)}[seed]
                    else:
                        assert last < 3 * RATE, 'late residual survived control'


if __name__ == '__main__':
    main()
