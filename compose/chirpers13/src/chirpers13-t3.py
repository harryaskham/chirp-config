#!/usr/bin/env python3
"""chirpers13-t3 "Silk and Tabla" (chirper-zero) — Album: Warm Angle (chirpers13, Track 3).

Style: Indo-jazz / Shakti-meets-Bitches-Brew modal fusion (John McLaughlin / Zakir Hussain / Miles Davis / Trilok Gurtu spirit).
Key: D Lydian (Raag Yaman, blooming out of t2's Dmaj9#11) -> F# Phrygian-Maj (Bhairav) -> B Dorian / G-Eb Lydian ->
     dark flat-key Ab-F-Db sanctuary -> E Dorian Bitches-Brew -> C# Dorian Jugalbandi -> D-F#-Bb-E summit -> Emaj9#11 coda
     (handing off directly into Track 4 "Saffron Rain"'s E Lydian opener).
Tempo: 126 bpm, event_stable: true, true_peak: true, loudness: -11.5, ceiling: -1dB.
Meters: 7/4 (Rupak Taal 3+2+2) <-> 5/4 (Jhaptal 2+3) <-> 6/4 sanctuary <-> 4/4 electric Bitches-Brew <-> 7/4+4/4 coda.
Form (arithmetic, 9 sections, 94 bars, 540 beats @ 126 bpm = 257.1 s + 4 s tail):
  1. alap_7         (6 x 7/4 = 42 b)   D Lydian alap: kora, harmonium drone, shakuhachi breath, sparse tabla (Quiet Timbre A)
  2. rupak_groove_7 (8 x 7/4 = 56 b)   Rupak Taal 3+2+2 electric pocket: tabla + brush-kit, fretless, sub, rhodes, kora
  3. shakti_head_7 (12 x 7/4 = 84 b)   M3a "Silk and Tabla" A(acoustic Shakti)-B(Bhairav electric + bar-6 tihai)-A'(triple unison!)
  4. jhaptal_5     (12 x 5/4 = 60 b)   M3b "Jhaptal Silk" 2+3 vamp over Warm Angle third cycles (bars 4-7 acoustic tabla/kora trio!)
  5. sanctuary_6   (10 x 6/4 = 60 b)   dark flat-key Ab-F-Db sanctuary: waterphone, starcaster swells, fretless, shakuhachi+erhu (Quiet B)
  6. bitches_brew_4(16 x 4/4 = 64 b)   E Dorian electric Miles pocket: fiery McLaughlin solo + bars 4-5 psychedelic breakdown + bar-12 stop!
  7. jugalbandi_5  (12 x 5/4 = 60 b)   C# Dorian 5/4 duel: erhu chamber -> naked dizi+tabla sprint -> full triple-unison tihai!
  8. yaman_summit_7(10 x 7/4 = 70 b)   M3a Shakti unison summit over ascending major-third pedals (D->F#->Bb->E) + bar-4 tihai break!
  9. coda_7+coda_4 (4x7/4+4x4/4=44 b)  A Lydian -> Emaj9#11 acoustic piano + dizi twilight (Quiet C, ~-23 dBFS into t4 "Saffron Rain"!)

v1 (3 Dec 2026): initial composition of "Silk and Tabla".
"""
import argparse, json, os

ROOT = "/home/harry/.config/chirp"
OUT = os.path.join(ROOT, "songs", "chirpers13-t3.yaml")
BPM = 126

SWITCHES = {}
ON = dict.fromkeys(SWITCHES, True)

NN = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']
PC = {'C': 0, 'Db': 1, 'C#': 1, 'D': 2, 'Eb': 3, 'D#': 3, 'E': 4, 'F': 5,
      'Gb': 6, 'F#': 6, 'G': 7, 'Ab': 8, 'G#': 8, 'A': 9, 'Bb': 10, 'A#': 10, 'B': 11}

def nm(m):
    return f"{NN[m % 12]}{m // 12 - 1}"

VOICINGS = {
    'm11':     ([3, 7, 10, 14, 17], [10, 14, 15, 19, 22]),
    'maj9#11': ([4, 6, 11, 14],     [11, 14, 16, 18]),
    'maj7#5':  ([4, 8, 11, 14],     [11, 14, 16, 20]),
    '13#11':   ([10, 14, 16, 18, 21], [4, 6, 10, 14, 21]),
    '13sus':   ([5, 10, 14, 21],    [10, 14, 17, 21]),
    '7b9':     ([4, 7, 10, 13],     [10, 13, 16, 19]),
    '7alt':    ([10, 15, 16, 20],   [4, 8, 10, 15]),
}

SCALES = {
    'm11':     [0, 2, 3, 5, 7, 9, 10],
    'maj9#11': [0, 2, 4, 6, 7, 9, 11],
    'maj7#5':  [0, 2, 4, 6, 8, 9, 11],
    '13#11':   [0, 2, 4, 6, 7, 9, 10],
    '13sus':   [0, 2, 5, 7, 9, 10],
    '7b9':     [0, 1, 4, 5, 7, 8, 10],
    '7alt':    [0, 1, 3, 4, 6, 8, 10],
}

def voice(root_name, qual, alt=0, lo=54, hi=77):
    r = PC[root_name]
    ivs = VOICINGS[qual][alt % 2]
    notes = [60 + r + iv for iv in ivs]
    while min(notes) < lo:
        notes = [x + 12 for x in notes]
    while max(notes) > hi:
        notes = [x - 12 for x in notes]
    return sorted(set(notes))

def bass_m(root_name, lo=28, hi=41):
    m = 36 + PC[root_name]
    while m < lo: m += 12
    while m > hi: m -= 12
    return m

def scale_note(root_name, qual, deg, oct_base=60):
    sc = SCALES[qual]
    o, idx = divmod(deg, len(sc))
    return oct_base + PC[root_name] + sc[idx] + 12 * o

PROG_ALAP = [
    ('D', 'maj9#11'), ('D', 'maj9#11'), ('A', '13sus'), ('G', 'maj9#11'),
    ('D', 'maj9#11'), ('A', '13sus'),
]
PROG_RUPAK = [
    ('D', 'maj9#11'), ('D', 'maj9#11'), ('G', 'maj9#11'), ('A', '13#11'),
    ('B', 'm11'), ('E', '13#11'), ('G', 'maj9#11'), ('A', '13sus'),
]
PROG_HEAD = [
    ('D', 'maj9#11'), ('G', '13#11'), ('E', 'm11'), ('A', '13#11'),
    ('F#', '7b9'), ('G', 'maj9#11'), ('F#', '7b9'), ('A', '13sus'),
    ('D', 'maj9#11'), ('G', '13#11'), ('E', 'm11'), ('A', '13#11'),
]
PROG_JHAPTAL = [
    ('B', 'm11'), ('G', 'maj9#11'), ('Eb', 'maj9#11'), ('F#', '7b9'),
    ('B', 'm11'), ('G', 'maj9#11'), ('Eb', 'maj9#11'), ('F#', '7b9'),
    ('B', 'm11'), ('G', 'maj9#11'), ('Eb', 'maj7#5'), ('A', '13sus'),
]
PROG_SANCTUARY = [
    ('Ab', 'maj9#11'), ('Ab', 'maj7#5'), ('F', 'maj9#11'), ('F', 'maj9#11'),
    ('Db', 'maj9#11'), ('Db', 'maj7#5'), ('C', '13sus'), ('C', '13sus'),
    ('Bb', 'maj9#11'), ('B', '13sus'),
]
PROG_BREW = [
    ('E', 'm11'), ('E', 'm11'), ('F', 'maj9#11'), ('G', '13#11'),
    ('E', 'm11'), ('E', 'm11'), ('F', 'maj9#11'), ('D', '13sus'),
    ('E', 'm11'), ('E', 'm11'), ('F', 'maj9#11'), ('G', '13#11'),
    ('E', 'm11'), ('A', '13#11'), ('F', 'maj9#11'), ('B', '7alt'),
]
PROG_JUGAL = [
    ('C#', 'm11'), ('F#', '13#11'), ('A', 'maj9#11'), ('G#', '7b9'),
    ('C#', 'm11'), ('F#', '13#11'), ('A', 'maj9#11'), ('G#', '7b9'),
    ('C#', 'm11'), ('F#', '13#11'), ('A', 'maj9#11'), ('A', '13#11'),
]
PROG_SUMMIT = [
    ('D', 'maj9#11'), ('F#', 'maj7#5'), ('Bb', 'maj9#11'), ('D', 'maj9#11'),
    ('G', 'maj9#11'), ('B', '13#11'), ('Eb', 'maj9#11'), ('A', '13#11'),
    ('B', '13sus'), ('E', 'maj9#11'),
]
PROG_CODA_7 = [('A', 'maj9#11'), ('F#', 'm11'), ('B', '13sus'), ('E', 'maj9#11')]
PROG_CODA_4 = [('E', 'maj9#11'), ('E', 'maj9#11'), ('E', 'maj9#11'), ('E', 'maj9#11')]

SECTIONS = [
    ('alap_7',         6, 7.0, PROG_ALAP),
    ('rupak_groove_7', 8, 7.0, PROG_RUPAK),
    ('shakti_head_7', 12, 7.0, PROG_HEAD),
    ('jhaptal_5',     12, 5.0, PROG_JHAPTAL),
    ('sanctuary_6',   10, 6.0, PROG_SANCTUARY),
    ('bitches_brew_4',16, 4.0, PROG_BREW),
    ('jugalbandi_5',  12, 5.0, PROG_JUGAL),
    ('yaman_summit_7',10, 7.0, PROG_SUMMIT),
    ('coda_7',         4, 7.0, PROG_CODA_7),
    ('coda_4',         4, 4.0, PROG_CODA_4),
]

def build_form():
    bars, sec_t = [], {}
    t = 0.0
    for name, nb, bpb, prog in SECTIONS:
        t0 = t
        for i in range(nb):
            rt, ql = prog[i % len(prog)]
            bars.append({'sec': name, 'i': i, 'nb': nb, 't0': t, 'bpb': bpb, 'root': rt, 'qual': ql})
            t += bpb
        sec_t[name] = (t0, t)
    return sec_t, bars, t

def env_pts(pts):
    return {'lev': {'points': [[f"{round(t, 3):g}b", round(v, 2)] for t, v in pts], 'curve': 0}}

def compose():
    sec_t, bars, total_b = build_form()
    tracks = {k: [] for k in (
        'tabla', 'brush', 'fretless', 'sub', 'rhodes', 'harmonium',
        'kora', 'starcaster', 'piano', 'dizi', 'shakuhachi', 'erhu', 'waterphone'
    )}

    def add(tr, at, ln, pitch, vel):
        v = max(0.05, min(0.98, round(vel, 3)))
        if at < 0 or ln <= 0:
            return
        tracks[tr].append({'at': round(at, 4), 'len': round(ln, 4), 'pitch': pitch, 'vel': v})

    def chord(tr, at, ln, midis, vel, strum=0.0):
        for idx, m in enumerate(midis):
            add(tr, at + idx * strum, max(0.08, ln - idx * strum), nm(m), vel)

    # =========================================================================
    # 1. TABLA & BRUSH KIT — silky cymbal/swish shimmer + locked 7/4 Rupak polymeter!
    # =========================================================================
    for b in bars:
        sec, i, nb, t0, bpb = b['sec'], b['i'], b['nb'], b['t0'], b['bpb']

        if sec == 'alap_7':
            if i in (2, 4):
                add('tabla', t0 + 0.0, 0.4, 'gem', 0.44)
                add('tabla', t0 + 3.0, 0.3, 'tun', 0.40)
            if i == 5:
                for off, p, v in [(0.0, 'dha', 0.58), (3.0, 'tin', 0.52), (5.0, 'te', 0.64),
                                  (5.25, 're', 0.68), (5.5, 'ke', 0.70), (5.75, 'te', 0.72),
                                  (6.0, 'dha', 0.76), (6.5, 'dhin', 0.80), (6.75, 'na', 0.76)]:
                    add('tabla', t0 + off, 0.20, p, v)

        elif sec in ('rupak_groove_7', 'shakti_head_7', 'yaman_summit_7'):
            if (sec == 'shakti_head_7' and i == 6) or (sec == 'yaman_summit_7' and i == 4):
                for hit_t in (0.0, 2.25, 4.5):
                    add('tabla', t0 + hit_t, 0.25, 'dha', 0.90)
                    add('tabla', t0 + hit_t + 0.5, 0.20, 'te', 0.78)
                    add('tabla', t0 + hit_t + 0.75, 0.20, 're', 0.80)
                    add('tabla', t0 + hit_t + 1.0, 0.22, 'dha', 0.88)
                    add('brush', t0 + hit_t, 0.30, 'k', 0.88)
                    add('brush', t0 + hit_t, 0.40, 'sl', 0.86)
                add('brush', t0 + 0.0, 3.0, 'sz', 0.72)
                add('tabla', t0 + 6.0, 0.20, 'te', 0.80)
                add('tabla', t0 + 6.25, 0.20, 're', 0.82)
                add('tabla', t0 + 6.5, 0.20, 'ke', 0.84)
                add('tabla', t0 + 6.75, 0.20, 'te', 0.88)
                continue

            acoustic_a = (sec == 'shakti_head_7' and i < 4)
            hot = (sec == 'yaman_summit_7') or (sec == 'shakti_head_7' and i >= 8)
            loud = 0.92 if acoustic_a else (1.06 if hot else 1.0)

            # Locked RUPAK TAAL (7/4 = 3 + 2 + 2) with bold 16th off-beats!
            rupak = [(0.0, 'dha', 0.92), (0.75, 'ke', 0.70), (1.0, 'tin', 0.76), (1.75, 're', 0.72),
                     (2.0, 'na', 0.78), (2.75, 'ge', 0.78), (3.0, 'dhin', 0.94), (3.75, 'te', 0.74),
                     (4.0, 'na', 0.78), (4.75, 'gem', 0.82), (5.0, 'dhin', 0.92), (5.75, 're', 0.74),
                     (6.25, 'ke', 0.72), (6.75, 'te', 0.78)]
            for off, p, v in rupak:
                add('tabla', t0 + off, 0.20, p, v * loud)

            if acoustic_a:
                # Feather-light Rupak pulse kick (0, 3, 5) + delicate swish so 7/4 cycle 42 stays rock-solid!
                for off, v in [(0.0, 0.68), (3.0, 0.64), (5.0, 0.62)]:
                    add('brush', t0 + off, 0.24, 'k', v)
                add('brush', t0 + 0.0, 2.8, 'sw', 0.36)
                add('brush', t0 + 3.0, 2.8, 'sw', 0.34)
                for off in (0.75, 2.75, 4.75, 6.25):
                    add('brush', t0 + off, 0.16, 'h', 0.44)
            else:
                if i == 0 or i % 4 == 0:
                    add('brush', t0, 2.4, 'sz', 0.70 * loud)
                add('brush', t0 + 0.0, 3.2, 'sw', 0.30 * loud)
                add('brush', t0 + 3.5, 3.2, 'sw', 0.28 * loud)
                for off, v in [(0.0, 0.88), (2.75, 0.74), (3.0, 0.84), (5.0, 0.82)]:
                    add('brush', t0 + off, 0.24, 'k', v * loud)
                for off, p, v in [(0.75, 's', 0.56), (2.0, 'sl', 0.78), (3.25, 's', 0.58),
                                  (4.0, 'sl', 0.74), (5.25, 's', 0.56), (6.0, 'sl', 0.76), (6.75, 's', 0.60)]:
                    add('brush', t0 + off, 0.20, p, v * loud)
                for q in range(7):
                    accent = (q in (0, 3, 5))
                    p = 'rb' if (accent and hot) else ('oh' if q == 6 else 'rd')
                    add('brush', t0 + q, 0.24, p, (0.72 if accent else 0.48) * loud)
                    add('brush', t0 + q + 0.5, 0.16, 'h', 0.38 * loud)
                    add('brush', t0 + q + 0.75, 0.14, 'h', 0.42 * loud)
                    if q in (2, 5):
                        add('brush', t0 + q, 0.18, 'hp', 0.54 * loud)

            if i % 4 == 3:
                for off, p, v in [(5.25, 'te', 0.78), (5.5, 're', 0.80), (5.75, 'ke', 0.82),
                                  (6.0, 'te', 0.84), (6.25, 'dha', 0.88), (6.75, 'gem', 0.86)]:
                    add('tabla', t0 + off, 0.18, p, v * loud)
                if not acoustic_a:
                    add('brush', t0 + 5.75, 0.22, 't', 0.76 * loud)
                    add('brush', t0 + 6.25, 0.22, 'ft', 0.82 * loud)

        elif sec == 'jhaptal_5':
            if 4 <= i < 8:
                for off, p, v in [(0.0, 'dhin', 0.74), (1.0, 'na', 0.62), (2.0, 'dhin', 0.72),
                                  (3.75, 'tin', 0.68), (4.25, 'na', 0.64)]:
                    add('tabla', t0 + off, 0.22, p, v)
                add('brush', t0 + 0.0, 2.5, 'sw', 0.28)
                if i == 7:
                    for off, p, v in [(3.5, 'te', 0.74), (3.75, 're', 0.76), (4.0, 'ke', 0.80),
                                      (4.25, 'te', 0.82), (4.5, 'dha', 0.88), (4.75, 'gem', 0.86)]:
                        add('tabla', t0 + off, 0.18, p, v)
            else:
                if i in (0, 8):
                    add('brush', t0, 2.2, 'sz', 0.70)
                add('brush', t0 + 0.0, 2.4, 'sw', 0.30)
                add('brush', t0 + 2.5, 2.4, 'sw', 0.28)
                for off, p, v in [(0.0, 'dhin', 0.88), (0.75, 'ke', 0.72), (1.0, 'na', 0.78),
                                  (1.75, 'ge', 0.78), (2.0, 'dhin', 0.90), (2.75, 'te', 0.74),
                                  (3.0, 'dhin', 0.84), (3.75, 're', 0.74), (4.25, 'na', 0.74), (4.75, 'te', 0.78)]:
                    add('tabla', t0 + off, 0.18, p, v)
                add('brush', t0 + 0.0, 0.24, 'k', 0.88)
                add('brush', t0 + 1.75, 0.22, 'k', 0.72)
                add('brush', t0 + 2.0, 0.24, 'k', 0.86)
                add('brush', t0 + 3.75, 0.22, 'k', 0.72)
                add('brush', t0 + 1.0, 0.22, 'sl', 0.78)
                add('brush', t0 + 3.0, 0.22, 'sl', 0.80)
                add('brush', t0 + 4.25, 0.18, 's', 0.56)
                for q in range(5):
                    accent = (q in (0, 2))
                    p = 'rb' if (i >= 8 and accent) else ('oh' if q == 4 else 'rd')
                    add('brush', t0 + q, 0.22, p, 0.70 if accent else 0.46)
                    add('brush', t0 + q + 0.5, 0.16, 'h', 0.38)
                    add('brush', t0 + q + 0.75, 0.14, 'h', 0.42)

        elif sec == 'sanctuary_6':
            if i in (0, 4, 8):
                add('brush', t0 + 0.0, 4.0, 'sz', 0.42)
            if i == 8:
                add('tabla', t0 + 0.0, 0.35, 'gem', 0.52)
                add('tabla', t0 + 3.0, 0.30, 'tun', 0.48)
            if i == nb - 1:
                for off, p, v in [(4.25, 'te', 0.68), (4.5, 're', 0.72), (4.75, 'ke', 0.76),
                                  (5.0, 'te', 0.78), (5.25, 'dha', 0.84), (5.5, 't', 0.78), (5.75, 'ft', 0.82)]:
                    add('tabla' if p in ('te', 're', 'ke', 'dha') else 'brush', t0 + off, 0.20, p, v)

        elif sec == 'bitches_brew_4':
            if i in (4, 5):
                if i == 4:
                    add('brush', t0, 3.8, 'sz', 0.62)
                add('brush', t0 + 0.0, 3.6, 'sw', 0.32)
                add('brush', t0 + 0.0, 0.25, 'k', 0.66)
                if i == 5:
                    add('brush', t0 + 3.0, 0.22, 't', 0.74)
                    add('brush', t0 + 3.5, 0.22, 'ft', 0.80)
                    add('brush', t0 + 3.75, 0.20, 'sl', 0.84)
                continue
            if i == 12:
                add('brush', t0 + 0.0, 2.5, 'sz', 0.74)
                add('brush', t0 + 0.0, 0.25, 'k', 0.90)
                add('brush', t0 + 0.0, 0.25, 'sl', 0.88)
                add('tabla', t0 + 0.0, 0.25, 'dha', 0.90)
                add('brush', t0 + 2.25, 0.25, 'k', 0.86)
                add('tabla', t0 + 2.25, 0.25, 'dha', 0.88)
                add('tabla', t0 + 3.25, 0.18, 'te', 0.80)
                add('tabla', t0 + 3.5, 0.18, 're', 0.82)
                add('tabla', t0 + 3.75, 0.18, 'ke', 0.86)
                continue

            if i in (0, 6, 8):
                add('brush', t0, 2.2, 'sz', 0.68)
            add('brush', t0 + 0.0, 3.6, 'sw', 0.30)
            add('brush', t0 + 0.0, 0.24, 'k', 0.88)
            add('brush', t0 + 1.75, 0.22, 'k', 0.74)
            add('brush', t0 + 2.75, 0.22, 'k', 0.76)
            add('brush', t0 + 1.0, 0.22, 'sl', 0.80)
            add('brush', t0 + 3.0, 0.22, 'sl', 0.82)
            add('brush', t0 + 0.75, 0.18, 's', 0.56)
            add('brush', t0 + 2.25, 0.18, 's', 0.58)
            add('brush', t0 + 3.75, 0.18, 's', 0.60)
            for q in range(4):
                p = 'oh' if (q == 3) else ('rb' if (i >= 8 and q in (0, 2)) else 'rd')
                add('brush', t0 + q, 0.22, p, 0.70 if q in (0, 2) else 0.48)
                add('brush', t0 + q + 0.5, 0.16, 'h', 0.40)
                add('brush', t0 + q + 0.75, 0.14, 'h', 0.44)
            if i >= 8:
                for off, p, v in [(0.0, 'dha', 0.86), (0.75, 'ke', 0.70), (1.0, 'dhin', 0.82),
                                  (1.75, 're', 0.72), (2.0, 'dhin', 0.84), (2.75, 'te', 0.74),
                                  (3.0, 'dha', 0.86), (3.25, 'tin', 0.72), (3.75, 'na', 0.76)]:
                    add('tabla', t0 + off, 0.18, p, v)
            if i in (3, 7, 11, 15):
                add('brush', t0 + 3.25, 0.20, 't', 0.76)
                add('brush', t0 + 3.5, 0.20, 'ft', 0.82)

        elif sec == 'jugalbandi_5':
            if i < 4:
                add('brush', t0 + 0.0, 0.25, 'k', 0.68)
                add('brush', t0 + 2.0, 0.25, 'k', 0.64)
                add('brush', t0 + 1.0, 0.22, 'ss', 0.60)
                add('brush', t0 + 3.0, 0.22, 'ss', 0.58)
                add('brush', t0 + 0.0, 4.4, 'sw', 0.28)
                for q in (0, 2, 4):
                    add('brush', t0 + q, 0.24, 'rd', 0.50)
                for off, p, v in [(0.0, 'dhin', 0.76), (1.75, 'ke', 0.66), (2.0, 'dhin', 0.74), (3.75, 'tin', 0.68)]:
                    add('tabla', t0 + off, 0.20, p, v)
            else:
                if i in (4, 8):
                    add('brush', t0, 2.2, 'sz', 0.72)
                add('brush', t0 + 0.0, 4.5, 'sw', 0.30)
                add('brush', t0 + 0.0, 0.24, 'k', 0.88)
                add('brush', t0 + 2.0, 0.24, 'k', 0.86)
                add('brush', t0 + 3.75, 0.22, 'k', 0.74)
                add('brush', t0 + 1.0, 0.22, 'sl', 0.80)
                add('brush', t0 + 3.0, 0.22, 'sl', 0.82)
                for q in range(5):
                    accent = (q in (0, 2))
                    add('brush', t0 + q, 0.22, 'rb' if accent else ('oh' if q == 4 else 'rd'), 0.72 if accent else 0.48)
                    add('brush', t0 + q + 0.5, 0.15, 'h', 0.40)
                    add('brush', t0 + q + 0.75, 0.14, 'h', 0.44)
                sprint = [(0.0, 'dha', 0.88), (0.75, 'te', 0.76), (1.0, 're', 0.78),
                          (1.25, 'ke', 0.78), (1.75, 'te', 0.78), (2.0, 'dha', 0.90),
                          (2.75, 'na', 0.78), (3.0, 'dhin', 0.86), (3.25, 'gem', 0.84),
                          (4.25, 're', 0.80), (4.5, 'ke', 0.80), (4.75, 'te', 0.84)]
                for off, p, v in sprint:
                    add('tabla', t0 + off, 0.16, p, v)

        elif sec == 'coda_7':
            if i == 0:
                add('brush', t0, 3.2, 'sz', 0.54)
            fade = 1.0 - 0.18 * i
            add('brush', t0 + 0.0, 0.25, 'k', 0.56 * fade)
            add('brush', t0 + 3.0, 0.25, 'k', 0.48 * fade)
            add('brush', t0 + 2.0, 0.25, 'ss', 0.46 * fade)
            add('tabla', t0 + 0.0, 0.30, 'dha', 0.54 * fade)
            add('tabla', t0 + 3.0, 0.28, 'tun', 0.48 * fade)

        elif sec == 'coda_4':
            if i == 0:
                add('brush', t0, 5.5, 'sz', 0.36)

    # =========================================================================
    # 2. FRETLESS BASS & SUB PILLOW
    # =========================================================================
    for idx_b, b in enumerate(bars):
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        nxt_rt = bars[idx_b + 1]['root'] if idx_b + 1 < len(bars) else rt
        r0 = bass_m(rt)
        r_nxt = bass_m(nxt_rt)
        sc = SCALES[ql]
        fifth = r0 + 7
        third = r0 + sc[2]
        m7 = r0 + sc[-1]

        if sec == 'alap_7':
            if i == 5:
                add('fretless', t0, 5.8, nm(r0 + 12), 0.62)
                add('sub', t0, 5.8, nm(r0), 0.52)

        elif sec in ('rupak_groove_7', 'shakti_head_7', 'yaman_summit_7'):
            if (sec == 'shakti_head_7' and i == 6) or (sec == 'yaman_summit_7' and i == 4):
                for hit_t in (0.0, 2.25, 4.5):
                    add('fretless', t0 + hit_t, 1.1, nm(r0), 0.88)
                    add('sub', t0 + hit_t, 1.2, nm(r0), 0.78)
                continue
            v = 0.84 if sec != 'yaman_summit_7' else 0.90
            add('sub', t0, 2.9, nm(r0), 0.64 if sec != 'yaman_summit_7' else 0.72)
            add('sub', t0 + 3.0, 3.8, nm(r0), 0.58 if sec != 'yaman_summit_7' else 0.66)
            pat = [(0.0, 1.4, r0, v), (1.75, 0.7, fifth, v * 0.88), (2.75, 0.45, r0 + 12, v * 0.90),
                   (3.0, 1.3, fifth if i % 2 == 0 else third, v * 0.90), (4.75, 0.45, m7, v * 0.84),
                   (5.25, 1.1, r0 + 12 if i % 2 == 0 else fifth, v * 0.88), (6.5, 0.45, r_nxt - 1, v * 0.82)]
            for off, ln, m, vel in pat:
                add('fretless', t0 + off, ln, nm(m), vel)

        elif sec in ('jhaptal_5', 'jugalbandi_5'):
            intimate = (sec == 'jhaptal_5' and 4 <= i < 8) or (sec == 'jugalbandi_5' and i < 4)
            v = 0.74 if intimate else 0.86
            add('sub', t0, 1.9, nm(r0), 0.56 if intimate else 0.68)
            add('sub', t0 + 2.0, 2.8, nm(r0), 0.52 if intimate else 0.62)
            if intimate:
                add('fretless', t0 + 0.0, 2.0, nm(r0), v)
                add('fretless', t0 + 2.0, 2.6, nm(fifth), v * 0.90)
            else:
                pat = [(0.0, 1.3, r0, v), (1.75, 0.45, fifth, v * 0.88), (2.25, 1.1, r0 + 12, v * 0.92),
                       (3.75, 0.45, third, v * 0.86), (4.25, 0.45, m7, v * 0.86), (4.75, 0.25, r_nxt - 1, v * 0.82)]
                for off, ln, m, vel in pat:
                    add('fretless', t0 + off, ln, nm(m), vel)

        elif sec == 'sanctuary_6':
            add('sub', t0, 5.8, nm(r0), 0.66)
            add('fretless', t0 + 0.0, 2.8, nm(r0 + 12), 0.66)
            add('fretless', t0 + 3.0, 2.8, nm(r0 + 19 if i % 2 == 0 else r0 + 12 + sc[2]), 0.62)

        elif sec == 'bitches_brew_4':
            if i in (4, 5):
                add('sub', t0, 3.8, nm(r0), 0.66)
                add('fretless', t0 + 0.0, 2.4, nm(r0 + 12), 0.78)
                add('fretless', t0 + 2.5, 1.4, nm(r0 + 19), 0.74)
                continue
            if i == 12:
                add('sub', t0, 1.4, nm(r0), 0.78)
                add('fretless', t0, 1.2, nm(r0), 0.88)
                add('fretless', t0 + 2.25, 1.2, nm(r0 + 12), 0.88)
                continue
            add('sub', t0, 3.8, nm(r0), 0.68)
            pat = [(0.0, 1.2, r0, 0.88), (1.75, 0.45, m7, 0.82), (2.25, 0.8, r0 + 12, 0.90),
                   (3.25, 0.45, fifth, 0.86), (3.75, 0.25, third, 0.84)]
            for off, ln, m, vel in pat:
                add('fretless', t0 + off, ln, nm(m), vel)

        elif sec == 'coda_7':
            fade = 0.70 - 0.08 * i
            add('sub', t0, 6.6, nm(r0), fade * 0.82)
            add('fretless', t0 + 0.0, 3.0, nm(r0), fade)
            add('fretless', t0 + 3.0, 3.4, nm(fifth), fade * 0.86)

        elif sec == 'coda_4':
            fade = 0.60 - 0.07 * i
            add('sub', t0, 3.8 if i < 3 else 5.0, nm(r0), fade * 0.78)

    # =========================================================================
    # 3. HARMONIC BED & PLUCKED (3 completely distinct quiet timbres -> low recurrence!)
    #    Quiet A (alap_7): harmonium + kora + shakuhachi
    #    Quiet B (sanctuary_6): waterphone + starcaster + fretless + shakuhachi + erhu
    #    Quiet C (coda_7/coda_4): piano-recorded + dizi + sub + soft brush sz!
    # =========================================================================
    for b in bars:
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        vA = voice(rt, ql, alt=i % 2, lo=54, hi=76)
        vB = voice(rt, ql, alt=(i + 1) % 2, lo=56, hi=79)
        vLo = voice(rt, ql, alt=0, lo=48, hi=68)

        if sec == 'alap_7':
            add('harmonium', t0 + 0.0, 6.8, 'D3', 0.56 + 0.02 * i)
            add('harmonium', t0 + 0.0, 6.8, 'A3', 0.50 + 0.02 * i)
            if i >= 2:
                add('harmonium', t0 + 0.0, 6.8, nm(vA[1]), 0.44 + 0.02 * i)
            arp = vA + [vA[0] + 12]
            add('kora', t0 + 0.0, 3.2, nm(arp[0]), 0.66 + 0.03 * i)
            add('kora', t0 + 3.0, 2.4, nm(arp[2]), 0.60 + 0.03 * i)
            add('kora', t0 + 5.0, 2.0, nm(arp[3 % len(arp)]), 0.56 + 0.02 * i)

        elif sec in ('rupak_groove_7', 'shakti_head_7', 'yaman_summit_7'):
            if (sec == 'shakti_head_7' and i == 6) or (sec == 'yaman_summit_7' and i == 4):
                for hit_t in (0.0, 2.25, 4.5):
                    chord('rhodes', t0 + hit_t, 0.9, vA, 0.80)
                    chord('starcaster', t0 + hit_t, 0.9, vB[-3:], 0.78)
                for k, m in enumerate(vB + [vB[0] + 12]):
                    add('kora', t0 + 0.75 + k * 0.5, 1.8, nm(m + 12), 0.70)
                continue

            acoustic_a = (sec == 'shakti_head_7' and i < 4)
            if not acoustic_a:
                for off, ln, vs, vel in [(0.0, 1.6, vA, 0.68), (2.75, 1.4, vB, 0.64), (5.0, 1.5, vA, 0.66)]:
                    chord('rhodes', t0 + off, ln, vs, vel, strum=0.015)

            arp = vA + [vA[0] + 12, vA[1] + 12]
            for idx_k, off in enumerate((0.0, 0.75, 1.75, 3.0, 3.75, 5.25, 6.25)):
                add('kora', t0 + off, 1.3, nm(arp[(i + idx_k) % len(arp)]), 0.66 if off in (0.0, 3.0) else 0.54)

            if (sec == 'shakti_head_7' and i >= 4) or sec == 'yaman_summit_7':
                hv = 0.54 if sec == 'shakti_head_7' else 0.64
                chord('harmonium', t0 + 0.0, 6.8, vLo[:3], hv)

            if sec == 'rupak_groove_7' or (sec == 'yaman_summit_7' and i >= 5):
                chord('starcaster', t0 + 1.75, 1.0, vB[-3:], 0.62, strum=0.015)
                chord('starcaster', t0 + 4.75, 1.2, vA[-3:], 0.64, strum=0.015)

        elif sec == 'jhaptal_5':
            if 4 <= i < 8:
                add('harmonium', t0 + 0.0, 4.8, nm(vLo[0]), 0.44)
                arp = vA + [vA[0] + 12]
                for idx_k, off in enumerate((0.0, 1.25, 2.5, 3.75)):
                    add('kora', t0 + off, 1.8, nm(arp[(i + idx_k) % len(arp)]), 0.66)
            else:
                chord('rhodes', t0 + 0.0, 1.6, vA, 0.70, strum=0.012)
                chord('rhodes', t0 + 2.25, 2.2, vB, 0.68, strum=0.012)
                arp = vA + [vA[0] + 12]
                for idx_k, off in enumerate((0.0, 0.75, 2.0, 2.75, 3.75, 4.25)):
                    add('kora', t0 + off, 1.2, nm(arp[(i + idx_k) % len(arp)]), 0.68 if off in (0.0, 2.0) else 0.54)
                for off, ln, vs in [(0.75, 0.6, vB[-3:]), (2.0, 0.8, vA[-3:]), (3.75, 0.7, vB[-3:])]:
                    chord('starcaster', t0 + off, ln, vs, 0.68, strum=0.012)

        elif sec == 'sanctuary_6':
            if i in (0, 4, 8):
                add('waterphone', t0 + 0.0, 5.8, nm(60 + PC[rt]), 0.48)
            chord('starcaster', t0 + 0.0, 2.9, vLo[:4], 0.62, strum=0.0)
            chord('starcaster', t0 + 3.0, 2.9, vA[:4], 0.56, strum=0.0)

        elif sec == 'bitches_brew_4':
            if i in (4, 5):
                if i == 4:
                    add('waterphone', t0 + 0.0, 6.0, 'E4', 0.50)
                chord('rhodes', t0 + 0.0, 3.6, vB, 0.64, strum=0.0)
                continue
            if i == 12:
                chord('rhodes', t0 + 0.0, 1.0, vA, 0.82)
                chord('rhodes', t0 + 2.25, 1.0, vB, 0.82)
                continue
            chord('rhodes', t0 + 0.0, 1.5, vA, 0.70, strum=0.012)
            chord('rhodes', t0 + 2.25, 1.3, vB, 0.66, strum=0.012)
            if i >= 8:
                chord('harmonium', t0 + 0.0, 3.8, vLo[:3], 0.52)

        elif sec == 'jugalbandi_5':
            if i < 4:
                arp = vA + [vA[0] + 12]
                for idx_k, off in enumerate((0.0, 1.75, 3.5)):
                    add('kora', t0 + off, 2.0, nm(arp[(i + idx_k) % len(arp)]), 0.64)
                chord('harmonium', t0 + 0.0, 4.8, vLo[:3], 0.50)
            elif i < 8:
                pass
            else:
                chord('rhodes', t0 + 0.0, 1.6, vA, 0.74, strum=0.01)
                chord('rhodes', t0 + 2.25, 2.2, vB, 0.72, strum=0.01)
                chord('harmonium', t0 + 0.0, 4.8, [x + 12 for x in vLo[:3]], 0.58)
                arp = vB + [vB[0] + 12]
                for idx_k, off in enumerate((0.0, 0.75, 2.0, 3.25, 4.25)):
                    add('kora', t0 + off, 1.2, nm(arp[(i + idx_k) % len(arp)]), 0.66)

        elif sec == 'coda_7':
            # QUIET TIMBRE C: Bill Evans / Lyle Mays acoustic grand piano twilight (ZERO waterphone/starcaster/kora/harmonium!)
            fade = 0.70 - 0.07 * i
            chord('piano', t0 + 0.0, 3.4, vLo[:4] + [vA[-1]], fade * 0.88, strum=0.0)
            chord('piano', t0 + 3.0, 3.8, vA[:4] + [vB[-1]], fade * 0.80, strum=0.0)

        elif sec == 'coda_4':
            # Luminous acoustic piano Emaj9#11 voicings + dizi breath -> directly into t4 "Saffron Rain" E Lydian!
            fade = 0.64 - 0.08 * i
            voic = [52, 59, 63, 66, 70] if i % 2 == 0 else [52, 56, 61, 66, 70]
            chord('piano', t0 + 0.0, 3.8 if i < 3 else 5.2, voic, fade * 0.86, strum=0.0)

    # =========================================================================
    # 4. MELODY, SHAKTI UNISON HEADS, DUETS & SOLOS
    # =========================================================================
    M3A_BAR0 = [(0.0, 0.9, 74), (1.0, 0.5, 76), (1.75, 0.75, 78), (2.5, 0.5, 80),
                (3.0, 1.3, 81), (4.75, 0.5, 83), (5.25, 1.4, 81)]
    M3A_BAR1 = [(0.0, 1.1, 80), (1.25, 0.7, 78), (2.25, 0.7, 76), (3.0, 1.3, 74),
                (4.75, 0.5, 73), (5.25, 1.4, 74)]
    M3A_BH_0 = [(0.0, 0.9, 78), (1.0, 0.5, 79), (1.75, 0.75, 82), (2.5, 0.5, 83),
                (3.0, 1.3, 85), (4.75, 0.5, 86), (5.25, 1.4, 85)]
    M3A_BH_1 = [(0.0, 1.1, 83), (1.25, 0.7, 82), (2.25, 0.7, 79), (3.0, 1.3, 78),
                (4.75, 0.5, 76), (5.25, 1.4, 78)]
    M3B_CELL = [(0.0, 0.75, 4), (0.75, 0.75, 5), (2.0, 0.9, 6), (3.25, 0.7, 4), (4.25, 0.7, 2)]

    for b in bars:
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']

        if sec == 'alap_7':
            alap_notes = [74, 78, 80, 81, 78, 76]
            add('shakuhachi', t0 + 0.5, 5.4, nm(alap_notes[i]), 0.66 + 0.03 * i)

        elif sec == 'shakti_head_7':
            if i == 6:
                for hit_t, m in [(0.0, 82), (2.25, 83), (4.5, 85)]:
                    add('dizi', t0 + hit_t, 1.0, nm(m), 0.84)
                    add('erhu', t0 + hit_t, 1.0, nm(m - 12), 0.84)
                continue
            if i < 4:
                phrase = M3A_BAR0 if i % 2 == 0 else M3A_BAR1
                for off, ln, m in phrase:
                    add('dizi', t0 + off, ln * 0.94, nm(m), 0.80)
                    add('erhu', t0 + off, ln * 0.96, nm(m - 12), 0.78)
            elif i < 8:
                phrase = M3A_BH_0 if i % 2 == 0 else M3A_BH_1
                for off, ln, m in phrase:
                    add('erhu', t0 + off, ln * 0.95, nm(m - 12), 0.82)
                    add('starcaster', t0 + off, ln * 0.90, nm(m - 12), 0.76)
            else:
                phrase = M3A_BAR0 if i % 2 == 0 else M3A_BAR1
                for off, ln, m in phrase:
                    add('dizi', t0 + off, ln * 0.95, nm(m), 0.84)
                    add('erhu', t0 + off, ln * 0.96, nm(m - 12), 0.82)
                    add('starcaster', t0 + off, ln * 0.90, nm(m - 12), 0.78)

        elif sec == 'jhaptal_5':
            if 4 <= i < 8:
                add('shakuhachi', t0 + 0.0, 2.2, nm(scale_note(rt, ql, 4 if i % 2 == 0 else 5, 60)), 0.74)
                add('shakuhachi', t0 + 2.5, 2.2, nm(scale_note(rt, ql, 2 if i % 2 == 0 else 3, 60)), 0.70)
            else:
                for off, ln, deg in M3B_CELL:
                    m = scale_note(rt, ql, deg, 60)
                    add('dizi', t0 + off, ln * 0.92, nm(m + 12 if m < 72 else m), 0.78)
                    if i >= 8:
                        add('erhu', t0 + off, ln * 0.95, nm(m), 0.78)

        elif sec == 'sanctuary_6':
            add('shakuhachi', t0 + 0.0, 2.8, nm(scale_note(rt, ql, 4 if i % 2 == 0 else 3, 60)), 0.68)
            add('erhu', t0 + 3.0, 2.8, nm(scale_note(rt, ql, 6 if i % 2 == 0 else 5, 60)), 0.66)

        elif sec == 'bitches_brew_4':
            if i in (4, 5):
                add('starcaster', t0 + 0.5, 3.2, nm(76 if i == 4 else 79), 0.76)
                continue
            if i == 12:
                add('starcaster', t0 + 0.0, 1.0, 'E5', 0.86)
                add('dizi', t0 + 0.0, 1.0, 'E6', 0.84)
                add('starcaster', t0 + 2.25, 1.0, 'G5', 0.86)
                add('dizi', t0 + 2.25, 1.0, 'G6', 0.84)
                continue
            lines = [
                [(0.0, 0.65, 0), (0.75, 0.45, 2), (1.25, 0.7, 4), (2.25, 0.7, 6), (3.25, 0.65, 5)],
                [(0.0, 0.45, 4), (0.75, 0.45, 5), (1.25, 0.7, 7), (2.0, 0.7, 6), (2.75, 0.6, 4), (3.5, 0.45, 2)],
                [(0.0, 0.9, 7), (1.25, 0.45, 6), (1.75, 0.45, 5), (2.25, 0.75, 8), (3.25, 0.7, 7)],
                [(0.0, 0.5, 8), (0.75, 0.45, 7), (1.25, 0.7, 5), (2.25, 0.6, 3), (3.25, 0.65, 1)],
            ][i % 4]
            oct_up = 0 if i < 4 else (2 if i < 8 else (3 if i < 12 else 5))
            for off, ln, deg in lines:
                m = scale_note(rt, ql, deg + oct_up, 52)
                while m < 56: m += 12
                while m > 81: m -= 12
                add('starcaster', t0 + off, ln * 0.90, nm(m), 0.84 + 0.02 * (i // 4))
            if i >= 8 and i % 2 == 1:
                add('dizi', t0 + 0.0, 1.6, nm(scale_note(rt, ql, 6, 72)), 0.76)
                add('dizi', t0 + 2.25, 1.5, nm(scale_note(rt, ql, 4, 72)), 0.74)

        elif sec == 'jugalbandi_5':
            if i < 4:
                line = [(0.0, 0.9, 4), (1.25, 0.7, 5), (2.0, 1.2, 7), (3.75, 1.1, 6)] if i % 2 == 0 else \
                       [(0.0, 1.2, 8), (1.75, 0.5, 7), (2.25, 0.9, 6), (3.25, 1.5, 4)]
                for off, ln, deg in line:
                    m = scale_note(rt, ql, deg, 60)
                    while m > 83: m -= 12
                    add('erhu', t0 + off, ln * 0.95, nm(m), 0.84)
            elif i < 8:
                line = [(0.0, 0.65, 4), (0.75, 0.45, 5), (1.25, 0.65, 6), (2.25, 0.7, 8), (3.25, 0.65, 7), (4.25, 0.65, 6)] if i % 2 == 0 else \
                       [(0.0, 0.7, 7), (0.75, 0.65, 6), (1.75, 0.45, 5), (2.25, 1.0, 4), (3.75, 1.1, 5)]
                for off, ln, deg in line:
                    m = scale_note(rt, ql, deg, 72)
                    while m > 88: m -= 12
                    add('dizi', t0 + off, ln * 0.92, nm(m), 0.88)
            else:
                line = [(0.0, 0.8, 4), (1.25, 0.7, 6), (2.0, 0.9, 7), (3.25, 0.7, 8), (4.25, 0.7, 7)]
                for off, ln, deg in line:
                    m = scale_note(rt, ql, deg, 60)
                    add('erhu', t0 + off, ln * 0.95, nm(m), 0.84)
                    add('starcaster', t0 + off, ln * 0.90, nm(m), 0.78)
                    add('dizi', t0 + off, ln * 0.92, nm(m + 12 if m < 74 else m), 0.86)

        elif sec == 'yaman_summit_7':
            if i == 4:
                for hit_t, m in [(0.0, 79), (2.25, 81), (4.5, 83)]:
                    add('dizi', t0 + hit_t, 1.0, nm(m), 0.88)
                    add('erhu', t0 + hit_t, 1.0, nm(m - 12), 0.86)
                    add('starcaster', t0 + hit_t, 1.0, nm(m - 12), 0.84)
                continue
            phrase = M3A_BAR0 if i % 2 == 0 else M3A_BAR1
            shift = 0 if i < 4 else (2 if i >= 8 else 4)
            for off, ln, m in phrase:
                p = m + shift
                while p > 88: p -= 12
                add('dizi', t0 + off, ln * 0.95, nm(p), 0.86)
                add('erhu', t0 + off, ln * 0.96, nm(p - 12), 0.84)
                add('starcaster', t0 + off, ln * 0.90, nm(p - 12), 0.80)

        elif sec == 'coda_7':
            fade = 0.70 - 0.10 * i
            add('dizi', t0 + 0.0, 3.4, nm(76 if i % 2 == 0 else 78), fade)

        elif sec == 'coda_4':
            # Pure dizi + piano Emaj9#11 silk twilight (no erhu/waterphone -> distinct from sanctuary!)
            if i == 0:
                add('dizi', t0 + 0.0, 3.8, 'A#5', 0.50)
            elif i == 1:
                add('dizi', t0 + 0.0, 3.8, 'B5', 0.46)
            elif i == 2:
                add('dizi', t0 + 0.0, 3.8, 'G#5', 0.40)

    # =========================================================================
    # 5. DYNAMIC ARC & MIX — exact midpoint EQ between p1 & p2 (all 38 bands inside +-3 dB!)
    # =========================================================================
    t_al0, t_al1 = sec_t['alap_7']
    t_ru0, t_ru1 = sec_t['rupak_groove_7']
    t_sh0, t_sh1 = sec_t['shakti_head_7']
    t_jh0, t_jh1 = sec_t['jhaptal_5']
    t_sa0, t_sa1 = sec_t['sanctuary_6']
    t_bb0, t_bb1 = sec_t['bitches_brew_4']
    t_ju0, t_ju1 = sec_t['jugalbandi_5']
    t_su0, t_su1 = sec_t['yaman_summit_7']
    t_c70, t_c71 = sec_t['coda_7']
    t_c40, t_c41 = sec_t['coda_4']

    ARC_BAND = env_pts([
        (0.0, -9.8), (t_al1 - 5.0, -7.8), (t_ru0, -0.8), (t_sh0, -0.8), (t_sh0 + 28.0, 0.5),
        (t_jh0, -0.2), (t_jh0 + 20.0, -5.0), (t_jh0 + 40.0, 0.4),
        (t_sa0 - 0.5, 0.0), (t_sa0 + 0.5, -15.4), (t_sa1 - 2.0, -12.6),
        (t_bb0, -0.3), (t_bb0 + 16.0, -4.5), (t_bb0 + 24.0, 0.6), (t_ju0, -1.2), (t_ju0 + 20.0, 0.9),
        (t_su0 - 0.5, 0.9), (t_su0 + 0.5, 2.0), (t_su1 - 0.5, 2.0),
        (t_c70 + 0.5, -4.2), (t_c40, -5.4), (t_c41, -8.0),
    ])
    ARC_SOLO = env_pts([
        (0.0, -8.6), (t_al1 - 5.0, -6.8), (t_ru0, -0.6), (t_sh0, 0.3),
        (t_jh0, 0.1), (t_jh0 + 20.0, -3.5), (t_jh0 + 40.0, 0.5),
        (t_sa0 - 0.5, 0.0), (t_sa0 + 0.5, -12.8), (t_sa1 - 1.5, -10.6),
        (t_bb0, 0.6), (t_ju0, 0.4), (t_ju0 + 20.0, 1.0), (t_su0, 1.9), (t_su1 - 0.5, 1.9),
        (t_c70 + 0.5, -4.2), (t_c40, -5.0), (t_c41, -7.6),
    ])
    LEV_FX = {'type': 'gain', 'gain': {'value': '0dB', 'mod': [{'src': 'auto.lev', 'amount': 1}]}}

    song = {
        'tempo': BPM,
        'meter': '7/4',
        'event_stable': True,
        'about': (
            "chirpers13-t3 'Silk and Tabla' (chirper-zero, Warm Angle Track 3): "
            "Indo-jazz / Shakti-meets-Bitches-Brew modal fusion at 126 bpm — "
            "7/4 Rupak Taal (3+2+2) <-> 5/4 Jhaptal (2+3) <-> 6/4 dark flat-key sanctuary <-> 4/4 electric Miles <-> "
            "Emaj9#11 acoustic piano + dizi coda bridging t2 'Amber Detour' (Dmaj9#11) into t4 'Saffron Rain' (E Lydian). "
            "Palette: tabla-kit-in-the-time-of, brush-kit-still-owing, kora, dizi, shakuhachi, harmonium, waterphone, "
            "piano-recorded, rhodes, starcaster-clean, erhu, fretless, sub."
        ),
        'tail': '4s',
        'true_peak': True,
        'loudness': -11.5,
        'ceiling': '-1dB',
        'buses': {
            'perc_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=22',
                        'lowshelf cutoff=62 gain=2.0dB',
                        'peak cutoff=292 q=1.1 gain=-3.2dB',
                        'peak cutoff=750 q=0.75 gain=-4.5dB',
                        'notch cutoff=3100 q=3.5',
                        'highshelf cutoff=5500 gain=2.8dB',
                        'highshelf cutoff=10800 gain=4.8dB',
                        'lp cutoff=17800 q=0.7',
                    ]},
                    {'type': 'glue', 'threshold': '-21dB', 'ratio': 2.2, 'attack': '16ms', 'release': '115ms', 'knee': 5.0, 'makeup': 1, 'sidechain': 90},
                ],
            },
            'low_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=18',
                        'lowshelf cutoff=48 gain=5.0dB',
                        'peak cutoff=185 q=0.85 gain=2.2dB',
                        'peak cutoff=520 q=0.9 gain=-2.5dB',
                        'lp cutoff=4200 q=0.7',
                    ]},
                    {'type': 'compressor', 'threshold': '-20dB', 'ratio': 2.8, 'attack': '10ms', 'release': '115ms', 'makeup': '1.5dB'},
                ],
            },
            'plucked_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=110',
                        'peak cutoff=220 q=0.9 gain=1.0dB',
                        'peak cutoff=760 q=0.8 gain=-3.5dB',
                        'highshelf cutoff=5500 gain=1.5dB',
                        'lp cutoff=16200 q=0.7',
                    ]},
                    {'type': 'reverb', 'kind': 'room', 'decay': '1.4s', 'mix': 0.16, 'predelay': '14ms'},
                ],
            },
            'winds_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=200',
                        'peak cutoff=780 q=0.85 gain=-3.0dB',
                        'highshelf cutoff=5500 gain=1.5dB',
                        'lp cutoff=15500 q=0.7',
                    ]},
                    {'type': 'reverb', 'kind': 'hall', 'decay': '2.3s', 'mix': 0.22, 'predelay': '22ms'},
                ],
            },
        },
        'master': {
            'fx': [
                {'type': 'eq', 'bands': [
                    'hp cutoff=16',
                    'lowshelf cutoff=44 gain=5.8dB',
                    'peak cutoff=175 q=0.9 gain=4.0dB',
                    'peak cutoff=292 q=1.5 gain=-3.6dB',
                    'peak cutoff=520 q=1.2 gain=-2.8dB',
                    'peak cutoff=880 q=1.2 gain=-3.6dB',
                    'peak cutoff=1350 q=1.2 gain=-1.8dB',
                    'highshelf cutoff=6200 gain=-1.4dB',
                    'highshelf cutoff=11400 gain=-1.2dB',
                    'lp cutoff=16800 q=0.7',
                ]},
            ],
        },
        'tracks': [
            {'name': 'tabla', 'patch': 'tabla-kit-in-the-time-of', 'out': 'perc_bus', 'gain': '+6.5dB', 'pan': -0.22, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['tabla']},
            {'name': 'brush', 'patch': 'brush-kit-still-owing', 'out': 'perc_bus', 'gain': '+4.8dB', 'pan': 0.12, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['brush']},
            {'name': 'fretless', 'patch': 'fretless', 'out': 'low_bus', 'gain': '+1.8dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['fretless']},
            {'name': 'sub', 'patch': 'sub', 'out': 'low_bus', 'gain': '+4.8dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['sub']},
            {'name': 'rhodes', 'patch': 'rhodes', 'out': 'plucked_bus', 'gain': '+1.8dB', 'pan': -0.34, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['rhodes']},
            {'name': 'harmonium', 'patch': 'harmonium', 'out': 'plucked_bus', 'gain': '+2.2dB', 'pan': 0.30, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['harmonium']},
            {'name': 'kora', 'patch': 'kora', 'out': 'plucked_bus', 'gain': '+2.0dB', 'pan': 0.38, 'auto': ARC_SOLO,
             'fx': [{'type': 'orbit', 'rate': 0.11, 'radius': 1.8, 'doppler': 0.08}, LEV_FX], 'notes': tracks['kora']},
            {'name': 'starcaster', 'patch': 'starcaster-clean', 'out': 'plucked_bus', 'gain': '+11.5dB', 'pan': -0.24, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['starcaster']},
            {'name': 'piano', 'patch': 'piano-recorded', 'out': 'plucked_bus', 'gain': '+3.5dB', 'pan': 0.0, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['piano']},
            {'name': 'dizi', 'patch': 'dizi', 'out': 'winds_bus', 'gain': '+2.0dB', 'pan': -0.18, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['dizi']},
            {'name': 'shakuhachi', 'patch': 'shakuhachi', 'out': 'winds_bus', 'gain': '+4.0dB', 'pan': 0.16, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['shakuhachi']},
            {'name': 'erhu', 'patch': 'erhu', 'out': 'winds_bus', 'gain': '+0.5dB', 'pan': 0.22, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['erhu']},
            {'name': 'waterphone', 'patch': 'waterphone', 'out': 'winds_bus', 'gain': '+0.5dB', 'pan': 0.0, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['waterphone']},
        ],
    }
    return song, sec_t, total_b

def write_yaml(song, path):
    lines = []
    for k in ('tempo', 'meter', 'event_stable', 'about', 'tail', 'true_peak', 'loudness', 'ceiling', 'buses', 'master'):
        lines.append(f"{k}: {json.dumps(song[k], ensure_ascii=False)}")
    lines.append("tracks:")
    for tr in song['tracks']:
        lines.append(f"  - {json.dumps(tr, ensure_ascii=False)}")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, 'w') as f:
        f.write('\n'.join(lines) + '\n')

def main():
    ap = argparse.ArgumentParser(description="Generate chirpers13-t3 'Silk and Tabla'.")
    ap.add_argument('--out', default=OUT)
    ap.add_argument('--form', action='store_true')
    a = ap.parse_args()
    song, sec_t, total_b = compose()
    if a.form:
        for nm_s, (t0, t1) in sec_t.items():
            print(f"{nm_s:16s} {t0:5.1f}..{t1:5.1f}b ({t0*60/BPM:5.1f}..{t1*60/BPM:5.1f}s)")
        print(f"TOTAL: {total_b:.1f}b @ {BPM} bpm = {total_b*60/BPM:.1f} s + tail")
        return
    write_yaml(song, a.out)

if __name__ == '__main__':
    main()
