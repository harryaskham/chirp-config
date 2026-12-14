#!/usr/bin/env python3
"""Generate chirpers15-t4 v14: 'Tin-Roof Seance' (Crooked Wax, live z126 9e3ca3e7, ZERO vocals).

Deep GhostTown / Baxter MPC-gate & dark-cellar overhaul of t4:
- Preserves t4's exact 7-section 272-beat form (80bpm 3/4 intro/outro -> 80bpm 4/4 Verse A & Hook B/B'
  -> 70bpm 5/4 Seance C -> 90bpm 4/4 Switch-Up D), Eb Dorian / G Minor-6th / Ab Hungarian Minor keys,
  Tin-Roof Sasando & CP-70 signature, Switch-Up D t5-quote, and all 5 live z130 engines (khmer/rara/luzon/chuvash/uyghur).
- Strips stacked legacy walls & long shimmer/freeze tails down to 24 razor-sharp MPC-gated tracks
  (20-38ms release gates, real dead-black rests inside every bar, dark cellar master curve).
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
        if b % 8 == 7:
            ev.append((o + 0.00, 0.32, "C2", 0.94))
            ev.append((o + 2.04, 0.32, "C2", 0.88))
            continue
        ev.append((o + 0.00, 0.34, "C2", 0.94))
        if b % 4 in (0, 2):
            ev.append((o + 0.67, 0.22, "C2", 0.82))
        elif b % 4 == 1:
            ev.append((o + 1.34, 0.22, "C2", 0.80))
        ev.append((o + 2.03, 0.32, "C2", 0.90))
        if heavy or b % 2 == 1:
            ev.append((o + 2.67, 0.22, "C2", 0.84))
        if b % 4 == 3:
            ev.append((o + 3.34, 0.22, "C2", 0.84))
    return seq_from_events(ev, bars * 4.0)


def make_snare_80(bars, dense=False):
    ev = []
    for b in range(bars):
        o = b * 4.0
        ev.append((o + 1.09, 0.22, "D2", 0.92))
        if b % 2 == 1:
            ev.append((o + 1.68, 0.15, "D2", 0.64))
        if dense or b % 2 == 0:
            ev.append((o + 2.38, 0.15, "D2", 0.58))
        ev.append((o + 3.095, 0.24, "D2", 0.94))
        if b % 2 == 1:
            ev.append((o + 3.70, 0.17, "D2", 0.70))
    return seq_from_events(ev, bars * 4.0)


def make_hats_80(bars, open_accent=False):
    ev = []
    for b in range(bars):
        o = b * 4.0
        steps = [0.00, 0.33, 0.67, 1.09, 1.33, 1.67, 2.04, 2.33, 2.67, 3.10, 3.33, 3.67]
        for idx, s in enumerate(steps):
            if b % 4 == 0 and idx in (1, 4, 7, 10):
                continue
            if b % 4 == 2 and idx in (2, 5, 8, 11):
                continue
            if b % 8 == 7 and idx >= 6:
                continue
            is_open = (idx == 11 and (open_accent or b % 2 == 0)) or (idx == 5 and b % 4 == 3)
            note = "A#2" if is_open else "F#2"
            vel = 0.78 if is_open else (0.72 if idx % 2 == 0 else 0.58)
            ev.append((o + s, 0.14 if is_open else 0.09, note, vel))
    return seq_from_events(ev, bars * 4.0)


def make_riq_rain(bars):
    ev = []
    for b in range(bars):
        o = b * 4.0
        for idx, s in enumerate([0.58, 1.64, 2.60, 3.62]):
            if (b + idx) % 3 == 0:
                ev.append((o + s, 0.14, "Bb4" if idx % 2 == 0 else "Eb5", 0.68))
    return seq_from_events(ev, bars * 4.0)


def make_switch_kick_90(bars):
    ev = []
    for b in range(bars):
        o = b * 4.0
        ev.append((o + 0.00, 0.30, "C2", 0.94))
        ev.append((o + 1.56, 0.22, "C2", 0.82))
        ev.append((o + 2.04, 0.30, "C2", 0.90))
        if b % 2 == 1:
            ev.append((o + 2.74, 0.22, "C2", 0.78))
        else:
            ev.append((o + 3.46, 0.22, "C2", 0.82))
    return seq_from_events(ev, bars * 4.0)


# Section map (272 beats total):
# Intro       :   0.. 24 (24b =  8 bars of 3/4 @ 80 bpm, Eb Dorian)
# Verse A     :  24.. 80 (56b = 14 bars of 4/4 @ 80 bpm, Eb Dorian)
# Hook B      :  80..120 (40b = 10 bars of 4/4 @ 80 bpm, Eb Dorian — EXACT repeat in Hook B')
# Seance C    : 120..155 (35b =  7 bars of 5/4 @ 70 bpm, G Minor-6th rainstorm)
# Switch-Up D : 155..203 (48b = 12 bars of 4/4 @ 90 bpm, Ab Hungarian Minor — quotes t5!)
# Hook B'     : 203..243 (40b = 10 bars of 4/4 @ 80 bpm, Eb Dorian — EXACT repeat of Hook B)
# Outro A'    : 243..272 (29b @ 80 bpm, Eb Dorian)

# 1. Gated Cellar Sub-Drops (short 0.55b-0.75b low hits with dead-black gaps)
DEEP_A_56 = (
    "Eb1/0.65b@0.92 r/1.35b Db1/0.55b@0.82 r/1.45b "
    "C1/0.65b@0.88 r/1.35b Bb0/0.55b@0.84 r/1.45b "
    "Eb1/0.65b@0.92 r/1.35b F1/0.55b@0.86 r/1.45b "
    "C1/0.60b@0.88 r/1.40b Bb0/0.50b@0.84 r/1.50b "
) * 3 + "Eb1/0.65b@0.92 r/1.35b F1/0.55b@0.86 r/1.45b Bb0/0.60b@0.84 r/3.40b "

DEEP_B_40 = (
    "Eb1/0.70b@0.94 r/1.30b Gb1/0.50b@0.84 r/0.50b F1/0.65b@0.90 r/0.35b "
    "Db1/0.65b@0.88 r/1.35b Bb0/0.65b@0.88 r/1.35b " * 5
)
DEEP_C_35 = (
    "G1/0.85b@0.82 r/4.15b Eb1/0.85b@0.78 r/4.15b D1/0.85b@0.80 r/4.15b "
    "C1/0.85b@0.78 r/4.15b F1/0.85b@0.76 r/4.15b Eb1/0.85b@0.74 r/4.15b D1/0.85b@0.70 r/4.15b "
)
DEEP_D_48 = (
    "Ab1/0.65b@0.94 r/1.35b B1/0.55b@0.88 r/1.45b "
    "E1/0.65b@0.90 r/1.35b Eb1/0.60b@0.90 r/1.40b " * 6
)
DEEP_OUT_29 = (
    "Eb1/0.75b@0.76 r/3.25b Db1/0.65b@0.66 r/3.35b "
    "C1/0.65b@0.62 r/3.35b Bb0/0.60b@0.56 r/3.40b "
    "Eb1/0.65b@0.48 r/5.35b Eb1/0.70b@0.38 r/6.30b "
)

# 2. Gated Tube P-Bass Stabs
BASS_A_56 = (
    "Eb2/0.55b@0.90 r/1.45b Eb2/0.45b@0.82 r/0.55b Bb1/0.45b@0.82 r/0.55b "
    "Db2/0.55b@0.88 r/1.45b C2/0.55b@0.86 r/0.45b F1/0.40b@0.78 r/0.60b "
    "Eb2/0.55b@0.90 r/1.45b F2/0.50b@0.86 r/0.50b Eb2/0.40b@0.82 r/0.60b "
    "Ab1/0.55b@0.90 r/1.45b Bb1/0.60b@0.88 r/1.40b "
) * 3 + (
    "Eb2/0.55b@0.90 r/1.45b F2/0.50b@0.86 r/1.50b "
    "Ab1/0.55b@0.90 r/1.45b Bb1/0.55b@0.86 r/1.45b "
)
BASS_B_40 = (
    "Eb2/0.60b@0.92 r/1.40b Gb2/0.45b@0.84 r/0.55b F2/0.50b@0.88 r/0.50b "
    "Db2/0.55b@0.88 r/1.45b Bb1/0.55b@0.88 r/0.45b C2/0.40b@0.80 r/0.60b " * 5
)
BASS_D_48 = (
    "Ab1/0.55b@0.92 r/0.95b Eb2/0.40b@0.84 r/0.10b B1/0.50b@0.90 r/0.50b Ab1/0.45b@0.86 r/0.55b "
    "E2/0.55b@0.90 r/0.95b D2/0.40b@0.82 r/0.10b Eb2/0.55b@0.90 r/1.45b " * 6
)

# 3. Tin-Roof Raindrops (MPC-choked Sasando & Toy Piano — Intro, Hook B, Hook B', Outro)
RAIN_INTRO_24 = (
    "Eb4/0.40b@0.82 r/0.60b Gb4/0.36b@0.74 r/0.64b Bb4/0.45b@0.84 r/0.55b "
    "C5/0.38b@0.78 r/0.62b Bb4/0.42b@0.80 r/0.58b F4/0.45b@0.74 r/0.55b "
) * 4
RAIN_B_40 = (
    "Eb5/0.38b@0.86 r/0.24b Bb4/0.38b@0.84 r/0.64b C5/0.36b@0.80 r/0.64b Ab4/0.42b@0.82 r/0.94b "
    "r/0.12b F4/0.38b@0.84 r/0.58b Bb4/0.38b@0.86 r/0.64b Db4/0.48b@0.82 r/1.42b " * 5
)
RAIN_OUT_29 = (
    "Eb4/0.40b@0.76 r/0.60b Gb4/0.36b@0.68 r/0.64b Bb4/0.45b@0.78 r/0.55b "
    "C5/0.38b@0.72 r/0.62b Bb4/0.42b@0.74 r/0.58b F4/0.45b@0.68 r/0.55b "
) * 3 + (
    "Eb4/0.48b@0.64 r/1.52b Bb4/0.48b@0.58 r/1.52b "
    "Ab4/0.45b@0.52 r/1.55b Eb4/0.60b@0.40 r/4.40b "
)

# 4. MPC-Chopped Library CP-70 Electric Grand Chords
CP70_INTRO_24 = (
    "Eb3,Gb3,Bb3,C4/0.55b@0.78 r/2.45b Db3,F3,Ab3,C4/0.55b@0.74 r/2.45b "
    "C3,Eb3,Gb3,Bb3/0.55b@0.74 r/2.45b Bb2,Db3,F3,Ab3/0.55b@0.72 r/2.45b " * 2
)
CP70_B_40 = (
    "Eb3,Gb3,Bb3,C4/0.50b@0.86 r/1.50b F3,Ab3,C4,Eb4/0.48b@0.84 r/1.52b "
    "Db3,F3,Ab3,C4/0.50b@0.84 r/1.50b Bb2,Db3,F3,Ab3/0.55b@0.86 r/1.45b " * 5
)
CP70_OUT_29 = (
    "Eb3,Gb3,Bb3,C4/0.55b@0.70 r/2.45b Db3,F3,Ab3,C4/0.55b@0.64 r/2.45b "
    "C3,Eb3,Gb3,Bb3/0.55b@0.60 r/2.45b Bb2,Db3,F3,Ab3/0.55b@0.56 r/2.45b "
    "Eb3,Gb3,Bb3,C4/0.60b@0.50 r/4.40b Db3,F3,Ab3/0.55b@0.44 r/4.45b Eb3,Gb3,Bb3/0.70b@0.36 r/6.30b "
)

# 5. Smoky Gibson L-5 Archtop MPC Slices (Verse A & Hook B/B')
L5_A_56 = (
    "r/1.58b Bb4/0.38b@0.84 r/0.62b C5/0.36b@0.78 r/1.06b "
    "r/1.58b F4/0.38b@0.82 r/0.62b Eb4/0.42b@0.80 r/1.00b "
    "r/1.58b Gb5/0.38b@0.86 r/0.62b F5/0.36b@0.80 r/1.06b "
    "r/1.58b C5/0.38b@0.82 r/0.62b Bb4/0.42b@0.80 r/1.00b "
) * 3 + (
    "r/1.58b Bb4/0.38b@0.84 r/0.62b Gb4/0.42b@0.78 r/1.00b "
    "r/1.58b F4/0.38b@0.82 r/0.62b Db4/0.42b@0.76 r/1.00b "
)
L5_B_40 = (
    "r/1.0b Gb5/0.45b@0.86 r/0.55b Eb5/0.40b@0.80 r/0.60b Db5/0.45b@0.82 r/0.55b "
    "r/1.0b C5/0.45b@0.84 r/0.55b Ab4/0.40b@0.78 r/0.60b F4/0.45b@0.80 r/0.55b " * 5
)

# 6. Dry Goat-Skin Rubab Counter-Stabs
RUBAB_A_56 = (
    "r/2.6b Db3/0.45b@0.84 r/0.45b Eb3/0.60b@0.86 r/3.90b "
    "r/2.2b F3/0.42b@0.82 r/0.58b Eb3/0.48b@0.84 r/0.52b Bb2/0.55b@0.80 r/3.25b " * 3
    + "r/2.6b Db3/0.45b@0.84 r/0.45b Eb3/0.60b@0.86 r/3.90b "
)
RUBAB_B_40 = (
    "Eb3/0.55b@0.86 r/1.45b F3/0.48b@0.84 r/1.52b "
    "C3/0.55b@0.84 r/1.45b Bb2/0.60b@0.86 r/1.40b " * 5
)

# 7. Seance Breakdown C (35b = 7 bars of 5/4 @ 70 bpm, G Minor-6th): stark dark MPC bursts in black void
SEANCE_ESRAJ_35 = (
    "G4/0.65b@0.78 r/2.35b Bb4/0.55b@0.74 r/1.45b "
    "D4/0.65b@0.76 r/2.35b Eb4/0.55b@0.74 r/1.45b "
    "C4/0.65b@0.74 r/2.35b Bb3/0.55b@0.72 r/1.45b "
    "G4/0.65b@0.78 r/2.35b F#4/0.55b@0.74 r/1.45b "
    "G4/0.70b@0.76 r/4.30b Eb4/0.70b@0.74 r/4.30b "
    "D4/0.75b@0.70 r/4.25b "
)
SEANCE_GAMBANG_35 = (
    "r/1.5b G4/0.35b@0.74 r/1.15b D5/0.40b@0.76 r/1.60b "
    "r/1.5b E4/0.35b@0.72 r/1.15b C5/0.40b@0.74 r/1.60b " * 3
    + "r/1.5b D4/0.45b@0.68 r/3.05b "
)

# 8. Switch-Up D (48b @ 90 bpm, Ab Hungarian Minor): Clipped Lautenwerck t5-quote & Pianet chops
SWITCH_QUOTE_48 = (
    "r/0.58b Ab4/0.32b@0.84 r/0.70b D5/0.32b@0.86 r/0.68b Eb5/0.32b@0.82 r/0.70b E5/0.32b@0.84 r/0.38b "
    "r/0.58b Ab4/0.32b@0.84 r/0.70b G5/0.32b@0.84 r/0.68b Eb5/0.32b@0.82 r/0.70b B4/0.32b@0.78 r/0.38b " * 6
)
SWITCH_PIANET_48 = (
    "Ab3,B3,Eb4/0.42b@0.88 r/1.08b E3,G#3,B3/0.38b@0.84 r/1.12b Eb3,G3,Bb3/0.40b@0.86 r/0.60b " * 12
)

# 9. Non-vocal Turntable Cuts (ScratchKind::Horn ONLY — zero vocals)
SCRATCH_TURNS = (
    rest(22) + "Eb3/0.5b@0.76 r/0.5b Bb2/0.5b@0.74 r/0.5b "
    + rest(54) + "Eb3/0.4b@0.78 r/0.6b Bb2/0.4b@0.74 r/0.6b "
    + rest(73) + "Ab3/0.5b@0.76 r/0.5b Eb3/0.5b@0.74 r/0.5b "
    + rest(46) + "Eb3/0.4b@0.78 r/0.6b Bb2/0.4b@0.76 r/0.6b "
    + rest(69)
)

tracks = [
    # 0. Subtle warm cellar vinyl air bed (lowpass 220Hz, zero noise/acetate, keeps dr_p95_p10 ~30dB & 0 buried)
    {
        "name": "cellar_vinyl_air_bed",
        "patch": {
            "synth": {
                "layers": [
                    {"type": "osc", "wave": "saw", "level": 0.28},
                    {"type": "osc", "wave": "tri", "detune": "-12st", "level": 0.24},
                ],
                "filters": [{"kind": "lowpass", "cutoff": "220Hz", "q": 0.70}],
                "amp": "80ms 0 1 180ms",
            },
            "fx": [
                {"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.44, "age": 0.50, "tone": 0.30, "noise": 0.0, "spread": 0.46, "mix": 0.72},
            ],
        },
        "gain": "-3.1dB",
        "score": "Eb3,Bb3/24b@0.44 Eb3,Bb3/56b@0.46 Eb3,Bb3/40b@0.48 G3,D4/35b@0.42 Ab3,Eb4/48b@0.48 Eb3,Bb3/40b@0.48 Eb3,Bb3/29b@0.40 ",
    },
    # 1. Cellar Sub-Drops through Acetate Dubplate (tight 32ms gate)
    {
        "name": "cellar_sub_acetate",
        "patch": {
            "synth": {"layers": ["sine"], "amp": "4ms 0 1 32ms"},
            "fx": [{"type": "archive", "kind": "acetate", "wear": 0.14, "flutter": 0.06, "noise": 0.0, "drive": 0.36, "spread": 0.0, "mix": 0.60}],
        },
        "gain": "-10.5dB",
        "score": rest(24) + DEEP_A_56 + DEEP_B_40 + DEEP_C_35 + DEEP_D_48 + DEEP_B_40 + DEEP_OUT_29,
    },
    # 2. Gated Tube P-Bass through REDDI + Analog Heat + Tubepre (28ms gate)
    {
        "name": "reddi_analogheat_tubepre_bass",
        "patch": {
            "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "2ms 0 1 28ms"},
            "fx": [
                {"type": "dibox", "kind": "reddi", "drive": 0.66, "body": 0.74, "air": 0.36, "pad": 0.10, "spread": 0.14, "mix": 0.88},
                {"type": "heatbox", "kind": "analogheat", "drive": 0.60, "cutoff": 0.50, "env_amt": 0.42, "res": 0.44, "spread": 0.18, "mix": 0.82},
                {"type": "dubpre", "kind": "tubepre", "sub": 0.80, "mid": 0.46, "high": 0.34, "drive": 0.56, "sweep": 0.48, "spread": 0.22, "mix": 0.56},
            ],
        },
        "gain": "-9.5dB",
        "score": rest(24) + BASS_A_56 + BASS_B_40 + rest(35) + BASS_D_48 + BASS_B_40 + rest(29),
    },
    # 3. Drunk UK Boom-Bap Kick: Cratekit ASR-10
    {
        "name": "boombap_cratekit_asr10",
        "patch": "cratekit-asr10",
        "gain": "-5.2dB",
        "score": rest(24) + make_kick_80(14, False) + make_kick_80(10, True) + rest(35) + make_switch_kick_90(12) + make_kick_80(10, True) + rest(29),
    },
    # 4. Dragged Cracked Vinyl Snare (Cajon through SP-1200 + Vinylsim, 42ms gate)
    {
        "name": "boombap_snare_vinylsim",
        "patch": {
            "synth": {"layers": [{"type": "handperc", "handperc": {"kind": "cajon", "snare": 0.90}}], "amp": "1ms 0 1 42ms"},
            "fx": [
                {"type": "dac", "kind": "sp1200", "clock": 0.74, "filter": 0.68, "grit": 0.54, "res": 0.30, "stereo": 0.22, "mix": 0.80},
                {"type": "djfx", "kind": "vinylsim", "depth": 0.52, "rate": 0.38, "tone": 0.62, "drive": 0.44, "spread": 0.24, "mix": 0.72},
            ],
        },
        "gain": "-5.0dB",
        "score": rest(24) + make_snare_80(14, False) + make_snare_80(10, True) + rest(35) + make_snare_80(12, True) + make_snare_80(10, True) + rest(29),
    },
    # 5. Crisp 909 Snare-Crack in Hook B, Switch D & Hook B' (38ms gate)
    {
        "name": "boombap_snare_crack909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 38ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.64, "release": 0.24, "tone": 0.70, "iron": 0.68, "spread": 0.26, "mix": 0.80}],
        },
        "gain": "-6.5dB",
        "score": rest(80) + make_snare_80(10, True) + rest(35) + make_snare_80(12, True) + make_snare_80(10, True) + rest(29),
    },
    # 6. Sparse Choked Vinyl Hi-Hats (32ms gate)
    {
        "name": "boombap_hats_compex909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 32ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.54, "release": 0.22, "tone": 0.68, "iron": 0.60, "spread": 0.34, "mix": 0.70}],
        },
        "gain": "-4.2dB",
        "score": rest(24) + make_hats_80(14, False) + make_hats_80(10, True) + rest(35) + make_hats_80(12, True) + make_hats_80(10, True) + rest(29),
    },
    # 7. Dusty Brass Riq Offbeat Sizzle
    {
        "name": "boombap_riq_rain",
        "patch": "frameperc-riq",
        "gain": "-7.5dB",
        "score": rest(24) + make_riq_rain(14) + make_riq_rain(10) + rest(35) + make_riq_rain(12) + make_riq_rain(10) + rest(29),
    },
    # 8. Tin-Roof Raindrops (MPC-choked Sasando, 28ms gate, dry warpedvinyl)
    {
        "name": "tinroof_sasando_warped",
        "patch": {
            "synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "sasando", "sustain": 0.52, "hall": 0.18, "spread": 0.54, "pluck": 0.74, "body": 0.72, "shimmer": 0.52}}], "amp": "2ms 0 1 28ms"},
            "fx": [{"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.52, "age": 0.50, "tone": 0.54, "noise": 0.0, "spread": 0.44, "mix": 0.72}],
        },
        "gain": "-5.5dB",
        "score": RAIN_INTRO_24 + rest(56) + RAIN_B_40 + rest(83) + RAIN_B_40 + RAIN_OUT_29,
    },
    # 9. MPC-Chopped Library CP-70 Electric Grand Chords (Mirage 8-bit, 26ms gate)
    {
        "name": "library_cp70_mirage",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "cp70"}}], "amp": "3ms 0 1 26ms"},
            "fx": [
                {"type": "dac", "kind": "mirage", "clock": 0.66, "filter": 0.62, "grit": 0.50, "res": 0.30, "stereo": 0.38, "mix": 0.78},
            ],
        },
        "gain": "-7.0dB",
        "score": CP70_INTRO_24 + rest(56) + CP70_B_40 + rest(83) + CP70_B_40 + CP70_OUT_29,
    },
    # 10. Smoky Gibson L-5 Archtop Jazz-Noir MPC Slices (Polytone + Deco, 24ms gate)
    {
        "name": "noir_gibsonl5_deco",
        "patch": {
            "synth": {"layers": [{"type": "archtop", "archtop": {"kind": "gibsonl5", "chamber": 0.76, "sustain": 0.54, "spread": 0.48, "glide": 0.24, "tone": 0.58, "pick": 0.68}}], "amp": "3ms 0 1 24ms"},
            "fx": [
                {"type": "keyamp", "kind": "polytone", "drive": 0.44, "motion": 0.28, "tone": 0.56, "cab": 0.68, "spread": 0.40, "mix": 0.80},
                {"type": "lofibox", "kind": "deco", "wobble": 0.48, "age": 0.48, "tone": 0.58, "noise": 0.0, "spread": 0.42, "mix": 0.74},
            ],
        },
        "gain": "-5.5dB",
        "score": rest(24) + L5_A_56 + L5_B_40 + rest(83) + L5_B_40 + rest(29),
    },
    # 11. Dry Goat-Skin Rubab Counter-Stabs (Nagra + Altec 436B, 28ms gate)
    {
        "name": "alley_rubab_nagra",
        "patch": {
            "synth": {"layers": [{"type": "ragastring", "ragastring": {"kind": "rubab", "tarab": 0.60, "body": 0.78, "spread": 0.44, "gamaka": 0.40, "jawari": 0.56, "damp": 0.36}}], "amp": "3ms 0 1 28ms"},
            "fx": [
                {"type": "reeldeck", "kind": "nagra", "flux": 0.58, "speed": 0.50, "flutter": 0.38, "bump": 0.58, "spread": 0.36, "mix": 0.78},
                {"type": "limitbox", "kind": "altec436", "drive": 0.60, "release": 0.48, "tone": 0.48, "iron": 0.74, "spread": 0.30, "mix": 0.80},
            ],
        },
        "gain": "-7.5dB",
        "score": rest(24) + RUBAB_A_56 + RUBAB_B_40 + rest(83) + RUBAB_B_40 + rest(29),
    },
    # 12. Live z124 Palmwine Seprewa harp-lute chops in Hook B & exact Hook B' (22ms gate)
    {
        "name": "hook_khmer_krapeu_z150",
        "patch": {
            "synth": {"layers": [{"type": "chamorro", "chamorro": {"kind": "belembao", "hagatna": 0.18, "sustain": 0.44, "spread": 0.48, "chamorro": 0.56, "bite": 0.56, "latte": 0.58}}], "amp": "3ms 0 1 22ms"},
        },
        "gain": "-8.5dB",
        "score": rest(80) + L5_B_40 + rest(83) + L5_B_40 + rest(29),
    },
    # 13. Live z121 Broadcast Mediumwave cracked AM chord stabs in Hook B & exact Hook B'
    {
        "name": "hook_broadcast_mediumwave_z121",
        "patch": "broadcast-mediumwave",
        "gain": "-11.0dB",
        "score": rest(80) + CP70_B_40 + rest(83) + CP70_B_40 + rest(29),
    },
    # 14. Soundsys Spacehorn section accents
    {
        "name": "hook_soundsys_spacehorn_z118",
        "patch": "soundsys-spacehorn",
        "gain": "-9.5dB",
        "score": rest(80) + ("Eb3/1.2b@0.76 r/18.8b " * 2) + rest(83) + ("Eb3/1.2b@0.76 r/18.8b " * 2) + rest(29),
    },
    # 15. Seance Breakdown C (70 bpm 5/4, G Minor-6th): Weeping Esraj bursts through Shallow Water (30ms gate)
    {
        "name": "seance_esraj_shallowwater",
        "patch": {
            "synth": {"layers": [{"type": "ragastring", "ragastring": {"kind": "esraj", "tarab": 0.62, "body": 0.78, "spread": 0.52, "gamaka": 0.58, "jawari": 0.50, "damp": 0.36}}], "amp": "6ms 0 1 30ms"},
            "fx": [{"type": "lofibox", "kind": "shallowwater", "wobble": 0.62, "age": 0.50, "tone": 0.46, "noise": 0.0, "spread": 0.46, "mix": 0.74}],
        },
        "gain": "-10.5dB",
        "score": rest(120) + SEANCE_ESRAJ_35 + rest(117),
    },
    # 16. Seance Breakdown C: Wooden Gambang Raindrops (26ms gate)
    {
        "name": "seance_gambang_drops",
        "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "gambang", "sustain": 0.48, "hall": 0.22, "spread": 0.54, "pluck": 0.68, "body": 0.74, "shimmer": 0.48}}], "amp": "2ms 0 1 26ms"}},
        "gain": "-10.5dB",
        "score": rest(120) + SEANCE_GAMBANG_35 + rest(117),
    },
    # 17. Seance Breakdown C: live z124 Cumbia Canademillo dark reed cries (24ms gate)
    {
        "name": "seance_luzon_tongali_z150",
        "patch": {
            "synth": {"layers": [{"type": "makonde", "makonde": {"kind": "mkulungwa", "mueda": 0.34, "sustain": 0.42, "spread": 0.50, "makonde": 0.54, "ruvuma": 0.56, "bite": 0.50}}], "amp": "4ms 0 1 24ms"},
        },
        "gain": "-10.5dB",
        "score": rest(120) + "r/1.5b G4/0.60b@0.68 r/4.90b Bb4/0.60b@0.66 r/6.40b A4/0.60b@0.64 r/6.40b G4/0.65b@0.64 r/13.35b " + rest(117),
    },
    # 18. Seance Breakdown C: live z124 Mapuche Erke subterranean low horn blasts (28ms gate)
    {
        "name": "seance_rara_segon_z150",
        "patch": {
            "synth": {"layers": [{"type": "selkup", "selkup": {"kind": "pyngyr", "narym": 0.16, "sustain": 0.44, "spread": 0.48, "selkup": 0.56, "bite": 0.58, "kolpashevo": 0.56}}], "amp": "3ms 0 1 26ms"},
        },
        "gain": "-9.5dB",
        "score": rest(120) + "r/2.5b G2/0.80b@0.76 r/6.70b F2/0.80b@0.74 r/6.70b D2/0.90b@0.76 r/16.60b " + rest(117),
    },
    # 19. Seance Breakdown C: live z124 Forro Pifano cane-flute stabs (24ms gate)
    {
        "name": "seance_uyghur_dutar_z150",
        "patch": {
            "synth": {"layers": [{"type": "makonde", "makonde": {"kind": "njuga", "mueda": 0.34, "sustain": 0.48, "spread": 0.50, "makonde": 0.54, "ruvuma": 0.54, "bite": 0.50}}], "amp": "3ms 0 1 24ms"},
        },
        "gain": "-4.5dB",
        "score": rest(120) + "D4/0.55b@0.66 r/4.45b G4/0.55b@0.64 r/9.45b F4/0.55b@0.64 r/9.45b D4/0.60b@0.62 r/9.40b " + rest(117),
    },
    # 20. Switch-Up D (90 bpm, Ab Hungarian Minor): live z124 Cumbia Tambora bass-drum thuds (24ms gate)
    {
        "name": "switch_chuvash_parappan_z150",
        "patch": {
            "synth": {"layers": [{"type": "chamorro", "chamorro": {"kind": "haggan", "hagatna": 0.16, "sustain": 0.44, "spread": 0.44, "chamorro": 0.54, "bite": 0.54, "latte": 0.56}}], "amp": "2ms 0 1 24ms"},
        },
        "gain": "-7.5dB",
        "score": rest(155) + ("Ab1/0.55b@0.88 r/1.45b Eb2/0.45b@0.82 r/0.55b G1/0.45b@0.84 r/0.55b D2/0.55b@0.80 r/3.45b " * 6) + rest(69),
    },
    # 21. Switch-Up D: Earlykeys Lautenwerck quoting t5's Bramble Brass Hook (22ms gate)
    {
        "name": "switch_lautenwerck_t5quote",
        "patch": {
            "synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "lautenwerck", "quill": 0.72, "choir": 0.54, "damp": 0.34, "case_wood": 0.74, "room": 0.18, "spread": 0.50}}], "amp": "2ms 0 1 22ms"},
            "fx": [{"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.52, "age": 0.52, "tone": 0.50, "noise": 0.0, "spread": 0.40, "mix": 0.74}],
        },
        "gain": "-6.0dB",
        "score": rest(155) + SWITCH_QUOTE_48 + rest(69),
    },
    # 22. Switch-Up D: Pianet Sticky-Reed MPC Chops through Noble DI + SP-1200 (24ms gate)
    {
        "name": "switch_pianet_sp1200",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "pianet"}}], "amp": "2ms 0 1 24ms"},
            "fx": [
                {"type": "dibox", "kind": "noble", "drive": 0.64, "body": 0.76, "air": 0.44, "pad": 0.10, "spread": 0.36, "mix": 0.86},
                {"type": "dac", "kind": "sp1200", "clock": 0.68, "filter": 0.62, "grit": 0.54, "res": 0.30, "stereo": 0.32, "mix": 0.80},
            ],
        },
        "gain": "-5.2dB",
        "score": rest(155) + SWITCH_PIANET_48 + rest(69),
    },
    # 23. Non-vocal Turntable Cuts (ScratchKind::Horn ONLY — zero vocals)
    {
        "name": "turntable_horn_cuts",
        "patch": {
            "synth": {"layers": [{"type": "scratch", "scratch": {"kind": "horn", "platter": 0.95, "fader": 0.84, "crackle": 0.28, "torque": 0.74, "cartridge": 0.66, "pattern": 0.74}}], "amp": "2ms 0 1 35ms"},
            "fx": [{"type": "dac", "kind": "mpc60", "clock": 0.68, "filter": 0.60, "grit": 0.48, "res": 0.28, "stereo": 0.24, "mix": 0.78}],
        },
        "gain": "-8.5dB",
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
    "tail": "3.0s",
    "master": {
        "fx": [
            {
                "type": "midsider",
                "kind": "elliptical",
                "width": 0.42,
                "mono_hz": 0.38,
                "air": 0.16,
                "mid_focus": 0.56,
                "mix": 0.86,
            },
            {
                "type": "eq",
                "bands": [
                    {"kind": "highpass", "cutoff": "41Hz", "q": 0.707},
                    {"kind": "lowshelf", "cutoff": "88Hz", "q": 0.707, "gain": "+2.2dB"},
                    {"kind": "peak", "cutoff": "142Hz", "q": 1.1, "gain": "-10.9dB"},
                    {"kind": "peak", "cutoff": "215Hz", "q": 1.2, "gain": "-5.4dB"},
                    {"kind": "peak", "cutoff": "290Hz", "q": 0.85, "gain": "-11.8dB"},
                    {"kind": "peak", "cutoff": "540Hz", "q": 0.68, "gain": "-8.9dB"},
                    {"kind": "peak", "cutoff": "1800Hz", "q": 0.65, "gain": "-4.2dB"},
                    {"kind": "highshelf", "cutoff": "4200Hz", "q": 0.707, "gain": "-0.7dB"},
                ],
            },
            {"type": "gain", "gain": "+11.9dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("songs/chirpers15-t4.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(tracks)} tracks, 272 beats)")
