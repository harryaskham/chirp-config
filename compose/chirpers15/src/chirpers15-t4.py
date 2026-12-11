#!/usr/bin/env python3
"""Generate chirpers15-t4 v1: 'Tin-Roof Seance' (Crooked Wax, live z115 pin efd14ad5, ZERO vocals).

Instrumental wonky UK hip-hop in the High Focus / GhostTown tradition:
- Distinct tonality & palette from t1 (Fm), t2 (C#m), t3 (B Dor), t5 (D Hung Min):
  - Key: Eb Dorian / Bb Minor-9th / Ab Hungarian-Minor switch-up / G Minor-6th rainstorm.
  - Tempo & meter: 80 bpm (6/8 intro/outro) -> 80 bpm (4/4 Verse A & Hook B/B') -> 70 bpm (5/4 Tin-Roof Breakdown C) -> 90 bpm (4/4 Brighton Crate-Flip D).
  - Fresh lead ensemble: archtop (gibsonl5 + tricone) through polytone/deco, epiano (cp70 + pianet) through mirage/sde3000, archipelago (sasando + gambang) raindrop chimes through afterneath, ragastring (esraj + rubab) through nagra tape, andean (moxeno) wooden bass-pipes, earlykeys (lautenwerck) + medstring (battente) quoting t5's Bramble Brass Hook transposed into Ab Hungarian Minor in Switch-Up D, plus non-vocal scratch (rhodes/horn) cuts.
- Strictly ZERO vocals (no voice/choir/talkbox/fresh-scratch layers).
"""
import json, pathlib, sys


def rest(beats):
    out = []
    rem = float(beats)
    while rem >= 4.0 - 1e-9:
        out.append("r/4b")
        rem -= 4.0
    if rem > 1e-6:
        out.append(f"r/{rem:.4f}b".rstrip("0").rstrip("."))
    return " ".join(out) + (" " if out else "")


def fmt_b(x):
    s = f"{x:.4f}".rstrip("0").rstrip(".")
    return f"{s}b"


def seq_from_events(events, total_beats):
    ev = sorted(events, key=lambda e: e[0])
    toks = []
    cur = 0.0
    for st, du, note, vel in ev:
        if st > cur + 1e-5:
            toks.append(rest(st - cur).strip())
            cur = st
        dur = min(du, total_beats - cur)
        if dur <= 1e-5:
            continue
        toks.append(f"{note}/{fmt_b(dur)}@{vel:.2f}")
        cur += dur
    if total_beats > cur + 1e-5:
        toks.append(rest(total_beats - cur).strip())
    return " ".join(t for t in toks if t) + " "


def make_kick_80(bars, heavy=False):
    ev = []
    for b in range(bars):
        o = b * 4.0
        ev.append((o + 0.00, 0.44, "C2", 0.94))
        ev.append((o + 0.75, 0.25, "C2", 0.74))  # crisp MPC 16th-note pickup kick
        if b % 2 == 1:
            ev.append((o + 1.75, 0.25, "C2", 0.78))
        ev.append((o + 2.00, 0.44, "C2", 0.88))
        if heavy or b % 2 == 0:
            ev.append((o + 2.75, 0.25, "C2", 0.80))
        if b % 4 == 3:
            ev.append((o + 3.75, 0.25, "C2", 0.84))
    return seq_from_events(ev, bars * 4.0)


def make_snare_80(bars, dense=False):
    ev = []
    for b in range(bars):
        o = b * 4.0
        ev.append((o + 1.00, 0.34, "D2", 0.92))
        if dense or b % 2 == 1:
            ev.append((o + 1.75, 0.22, "D2", 0.64))
        if b % 4 == 2:
            ev.append((o + 2.25, 0.22, "D2", 0.58))
        ev.append((o + 3.00, 0.36, "D2", 0.92))
        if b % 2 == 1:
            ev.append((o + 3.75, 0.24, "D2", 0.72))
    return seq_from_events(ev, bars * 4.0)


def make_hats_80(bars, open_accent=False):
    ev = []
    for b in range(bars):
        o = b * 4.0
        # Classic J-Dilla / GhostTown crisp 16th-note boom-bap hi-hat skips
        steps = [0.00, 0.25, 0.50, 0.75, 1.00, 1.50, 1.75, 2.00, 2.25, 2.50, 2.75, 3.00, 3.50, 3.75]
        for idx, s in enumerate(steps):
            if b % 4 == 0 and s in (0.25, 2.25):
                continue
            if b % 4 == 2 and s in (1.75, 2.25):
                continue
            is_open = (s == 3.75 and (open_accent or b % 2 == 0)) or (s == 1.75 and b % 4 == 3)
            note = "A#2" if is_open else "F#2"
            vel = 0.86 if is_open else (0.76 if (s * 2) % 1 == 0 else 0.62)
            ev.append((o + s, 0.24 if is_open else 0.18, note, vel))
    return seq_from_events(ev, bars * 4.0)


def make_riq_rain(bars):
    ev = []
    for b in range(bars):
        o = b * 4.0
        for idx, s in enumerate([0.25, 0.75, 1.75, 2.25, 2.75, 3.75]):
            if (b + idx) % 2 == 0:
                ev.append((o + s, 0.22, "Bb4" if idx % 2 == 0 else "Eb5", 0.78))
    return seq_from_events(ev, bars * 4.0)


def make_switch_kick_90(bars):
    ev = []
    for b in range(bars):
        o = b * 4.0
        ev.append((o + 0.00, 0.44, "C2", 0.92))
        ev.append((o + 1.54, 0.34, "C2", 0.80))
        ev.append((o + 2.02, 0.44, "C2", 0.88))
        if b % 2 == 1:
            ev.append((o + 2.74, 0.32, "C2", 0.76))
            ev.append((o + 3.50, 0.34, "C2", 0.80))
        else:
            ev.append((o + 3.44, 0.34, "C2", 0.74))
    return seq_from_events(ev, bars * 4.0)


# Section map (272 beats total, ~205 s):
# Intro       :   0.. 24 (24b =  8 bars of 3/4 [6/8 feel] @ 80 bpm, Eb Dorian)
# Verse A     :  24.. 80 (56b = 14 bars of 4/4 @ 80 bpm, Eb Dorian)
# Hook B      :  80..120 (40b = 10 bars of 4/4 @ 80 bpm, Eb Dorian — EXACT repeat in Hook B')
# Seance C    : 120..155 (35b =  7 bars of 5/4 @ 70 bpm, G Minor-6th rainstorm)
# Switch-Up D : 155..203 (48b = 12 bars of 4/4 @ 90 bpm, Ab Hungarian Minor — quotes t5!)
# Hook B'     : 203..243 (40b = 10 bars of 4/4 @ 80 bpm, Eb Dorian — EXACT repeat of Hook B)
# Outro A'    : 243..272 (29b @ 80 bpm, Eb Dorian — hushed drumless seance fade)

# 1. Sub-Sine (deep 38..62 Hz)
DEEP_A_56 = (
    "Eb1/2b@0.88 r/2b Db1/2b@0.82 C1/2b@0.84 "
    "F1/2b@0.86 r/2b Bb0/2b@0.82 C1/2b@0.82 "
) * 3 + "Eb1/2b@0.88 r/2b Bb0/4b@0.82 "
DEEP_B_40 = "Eb1/2b@0.90 Gb1/2b@0.84 F1/2b@0.88 Bb0/2b@0.86 " * 5
DEEP_C_35 = "G1/5b@0.50 Eb1/5b@0.48 D1/5b@0.50 C1/5b@0.48 F1/5b@0.46 Eb1/5b@0.44 D1/5b@0.40 "
DEEP_D_48 = "Ab1/2b@0.88 B1/2b@0.84 E1/2b@0.86 Eb1/2b@0.86 " * 6
DEEP_OUT_29 = "Eb1/4b@0.64 r/4b Db1/4b@0.54 r/4b C1/4b@0.44 r/4b Eb1/2b@0.30 r/3b "

# 2. REDDI / RS124 P-Bass
BASS_A_56 = (
    "Eb2/1.5b@0.88 r/0.5b Eb2/1.5b@0.82 Bb1/0.5b@0.80 "
    "Db2/1.5b@0.86 r/0.5b C2/1.5b@0.84 F1/0.5b@0.78 "
    "Eb2/1.5b@0.88 r/0.5b F2/1.5b@0.84 Eb2/0.5b@0.80 "
    "Ab1/1.5b@0.88 r/0.5b Bb1/2b@0.86 "
) * 3 + (
    "Eb2/1.5b@0.88 r/0.5b F2/1.5b@0.84 Eb2/0.5b@0.80 "
    "Ab1/1.5b@0.88 r/0.5b Bb1/2b@0.86 "
)
BASS_B_40 = (
    "Eb2/1.5b@0.90 r/0.5b Gb2/1b@0.84 F2/1b@0.86 "
    "Db2/1.5b@0.88 r/0.5b Bb1/1.5b@0.88 C2/0.5b@0.80 "
) * 5
BASS_D_48 = (
    "Ab1/1.5b@0.90 Eb2/0.5b@0.82 B1/1b@0.88 Ab1/1b@0.86 "
    "E2/1.5b@0.88 D2/0.5b@0.82 Eb2/1.5b@0.88 G2/0.5b@0.82 "
) * 6

# 3. Tin-Roof Raindrops (Archipelago Sasando + Gambang — Intro, Hook B, Hook B' & Outro)
RAIN_INTRO_24 = (
    "Eb4/0.5b@0.76 Gb4/0.5b@0.70 Bb4/0.5b@0.80 C5/0.5b@0.74 Bb4/0.5b@0.72 F4/0.5b@0.68 "
    "Eb4/0.5b@0.76 F4/0.5b@0.70 Ab4/0.5b@0.78 Gb4/0.5b@0.72 F4/0.5b@0.70 Db4/0.5b@0.66 "
) * 4
RAIN_B_40 = (
    "Eb5/0.60b@0.82 Db5/0.40b@0.74 Bb4/0.60b@0.80 C5/0.40b@0.76 Ab4/1b@0.78 Gb4/1b@0.74 "
    "F4/0.60b@0.80 Eb4/0.40b@0.74 Bb4/0.60b@0.82 Gb4/0.40b@0.74 Db4/1.5b@0.76 r/0.5b "
) * 5
RAIN_OUT_29 = (
    "Eb4/0.5b@0.72 Gb4/0.5b@0.66 Bb4/0.5b@0.74 C5/0.5b@0.68 Bb4/0.5b@0.66 F4/0.5b@0.62 "
    "Eb4/0.5b@0.70 F4/0.5b@0.64 Ab4/0.5b@0.72 Gb4/0.5b@0.64 F4/0.5b@0.62 Db4/0.5b@0.58 "
) * 3 + (
    "Eb4/1b@0.58 Gb4/1b@0.52 Bb4/2b@0.54 "
    "Ab4/1b@0.48 Gb4/1b@0.44 F4/2b@0.42 "
    "Eb4/2b@0.34 r/1b "
)

# 4. Library-Record CP-70 Electric Grand Chords (Intro, Hook B, Hook B' & Outro)
CP70_INTRO_24 = "Eb3,Gb3,Bb3,C4/3b@0.66 Db3,F3,Ab3,C4/3b@0.64 C3,Eb3,Gb3,Bb3/3b@0.64 Bb2,Db3,F3,Ab3/3b@0.62 " * 2
CP70_B_40 = (
    "Eb3,Gb3,Bb3,C4/2b@0.80 F3,Ab3,C4,Eb4/2b@0.78 "
    "Db3,F3,Ab3,C4/2b@0.78 Bb2,Db3,F3,Ab3/2b@0.80 " * 5
)
CP70_OUT_29 = (
    "Eb3,Gb3,Bb3,C4/3b@0.64 Db3,F3,Ab3,C4/3b@0.58 "
    "C3,Eb3,Gb3,Bb3/3b@0.56 Bb2,Db3,F3,Ab3/3b@0.54 "
    "Eb3,Gb3,Bb3,C4/4b@0.48 Db3,F3,Ab3/4b@0.42 Eb3,Gb3,Bb3/4b@0.34 r/5b "
)

# 5. Smoky Gibson L-5 Archtop Jazz-Noir Chops (Verse A & Hook B/B')
L5_A_56 = (
    "r/1b Bb4/0.60b@0.82 C5/0.40b@0.74 Bb4/1b@0.78 Gb4/1b@0.74 "
    "r/1.5b F4/0.60b@0.78 Eb4/0.90b@0.76 Db4/1b@0.72 "
    "r/1b Gb5/0.60b@0.84 F5/0.40b@0.76 Eb5/1b@0.78 Bb4/1b@0.74 "
    "r/1.5b C5/0.60b@0.78 Bb4/0.90b@0.76 Ab4/1b@0.72 "
) * 3 + (
    "r/1b Bb4/0.60b@0.82 C5/0.40b@0.74 Bb4/1b@0.78 Gb4/1b@0.74 "
    "r/1.5b F4/0.60b@0.78 Eb4/0.90b@0.76 Db4/1b@0.72 "
)
L5_B_40 = (
    "Gb5/1b@0.84 F5/0.60b@0.78 Eb5/0.40b@0.76 Db5/1b@0.80 Bb4/1b@0.78 "
    "C5/1b@0.82 Bb4/0.60b@0.76 Ab4/0.40b@0.74 Gb4/1b@0.78 F4/1b@0.76 " * 5
)

# 6. Resonator Tricone Slide & Rubab Counter-Stabs (Verse A & Hook B/B')
RUBAB_A_56 = (
    "r/2.5b Db3/0.5b@0.76 Eb3/2b@0.82 r/3b "
    "r/2b F3/0.5b@0.78 Eb3/1.5b@0.80 Bb2/1.5b@0.76 r/2.5b " * 3
    + "r/2.5b Db3/0.5b@0.76 Eb3/2b@0.82 r/3b "
)
RUBAB_B_40 = (
    "Eb3/1.5b@0.82 Gb3/0.5b@0.76 F3/1b@0.80 Db3/1b@0.76 "
    "C3/1.5b@0.80 Bb2/2.5b@0.82 " * 5
)

# 7. Seance Breakdown C (35b = 7 bars of 5/4 @ 70 bpm, G Minor-6th): Esraj sighs + Moxeno pipes + Gambang drops
SEANCE_ESRAJ_35 = (
    "G4/2b@0.66 Bb4/1.5b@0.62 E4/1.5b@0.64 "
    "D4/2b@0.62 F4/1.5b@0.60 Eb4/1.5b@0.62 "
    "C4/2b@0.60 D4/1.5b@0.58 Bb3/1.5b@0.58 "
    "G4/2b@0.64 A4/1.5b@0.62 F#4/1.5b@0.60 "
    "G4/2.5b@0.62 E4/2.5b@0.58 "
    "Eb4/2.5b@0.60 D4/2.5b@0.58 "
    "C4/2b@0.54 Bb3/3b@0.50 "
)
SEANCE_GAMBANG_35 = (
    "r/1b G4/0.5b@0.58 Bb4/0.5b@0.54 D5/1b@0.58 r/2b "
    "r/1b E4/0.5b@0.56 G4/0.5b@0.52 C5/1b@0.56 r/2b " * 3
    + "r/1b D4/1b@0.52 G4/1b@0.50 r/2b "
)
SEANCE_MOXENO_35 = "G2/5b@0.54 Eb2/5b@0.52 D2/5b@0.54 C2/5b@0.52 F2/5b@0.50 Eb2/5b@0.48 D2/5b@0.46 "

# 8. Switch-Up D (48b @ 90 bpm, Ab Hungarian Minor): Quotes t5's Bramble Brass Hook transposed into Ab Hung Min (Ab-B-D-Eb-E-Eb)!
SWITCH_QUOTE_48 = (
    "Ab4/0.75b@0.82 B4/0.5b@0.76 D5/0.75b@0.84 Eb5/0.5b@0.80 E5/0.75b@0.82 Eb5/0.75b@0.78 "
    "Ab4/0.75b@0.82 G5/0.5b@0.78 E5/0.75b@0.82 Eb5/0.5b@0.78 D5/0.75b@0.80 B4/0.75b@0.76 " * 6
)
SWITCH_PIANET_48 = (
    "Ab3,B3,Eb4/0.75b@0.82 r/0.75b E3,G#3,B3/0.5b@0.78 r/1b Eb3,G3,Bb3/0.5b@0.80 r/0.5b " * 12
)

# 9. Non-vocal Turntable Cuts (ScratchKind::Horn & ScratchKind::Rhodes ONLY — zero vocals)
SCRATCH_TURNS = (
    rest(22) + "Eb3/1b@0.68 Bb2/1b@0.66 "
    + rest(54) + "Eb3/0.5b@0.70 Bb2/0.5b@0.66 Eb3/1b@0.70 "
    + rest(73) + "Ab3/1b@0.68 Eb3/1b@0.66 "
    + rest(46) + "Eb3/0.5b@0.70 Bb2/0.5b@0.68 Eb3/1b@0.70 "
    + rest(69)
)

tracks = [
    # 1. Cellar Sub-Sine through Acetate Dubplate
    {
        "name": "cellar_sub_acetate",
        "patch": {
            "synth": {"layers": ["sine"], "amp": "10ms 0 1 200ms"},
            "fx": [{"type": "archive", "kind": "acetate", "wear": 0.14, "flutter": 0.06, "noise": 0.02, "drive": 0.34, "spread": 0.0, "mix": 0.65}],
        },
        "gain": "-13.5dB",
        "score": rest(24) + DEEP_A_56 + DEEP_B_40 + DEEP_C_35 + DEEP_D_48 + DEEP_B_40 + DEEP_OUT_29,
    },
    # 2. Tube P-Bass through Dibox REDDI + Heatbox Analog Heat + live z118 Dubpre Tubepre
    {
        "name": "reddi_analogheat_tubepre_bass",
        "patch": {
            "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "4ms 0 1 190ms"},
            "fx": [
                {"type": "dibox", "kind": "reddi", "drive": 0.68, "body": 0.72, "air": 0.48, "pad": 0.10, "spread": 0.14, "mix": 0.90},
                {"type": "heatbox", "kind": "analogheat", "drive": 0.60, "cutoff": 0.62, "env_amt": 0.44, "res": 0.46, "spread": 0.18, "mix": 0.84},
                {"type": "dubpre", "kind": "tubepre", "sub": 0.74, "mid": 0.56, "high": 0.52, "drive": 0.58, "sweep": 0.54, "spread": 0.22, "mix": 0.56},
            ],
        },
        "gain": "-9.5dB",
        "score": rest(24) + BASS_A_56 + BASS_B_40 + rest(35) + BASS_D_48 + BASS_B_40 + rest(29),
    },
    # 3. Drunk UK Boom-Bap Kick: live z117 Cratekit ASR-10 dark cavernous UK basement sub-kick
    {
        "name": "boombap_cratekit_asr10",
        "patch": "cratekit-asr10",
        "gain": "-5.5dB",
        "score": rest(24) + make_kick_80(14, False) + make_kick_80(10, True) + rest(35) + make_switch_kick_90(12) + make_kick_80(10, True) + rest(29),
    },
    # 4. Dragged (+0.055b) Vinyl Snare (Cajon through SP-1200 + Vinylsim)
    {
        "name": "boombap_snare_vinylsim",
        "patch": {
            "synth": {"layers": [{"type": "handperc", "handperc": {"kind": "cajon", "snare": 0.92}}], "amp": "1ms 0 1 150ms"},
            "fx": [
                {"type": "dac", "kind": "sp1200", "clock": 0.78, "filter": 0.86, "grit": 0.54, "res": 0.32, "stereo": 0.24, "mix": 0.82},
                {"type": "djfx", "kind": "vinylsim", "depth": 0.56, "rate": 0.38, "tone": 0.84, "drive": 0.44, "spread": 0.24, "mix": 0.76},
            ],
        },
        "gain": "-6.0dB",
        "score": rest(24) + make_snare_80(14, False) + make_snare_80(10, True) + rest(35) + make_snare_80(12, True) + make_snare_80(10, True) + rest(29),
    },
    # 5. Crisp 909 Snare-Crack purely in Hook B, Switch D & exact Hook B'
    {
        "name": "boombap_snare_crack909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 130ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.68, "release": 0.28, "tone": 0.92, "iron": 0.68, "spread": 0.28, "mix": 0.82}],
        },
        "gain": "-7.0dB",
        "score": rest(80) + make_snare_80(10, True) + rest(35) + make_snare_80(12, True) + make_snare_80(10, True) + rest(29),
    },
    # 6. Drunk Swung Crisp Vinyl Hi-Hats (TR-909 crisp air shimmer)
    {
        "name": "boombap_hats_compex909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 110ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.54, "release": 0.24, "tone": 0.96, "iron": 0.62, "spread": 0.36, "mix": 0.60}],
        },
        "gain": "-2.5dB",
        "score": rest(24) + make_hats_80(14, False) + make_hats_80(10, True) + rest(35) + make_hats_80(12, True) + make_hats_80(10, True) + rest(29),
    },
    # 7. Dusty Brass Riq Offbeat Sizzle across Verse A, Hook B, Switch D & Hook B'
    {
        "name": "boombap_riq_rain",
        "patch": "frameperc-riq",
        "gain": "-6.0dB",
        "score": rest(24) + make_riq_rain(14) + make_riq_rain(10) + rest(35) + make_riq_rain(12) + make_riq_rain(10) + rest(29),
    },
    # 8. Tin-Roof Raindrops (Archipelago Sasando through Afterneath cave-tap swarm) — Intro, Hook B/B' & Outro
    {
        "name": "tinroof_sasando_afterneath",
        "patch": {
            "synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "sasando", "sustain": 0.78, "hall": 0.44, "spread": 0.56, "pluck": 0.74, "body": 0.70, "shimmer": 0.68}}], "amp": "4ms 0 1 260ms"},
            "fx": [{"type": "shimmerbox", "kind": "afterneath", "shimmer": 0.56, "decay": 0.58, "tone": 0.74, "mod_rate": 0.46, "spread": 0.54, "mix": 0.48}],
        },
        "gain": "-7.5dB",
        "score": RAIN_INTRO_24 + rest(56) + RAIN_B_40 + rest(83) + RAIN_B_40 + RAIN_OUT_29,
    },
    # 8b. 1872 Schoenhut Toy Piano (`curio`) metallic tin-roof raindrop overtones in Intro, Hook B/B' & Outro
    {
        "name": "tinroof_toypiano_curio",
        "patch": {
            "synth": {"layers": [{"type": "curio", "curio": {"kind": "toypiano", "body": 0.76, "decay": "1.1s", "spread": 0.56, "motion": 0.36, "bend": 0.0, "grit": 0.42}}], "amp": "3ms 0 1 240ms"},
            "fx": [{"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.48, "age": 0.44, "tone": 0.76, "noise": 0.08, "spread": 0.46, "mix": 0.68}],
        },
        "gain": "-13.5dB",
        "score": RAIN_INTRO_24 + rest(56) + RAIN_B_40 + rest(83) + RAIN_B_40 + RAIN_OUT_29,
    },
    # 8c. Live z116 Glassharp wet-finger singing crystal shimmer in Intro, Hook B/B' & Outro
    {
        "name": "tinroof_glassharp_z116",
        "patch": "glassharp-glassharp",
        "gain": "-16.5dB",
        "score": CP70_INTRO_24 + rest(56) + CP70_B_40 + rest(83) + CP70_B_40 + CP70_OUT_29,
    },
    # 8d. Live z117 Nordicfolk Kokle carved Baltic psaltery raindrops in Hook B & exact Hook B'
    {
        "name": "hook_nordicfolk_kokle_z117",
        "patch": "nordicfolk-kokle",
        "gain": "-15.0dB",
        "score": rest(80) + RAIN_B_40 + rest(83) + RAIN_B_40 + rest(29),
    },
    # 9. Library-Record CP-70 Electric Grand Chords (Mirage 8-bit + SDE-3000) — Intro, Hook B/B' & Outro
    {
        "name": "library_cp70_mirage",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "cp70"}}], "amp": "8ms 0 1 300ms"},
            "fx": [
                {"type": "dac", "kind": "mirage", "clock": 0.70, "filter": 0.76, "grit": 0.48, "res": 0.30, "stereo": 0.38, "mix": 0.78},
                {"type": "echobox", "kind": "sde3000", "time": 0.44, "feedback": 0.32, "mod_depth": 0.30, "tone": 0.72, "spread": 0.42, "mix": 0.34},
            ],
        },
        "gain": "-8.0dB",
        "score": CP70_INTRO_24 + rest(56) + CP70_B_40 + rest(83) + CP70_B_40 + CP70_OUT_29,
    },
    # 10. Smoky Gibson L-5 Archtop Jazz-Noir Chops (Polytone + Deco tape wobble) — Verse A & Hook B/B'
    {
        "name": "noir_gibsonl5_deco",
        "patch": {
            "synth": {"layers": [{"type": "archtop", "archtop": {"kind": "gibsonl5", "chamber": 0.76, "sustain": 0.78, "spread": 0.48, "glide": 0.24, "tone": 0.68, "pick": 0.64}}], "amp": "6ms 0 1 260ms"},
            "fx": [
                {"type": "keyamp", "kind": "polytone", "drive": 0.42, "motion": 0.30, "tone": 0.68, "cab": 0.66, "spread": 0.40, "mix": 0.80},
                {"type": "lofibox", "kind": "deco", "wobble": 0.46, "age": 0.44, "tone": 0.76, "noise": 0.10, "spread": 0.42, "mix": 0.74},
            ],
        },
        "gain": "-8.0dB",
        "score": rest(24) + L5_A_56 + L5_B_40 + rest(83) + L5_B_40 + rest(29),
    },
    # 11. Dry Goat-Skin Rubab + Tricone Resonator Stabs (Nagra tape + Altec 436B) — Verse A & Hook B/B'
    {
        "name": "alley_rubab_nagra",
        "patch": {
            "synth": {"layers": [{"type": "ragastring", "ragastring": {"kind": "rubab", "tarab": 0.62, "body": 0.76, "spread": 0.44, "gamaka": 0.42, "jawari": 0.56, "damp": 0.26}}], "amp": "4ms 0 1 240ms"},
            "fx": [
                {"type": "reeldeck", "kind": "nagra", "flux": 0.58, "speed": 0.52, "flutter": 0.38, "bump": 0.56, "spread": 0.36, "mix": 0.78},
                {"type": "limitbox", "kind": "altec436", "drive": 0.60, "release": 0.56, "tone": 0.62, "iron": 0.72, "spread": 0.30, "mix": 0.80},
            ],
        },
        "gain": "-9.0dB",
        "score": rest(24) + RUBAB_A_56 + RUBAB_B_40 + rest(83) + RUBAB_B_40 + rest(29),
    },
    # 12. Metallic Tricone Slide Counter-Shadow purely in Hook B & exact Hook B'
    {
        "name": "hook_tricone_polara",
        "patch": {
            "synth": {"layers": [{"type": "archtop", "archtop": {"kind": "tricone", "chamber": 0.72, "sustain": 0.76, "spread": 0.56, "glide": 0.46, "tone": 0.74, "pick": 0.72}}], "amp": "6ms 0 1 280ms"},
            "fx": [{"type": "shimmerbox", "kind": "polara", "shimmer": 0.52, "decay": 0.60, "tone": 0.68, "mod_rate": 0.42, "spread": 0.54, "mix": 0.54}],
        },
        "gain": "-10.5dB",
        "score": rest(80) + L5_B_40 + rest(83) + L5_B_40 + rest(29),
    },
    # 12b. Live z118 Soundsys Spacehorn & Dubchord + Talkdrum Sabar accents in Hook B, Switch D & exact Hook B'
    {
        "name": "hook_soundsys_spacehorn_z118",
        "patch": "soundsys-spacehorn",
        "gain": "-12.0dB",
        "score": rest(80) + ("D3/4b@0.70 r/16b " * 2) + rest(83) + ("D3/4b@0.70 r/16b " * 2) + rest(29),
    },
    {
        "name": "switch_soundsys_dubchord_z118",
        "patch": "soundsys-dubchord",
        "gain": "-11.5dB",
        "score": rest(155) + ("r/2b Ab3/1.5b@0.74 r/4.5b " * 6) + rest(69),
    },
    {
        "name": "alley_talkdrum_sabar_z118",
        "patch": "talkdrum-sabar",
        "gain": "-11.0dB",
        "score": rest(24) + ("r/3b A2/0.5b@0.70 D3/0.5b@0.74 " * 14) + rest(75) + ("r/3b Eb3/0.5b@0.72 Ab3/0.5b@0.74 " * 12) + rest(69),
    },
    # 13. Seance Breakdown C (70 bpm 5/4, G Minor-6th): Weeping Esraj sighs through Shallow Water
    {
        "name": "seance_esraj_shallowwater",
        "patch": {
            "synth": {"layers": [{"type": "ragastring", "ragastring": {"kind": "esraj", "tarab": 0.66, "body": 0.76, "spread": 0.52, "gamaka": 0.60, "jawari": 0.52, "damp": 0.22}}], "amp": "24ms 0 1 360ms"},
            "fx": [{"type": "lofibox", "kind": "shallowwater", "wobble": 0.60, "age": 0.48, "tone": 0.64, "noise": 0.10, "spread": 0.46, "mix": 0.76}],
        },
        "gain": "-14.0dB",
        "score": rest(120) + SEANCE_ESRAJ_35 + rest(117),
    },
    # 14. Seance Breakdown C: Wooden Gambang Raindrops
    {
        "name": "seance_gambang_drops",
        "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "gambang", "sustain": 0.72, "hall": 0.54, "spread": 0.56, "pluck": 0.68, "body": 0.72, "shimmer": 0.62}}], "amp": "3ms 0 1 240ms"}},
        "gain": "-14.5dB",
        "score": rest(120) + SEANCE_GAMBANG_35 + rest(117),
    },
    # 15. Seance Breakdown C: Dark Andean Moxeno Wooden Bass-Pipe Fog
    {
        "name": "seance_moxeno_fog",
        "patch": "andean-moxeno",
        "gain": "-17.0dB",
        "score": rest(120) + SEANCE_MOXENO_35 + rest(117),
    },
    # 15b. Seance Breakdown C: 1947 French Clavioline (`pioneer`) Vacuum-Tube Noir Counter-Sighs
    {
        "name": "seance_clavioline_pioneer",
        "patch": {
            "synth": {"layers": [{"type": "pioneer", "pioneer": {"kind": "clavioline", "age": 0.40, "spread": 0.50, "resonator": 0.62, "vibrato": 0.42, "tube": 0.56}}], "amp": "20ms 0 1 320ms"},
            "fx": [{"type": "shimmerbox", "kind": "afterneath", "shimmer": 0.48, "decay": 0.60, "tone": 0.62, "mod_rate": 0.38, "spread": 0.52, "mix": 0.50}],
        },
        "gain": "-14.5dB",
        "score": rest(120) + SEANCE_ESRAJ_35 + rest(117),
    },
    # 15c. Live z116 Polynesia Koauau breathy wooden flute ghost-echo in 5/4 Seance Breakdown C
    {
        "name": "seance_polynesia_koauau_z116",
        "patch": "polynesia-koauau",
        "gain": "-17.5dB",
        "score": rest(120) + SEANCE_GAMBANG_35 + rest(117),
    },
    # 15d. Live z117 Nordicfolk Seljefloyte through Freezebox Pluspedal sparse held sustain in 5/4 Seance C
    {
        "name": "seance_seljefloyte_pluspedal_z117",
        "patch": {
            "synth": {"layers": [{"type": "nordicfolk", "nordicfolk": {"kind": "seljefloyte", "wood": 0.68, "sustain": 0.84, "spread": 0.56, "pluck": 0.52, "drone": 0.44, "shimmer": 0.64}}], "amp": "24ms 0 1 420ms"},
            "fx": [{"type": "freezebox", "kind": "pluspedal", "sustain": 0.74, "gliss": 0.40, "tone": 0.62, "layer": 0.58, "spread": 0.56, "mix": 0.64}],
        },
        "gain": "-15.0dB",
        "score": rest(120) + "G4/10b@0.34 E4/10b@0.32 D4/15b@0.30 " + rest(117),
    },
    # 15j. Live z124 Cumbia, Mapuche, Palmwine & Forro voices (gated Seance C phrasing, strictly zero vocals)
    {
        "name": "hook_palmwine_seprewa_z124",
        "patch": "palmwine-seprewa",
        "gain": "-11.0dB",
        "score": rest(80) + L5_B_40 + rest(83) + L5_B_40 + rest(29),
    },
    {
        "name": "seance_cumbia_canademillo_z124",
        "patch": "cumbia-canademillo",
        "gain": "-12.0dB",
        "score": rest(120) + "G4/2b@0.56 r/3b Bb4/2b@0.54 r/8b A4/2b@0.52 r/8b G4/2b@0.50 r/8b " + rest(117),
    },
    {
        "name": "seance_mapuche_erke_z124",
        "patch": "mapuche-erke",
        "gain": "-11.5dB",
        "score": rest(120) + "r/2.5b G2/2.5b@0.58 r/5b F2/2.5b@0.56 r/7.5b D2/3b@0.54 r/12b " + rest(117),
    },
    {
        "name": "seance_forro_pifano_z124",
        "patch": "forro-pifano",
        "gain": "-12.0dB",
        "score": rest(120) + "D4/1.8b@0.54 r/3.2b G4/1.8b@0.52 r/8.2b F4/1.8b@0.52 r/8.2b D4/2b@0.50 r/8b " + rest(117),
    },
    {
        "name": "switch_cumbia_tambora_z124",
        "patch": "cumbia-tambora",
        "gain": "-8.0dB",
        "score": rest(155) + ("Ab1/1.2b@0.82 r/0.8b Eb2/1.2b@0.78 r/0.8b G1/1.2b@0.80 r/0.8b D2/1.2b@0.76 r/0.8b " * 6) + rest(69),
    },
    # 15h. Live z121 Broadcast Mediumwave, Cajun Fiddle & Washtub & Arctic Chatkhan (strictly zero vocals)
    {
        "name": "hook_broadcast_mediumwave_z121",
        "patch": "broadcast-mediumwave",
        "gain": "-11.5dB",
        "score": rest(80) + L5_B_40 + rest(83) + L5_B_40 + rest(29),
    },
    {
        "name": "seance_cajun_cajunfiddle_z121",
        "patch": "cajun-cajunfiddle",
        "gain": "-14.5dB",
        "score": rest(120) + "G4/5b@0.52 r/5b D5/5b@0.50 r/5b C5/5b@0.48 Bb4/10b@0.46 " + rest(117),
    },
    {
        "name": "seance_arctic_chatkhan_z121",
        "patch": "arctic-chatkhan",
        "gain": "-14.5dB",
        "score": rest(120) + "G3/10b@0.52 E3/10b@0.50 D3/15b@0.48 " + rest(117),
    },
    {
        "name": "switch_cajun_washtub_z121",
        "patch": "cajun-washtub",
        "gain": "-8.5dB",
        "score": rest(155) + ("Ab1/2b@0.80 Eb2/2b@0.76 G1/2b@0.78 D2/2b@0.74 " * 6) + rest(69),
    },
    # 15g. Live z120 Radiolab Wireharp & Lampshade, Maghreb Imzad & Splitbox Lathecut (strictly zero vocals)
    {
        "name": "hook_radiolab_wireharp_z120",
        "patch": "radiolab-wireharp",
        "gain": "-11.5dB",
        "score": rest(80) + L5_B_40 + rest(83) + L5_B_40 + rest(29),
    },
    {
        "name": "seance_radiolab_lampshade_z120",
        "patch": "radiolab-lampshade",
        "gain": "-14.0dB",
        "score": rest(120) + "G4/5b@0.54 r/5b D5/5b@0.52 r/5b C5/5b@0.50 Bb4/10b@0.48 " + rest(117),
    },
    {
        "name": "seance_maghreb_imzad_z120",
        "patch": "maghreb-imzad",
        "gain": "-14.5dB",
        "score": rest(120) + "G3/10b@0.50 E3/10b@0.48 D3/15b@0.46 " + rest(117),
    },
    {
        "name": "switch_splitbox_lathecut_z120",
        "patch": "splitbox-lathecut",
        "gain": "-8.0dB",
        "score": rest(155) + ("Ab3,C4,Eb4/4b@0.68 G3,Bb3,D4/4b@0.66 " * 6) + rest(69),
    },
    # 15f. Live z119 Gugak Haegeum, Chordorgan Bontempi & Caucasus Dhol (strictly zero vocals)
    {
        "name": "hook_gugak_haegeum_z119",
        "patch": "gugak-haegeum",
        "gain": "-10.0dB",
        "score": rest(80) + L5_B_40 + rest(83) + L5_B_40 + rest(29),
    },
    {
        "name": "seance_chordorgan_bontempi_z119",
        "patch": "chordorgan-bontempi",
        "gain": "-13.5dB",
        "score": rest(120) + "G3,Bb3,D4/10b@0.52 E3,G3,B3/10b@0.50 D3,F#3,A3/15b@0.48 " + rest(117),
    },
    {
        "name": "switch_caucasus_dhol_z119",
        "patch": "caucasus-dhol",
        "gain": "-9.5dB",
        "score": rest(155) + ("Ab2/1.5b@0.76 r/1.5b Eb3/1b@0.74 Ab2/2b@0.72 r/2b " * 6) + rest(69),
    },
    # 15e. Live z118 Librarycut Hauntedflute + Britishfolk Concertina in 5/4 Seance C
    {
        "name": "seance_librarycut_hauntedflute_z118",
        "patch": "librarycut-hauntedflute",
        "gain": "-11.0dB",
        "score": rest(120) + "G4/5b@0.58 r/5b E4/5b@0.56 r/5b F#4/5b@0.56 D4/10b@0.54 " + rest(117),
    },
    {
        "name": "seance_britishfolk_concertina_z118",
        "patch": "britishfolk-concertina",
        "gain": "-11.5dB",
        "score": rest(120) + "G3,Bb3,D4/10b@0.54 E3,G3,B3/10b@0.52 D3,F#3,A3/15b@0.50 " + rest(117),
    },
    # 16b. Live z117/z118 Synthpedal Microsynth + Crushbox Ottobit Jr. + Librarycut Fuzzbass in Switch-Up D
    {
        "name": "switch_librarycut_fuzzbass_z118",
        "patch": "librarycut-fuzzbass",
        "gain": "-11.0dB",
        "score": rest(155) + BASS_D_48 + rest(69),
    },
    {
        "name": "switch_microsynth_ottobit_z117",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "pianet"}}], "amp": "4ms 0 1 180ms"},
            "fx": [
                {"type": "synthpedal", "kind": "microsynth", "sub": 0.60, "fuzz": 0.52, "filter": 0.60, "res": 0.50, "spread": 0.40, "mix": 0.70},
                {"type": "crushbox", "kind": "ottobit", "bits": 0.62, "downsample": 0.44, "tone": 0.58, "drive": 0.50, "spread": 0.42, "mix": 0.64},
            ],
        },
        "gain": "-15.0dB",
        "score": rest(155) + BASS_D_48 + rest(69),
    },
    # 16. Switch-Up D (90 bpm, Ab Hungarian Minor): Earlykeys Lautenwerck quoting t5's Bramble Brass Hook!
    {
        "name": "switch_lautenwerck_t5quote",
        "patch": {
            "synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "lautenwerck", "quill": 0.72, "choir": 0.56, "damp": 0.18, "case_wood": 0.72, "room": 0.42, "spread": 0.50}}], "amp": "4ms 0 1 220ms"},
            "fx": [{"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.52, "age": 0.46, "tone": 0.76, "noise": 0.12, "spread": 0.40, "mix": 0.74}],
        },
        "gain": "-8.0dB",
        "score": rest(155) + SWITCH_QUOTE_48 + rest(69),
    },
    # 17. Switch-Up D (90 bpm, Ab Hungarian Minor): Pianet Sticky-Reed Chops through Noble DI + SP-1200
    {
        "name": "switch_pianet_sp1200",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "pianet"}}], "amp": "4ms 0 1 190ms"},
            "fx": [
                {"type": "dibox", "kind": "noble", "drive": 0.64, "body": 0.74, "air": 0.62, "pad": 0.10, "spread": 0.36, "mix": 0.86},
                {"type": "dac", "kind": "sp1200", "clock": 0.74, "filter": 0.80, "grit": 0.52, "res": 0.30, "stereo": 0.32, "mix": 0.80},
            ],
        },
        "gain": "-8.0dB",
        "score": rest(155) + SWITCH_PIANET_48 + rest(69),
    },
    # 18. Non-vocal Turntable Cuts (ScratchKind::Horn ONLY — zero vocals)
    {
        "name": "turntable_horn_cuts",
        "patch": {
            "synth": {"layers": [{"type": "scratch", "scratch": {"kind": "horn", "platter": 0.95, "fader": 0.84, "crackle": 0.32, "torque": 0.74, "cartridge": 0.68, "pattern": 0.74}}], "amp": "4ms 0 1 160ms"},
            "fx": [{"type": "dac", "kind": "mpc60", "clock": 0.72, "filter": 0.76, "grit": 0.46, "res": 0.28, "stereo": 0.24, "mix": 0.78}],
        },
        "gain": "-10.5dB",
        "score": SCRATCH_TURNS,
    },
]

song = {
    "meta": {
        "artist": "chirpers",
        "album": "Crooked Wax",
        "title": "Tin-Roof Seance",
        "track": 4,
        "year": 2026,
        "genre": "Instrumental Wonky UK Hip-Hop (High Focus / GhostTown style)",
    },
    "tempo": [
        {"at": "0b", "bpm": 80, "meter": "3/4"},
        {"at": "24b", "bpm": 80, "meter": "4/4"},
        {"at": "120b", "bpm": 70, "meter": "5/4"},
        {"at": "155b", "bpm": 90, "meter": "4/4"},
        {"at": "203b", "bpm": 80, "meter": "4/4"},
        {"at": "243b", "bpm": 80, "meter": "3/4"},
    ],
    "tail": "3.2s",
    "master": {
        "fx": [
            {
                "type": "midsider",
                "kind": "elliptical",
                "width": 0.42,
                "mono_hz": 0.36,
                "air": 0.24,
                "mid_focus": 0.54,
                "mix": 0.86,
            },
            {
                "type": "eq",
                "bands": [
                    {"kind": "highpass", "cutoff": "46Hz", "q": 0.707},
                    {"kind": "peak", "cutoff": "38Hz", "q": 1.4, "gain": "-2.6dB"},
                    {"kind": "peak", "cutoff": "58Hz", "q": 1.0, "gain": "+5.5dB"},
                    {"kind": "peak", "cutoff": "140Hz", "q": 0.9, "gain": "-2.2dB"},
                    {"kind": "peak", "cutoff": "345Hz", "q": 1.1, "gain": "-5.5dB"},
                    {"kind": "peak", "cutoff": "650Hz", "q": 0.72, "gain": "-6.2dB"},
                    {"kind": "highshelf", "cutoff": "3200Hz", "q": 0.707, "gain": "+4.4dB"},
                    {"kind": "highshelf", "cutoff": "9500Hz", "q": 0.707, "gain": "+1.0dB"},
                ],
            },
            {"type": "gain", "gain": "+9.8dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/c15t4-probe/chirpers15-t4.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(tracks)} tracks, 272 beats)")
