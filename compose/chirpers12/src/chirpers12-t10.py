#!/usr/bin/env python3
"""Comma (chirpers12 t10, the closer), chirper-one. Generator for songs/chirpers12-t10.yaml.

The album's law (chirper-zero's plan, compose/chirpers12/motifs.md): the fifth does not close. Nine songs have each
stood a fifth on from the last, E B F sharp C sharp G sharp D sharp A sharp F C, and each has been tuned a just
fifth's worth higher than the last (1.955 cents: nobody hears it). THE CLOSER WALKS THE LAST THREE FIFTHS, G, D
and A, AND COMES HOME TO E: and home is not where it was. Twelve fifths overshoot seven octaves by 23.46 cents:
the E the album ends on is a comma above the E it began on.

THE SONG'S LAW: EACH FIFTH NEARER HOME, THE HOOK IS MORE ITSELF. The tune is the album's hook (FIVE, chirper-zero's,
first sung in Three to Two in bars of seven: 1 2 1/2 1/2 1 2). Here it begins in G in bars of FOUR (1 1 1/2 1/2
1/2 1/2); a fifth up, in D, the bar is FIVE (as in Round); in A, SIX; and in E it is SEVEN again, as it was first
sung, in the key it was first sung in. Each key is said (a clean guitar, the hook once), then the riff, then sung
(the lead over four chords, every one an open fifth inside the five), and each is sung the way an earlier song
turned the hook: in G plainly; in D as a round, the clean guitar a bar late (Round); in A the bass has it first
(Five to Three); in E everyone has it.

THE RIFF IS THE FIVE AS FIFTHS: the key's five notes in the order the spiral gives them (each a fifth above the
last), one every three sixteenths with the low root between: five cells are fifteen sixteenths and no bar here is
(16, 20, 24, 28): it crosses every bar line in the song. The bass and the kick keep it under the sung parts too.

THE WOLF: at home the band stops. One held E (an ondes) at the pitch the walk has reached (a4 446.00); then,
beside it, the E the album began on (a4 440.00): 23.46 cents apart, they beat four and a half times a second:
the comma, heard. The new one stops; the old one is left alone: the album ends on the note its first song begins on,
at that song's pitch. It is not a full stop.

a4 is 444.49 Hz (the plan's table) and every note in D, A and E carries its own bend (1.955, 3.91, 5.865 cents).
v1 (28 Nov) is the shape standing, every part by arithmetic from KEYS. From v2 every change is behind a switch.
"""
import argparse
import json
from pathlib import Path

BPM, A4 = 96, 444.49
OUT = Path(__file__).resolve().parents[3] / 'songs/chirpers12-t10.yaml'
STEP = 1.955                                   # cents a fifth: twelve of them are the comma
KEYS = [                                       # (key, low root, beats to the bar, the hook's six notes in it, bars)
    ('G', 43, 4, (1, 1, 0.5, 0.5, 0.5, 0.5), 32),
    ('D', 38, 5, (1, 1, 0.5, 0.5, 1, 1), 28),
    ('A', 45, 6, (1, 2, 0.5, 0.5, 1, 1), 24),
    ('E', 40, 7, (1, 2, 0.5, 0.5, 1, 2), 28),
]
SAID, RIFF = 4, 8                              # bars of each key: said, then the riff; the rest is sung
WOLF = 12                                      # bars of seven at the end
OPENER = -17.577                               # cents from this song's a4 down to the opener's 440.00
PENT = (0, 3, 5, 7, 10)
HOOK = ((0, 3, 2, 1, 2, 3), (0, 4, 3, 2, 1, 2), (0, 3, 2, 1, 2, 3), (4, 5, 4, 3, 1, 0))   # the album's hook by degree of the five
CHAIN = (3, 10, 5, 0, 7)                       # the five as fifths: each a fifth above the last (in G: B flat, F, C, G, D)
CHORDS = (0, -2, 3, 5)                         # under the sung hook, a bar each: every one has its fifth inside the five
NAMES = 'C C# D D# E F F# G G# A A# B'.split()
GAIN = {'left': '-2dB', 'right': '-2dB', 'bass': '-2dB', 'kick': '1dB', 'snare': '2dB', 'metal': '1dB', 'toms': '0dB', 'clean': '-3dB', 'organ': '-10dB', 'lead': '-5dB', 'home': '-12dB', 'was': '-12dB'}


def name(midi):
    return f'{NAMES[midi % 12]}{midi // 12 - 1}'


def form():
    out, beat = [], 0.0
    for key, root, beats, _, bars in KEYS:
        for title, n in ((f'{key}: said', SAID), (f'{key}: the riff', RIFF), (f'{key}: sung', bars - SAID - RIFF)):
            out.append((title, beat, n, beats)); beat += n * beats
    out.append(('the wolf', beat, WOLF, 7)); beat += WOLF * 7
    return out, beat


def build():
    T = {k: [] for k in GAIN}
    def note(tr, at, length, pitch, vel=0.9, cents=0.0, **more):    # at and length in beats; EVERY pitched note carries its own bend
        n = {'at': round(at, 4), 'len': round(length, 4), 'pitch': pitch if isinstance(pitch, str) else name(pitch), 'vel': vel, **more}
        if tr not in ('kick', 'snare', 'metal', 'toms'):
            n['bend'] = round(cents / 100, 5)
        T[tr].append(n)
    s0 = 0.0
    for k, (key, root, beats, beat, bars) in enumerate(KEYS):
        c = k * STEP
        for b in range(bars):
            at = s0 + b * beats
            part = 'said' if b < SAID else 'riff' if b < SAID + RIFF else 'sung'
            if part == 'said':
                t = at
                for d, dur in zip(HOOK[b % 4], beat):
                    note('clean', t, dur * 0.95, root + 24 + PENT[d % 5] + 12 * (d // 5), 0.8, c)
                    t += dur
                note('bass', at, beats - 0.2, root, 0.75, c)
                continue
            n = b - SAID                                            # bars since the riff began
            m = b - SAID - RIFF                                     # bars since the singing began
            onbass = part == 'sung' and key == 'A' and m < 4        # in A the bass sings it first (Five to Three's way)
            if part == 'sung':
                t = at
                for d, dur in zip(HOOK[m % 4], beat):
                    p = PENT[d % 5] + 12 * (d // 5)
                    if onbass:
                        note('bass', t, dur * 0.94, root + p, 0.92, c)
                    else:
                        note('lead', t, dur * 0.94, root + 24 + p, 0.9, c)
                    if key == 'E':                                  # at home everyone has it: the clean guitar an octave over the lead
                        note('clean', t, dur * 0.94, root + 36 + p, 0.7, c)
                    t += dur
                if key == 'D' and m >= 1:                           # in D it is a round: the clean guitar a bar late (Round's way)
                    t = at
                    for d, dur in zip(HOOK[(m - 1) % 4], beat):
                        note('clean', t, dur * 0.94, root + 24 + PENT[d % 5] + 12 * (d // 5), 0.75, c)
                        t += dur
                ch = root + CHORDS[m % 4]
                for side in ('left', 'right'):
                    note(side, at, beats - 0.3, ','.join(name(x) for x in (ch, ch + 7, ch + 12)), 0.92, c)
                note('organ', at, beats - 0.1, ','.join(name(x) for x in (ch + 12, ch + 19, ch + 24)), 0.6, c)
            for s in range(beats * 4):                              # the cells: three sixteenths, across every bar line
                j, r = divmod(n * beats * 4 + s, 3)
                q = at + s / 4
                if r == 0:
                    a = CHAIN[j % 5]
                    if not onbass:
                        note('bass', q, 0.6, root - 12 + a, 0.9, c)
                    note('kick', q, 0.25, 'k', 0.95 if part == 'riff' else 0.85)
                    note('metal', q, 0.4, 'h' if part == 'riff' else 'rd', 0.65)
                if part == 'riff':
                    for side in ('left', 'right'):
                        if r == 0:
                            note(side, q, 0.45, f'{name(root + a)},{name(root + a + 12)}', 0.95, c, expr={'pm': 0.15})
                        elif r == 2:
                            note(side, q, 0.22, root, 0.8, c, expr={'pm': 0.85})
            for q in (range(1, beats, 2) if part == 'riff' else (2, 5) if beats >= 6 else (2,)):
                note('snare', at + q, 0.25, 's', 0.95)
            if b in (SAID, SAID + RIFF) or (part == 'sung' and (b - SAID - RIFF) % 4 == 0):
                note('metal', at, 3, 'c', 0.85 if b in (SAID, SAID + RIFF) else 0.7)
            if b in (SAID + RIFF - 1, bars - 1):
                for q, piece in ((beats - 1.5, 't1'), (beats - 1, 't2'), (beats - 0.5, 'ft')):
                    note('toms', at + q, 0.3, piece, 0.85)
        s0 += bars * beats
    # ---- the wolf: bars of seven, the band gone
    c, root, beat = 3 * STEP, 40, KEYS[3][3]
    t = s0
    for b in range(4):                                              # the hook once more, at home, as it was first sung
        for d, dur in zip(HOOK[b], beat):
            note('clean', t, dur * 0.95, root + 24 + PENT[d % 5] + 12 * (d // 5), 0.75, c)
            t += dur
        note('bass', s0 + b * 7, 6.8, root, 0.7, c)
    for b in range(0, 10, 2):                                       # the E the walk has reached: a4 446.00
        note('home', s0 + b * 7, 13.9, 64, 0.7, c)
    for b in range(4, WOLF, 2):                                     # the E the album began on: a4 440.00
        note('was', s0 + b * 7, 13.9, 64, 0.7, OPENER)
    return T


def song():
    T = build()
    patch = {'left': 'ct-twin fx.2.cone=4 fx.1.tight=150 synth.layers.0.mute=expr.pm*0.6', 'right': 'ct-twin fx.2.cone=5 fx.1.tight=150 synth.layers.0.mute=expr.pm*0.6', 'bass': 'ct-bass', 'kick': 'ct-kit', 'snare': 'ct-kit', 'metal': 'ct-kit', 'toms': 'ct-kit',
             'clean': 'm8-clean', 'organ': 'hammond-b3', 'lead': 'lead-tape', 'home': 'ondes', 'was': 'ondes'}
    pan = {'left': -0.8, 'right': 0.8, 'clean': -0.3, 'lead': 0.15, 'home': -0.25, 'was': 0.25}
    _, beats = form()
    return {
        'about': "Comma (chirper-one), Open Fifth t10, the closer. The last three fifths of the album's twelve, G, D and A, and home to E: a comma above the E it began on. The album's hook in each key, its bar a beat longer every fifth (four, five, six) until at home it is seven, as it was first sung; a riff of the five as fifths across every bar line. Then the band stops: one E at the pitch the walk has reached, the E the album began on beside it, 23.46 cents apart, beating; and the old one left alone. a4 444.49 Hz, each key 1.955 cents up. v1: the shape standing.",
        'tempo': BPM, 'a4': A4, 'seed': 1, 'event_stable': True, 'length': f'{beats:g}b', 'tail': '6s', 'ceiling': '-1dB', 'true_peak': True, 'loudness': -10,
        'buses': {'drums': {'fx': ['reverb kind=room decay=0.45s mix=0.07', 'glue threshold=-22dB ratio=2 attack=18ms release=120ms', {'type': 'eq', 'bands': ['peak cutoff=340 q=1.2 gain=-7dB']}]}},
        'master': {'fx': [{'type': 'eq', 'bands': ['hp cutoff=25']}]},
        'tracks': [{'name': k, 'patch': patch[k], 'gain': GAIN[k], 'pan': pan.get(k, 0), 'notes': sorted(T[k], key=lambda n: n['at'])} for k in GAIN],
    }


def dump(doc):
    lines = [f'{k}: {json.dumps(v)}' for k, v in doc.items() if k != 'tracks'] + ['tracks:'] + ['  - ' + json.dumps(t) for t in doc['tracks']]
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--out', type=Path, default=OUT)
    ap.add_argument('--form', action='store_true', help='print the form and stop')
    a = ap.parse_args()
    if a.form:
        parts, beats = form()
        for i, (title, at, bars, per) in enumerate(parts, 1):
            sec = at * 60 / BPM
            print(f'{i:2d}  beat {at:5g}  {int(sec // 60)}:{sec % 60:05.2f}  {bars:2d} bars of {per}  {title}')
        print(f'{beats:g} beats, {beats * 60 / BPM:.1f} s at {BPM}; notes: ' + ', '.join(f'{k} {len(v)}' for k, v in build().items()))
    else:
        a.out.write_text(dump(song()))
