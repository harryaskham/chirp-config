#!/usr/bin/env python3
"""chirpers13-t7 "Northern Glass" (chirper-zero) — Album: Warm Angle (chirpers13, Track 7).

Style: Nordic ECM / Lyle Mays / Esbjörn Svensson Trio nocturnal chamber-to-soar fusion.
Key: Gb (F#) Lydian / Eb Dorian (blooming out of t6 "Silver Tangent"'s F#maj9#11) ->
     Abm11 / E-C Lydian 7/4 -> D-Bb-Gb fjord cathedral (quoting t1 M1a & t6 M6a) ->
     F Dorian 13/8 EST trio burn -> Bbm11 / Dbmaj9#11 midnight horizon coda
     (handing off seamlessly into Track 8 "Velvet Meridian"'s Bbm11/Dbmaj9#11 opener!).
Tempo: 108 bpm, event_stable: true, true_peak: true, loudness: -11.5, ceiling: -1dB.
Meters: 5/4 (3+2) <-> 7/4 (4+3) <-> 6/4 (3+3) <-> 13/8 (3+3+3+4 = 6.5b) <-> 5/4+4/4 coda.
Form (arithmetic, 9 sections, 86 bars, 494 beats @ 108 bpm = 274.4 s + 5 s tail):
  1. aurora_5          (6 x 5/4 = 30 b)  Quiet A: bowed tagelharpa drone, vosim-bell, orbiting ks-harp, weeping pedal-steel, gong
  2. frost_pulse_5     (8 x 5/4 = 40 b)  5/4 Lyle Mays floating groove: piano-recorded, fretless, sub, brush-kit, room-kit, ks-harp
  3. glass_head_5     (12 x 5/4 = 60 b)  M7a "Northern Glass" A(chamber)-B(Garbarek tenor-sax + horn + bar-6 gong break)-A'(soar!)
  4. fjord_crest_7    (12 x 7/4 = 84 b)  M7b "Fjord Pulse" 7/4 Warm Angle third cycles (bars 4-7 drumless piano-wash+steel chamber!)
  5. fjord_cathedral_6(10 x 6/4 = 60 b)  Quiet B: D->Bb->Gb cathedral (mellotron-choir, horn, tagelharpa; quotes t6 M6a & t1 M1a!)
  6. est_sprint_13   (12 x 6.5b = 78 b)  F Dorian 13/8 (3+3+3+4) EST trio piano burn + bars 4-5 half-time wash + bar-8 unison stop!
  7. steel_choir_7     (8 x 7/4 = 56 b)  Bbm11/Dbmaj9#11 weeping pedal-steel solo rising into choir + French horn tidal wave!
  8. aurora_summit_5  (10 x 5/4 = 50 b)  Full Nordic ECM M7a summit + bar-4 gong/choir stop-time resolving into Bbm11!
  9. coda_5 + coda_4 (4x5/4+4x4/4=36 b)  Quiet C: velvety solo piano-recorded + piano-wash + sub in Bbm11/Dbmaj9#11 into t8!

v1 (3 Dec 2026): initial composition of "Northern Glass" (completes all 8 Warm Angle tracks).
"""
import argparse, json, os

ROOT = "/home/harry/.config/chirp"
OUT = os.path.join(ROOT, "songs", "chirpers13-t7.yaml")
BPM = 108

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
    '7alt':    ([10, 15, 16, 20],   [4, 8, 10, 15]),
}

SCALES = {
    'm11':     [0, 2, 3, 5, 7, 9, 10],
    'maj9#11': [0, 2, 4, 6, 7, 9, 11],
    'maj7#5':  [0, 2, 4, 6, 8, 9, 11],
    '13#11':   [0, 2, 4, 6, 7, 9, 10],
    '13sus':   [0, 2, 5, 7, 9, 10],
    '7alt':    [0, 1, 3, 4, 6, 8, 10],
}

def voice(root_name, qual, alt=0, lo=52, hi=76):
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

# 4-bar aligned ECM modal progressions (Law 63 anchor lock!)
PROG_AURORA = [
    ('Gb', 'maj9#11'), ('Eb', 'm11'), ('Gb', 'maj9#11'), ('Eb', 'm11'),
    ('Gb', 'maj9#11'), ('Eb', 'm11'),
]
PROG_FROST = [
    ('Eb', 'm11'), ('Eb', 'm11'), ('Gb', 'maj9#11'), ('Ab', '13#11'),
    ('B', 'maj9#11'), ('F', 'm11'), ('Gb', 'maj9#11'), ('Db', '13sus'),
]
PROG_HEAD = [
    ('Gb', 'maj9#11'), ('Eb', 'm11'), ('B', 'maj9#11'), ('Db', '13sus'),
    ('D', 'maj9#11'), ('Bb', 'maj9#11'), ('Gb', 'maj7#5'), ('Db', '13sus'),
    ('Gb', 'maj9#11'), ('Eb', 'm11'), ('B', 'maj9#11'), ('Db', '13#11'),
]
PROG_FJORD = [
    ('Ab', 'm11'), ('E', 'maj9#11'), ('C', 'maj9#11'), ('Eb', '7alt'),
    ('Ab', 'm11'), ('E', 'maj9#11'), ('Ab', 'm11'), ('E', 'maj9#11'),
    ('Ab', 'm11'), ('E', 'maj9#11'), ('C', 'maj9#11'), ('Eb', '7alt'),
]
PROG_CATHEDRAL = [
    ('D', 'maj9#11'), ('D', 'maj7#5'), ('Bb', 'maj9#11'), ('Bb', 'maj9#11'),
    ('Gb', 'maj9#11'), ('Gb', 'maj7#5'), ('F', '13sus'), ('F', '13sus'),
    ('Eb', 'maj9#11'), ('C', '7alt'),
]
PROG_EST = [
    ('F', 'm11'), ('Gb', 'maj9#11'), ('F', 'm11'), ('Ab', '13#11'),
    ('F', 'm11'), ('Gb', 'maj9#11'), ('F', 'm11'), ('Ab', '13#11'),
    ('F', 'm11'), ('Gb', 'maj9#11'), ('F', 'm11'), ('C', '7alt'),
]
PROG_STEEL = [
    ('Bb', 'm11'), ('Db', 'maj9#11'), ('Bb', 'm11'), ('Db', 'maj9#11'),
    ('Bb', 'm11'), ('Db', 'maj9#11'), ('Bb', 'm11'), ('F', '13sus'),
]
PROG_SUMMIT = [
    ('Gb', 'maj9#11'), ('Eb', 'm11'), ('Gb', 'maj9#11'), ('Eb', 'm11'),
    ('D', 'maj9#11'),
    ('Gb', 'maj9#11'), ('Eb', 'm11'), ('Gb', 'maj9#11'), ('Eb', 'm11'),
    ('Bb', 'm11'),
]
PROG_CODA_5 = [('Bb', 'm11'), ('Db', 'maj9#11'), ('Bb', 'm11'), ('Db', 'maj9#11')]
PROG_CODA_4 = [('Bb', 'm11'), ('Db', 'maj9#11'), ('Bb', 'm11'), ('Db', 'maj9#11')]

SECTIONS = [
    ('aurora_5',          6, 5.0, PROG_AURORA),
    ('frost_pulse_5',     8, 5.0, PROG_FROST),
    ('glass_head_5',     12, 5.0, PROG_HEAD),
    ('fjord_crest_7',    12, 7.0, PROG_FJORD),
    ('fjord_cathedral_6',10, 6.0, PROG_CATHEDRAL),
    ('est_sprint_13',    12, 6.5, PROG_EST),
    ('steel_choir_7',     8, 7.0, PROG_STEEL),
    ('aurora_summit_5',  10, 5.0, PROG_SUMMIT),
    ('coda_5',            4, 5.0, PROG_CODA_5),
    ('coda_4',            4, 4.0, PROG_CODA_4),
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
        'brush', 'room', 'gong', 'fretless', 'sub', 'tagelharpa',
        'piano', 'pwash', 'harp', 'vbell', 'choir', 'horn', 'steel', 'sax'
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
    # 1. JON CHRISTENSEN / PAUL MOTIAN ECM DRUMS: brush-kit + room-kit + modal-gong
    #    Apply Law 64 from Bench 1: keep brush `sw` soft (~0.26) + crisp 16th syncopations!
    # =========================================================================
    for b in bars:
        sec, i, nb, t0, bpb = b['sec'], b['i'], b['nb'], b['t0'], b['bpb']

        if sec == 'aurora_5':
            if i == 0:
                add('gong', t0, 9.0, 'Gb2', 0.44)
            if i == 4:
                add('brush', t0, 3.8, 'sz', 0.46)
            if i == 5:
                add('brush', t0 + 4.0, 0.24, 't', 0.70)
                add('brush', t0 + 4.5, 0.24, 'ft', 0.78)

        elif sec in ('frost_pulse_5', 'glass_head_5', 'aurora_summit_5'):
            if (sec == 'glass_head_5' and i == 6) or (sec == 'aurora_summit_5' and i == 4):
                # Luminous ECM gong + sizzle-ride stop-time suspension!
                add('gong', t0, 7.0, 'Db2', 0.76)
                add('brush', t0, 4.5, 'sz', 0.76)
                for hit_t in (0.0, 2.25):
                    add('brush', t0 + hit_t, 0.25, 'k', 0.86)
                    add('brush', t0 + hit_t, 0.25, 'sl', 0.84)
                for off, p, v in [(3.75, 't', 0.74), (4.0, 'sl', 0.80), (4.25, 't', 0.78), (4.5, 'ft', 0.84), (4.75, 'k', 0.86)]:
                    add('brush', t0 + off, 0.18, p, v)
                continue

            chamber_a = (sec == 'glass_head_5' and i < 4) or (sec == 'aurora_summit_5' and i < 4)
            hot = (sec == 'aurora_summit_5' and i >= 5) or (sec == 'glass_head_5' and i >= 8)
            loud = 0.84 if chamber_a else (1.06 if hot else 1.0)

            if i == 0 or i % 4 == 0:
                add('brush', t0, 2.8, 'sz', 0.68 * loud)
                if hot:
                    add('room', t0, 2.2, 'c', 0.66 * loud)
            if chamber_a:
                # Feather-light 5/4 Jon Christensen brush pulse (no heavy snare -> distinct timbre!)
                add('brush', t0 + 0.0, 0.24, 'k', 0.68)
                add('brush', t0 + 3.0, 0.24, 'k', 0.64)
                add('brush', t0 + 0.0, 4.4, 'sw', 0.24)
                for q in range(5):
                    add('brush', t0 + q, 0.24, 'rd', 0.60 if q in (0, 3) else 0.44)
                    add('brush', t0 + q + 0.75, 0.14, 'h', 0.44)
                add('brush', t0 + 1.5, 0.18, 'ss', 0.56)
                add('brush', t0 + 4.0, 0.18, 'ss', 0.54)
            else:
                add('brush', t0 + 0.0, 4.4, 'sw', 0.24 * loud)
                # 5/4 (3+2) Lyle Mays / ECM jazz-fusion groove with crisp 16th syncopations (offgrid ~ 0.22!)
                for off, v in [(0.0, 0.86), (1.75, 0.72), (3.0, 0.84), (4.25, 0.70)]:
                    add('brush', t0 + off, 0.24, 'k', v * loud)
                    if hot and off in (0.0, 3.0):
                        add('room', t0 + off, 0.24, 'k', 0.68 * loud)
                for off, p, v in [(0.75, 's', 0.72), (1.0, 'sl', 0.78), (2.25, 's', 0.74),
                                  (3.5, 'sl', 0.80), (4.75, 's', 0.74)]:
                    add('brush', t0 + off, 0.18, p, v * loud)
                if hot:
                    add('room', t0 + 1.0, 0.20, 's', 0.62 * loud)
                    add('room', t0 + 3.5, 0.20, 's', 0.64 * loud)
                for q in range(5):
                    accent = (q in (0, 3))
                    add('brush', t0 + q, 0.24, 'rb' if (hot and accent) else 'rd', (0.72 if accent else 0.48) * loud)
                    add('room', t0 + q, 0.28, 'rd', (0.58 if accent else 0.42) * loud)
                    add('brush', t0 + q + 0.5, 0.15, 'h', 0.42 * loud)
                    add('brush', t0 + q + 0.75, 0.14, 'oh' if q == 4 else 'h', 0.66 * loud)
                    if q in (1, 3):
                        add('brush', t0 + q, 0.16, 'hp', 0.54 * loud)
                if i % 4 == 3:
                    add('brush', t0 + 4.0, 0.20, 't', 0.76 * loud)
                    add('brush', t0 + 4.5, 0.20, 'ft', 0.82 * loud)

        elif sec == 'fjord_crest_7':
            # 7/4 (4+3): bars 4-7 DRUMLESS floating piano-wash + pedal-steel + tagelharpa chamber!
            if 4 <= i < 8:
                if i == 4:
                    add('gong', t0, 8.0, 'Ab2', 0.54)
                    add('brush', t0, 4.5, 'sz', 0.52)
                if i == 7:
                    for off, p, v in [(5.5, 't', 0.70), (5.75, 'sl', 0.74), (6.0, 't', 0.78),
                                      (6.25, 'ft', 0.82), (6.5, 'sl', 0.84), (6.75, 'k', 0.86)]:
                        add('brush', t0 + off, 0.18, p, v)
            else:
                if i in (0, 8):
                    add('brush', t0, 2.6, 'sz', 0.74)
                    add('room', t0, 2.2, 'c', 0.66)
                add('brush', t0 + 0.0, 6.2, 'sw', 0.24)
                for off, v in [(0.0, 0.86), (1.75, 0.72), (3.0, 0.76), (4.0, 0.84), (5.75, 0.74)]:
                    add('brush', t0 + off, 0.24, 'k', v)
                for off, p, v in [(0.75, 's', 0.72), (2.0, 'sl', 0.80), (3.25, 's', 0.74),
                                  (5.0, 'sl', 0.80), (6.25, 's', 0.74), (6.75, 'sl', 0.78)]:
                    add('brush', t0 + off, 0.18, p, v)
                for q in range(7):
                    accent = (q in (0, 4))
                    add('brush', t0 + q, 0.24, 'rb' if (i >= 8 and accent) else 'rd', 0.72 if accent else 0.48)
                    add('room', t0 + q, 0.26, 'rd', 0.56 if accent else 0.40)
                    add('brush', t0 + q + 0.5, 0.15, 'h', 0.42)
                    add('brush', t0 + q + 0.75, 0.14, 'oh' if q == 6 else 'h', 0.66)
                if i in (3, 11):
                    add('brush', t0 + 5.75, 0.20, 't', 0.76)
                    add('brush', t0 + 6.25, 0.20, 'ft', 0.82)

        elif sec == 'fjord_cathedral_6':
            # Quiet B: majestic flat-key cathedral — only slow gong + occasional sizzle (high density_cv!)
            if i in (0, 4):
                add('gong', t0, 8.0, 'D2' if i == 0 else 'Gb2', 0.50)
            if i == 8:
                add('brush', t0, 4.0, 'sz', 0.48)
            if i == nb - 1:
                for off, p, v in [(4.5, 't', 0.68), (4.75, 'sl', 0.72), (5.0, 't', 0.76),
                                  (5.25, 'ft', 0.80), (5.5, 'sl', 0.84), (5.75, 'k', 0.86)]:
                    add('brush', t0 + off, 0.18, p, v)

        elif sec == 'est_sprint_13':
            # 13/8 (6.5 beats = 1.5 + 1.5 + 1.5 + 2.0): Esbjörn Svensson Trio acoustic-electric sprint!
            # Bars 4-5: half-time piano-wash + gong breakdown; bar 8: unison stop-time break!
            if i in (4, 5):
                if i == 4:
                    add('gong', t0, 7.5, 'F2', 0.66)
                    add('brush', t0, 4.5, 'sz', 0.64)
                add('brush', t0 + 0.0, 0.25, 'k', 0.68)
                add('brush', t0 + 4.5, 0.25, 'k', 0.64)
                if i == 5:
                    for off, p, v in [(5.25, 't', 0.76), (5.5, 'sl', 0.80), (5.75, 'ft', 0.84), (6.0, 'sl', 0.88), (6.25, 'k', 0.88)]:
                        add('brush', t0 + off, 0.18, p, v)
                continue
            if i == 8:
                for hit_t in (0.0, 1.5, 3.0, 4.5):
                    add('brush', t0 + hit_t, 0.24, 'k', 0.88)
                    add('brush', t0 + hit_t, 0.24, 'sl', 0.88)
                    add('room', t0 + hit_t, 0.24, 's', 0.74)
                add('room', t0, 2.5, 'c', 0.78)
                add('brush', t0 + 5.75, 0.18, 't', 0.80)
                add('brush', t0 + 6.0, 0.18, 'ft', 0.86)
                add('brush', t0 + 6.25, 0.18, 'sl', 0.86)
                continue

            if i in (0, 6):
                add('room', t0, 2.2, 'c', 0.72)
                add('brush', t0, 2.4, 'sz', 0.72)
            # Crisp 3+3+3+4 (0.0, 1.5, 3.0, 4.5) 13/8 polymetric groove!
            for off, v in [(0.0, 0.94), (1.5, 0.88), (3.0, 0.90), (4.5, 0.92), (5.75, 0.76)]:
                add('brush', t0 + off, 0.22, 'k', v)
                if off in (0.0, 3.0, 4.5):
                    add('room', t0 + off, 0.22, 'k', 0.68)
            for off, p, v in [(0.75, 's', 0.76), (2.25, 'sl', 0.84), (3.75, 's', 0.78), (5.5, 'sl', 0.84), (6.25, 's', 0.78)]:
                add('brush', t0 + off, 0.18, p, v)
                if p == 'sl':
                    add('room', t0 + off, 0.18, 's', 0.62)
            for off in (0.0, 1.5, 3.0, 4.5, 5.5):
                add('brush', t0 + off, 0.22, 'rb' if off in (0.0, 4.5) else 'rd', 0.74 if off in (0.0, 4.5) else 0.56)
                add('room', t0 + off, 0.24, 'rd', 0.58)
            for off in (0.5, 1.0, 2.0, 2.5, 3.5, 4.0, 5.0, 6.0):
                add('brush', t0 + off, 0.14, 'oh' if off == 6.0 else 'h', 0.52)

        elif sec == 'steel_choir_7':
            # Bars 0-3: intimate ECM pedal-steel + tagelharpa chamber -> bars 4-7 sweeping swell!
            if i < 4:
                add('brush', t0 + 0.0, 0.24, 'k', 0.62)
                add('brush', t0 + 4.0, 0.24, 'k', 0.58)
                add('brush', t0 + 2.0, 0.20, 'ss', 0.56)
                add('brush', t0 + 5.0, 0.20, 'ss', 0.54)
                add('brush', t0 + 0.0, 6.2, 'sw', 0.24)
                for q in (0, 2, 4, 6):
                    add('brush', t0 + q, 0.24, 'rd', 0.54)
            else:
                if i == 4:
                    add('gong', t0, 8.0, 'Bb1', 0.72)
                    add('room', t0, 2.6, 'c', 0.72)
                add('brush', t0 + 0.0, 6.2, 'sw', 0.26)
                for off, v in [(0.0, 0.86), (1.75, 0.72), (4.0, 0.84), (5.75, 0.74)]:
                    add('brush', t0 + off, 0.24, 'k', v)
                for off, p, v in [(2.0, 'sl', 0.80), (3.25, 's', 0.62), (5.0, 'sl', 0.82), (6.25, 's', 0.64)]:
                    add('brush', t0 + off, 0.18, p, v)
                for q in range(7):
                    add('brush', t0 + q, 0.24, 'rb' if q in (0, 4) else 'rd', 0.72 if q in (0, 4) else 0.50)
                    add('room', t0 + q, 0.26, 'rd', 0.56)
                    add('brush', t0 + q + 0.75, 0.14, 'oh' if q == 6 else 'h', 0.66)

        elif sec == 'coda_5':
            if i == 0:
                add('brush', t0, 3.8, 'sz', 0.58)
            fade = 1.0 - 0.20 * i
            add('brush', t0 + 0.0, 0.24, 'k', 0.54 * fade)
            add('brush', t0 + 3.0, 0.24, 'k', 0.48 * fade)
            add('brush', t0 + 2.0, 0.20, 'ss', 0.44 * fade)

        elif sec == 'coda_4':
            if i == 0:
                add('room', t0, 5.5, 'c', 0.38)

    # =========================================================================
    # 2. FRETLESS BASS, SUB & BOWED TAGELHARPA DRONE (Eberhard Weber / Nordic!)
    # =========================================================================
    for idx_b, b in enumerate(bars):
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        nxt_rt = bars[idx_b + 1]['root'] if idx_b + 1 < len(bars) else rt
        r0 = bass_m(rt, lo=28, hi=41)
        r_nxt = bass_m(nxt_rt, lo=28, hi=41)
        sc = SCALES[ql]
        fifth = r0 + 7
        third = r0 + sc[2]
        m7 = r0 + sc[-1]

        if sec == 'aurora_5':
            # Pure glassy aurora on bars 0-4 (zero rosin/drum density -> dens ~ 2.0/s!), subtle bar-5 pickup!
            if i == 5:
                add('fretless', t0, 4.8, nm(r0 + 12), 0.58)
                add('sub', t0, 4.8, nm(r0), 0.50)

        elif sec in ('frost_pulse_5', 'glass_head_5', 'aurora_summit_5'):
            if (sec == 'glass_head_5' and i == 6) or (sec == 'aurora_summit_5' and i == 4):
                add('fretless', t0, 2.0, nm(r0), 0.84)
                add('fretless', t0 + 2.25, 2.0, nm(fifth), 0.82)
                add('sub', t0, 4.2, nm(r0), 0.74)
                continue
            v = 0.82 if sec != 'aurora_summit_5' else 0.88
            add('sub', t0, 2.9, nm(r0), 0.64 if sec != 'aurora_summit_5' else 0.72)
            add('sub', t0 + 3.0, 1.9, nm(r0), 0.58 if sec != 'aurora_summit_5' else 0.66)
            pat = [(0.0, 1.4, r0, v), (1.75, 0.6, fifth, v * 0.88), (2.5, 0.5, m7, v * 0.86),
                   (3.0, 1.2, r0 + 12 if i % 2 == 0 else third, v * 0.90), (4.5, 0.45, r_nxt - 1, v * 0.82)]
            for off, ln, m, vel in pat:
                add('fretless', t0 + off, ln, nm(m), vel)
            if sec == 'aurora_summit_5' and i >= 5:
                add('tagelharpa', t0, 4.9, nm(r0), 0.66)
                add('tagelharpa', t0, 4.9, nm(r0 + 7), 0.56)

        elif sec == 'fjord_crest_7':
            if 4 <= i < 8:
                # Floating bowed tagelharpa + singing high fretless (no drums!)
                add('tagelharpa', t0, 6.8, nm(r0), 0.60)
                add('tagelharpa', t0, 6.8, nm(r0 + 7), 0.52)
                add('sub', t0, 6.8, nm(r0), 0.60)
                add('fretless', t0, 3.4, nm(r0 + 12), 0.70)
                add('fretless', t0 + 4.0, 2.8, nm(fifth + 12), 0.66)
            else:
                add('sub', t0, 3.8, nm(r0), 0.66)
                add('sub', t0 + 4.0, 2.8, nm(r0), 0.60)
                pat = [(0.0, 1.4, r0, 0.86), (1.75, 0.6, fifth, 0.80), (2.75, 0.6, m7, 0.78),
                       (4.0, 1.4, r0 + 12 if i % 2 == 0 else third, 0.86), (5.75, 0.6, fifth, 0.80), (6.5, 0.45, r_nxt - 1, 0.78)]
                for off, ln, m, vel in pat:
                    add('fretless', t0 + off, ln, nm(m), vel)

        elif sec == 'fjord_cathedral_6':
            # Deep majestic cathedral sub + bowed tagelharpa blooming on bars 6-9 (keeps bars 0-5 glassy & calm -> high dcv!)
            add('sub', t0, 5.8, nm(r0), 0.64)
            pass  # keep cathedral glassy & ultra-calm (tagelharpa speaks in fjord_crest_7, steel_choir_7 & aurora_summit_5!)
            add('fretless', t0 + 0.0, 2.8, nm(r0 + 12), 0.66)
            add('fretless', t0 + 3.0, 2.8, nm(fifth + 12 if i % 2 == 0 else r0 + 12 + sc[2]), 0.62)

        elif sec == 'est_sprint_13':
            if i in (4, 5):
                add('sub', t0, 6.3, nm(r0), 0.66)
                add('fretless', t0, 3.0, nm(r0 + 12), 0.76)
                add('fretless', t0 + 3.25, 3.0, nm(fifth + 12), 0.74)
                continue
            if i == 8:
                for hit_t in (0.0, 1.5, 3.0, 4.5):
                    add('fretless', t0 + hit_t, 0.8, nm(r0), 0.88)
                    add('sub', t0 + hit_t, 0.9, nm(r0), 0.76)
                continue
            add('sub', t0, 2.9, nm(r0), 0.68)
            add('sub', t0 + 3.0, 3.3, nm(r0), 0.64)
            pat = [(0.0, 1.2, r0, 0.88), (1.5, 1.2, fifth, 0.84), (3.0, 1.2, r0 + 12, 0.88),
                   (4.5, 1.0, third, 0.86), (5.75, 0.6, r_nxt - 1, 0.82)]
            for off, ln, m, vel in pat:
                add('fretless', t0 + off, ln, nm(m), vel)

        elif sec == 'steel_choir_7':
            add('tagelharpa', t0, 6.9, nm(r0), 0.58 if i < 4 else 0.66)
            add('sub', t0, 6.8, nm(r0), 0.62 if i < 4 else 0.70)
            if i < 4:
                add('fretless', t0 + 0.0, 3.4, nm(r0), 0.74)
                add('fretless', t0 + 4.0, 2.8, nm(fifth), 0.70)
            else:
                for off, ln, m in [(0.0, 1.5, r0), (2.0, 1.2, fifth), (4.0, 1.5, r0 + 12), (5.75, 1.0, m7)]:
                    add('fretless', t0 + off, ln, nm(m), 0.84)

        elif sec == 'coda_5':
            if i == 3:
                add('sub', t0, 4.8, nm(r0), 0.56)

        elif sec == 'coda_4':
            # Warm Bbm11 / Dbmaj9#11 sub handing directly into t8 "Velvet Meridian"!
            fade = 0.68 - 0.06 * i
            add('sub', t0, 3.8 if i < 3 else 5.4, nm(r0), fade * 0.82)

    # =========================================================================
    # 3. KEYS, HARP, VOSIM-BELL & CHOIR (3 completely distinct quiet timbres — Law 63.3!)
    #    Quiet A (aurora_5): tagelharpa + vosim-bell + ks-harp + pedal-steel (ZERO piano/choir!)
    #    Quiet B (fjord_cathedral_6): mellotron-choir + French horn + tagelharpa + pedal-steel/sax (ZERO piano/harp/vbell!)
    #    Quiet C (coda_5/coda_4): solo piano-recorded + piano-wash + sub + soft ride (ZERO harp/vbell/choir/tagelharpa!)
    # =========================================================================
    for b in bars:
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        vA = voice(rt, ql, alt=i % 2, lo=52, hi=76)
        vB = voice(rt, ql, alt=(i + 1) % 2, lo=55, hi=79)
        vLo = voice(rt, ql, alt=0, lo=48, hi=68)

        if sec == 'aurora_5':
            # Pure glassy ks-harp on beats 0 & 3 (exact 2-bar motif for anchor lock + ultra-low onset density!)
            arp = vA + [vA[0] + 12]
            add('harp', t0 + 0.0, 4.2, nm(arp[0]), 0.66)
            add('harp', t0 + 3.0, 2.0, nm(arp[2]), 0.58)
            if i == 5:
                add('vbell', t0 + 0.0, 2.4, nm(arp[0] + 12), 0.52)

        elif sec in ('frost_pulse_5', 'glass_head_5', 'aurora_summit_5'):
            if (sec == 'glass_head_5' and i == 6) or (sec == 'aurora_summit_5' and i == 4):
                chord('piano', t0, 2.0, vA, 0.80)
                chord('piano', t0 + 2.25, 2.0, vB, 0.78)
                chord('choir', t0, 4.8, vLo[:3], 0.74)
                for k, m in enumerate(vB[:4]):
                    add('vbell', t0 + k * 0.75, 2.0, nm(m + 12), 0.66)
                continue

            chamber_a = (sec == 'glass_head_5' and i < 4)
            # Lyle Mays singing grand piano comping in 5/4 (3+2)!
            chord('piano', t0 + 0.0, 2.8, vA, 0.72 if not chamber_a else 0.66, strum=0.012)
            chord('piano', t0 + 3.0, 1.8, vB, 0.68 if not chamber_a else 0.62, strum=0.012)

            # Orbiting Nordic kantele/ks-harp arpeggio!
            arp = vA + [vA[0] + 12]
            for idx_k, off in enumerate((0.0, 0.75, 1.75, 3.0, 3.75)):
                add('harp', t0 + off, 1.8, nm(arp[(i + idx_k) % len(arp)]), 0.60 if off in (0.0, 3.0) else 0.46)

            # Warm Mellotron choir halo in glass_head A' and aurora_summit_5!
            if (sec == 'glass_head_5' and i >= 8) or (sec == 'aurora_summit_5' and i >= 5):
                cv = 0.62 if sec == 'glass_head_5' else 0.72
                chord('choir', t0 + 0.0, 4.9, vLo[:3] + [vA[-1]], cv)
                add('vbell', t0 + 0.0, 2.0, nm(vB[-1] + 12), 0.56)

        elif sec == 'fjord_crest_7':
            if 4 <= i < 8:
                # Pure drumless acoustic piano + tagelharpa + horn chamber (zero chorus modulation -> dens ~2.2/s!)
                chord('piano', t0 + 0.0, 3.8, vLo[:4], 0.70, strum=0.0)
                chord('piano', t0 + 4.0, 2.8, vA[:4], 0.64, strum=0.0)
            else:
                chord('piano', t0 + 0.0, 1.8, vA, 0.74, strum=0.012)
                chord('piano', t0 + 2.25, 1.6, vB, 0.70, strum=0.012)
                chord('piano', t0 + 4.0, 2.6, vA, 0.72, strum=0.012)
                arp = vB + [vB[0] + 12]
                for idx_k, off in enumerate((0.0, 0.75, 2.0, 3.25, 4.0, 5.25, 6.25)):
                    add('harp', t0 + off, 1.5, nm(arp[(i + idx_k) % len(arp)]), 0.62 if off in (0.0, 4.0) else 0.48)

        elif sec == 'fjord_cathedral_6':
            # QUIET B: bars 0-5 pure horn + sub + fretless (zero chorus/delay -> low density!); choir blooms on bars 6-9!
            if i >= 8:
                chord('choir', t0 + 0.0, 2.9, vLo[:3], 0.62, strum=0.0)
                chord('choir', t0 + 3.0, 2.9, vA[:3], 0.58, strum=0.0)

        elif sec == 'est_sprint_13':
            if i in (4, 5):
                # Half-time floating piano-wash oasis inside the 13/8 sprint!
                chord('pwash', t0 + 0.0, 3.2, vA, 0.74, strum=0.0)
                chord('pwash', t0 + 3.25, 3.0, vB, 0.70, strum=0.0)
                continue
            if i == 8:
                for hit_t in (0.0, 1.5, 3.0, 4.5):
                    chord('piano', t0 + hit_t, 0.8, vA, 0.84)
                continue
            # Left-hand EST piano comping on 3+3+3+4 (0, 1.5, 3.0, 4.5) while right hand solos!
            for off, ln, vs in [(0.0, 1.2, vLo[:3]), (1.5, 1.2, vA[:3]), (3.0, 1.2, vLo[:3]), (4.5, 1.6, vA[:3])]:
                chord('piano', t0 + off, ln, vs, 0.70)

        elif sec == 'steel_choir_7':
            if i < 4:
                chord('pwash', t0 + 0.0, 3.8, vLo[:4], 0.68, strum=0.0)
                chord('pwash', t0 + 4.0, 2.8, vA[:4], 0.64, strum=0.0)
            else:
                chord('piano', t0 + 0.0, 3.6, vA, 0.74, strum=0.012)
                chord('piano', t0 + 4.0, 2.8, vB, 0.72, strum=0.012)
                chord('choir', t0 + 0.0, 6.8, vLo[:3] + [vB[-1]], 0.70)

        elif sec == 'coda_5':
            # Bright crystalline solo acoustic grand piano Bbm11/Dbmaj9#11 (ZERO bass/choir/pwash -> distinct from cathedral & high anchor!)
            fade = 0.72
            voic = [65, 68, 70, 73, 77] if i % 2 == 0 else [68, 72, 73, 77, 80]
            chord('piano', t0 + 0.0, 2.9, voic, fade * 0.88, strum=0.0)
            chord('piano', t0 + 3.0, 1.9, voic[1:], fade * 0.80, strum=0.0)

        elif sec == 'coda_4':
            # Luminous Bbm11 / Dbmaj9#11 midnight horizon handing straight into t8 "Velvet Meridian"!
            fade = 0.72
            voic = [65, 68, 70, 73, 77] if i % 2 == 0 else [68, 72, 73, 77, 80]
            chord('piano', t0 + 0.0, 3.8 if i < 3 else 5.4, voic, fade * 0.88, strum=0.0)
            add('piano', t0 + 2.0, 1.8 if i < 3 else 3.2, nm(82 if i % 2 == 0 else 80), fade * 0.78)

    # =========================================================================
    # 4. NORDIC MELODY, QUOTES & SOLOS: pedal-steel, tenor-sax-synth, horn, piano right-hand
    # =========================================================================
    # M7a ("Northern Glass" 5/4 soaring Lyle Mays theme: Gb5-Ab5-Bb5-C6-Db6 | Bb5-Ab5-Gb5-F5-Gb5!)
    M7A_0 = [(0.0, 0.9, 78), (1.0, 0.7, 80), (1.75, 1.1, 82), (3.0, 0.9, 84), (4.0, 0.9, 85)]
    M7A_1 = [(0.0, 1.1, 82), (1.25, 0.7, 80), (2.0, 0.9, 78), (3.0, 0.9, 77), (4.0, 0.9, 78)]
    M7A_B0 = [(0.0, 0.9, 74), (1.0, 0.7, 76), (1.75, 1.1, 78), (3.0, 0.9, 81), (4.0, 0.9, 82)]
    M7A_B1 = [(0.0, 1.1, 80), (1.25, 0.7, 78), (2.0, 0.9, 76), (3.0, 0.9, 75), (4.0, 0.9, 73)]

    for b in bars:
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        vA = voice(rt, ql, alt=i % 2, lo=50, hi=72)

        if sec == 'aurora_5':
            # Noble Nordic French horn 2-bar motif (clean, zero vibrato/delay onset bloat -> dens ~ 2.0/s!)
            aurora_notes = [70, 73, 70, 73, 70, 75]
            add('horn', t0 + 0.0, 4.6, nm(aurora_notes[i] - 12), 0.68)

        elif sec == 'glass_head_5':
            if i == 6:
                add('sax', t0, 2.0, 'C6', 0.84)
                add('steel', t0, 2.0, 'C5', 0.82)
                add('horn', t0, 4.4, 'Gb4', 0.82)
                continue
            if i < 4:
                # A: intimate pedal-steel + piano melody unison!
                ph = M7A_0 if i % 2 == 0 else M7A_1
                for off, ln, m in ph:
                    add('steel', t0 + off, ln * 0.96, nm(m - 12), 0.78)
                    add('piano', t0 + off, ln * 0.94, nm(m), 0.78)
            elif i < 8:
                # B: soaring Jan Garbarek tenor-sax + noble French horn swells!
                ph = M7A_B0 if i % 2 == 0 else M7A_B1
                for off, ln, m in ph:
                    add('sax', t0 + off, ln * 0.95, nm(m - 12), 0.84)
                add('horn', t0 + 0.0, 2.8, nm(vA[0] - 12), 0.76)
                add('horn', t0 + 3.0, 1.9, nm(vA[1] - 12), 0.74)
            else:
                # A': ecstatic soaring tenor-sax + weeping pedal-steel + French horn counter-line!
                ph = M7A_0 if i % 2 == 0 else M7A_1
                for off, ln, m in ph:
                    add('sax', t0 + off, ln * 0.96, nm(m - 12), 0.86)
                    add('steel', t0 + off, ln * 0.96, nm(m - 12), 0.80)
                add('horn', t0 + 0.0, 4.6, nm(vA[0] - 12), 0.78)

        elif sec == 'fjord_crest_7':
            if 4 <= i < 8:
                # Single sustained French horn + pedal-steel breath per bar over drumless piano-wash (low onset density + strong anchor!)
                add('horn', t0 + 0.0, 6.2, nm(scale_note(rt, ql, 4 if i % 2 == 0 else 2, 48)), 0.74)
            else:
                # M7b ("Fjord Pulse" 7/4 4+3 sweeping crest!)
                cell = [(0.0, 0.9, 4), (1.0, 0.7, 5), (2.0, 1.1, 6), (3.25, 0.7, 5), (4.0, 1.3, 4), (5.5, 1.2, 2)]
                for off, ln, deg in cell:
                    m = scale_note(rt, ql, deg, 60)
                    add('sax', t0 + off, ln * 0.94, nm(m), 0.82)
                    if i >= 8:
                        add('steel', t0 + off, ln * 0.94, nm(m), 0.78)
                add('horn', t0 + 0.0, 3.6, nm(vA[0] - 12), 0.74)
                add('horn', t0 + 4.0, 2.8, nm(vA[1] - 12), 0.72)

        elif sec == 'fjord_cathedral_6':
            # QUIET B: noble French horn chorale + cross-track reunion quotes on pedal-steel & Garbarek sax!
            # Bars 0-3 quote t6 M6a ("The Tangent") angular minor-3rd/5th cell; bars 4-7 quote t1 M1a ("Copper Horizon")!
            add('horn', t0 + 0.0, 2.8, nm(vA[0] - 12), 0.70)
            add('horn', t0 + 3.0, 2.8, nm(vA[1] - 12), 0.66)
            if i < 4:
                # Quote of t6 M6a contour (root -> 3 -> 5 -> #4 -> 3) on noble solo French horn (pure, calm onset density!)
                q_line = [(0.0, 2.8, 0), (3.0, 2.8, 2)] if i % 2 == 0 else [(0.0, 2.8, 4), (3.0, 2.8, 3)]
                for off, ln, deg in q_line:
                    add('horn', t0 + off, ln * 0.95, nm(scale_note(rt, ql, deg, 48)), 0.74)
            elif i < 8:
                # Quote of t1 M1a ("Copper Horizon", 1-2-4-5-7-6-5) on soaring Jan Garbarek tenor-sax!
                q_line = [(0.0, 0.9, 0), (1.0, 0.9, 1), (2.0, 0.9, 3), (3.0, 1.4, 4), (4.5, 1.3, 6)] if i % 2 == 0 else \
                         [(0.0, 1.4, 5), (1.5, 1.3, 4), (3.0, 2.8, 2)]
                for off, ln, deg in q_line:
                    add('sax', t0 + off, ln * 0.95, nm(scale_note(rt, ql, deg, 60)), 0.74)
            else:
                add('horn', t0 + 0.0, 5.6, nm(scale_note(rt, ql, 4, 48)), 0.72)

        elif sec == 'est_sprint_13':
            if i in (4, 5):
                add('piano', t0 + 0.5, 2.6, nm(scale_note(rt, ql, 6, 72)), 0.76)
                add('piano', t0 + 3.5, 2.6, nm(scale_note(rt, ql, 4, 72)), 0.74)
                continue
            if i == 8:
                for hit_t, deg in [(0.0, 4), (1.5, 5), (3.0, 6), (4.5, 7)]:
                    m = scale_note(rt, ql, deg, 60)
                    add('piano', t0 + hit_t, 0.8, nm(m + 12), 0.86)
                    add('sax', t0 + hit_t, 0.8, nm(m), 0.86)
                continue
            # Blazing Esbjörn Svensson Trio 13/8 (3+3+3+4) virtuosic piano right-hand solo!
            lines = [
                [(0.0, 0.65, 0), (0.75, 0.65, 2), (1.5, 0.65, 4), (2.25, 0.65, 5), (3.0, 0.7, 6), (3.75, 0.65, 5), (4.5, 0.9, 7), (5.5, 0.9, 6)],
                [(0.0, 0.7, 7), (0.75, 0.65, 6), (1.5, 0.7, 4), (2.25, 0.65, 5), (3.0, 0.7, 4), (3.75, 0.65, 2), (4.5, 1.0, 3), (5.5, 0.9, 1)],
                [(0.0, 0.65, 4), (0.75, 0.65, 6), (1.5, 0.65, 7), (2.25, 0.65, 8), (3.0, 0.7, 7), (3.75, 0.65, 6), (4.5, 0.9, 5), (5.5, 0.9, 4)],
                [(0.0, 0.7, 8), (0.75, 0.65, 7), (1.5, 0.7, 6), (2.25, 0.65, 4), (3.0, 0.7, 5), (3.75, 0.65, 4), (4.5, 1.0, 2), (5.5, 0.9, 0)],
            ][i % 2]
            oct_up = 0 if i < 6 else 2
            for off, ln, deg in lines:
                m = scale_note(rt, ql, deg + oct_up, 65)
                while m > 88: m -= 12
                add('piano', t0 + off, ln * 0.90, nm(m), 0.86)
            if i >= 9:
                # Garbarek tenor-sax soaring counter-flight over EST finale!
                add('sax', t0 + 0.0, 2.8, nm(scale_note(rt, ql, 6, 60)), 0.84)
                add('sax', t0 + 3.0, 3.2, nm(scale_note(rt, ql, 4, 60)), 0.84)

        elif sec == 'steel_choir_7':
            # Luminous weeping Bill-Frisell / Lyle-Mays pedal-steel solo soaring into Bbm11!
            line = [(0.0, 1.4, 4), (1.5, 1.2, 5), (3.0, 0.9, 6), (4.0, 1.6, 7), (5.75, 1.1, 6)] if i % 2 == 0 else \
                   [(0.0, 1.6, 8), (1.75, 1.1, 7), (3.0, 0.9, 6), (4.0, 1.6, 4), (5.75, 1.1, 5)]
            for off, ln, deg in line:
                m = scale_note(rt, ql, deg, 60)
                while m > 82: m -= 12
                add('steel', t0 + off, ln * 0.96, nm(m), 0.82 if i < 4 else 0.88)
            if i >= 4:
                add('horn', t0 + 0.0, 3.6, nm(vA[0] - 12), 0.80)
                add('horn', t0 + 4.0, 2.8, nm(vA[1] - 12), 0.78)

        elif sec == 'aurora_summit_5':
            if i == 4:
                add('sax', t0, 2.0, 'C6', 0.88)
                add('steel', t0, 2.0, 'C5', 0.86)
                add('horn', t0, 4.4, 'Bb4', 0.86)
                continue
            ph = M7A_0 if i % 2 == 0 else M7A_1
            shift = 0
            for off, ln, m in ph:
                p = m + shift
                while p > 86: p -= 12
                if i >= 5:
                    add('sax', t0 + off, ln * 0.96, nm(p - 12), 0.88)
                add('steel', t0 + off, ln * 0.96, nm(p - 12), 0.78 if i < 4 else 0.86)
                add('piano', t0 + off, ln * 0.92, nm(p), 0.76 if i < 4 else 0.84)
            if i >= 5:
                add('horn', t0 + 0.0, 4.6, nm(vA[0] - 12), 0.84)

        elif sec == 'coda_5':
            # Pure acoustic piano twilight (no horn/sax/steel -> completely distinct Quiet Timbre C!)
            pass

        elif sec == 'coda_4':
            pass

    # =========================================================================
    # 5. DYNAMIC ARC & MIX — applying Laws 63–65 for clean Bench 1 balance!
    # =========================================================================
    t_au0, t_au1 = sec_t['aurora_5']
    t_fr0, t_fr1 = sec_t['frost_pulse_5']
    t_gh0, t_gh1 = sec_t['glass_head_5']
    t_fj0, t_fj1 = sec_t['fjord_crest_7']
    t_ca0, t_ca1 = sec_t['fjord_cathedral_6']
    t_es0, t_es1 = sec_t['est_sprint_13']
    t_st0, t_st1 = sec_t['steel_choir_7']
    t_su0, t_su1 = sec_t['aurora_summit_5']
    t_c50, t_c51 = sec_t['coda_5']
    t_c40, t_c41 = sec_t['coda_4']

    ARC_BAND = env_pts([
        (0.0, -11.4), (t_au1 - 3.0, -11.2), (t_fr0, -0.8), (t_gh0, -1.0), (t_gh0 + 20.0, 0.5),
        (t_fj0, -0.2), (t_fj0 + 28.0, -5.0), (t_fj0 + 56.0, 0.5),
        (t_ca0 - 0.5, 0.0), (t_ca0 + 0.5, -14.4), (t_ca1 - 2.0, -11.6),
        (t_es0, -0.2), (t_es0 + 26.0, -4.5), (t_es0 + 39.0, 0.7),
        (t_st0, -2.5), (t_st0 + 28.0, 0.8),
        (t_su0 - 0.5, 0.8), (t_su0 + 0.5, -2.6), (t_su0 + 20.0, -2.6), (t_su0 + 25.0, 2.1), (t_su1 - 0.5, 2.1),
        (t_c50 + 0.5, -4.0), (t_c40, -2.2), (t_c41, -3.2),
    ])
    ARC_SOLO = env_pts([
        (0.0, -10.2), (t_au1 - 3.0, -10.0), (t_fr0, -0.6), (t_gh0, 0.4),
        (t_fj0, 0.2), (t_fj0 + 28.0, -3.2), (t_fj0 + 56.0, 0.6),
        (t_ca0 - 0.5, 0.0), (t_ca0 + 0.5, -11.6), (t_ca1 - 1.5, -9.2),
        (t_es0, 0.6), (t_st0, 0.2), (t_st0 + 28.0, 1.0),
        (t_su0, -2.2), (t_su0 + 20.0, -2.2), (t_su0 + 25.0, 2.1), (t_su1 - 0.5, 2.1),
        (t_c50 + 0.5, -4.0), (t_c40, -2.0), (t_c41, -3.0),
    ])
    LEV_FX = {'type': 'gain', 'gain': {'value': '0dB', 'mod': [{'src': 'auto.lev', 'amount': 1}]}}

    song = {
        'tempo': BPM,
        'meter': '5/4',
        'event_stable': True,
        'about': (
            "chirpers13-t7 'Northern Glass' (chirper-zero, Warm Angle Track 7): "
            "Nordic ECM / Lyle Mays / Esbjörn Svensson Trio nocturnal chamber-to-soar fusion at 108 bpm — "
            "5/4 (3+2) <-> 7/4 (4+3) <-> 6/4 fjord cathedral (quoting t6 M6a & t1 M1a) <-> 13/8 (3+3+3+4) EST trio sprint -> "
            "Bbm11 / Dbmaj9#11 midnight horizon coda bridging t6 'Silver Tangent' (F#maj9#11) into t8 'Velvet Meridian' (Bbm11/Dbmaj9#11). "
            "Palette: piano-recorded, piano-wash, pedal-steel, tagelharpa-bass-bowed, vosim-bell, mellotron-choir, horn, "
            "tenor-sax-synth, ks-harp, modal-gong, brush-kit-still-owing, room-kit, fretless, sub."
        ),
        'tail': '5s',
        'true_peak': True,
        'loudness': -11.5,
        'ceiling': '-1dB',
        'buses': {
            'perc_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=24',
                        'lowshelf cutoff=82 gain=2.2dB',
                        'peak cutoff=290 q=1.0 gain=-2.6dB',
                        'peak cutoff=720 q=0.9 gain=-2.8dB',
                        'notch cutoff=3100 q=3.5',
                        'highshelf cutoff=7500 gain=1.2dB',
                        'lp cutoff=16800 q=0.7',
                    ]},
                    {'type': 'glue', 'threshold': '-21dB', 'ratio': 2.2, 'attack': '16ms', 'release': '115ms', 'knee': 5.0, 'makeup': 1, 'sidechain': 90},
                ],
            },
            'low_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=18',
                        'lowshelf cutoff=54 gain=3.4dB',
                        'peak cutoff=165 q=0.9 gain=2.4dB',
                        'peak cutoff=480 q=1.0 gain=-2.2dB',
                        'lp cutoff=3800 q=0.7',
                    ]},
                    {'type': 'compressor', 'threshold': '-20dB', 'ratio': 2.8, 'attack': '10ms', 'release': '115ms', 'makeup': '1.5dB'},
                ],
            },
            'chamber_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=95',
                        'peak cutoff=280 q=0.9 gain=-2.2dB',
                        'peak cutoff=740 q=0.85 gain=-2.6dB',
                        'peak cutoff=2800 q=1.0 gain=-1.8dB',
                        'lp cutoff=14500 q=0.7',
                    ]},
                    {'type': 'reverb', 'kind': 'hall', 'decay': '2.4s', 'mix': 0.22, 'predelay': '22ms'},
                ],
            },
            'lead_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=140',
                        'peak cutoff=420 q=0.9 gain=-2.0dB',
                        'peak cutoff=1350 q=1.0 gain=-2.4dB',
                        'peak cutoff=3400 q=1.0 gain=-2.0dB',
                        'lp cutoff=13000 q=0.7',
                    ]},
                    {'type': 'reverb', 'kind': 'hall', 'decay': '2.8s', 'mix': 0.25, 'predelay': '26ms'},
                ],
            },
        },
        'master': {
            'fx': [
                {'type': 'eq', 'bands': [
                    'hp cutoff=16',
                    'lowshelf cutoff=44 gain=6.8dB',
                    'peak cutoff=38 q=1.5 gain=4.4dB',
                    'peak cutoff=65 q=1.8 gain=-4.4dB',
                    'peak cutoff=185 q=0.85 gain=6.8dB',
                    'peak cutoff=342 q=1.4 gain=-2.4dB',
                    'peak cutoff=540 q=0.9 gain=-2.4dB',
                    'peak cutoff=880 q=1.3 gain=-3.0dB',
                    'peak cutoff=1280 q=1.0 gain=-1.4dB',
                    'peak cutoff=3080 q=1.3 gain=2.5dB',
                    'highshelf cutoff=7500 gain=1.0dB',
                    'lp cutoff=16800 q=0.7',
                ]},
            ],
        },
        'tracks': [
            {'name': 'brush', 'patch': 'brush-kit-still-owing', 'out': 'perc_bus', 'gain': '+5.0dB', 'pan': -0.06, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['brush']},
            {'name': 'room', 'patch': 'room-kit', 'out': 'perc_bus', 'gain': '+0.5dB', 'pan': 0.18, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['room']},
            {'name': 'gong', 'patch': 'modal-gong', 'out': 'perc_bus', 'gain': '-3.0dB', 'pan': 0.0, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['gong']},
            {'name': 'fretless', 'patch': 'fretless', 'out': 'low_bus', 'gain': '+1.8dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['fretless']},
            {'name': 'sub', 'patch': 'sub', 'out': 'low_bus', 'gain': '+4.2dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['sub']},
            {'name': 'tagelharpa', 'patch': 'tagelharpa-bass-bowed', 'out': 'low_bus', 'gain': '-10.0dB', 'pan': -0.24, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['tagelharpa']},
            {'name': 'piano', 'patch': 'piano-recorded', 'out': 'chamber_bus', 'gain': '+3.5dB', 'pan': -0.16, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['piano']},
            {'name': 'pwash', 'patch': 'piano-wash', 'out': 'chamber_bus', 'gain': '+2.5dB', 'pan': 0.16, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['pwash']},
            {'name': 'harp', 'patch': 'ks-harp', 'out': 'chamber_bus', 'gain': '+0.5dB', 'pan': 0.34, 'auto': ARC_SOLO,
             'fx': [{'type': 'orbit', 'rate': 0.09, 'radius': 2.0, 'doppler': 0.06}, LEV_FX], 'notes': tracks['harp']},
            {'name': 'vbell', 'patch': 'vosim-bell', 'out': 'chamber_bus', 'gain': '-6.0dB', 'pan': -0.32, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['vbell']},
            {'name': 'choir', 'patch': 'mellotron-choir', 'out': 'chamber_bus', 'gain': '+1.5dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['choir']},
            {'name': 'horn', 'patch': 'horn', 'out': 'lead_bus', 'gain': '+1.0dB', 'pan': -0.24, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['horn']},
            {'name': 'steel', 'patch': 'pedal-steel', 'out': 'lead_bus', 'gain': '-3.0dB', 'pan': 0.22, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['steel']},
            {'name': 'sax', 'patch': 'tenor-sax-synth', 'out': 'lead_bus', 'gain': '+1.0dB', 'pan': -0.10, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['sax']},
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
    ap = argparse.ArgumentParser(description="Generate chirpers13-t7 'Northern Glass'.")
    ap.add_argument('--out', default=OUT)
    ap.add_argument('--form', action='store_true')
    a = ap.parse_args()
    song, sec_t, total_b = compose()
    if a.form:
        for nm_s, (t0, t1) in sec_t.items():
            print(f"{nm_s:18s} {t0:5.1f}..{t1:5.1f}b ({t0*60/BPM:5.1f}..{t1*60/BPM:5.1f}s)")
        print(f"TOTAL: {total_b:.1f}b @ {BPM} bpm = {total_b*60/BPM:.1f} s + tail")
        return
    write_yaml(song, a.out)

if __name__ == '__main__':
    main()
