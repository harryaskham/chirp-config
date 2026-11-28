#!/usr/bin/env python3
"""Round (chirpers12 t6), chirper-one. Generator for songs/chirpers12-t6.yaml.

The album's law (chirper-zero's plan, compose/chirpers12/motifs.md): the fifth does not close. This song is the
spiral's FIFTH turn: five fifths folded into an octave are the pentatonic, the album's notes for its hooks. On D
sharp they are the five black keys: D sharp, F sharp, G sharp, A sharp, C sharp.

THE SONG'S LAW: FIVE CANNOT DISAGREE. Between any two of the five there is a tone, a minor third, a fourth or a
fifth, and nothing else: no semitone and no tritone. So a tune on the five can be sung against itself AT ANY
DISTANCE AND ANY SPEED: a round. The tune here is the album's hook (FIVE, written by chirper-zero in Three to Two),
a semitone down and in bars of five beats instead of seven. The song sings it alone; then against itself a bar
late; as its own riff; against itself two beats late, across the bar line; and at THREE TO TWO, one voice half as
slow again as the other (a fifth is 3 to 2: together again after twelve bars). Under it the bass says the same
tune one note to a bar: the tune is its own bass line.

Then the spiral turns once more. A SIXTH fifth (B) brings the first semitone, and the round grinds on it (first
over bass and kit, then with the riff under it); a SEVENTH (F) brings the tritone: the band stops, two guitars hold
B and F alone, and the riff is made of it: B and F against D sharp and A sharp, the wolf and the open fifth. Then
five again: the round alone, as it was at the start, and then everything playing, and nothing disagrees.

D sharp is the root (a fifth on from the fifth song's G sharp) and the reference pitch is 442.49 Hz (the plan's
table). v1 (28 Nov) is the shape standing, every part by arithmetic from FORM and HOOK. From v2 every change is
behind a switch.
"""
import argparse
import json
from pathlib import Path

BPM, A4, BEATS = 126, 442.49, 5                # a bar is five beats
OUT = Path(__file__).resolve().parents[3] / 'songs/chirpers12-t6.yaml'
ROOT = 39                                      # D sharp 2
PENT = (0, 3, 5, 7, 10)                        # D# F# G# A# C#: five fifths (F# C# G# D# A#) folded
HOOK = ((0, 3, 2, 1, 2, 3), (0, 4, 3, 2, 1, 2), (0, 3, 2, 1, 2, 3), (4, 5, 4, 3, 1, 0))   # the album's hook by degree of the five (5 is the root's octave)
BEAT = (1, 1, 0.5, 0.5, 1, 1)                  # its six notes in a bar of five (in Three to Two: 1 2 1/2 1/2 1 2, a bar of seven)
SIXTH, SEVENTH = 8, 2                          # B (the sixth fifth, under F sharp) and F (the seventh, over A sharp), in semitones over D sharp
CYCLE = 12                                     # bars in which three turns of the tune at one speed and two at the other come together again
HALF, STOP, ALONE = 8, 2, 4                    # six: bars before the riff comes under the round; seven: bars of the tritone alone; five again: bars of the round alone
FORM = [                                       # (name, bars, kind)
    ('one voice',            8, 'one'),
    ('a round at the bar',  16, 'bar'),
    ('the tune as a riff',  16, 'riff'),
    ('a round at two beats', 24, 'two'),
    ('three to two',        24, 'tempo'),
    ('six',                 16, 'six'),
    ('seven',               24, 'seven'),
    ('five again',          24, 'five'),
    ('one voice, twice',     8, 'end'),
]
BARS = sum(f[1] for f in FORM)
NAMES = 'C C# D D# E F F# G G# A A# B'.split()
GAIN = {'left': '-2dB', 'right': '-2dB', 'bass': '-1dB', 'kick': '1dB', 'snare': '2dB', 'metal': '1dB', 'toms': '0dB', 'clean': '-2dB', 'clean2': '-2dB', 'flute': '-15dB', 'lead': '-5dB', 'lead2': '-5dB'}


def name(midi):
    return f'{NAMES[midi % 12]}{midi // 12 - 1}'


def pit(d, six=False):
    """A degree of the five as semitones over D sharp; with `six`, the C sharp is lowered to B (the sixth fifth)."""
    return (SIXTH if six and d % 5 == 4 else PENT[d % 5]) + 12 * (d // 5)


def build():
    T = {k: [] for k in GAIN}
    def note(tr, at, length, pitch, vel=0.9, **more):               # at and length in beats
        T[tr].append({'at': round(at, 4), 'len': round(length, 4), 'pitch': pitch if isinstance(pitch, str) else name(pitch), 'vel': vel, **more})
    def voice(tr, start, end, base, speed=1.0, vel=0.85, six=False, hold=False):
        """The hook from beat `start`, round and round, until beat `end`; `speed` stretches every note."""
        at, k = start, 0
        while at < end - 1e-9:
            for d, dur in zip(HOOK[k % 4], BEAT):
                if at < end - 1e-9:
                    note(tr, at, min(dur * speed, end - at) * 0.94, base + pit(d, six), vel)
                at += dur * speed
            k += 1
        if hold:
            T[tr][-1]['len'] = 4.0
    def slow(b):
        """The tune one note to a bar: the root under bar b of a section."""
        return pit(HOOK[(b % 24) // 6][(b % 24) % 6]) % 12
    def chord(r):
        """A root and its fifth and octave; on A sharp the fifth would be the seventh fifth (F), so the fourth instead."""
        return (ROOT + r, ROOT + r + (5 if r == 7 else 7), ROOT + r + 12)
    bar0 = 0
    for title, bars, kind in FORM:
        s0, s1 = bar0 * BEATS, (bar0 + bars) * BEATS
        six = kind in ('six', 'seven')
        # ---- the voices
        if kind == 'one':
            voice('clean', s0, s1, 63)
        if kind == 'bar':
            voice('clean', s0, s1, 63)
            voice('clean2', s0 + BEATS, s1, 63)
        if kind == 'two':
            voice('lead', s0, s1, 63)
            voice('lead2', s0 + 2, s1, 63)
        if kind == 'tempo':
            voice('clean', s0, s1, 51, vel=0.8)
            voice('flute', s0, s1, 63, speed=1.5, vel=0.8)          # three notes of this to two of that... two of this to three of that
        if kind == 'six':
            voice('lead', s0, s1, 63, six=True)
            voice('lead2', s0 + BEATS, s1, 63, six=True)
        if kind == 'seven':                                         # one voice keeps its C sharp, the other has the B: all seven notes
            voice('lead', s0 + STOP * BEATS, s1, 63)
            voice('lead2', s0 + STOP * BEATS + 2, s1, 63, six=True)
        if kind == 'five':                                          # first the round alone, as it was at the start; then everything
            voice('clean', s0, s0 + ALONE * BEATS, 63)
            voice('clean2', s0 + BEATS, s0 + ALONE * BEATS, 63)
            voice('lead', s0 + ALONE * BEATS, s1, 63)
            voice('lead2', s0 + (ALONE + 1) * BEATS, s1, 63)
        if kind == 'end':
            voice('clean', s0, s1, 63, hold=True)
            voice('clean2', s0 + 4 * BEATS, s1, 63, hold=True)       # the second voice comes in at no distance at all
        for b in range(bars):
            at, r, last = s0 + b * BEATS, slow(b), b == bars - 1
            if kind == 'seven' and b < STOP:                        # the band stops: the tritone alone, B and F
                for side in ('left', 'right'):
                    note(side, at, 4.8, ','.join(name(x) for x in (ROOT + SIXTH - 12, ROOT + SEVENTH)), 0.9)
                continue
            if kind == 'five' and b < ALONE:
                continue
            # ---- the guitars and the bass
            if kind in ('riff', 'five') or (kind == 'six' and b >= HALF):   # the tune as a riff, in open fifths: its notes, and the low root between them
                t = at
                for d, dur in zip(HOOK[b % 4], BEAT):
                    p = ROOT + pit(d, six)
                    for side in ('left', 'right'):
                        note(side, t, 0.45 if dur >= 1 else 0.24, f'{name(p)},{name(p + (5 if (p - ROOT) % 12 == 7 else 7))}', 0.95, expr={'pm': 0.15})
                        for k in range(2 if dur >= 1 else 1, int(dur * 4)):
                            note(side, t + k / 4, 0.22, ROOT, 0.8, expr={'pm': 0.85})
                    t += dur
            if kind in ('riff', 'six', 'five'):
                note('bass', at, 2.3, ROOT + r - 12, 0.92)       # the tune one note to a bar, low on the bar's first stroke only
                note('bass', at + 3, 1.6, ROOT + r, 0.82)
            if kind == 'two':
                for side in ('left', 'right'):
                    note(side, at, 4.7, ','.join(name(x) for x in chord(r)), 0.92)
                note('bass', at, 2.3, ROOT + r - (12 if b % 4 == 0 else 0), 0.9)
                note('bass', at + 3, 1.6, ROOT + r, 0.8)
            if kind == 'seven':                                     # the wolf and the open fifth: B and F, then D sharp and A sharp
                for side in ('left', 'right'):
                    for k in range(20):
                        low, dyad = (ROOT + SIXTH - 12, (ROOT + SIXTH - 12, ROOT + SEVENTH)) if k < 10 else (ROOT, (ROOT, ROOT + 7))
                        if k in (0, 6, 10, 16):
                            note(side, at + k / 4, 0.45, ','.join(name(x) for x in dyad), 0.95, expr={'pm': 0.1})
                        elif k not in (1, 7, 11, 17):
                            note(side, at + k / 4, 0.22, low, 0.8, expr={'pm': 0.85})
                note('bass', at, 2.3, ROOT + SIXTH - 24, 0.92)
                note('bass', at + 2.5, 2.3, ROOT - 12, 0.92)
            if kind == 'bar' and b >= 8:
                note('bass', at, 4.6, ROOT + r, 0.78)
            if kind == 'tempo':                                     # the first time round the two voices are alone; the second, a low D sharp and a hat under them
                if b % 2 == 0 and b >= CYCLE:
                    note('bass', at, 9.5, ROOT, 0.5)
            # ---- the kit
            if kind in ('riff', 'two', 'six', 'seven', 'five') and (b - (STOP if kind == 'seven' else 0)) % 4 == 0:
                note('metal', at, 3, 'c', 0.85 if b in (0, STOP, ALONE, HALF) else 0.7)
            if kind == 'bar' and b >= 8:
                note('kick', at, 0.25, 'k', 0.85)
                note('snare', at + 3, 0.25, 'ss', 0.7)
                for k in range(BEATS):
                    note('metal', at + k, 0.25, 'h', 0.5 if k in (0, 3) else 0.35)
            if kind in ('riff', 'six', 'five'):
                for t in (0, 1.5, 3):
                    note('kick', at + t, 0.25, 'k', 0.95)
                for t in (2, 4):
                    note('snare', at + t, 0.25, 's', 0.95)
                for k in range(10):
                    note('metal', at + k / 2, 0.4, 'h' if kind != 'five' else 'rd', 0.65 if k % 2 == 0 else 0.45)
            if kind == 'two':
                for t in (0, 2.5):
                    note('kick', at + t, 0.25, 'k', 0.95)
                note('snare', at + 3, 0.25, 's', 0.97)
                for k in range(BEATS):
                    note('metal', at + k, 0.8, 'rd', 0.7)
            if kind == 'seven':
                for t in (0, 0.5, 1.5, 2.5, 3, 4):
                    note('kick', at + t, 0.25, 'k', 0.95)
                for t in (2, 4.5):
                    note('snare', at + t, 0.25, 's', 0.97)
                for t in (0, 2.5):
                    note('metal', at + t, 1.5, 'x', 0.7)
                for k in range(BEATS):
                    note('metal', at + k, 0.4, 'h', 0.6)
            if kind == 'tempo' and b >= CYCLE:
                for k in range(BEATS):
                    note('metal', at + k, 0.25, 'h', 0.35)
            if last and kind in ('bar', 'riff', 'two', 'six', 'seven'):
                for t, piece in ((3.5, 't1'), (4, 't2'), (4.5, 'ft')):
                    note('toms', at + t, 0.3, piece, 0.85)
        bar0 += bars
    return T


def song():
    T = build()
    patch = {'left': 'ct-twin fx.2.cone=4 fx.1.tight=150 synth.layers.0.mute=expr.pm*0.6', 'right': 'ct-twin fx.2.cone=5 fx.1.tight=150 synth.layers.0.mute=expr.pm*0.6', 'bass': 'ct-bass', 'kick': 'ct-kit', 'snare': 'ct-kit', 'metal': 'ct-kit', 'toms': 'ct-kit',
             'clean': 'm8-clean', 'clean2': 'm8-clean', 'flute': 'mellotron-flute', 'lead': 'lead-tape', 'lead2': 'lead-tape'}
    pan = {'left': -0.8, 'right': 0.8, 'clean': -0.45, 'clean2': 0.45, 'flute': 0.3, 'lead': -0.35, 'lead2': 0.35}
    return {
        'about': "Round (chirper-one), Open Fifth t6. Five fifths folded are the pentatonic: on D sharp, the five black keys. Five cannot disagree (no semitone, no tritone between any two), so a tune on them can be sung against itself at any distance and any speed: the album's hook, in bars of five, alone; a bar late; as its own riff; two beats late; at three to two; and one note to a bar as its own bass. A sixth fifth brings the semitone, a seventh the tritone; then five again. a4 442.49 Hz. v1: the shape standing.",
        'tempo': BPM, 'a4': A4, 'seed': 1, 'event_stable': True, 'length': f'{BARS * BEATS}b', 'tail': '5s', 'ceiling': '-1dB', 'true_peak': True, 'loudness': -10,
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
        length, first = BEATS * 60 / BPM, 0
        for n, (title, bars, kind) in enumerate(FORM, 1):
            print(f'{n:2d}  bars {first + 1:3d}-{first + bars:3d}  {int(first * length // 60)}:{first * length % 60:05.2f}  {title}')
            first += bars
        print(f'{BARS} bars of five beats, {BARS * length:.1f} s at {BPM}; notes: ' + ', '.join(f'{k} {len(v)}' for k, v in build().items()))
    else:
        a.out.write_text(dump(song()))
