#!/usr/bin/env python3
"""Generate chirpers15-t6 v15: 'Closing Bell at The Damp Cellar' (Crooked Wax, live z126 9e3ca3e7, ZERO vocals).

Deep GhostTown / Baxter MPC-gate & dark-cellar overhaul of t6:
- Preserves t6's exact 7-section 292-beat form (88bpm 4/4 -> 76bpm 6/4 Cathedral C -> 96bpm 4/4 Switch-Up D
  -> exact Hook B' -> hushed Outro), A Phrygian-Noir / F Lydian-Noir / C Phrygian keys, Closing Bell
  Cimbalom & Wurlitzer signature, Switch-Up D t1-Cobweb quote, and all 3 live z126 engines (nyabinghi/occitania/garifuna).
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


def make_kick_88(bars, heavy=False):
    ev = []
    for b in range(bars):
        o = b * 4.0
        if b % 8 == 7:
            ev.append((o + 0.00, 0.30, "C2", 0.94))
            ev.append((o + 2.04, 0.30, "C2", 0.88))
            continue
        ev.append((o + 0.00, 0.32, "C2", 0.94))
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


def make_snare_88(bars, dense=False):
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


def make_hats_88(bars, open_accent=False):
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


def make_riq_88(bars):
    ev = []
    for b in range(bars):
        o = b * 4.0
        for idx, s in enumerate([0.58, 1.64, 2.60, 3.62]):
            if (b + idx) % 3 == 0:
                ev.append((o + s, 0.14, "A4" if idx % 2 == 0 else "E5", 0.68))
    return seq_from_events(ev, bars * 4.0)


def make_switch_kick_96(bars):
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


# Section map (292 beats total):
# Intro         :   0.. 24 (24b =  6 bars of 4/4 @ 88 bpm, A Phrygian-Noir)
# Verse A       :  24.. 84 (60b = 15 bars of 4/4 @ 88 bpm, A Phrygian-Noir)
# Hook B        :  84..128 (44b = 11 bars of 4/4 @ 88 bpm, A Phrygian-Noir — EXACT repeat in Hook B')
# Cathedral C   : 128..164 (36b =  6 bars of 6/4 @ 76 bpm, F Lydian-Noir hushed bell breakdown)
# Switch-Up D   : 164..216 (52b = 13 bars of 4/4 @ 96 bpm, C Phrygian — quotes t1 Cobweb Vinyl!)
# Hook B'       : 216..260 (44b = 11 bars of 4/4 @ 88 bpm, A Phrygian-Noir — EXACT repeat of Hook B)
# Outro A'      : 260..292 (32b =  8 bars of 4/4 @ 88 bpm, A Phrygian-Noir)

# 1. Gated Cellar Sub-Drops (short 0.55b-0.75b low hits with dead-black gaps)
DEEP_A_60 = (
    "A1/0.65b@0.92 r/1.35b Bb1/0.55b@0.82 r/1.45b "
    "G1/0.65b@0.88 r/1.35b F1/0.55b@0.84 r/1.45b "
    "A1/0.65b@0.92 r/1.35b E1/0.55b@0.86 r/1.45b "
    "G1/0.60b@0.88 r/1.40b E1/0.50b@0.84 r/1.50b "
) * 3 + "A1/0.65b@0.92 r/1.35b Bb1/0.55b@0.84 r/1.45b E1/0.60b@0.84 r/3.40b A1/0.60b@0.86 r/3.40b "

DEEP_B_44 = (
    "A1/0.70b@0.94 r/1.30b C2/0.50b@0.84 r/0.50b Bb1/0.65b@0.90 r/0.35b "
    "G1/0.65b@0.88 r/1.35b E1/0.65b@0.88 r/1.35b " * 5
    + "A1/0.65b@0.90 r/1.35b E1/0.60b@0.86 r/1.40b "
)
DEEP_C_36 = (
    "F1/0.85b@0.82 r/5.15b B1/0.85b@0.78 r/5.15b A1/0.85b@0.80 r/5.15b "
    "G1/0.85b@0.78 r/5.15b F1/0.85b@0.76 r/5.15b E1/0.85b@0.72 r/5.15b "
)
DEEP_D_52 = (
    "C2/0.65b@0.94 r/1.35b Db2/0.55b@0.88 r/1.45b "
    "G1/0.65b@0.90 r/1.35b Bb1/0.60b@0.90 r/1.40b " * 6
    + "C2/0.65b@0.90 r/1.35b G1/0.60b@0.86 r/1.40b "
)
DEEP_OUT_32 = (
    "A1/0.75b@0.76 r/3.25b Bb1/0.65b@0.66 r/3.35b "
    "G1/0.65b@0.62 r/3.35b E1/0.60b@0.56 r/3.40b "
    "A1/0.65b@0.48 r/7.35b A1/0.70b@0.38 r/7.30b "
)

# 2. Gated Tube P-Bass Stabs
BASS_A_60 = (
    "A1/0.55b@0.90 r/1.45b E2/0.45b@0.82 r/0.55b Bb1/0.45b@0.82 r/0.55b "
    "G1/0.55b@0.88 r/1.45b F1/0.55b@0.86 r/0.45b E1/0.40b@0.78 r/0.60b "
    "A1/0.55b@0.90 r/1.45b C2/0.50b@0.86 r/0.50b Bb1/0.40b@0.82 r/0.60b "
    "F1/0.55b@0.90 r/1.45b E1/0.60b@0.88 r/1.40b "
) * 3 + (
    "A1/0.55b@0.90 r/1.45b C2/0.50b@0.86 r/1.50b "
    "F1/0.55b@0.90 r/1.45b E1/0.55b@0.86 r/1.45b "
    "A1/0.55b@0.88 r/1.45b E1/0.55b@0.84 r/1.45b "
)
BASS_B_44 = (
    "A1/0.60b@0.92 r/1.40b C2/0.45b@0.84 r/0.55b Bb1/0.50b@0.88 r/0.50b "
    "G1/0.55b@0.88 r/1.45b E1/0.55b@0.88 r/0.45b F1/0.40b@0.80 r/0.60b " * 5
    + "A1/0.60b@0.90 r/1.40b E1/0.55b@0.86 r/1.45b "
)
BASS_D_52 = (
    "C2/0.55b@0.92 r/0.95b G2/0.40b@0.84 r/0.10b Db2/0.50b@0.90 r/0.50b C2/0.45b@0.86 r/0.55b "
    "Bb1/0.55b@0.90 r/0.95b Ab1/0.40b@0.82 r/0.10b G1/0.55b@0.90 r/1.45b " * 6
    + "C2/0.55b@0.90 r/1.45b G1/0.55b@0.86 r/1.45b "
)

# 3. Closing-Bell Cimbalom MPC Chops (Intro, Hook B, Hook B', Outro)
BELL_INTRO_24 = (
    "A4/0.40b@0.82 r/0.60b C5/0.36b@0.74 r/0.64b E5/0.45b@0.84 r/1.55b "
    "F5/0.38b@0.78 r/0.62b E5/0.42b@0.80 r/0.58b Bb4/0.45b@0.74 r/1.55b "
) * 3
BELL_B_44 = (
    "A5/0.38b@0.86 r/0.24b F5/0.38b@0.84 r/0.64b E5/0.36b@0.80 r/0.64b C5/0.42b@0.82 r/0.94b "
    "r/0.12b A4/0.38b@0.84 r/0.58b Bb4/0.38b@0.86 r/0.64b E4/0.48b@0.82 r/1.42b " * 5
    + "A5/0.40b@0.84 r/0.60b E5/0.40b@0.80 r/0.60b Bb4/0.45b@0.78 r/1.55b "
)
BELL_OUT_32 = (
    "A4/0.40b@0.76 r/0.60b C5/0.36b@0.68 r/0.64b E5/0.45b@0.78 r/1.55b "
    "F5/0.38b@0.72 r/0.62b E5/0.42b@0.74 r/0.58b Bb4/0.45b@0.68 r/1.55b "
) * 2 + (
    "A4/0.48b@0.64 r/1.52b E5/0.48b@0.58 r/1.52b "
    "Bb4/0.45b@0.52 r/1.55b A4/0.55b@0.46 r/3.45b A4/0.60b@0.36 r/5.40b "
)

# 4. MPC-Chopped Barky Wurlitzer 200A Jazz-Hop Chords
WURLI_INTRO_24 = (
    "A3,C4,E4,G4/0.55b@0.78 r/3.45b Bb3,D4,F4,A4/0.55b@0.74 r/3.45b G3,Bb3,D4,F4/0.55b@0.74 r/3.45b "
    "F3,A3,C4,E4/0.55b@0.72 r/3.45b E3,G#3,B3,D4/0.55b@0.74 r/3.45b A3,C4,E4/0.60b@0.70 r/3.40b "
)
WURLI_B_44 = (
    "A3,C4,E4,G4/0.50b@0.86 r/1.50b Bb3,D4,F4,A4/0.48b@0.84 r/1.52b "
    "G3,Bb3,D4,F4/0.50b@0.84 r/1.50b E3,G#3,B3,D4/0.55b@0.86 r/1.45b " * 5
    + "A3,C4,E4,G4/0.50b@0.84 r/1.50b E3,G#3,B3,D4/0.55b@0.82 r/1.45b "
)
WURLI_OUT_32 = (
    "A3,C4,E4,G4/0.55b@0.70 r/3.45b Bb3,D4,F4,A4/0.55b@0.64 r/3.45b "
    "G3,Bb3,D4,F4/0.55b@0.60 r/3.45b F3,A3,C4,E4/0.55b@0.56 r/3.45b "
    "E3,G#3,B3,D4/0.55b@0.50 r/3.45b A3,C4,E4/0.60b@0.44 r/3.40b A3,C4,E4/0.70b@0.36 r/7.30b "
)

# 5. Steppe Dombra Dry Nomadic Lute MPC Slices (Verse A & Hook B/B')
DOMBRA_A_60 = (
    "r/1.58b A3/0.38b@0.84 r/0.62b C4/0.36b@0.78 r/1.06b "
    "r/1.58b F3/0.38b@0.82 r/0.62b E3/0.42b@0.80 r/1.00b "
    "r/1.58b E4/0.38b@0.86 r/0.62b F4/0.36b@0.80 r/1.06b "
    "r/1.58b A3/0.38b@0.82 r/0.62b E3/0.42b@0.80 r/1.00b "
) * 3 + (
    "r/1.58b A3/0.38b@0.84 r/0.62b Bb3/0.42b@0.78 r/1.00b "
    "r/1.58b F3/0.38b@0.82 r/0.62b E3/0.42b@0.76 r/1.00b "
    "r/1.58b A3/0.38b@0.82 r/0.62b E3/0.42b@0.76 r/1.00b "
)
DOMBRA_B_44 = (
    "r/1.0b A3/0.45b@0.86 r/0.55b E4/0.40b@0.80 r/0.60b F4/0.45b@0.82 r/0.55b "
    "r/1.0b Bb3/0.45b@0.84 r/0.55b G3/0.40b@0.78 r/0.60b E3/0.45b@0.80 r/0.55b " * 5
    + "r/1.0b A3/0.45b@0.84 r/0.55b Bb3/0.40b@0.78 r/0.60b E3/0.45b@0.78 r/0.55b "
)

# 6. Mediterranean Laud Counter-Stabs
LAUD_A_60 = (
    "r/2.6b E4/0.45b@0.84 r/0.45b F4/0.55b@0.86 r/3.95b "
    "r/2.2b D4/0.42b@0.82 r/0.58b C4/0.48b@0.84 r/0.52b Bb3/0.55b@0.80 r/3.25b " * 3
    + "r/2.6b E4/0.45b@0.84 r/0.45b Bb3/0.55b@0.84 r/3.95b "
    + "r/2.0b A3/0.50b@0.82 r/1.50b "
)
LAUD_B_44 = (
    "E4/0.55b@0.86 r/1.45b C4/0.48b@0.84 r/1.52b "
    "G3/0.55b@0.84 r/1.45b E3/0.60b@0.86 r/1.40b " * 5
    + "E4/0.55b@0.84 r/1.45b A3/0.55b@0.80 r/1.45b "
)

# 7. Cathedral Breakdown C (36b = 6 bars of 6/4 @ 76 bpm, F Lydian-Noir): sparse dark bursts in black void
CATH_KANTELE_36 = (
    "F4/0.55b@0.78 r/2.45b B4/0.50b@0.76 r/2.50b "
    "D5/0.55b@0.76 r/2.45b A4/0.50b@0.74 r/2.50b "
    "F4/0.55b@0.76 r/2.45b E5/0.50b@0.76 r/2.50b "
    "C5/0.55b@0.74 r/2.45b G4/0.50b@0.72 r/2.50b "
    "F4/0.60b@0.74 r/2.40b A4/0.55b@0.70 r/2.45b "
    "F4/0.65b@0.68 r/5.35b "
)
CATH_SULING_36 = (
    "r/1.5b B4/0.65b@0.76 r/3.85b "
    "r/1.5b G4/0.65b@0.74 r/3.85b "
    "r/1.5b C5/0.65b@0.76 r/3.85b "
    "r/1.5b A4/0.65b@0.72 r/3.85b "
    "r/1.5b F4/0.65b@0.70 r/3.85b "
    "r/2.0b E4/0.75b@0.66 r/3.25b "
)

# 8. Switch-Up D (52b = 13 bars of 4/4 @ 96 bpm, C Phrygian): Clipped Virginal t1-Cobweb quote & Tangent chops
SWITCH_VIRGINAL_52 = (
    "r/0.58b C4/0.32b@0.84 r/0.70b G4/0.32b@0.86 r/0.68b Db4/0.32b@0.82 r/0.70b B3/0.32b@0.84 r/0.38b "
    "r/0.58b C4/0.32b@0.84 r/0.70b Ab4/0.32b@0.84 r/0.68b G4/0.32b@0.82 r/0.70b B3/0.32b@0.78 r/0.38b " * 6
    + "r/0.58b C4/0.32b@0.84 r/0.70b G4/0.32b@0.84 r/0.68b Db4/0.38b@0.80 r/1.02b "
)
SWITCH_TANGENT_52 = (
    "C3,Eb3,G3/0.42b@0.88 r/1.08b Db3,F3,Ab3/0.38b@0.84 r/1.12b G2,B2,D3/0.40b@0.86 r/0.60b " * 13
)

# 9. Non-vocal Turntable Cuts (ScratchKind::Rhodes ONLY — zero vocals)
SCRATCH_TURNS = (
    rest(22) + "A3/0.5b@0.76 r/0.5b E3/0.5b@0.74 r/0.5b "
    + rest(58) + "A3/0.4b@0.78 r/0.6b E3/0.4b@0.74 r/0.6b "
    + rest(78) + "C4/0.5b@0.76 r/0.5b G3/0.5b@0.74 r/0.5b "
    + rest(50) + "A3/0.4b@0.78 r/0.6b E3/0.4b@0.76 r/0.6b "
    + rest(76)
)

tracks = [
    # 0. Subtle warm cellar vinyl air bed (lowpass 220Hz, zero noise/acetate, dr ~32dB & 0 buried)
    {
        "name": "cellar_vinyl_air_bed",
        "patch": {
            "synth": {
                "layers": [
                    {"type": "osc", "wave": "saw", "level": 0.28},
                    {"type": "osc", "wave": "tri", "detune": "-12st", "level": 0.24},
                ],
                "filters": [
                    {"kind": "highpass", "cutoff": "115Hz", "q": 0.707},
                    {"kind": "lowpass", "cutoff": "240Hz", "q": 0.707},
                ],
                "amp": "80ms 0 1 180ms",
            },
            "fx": [
                {"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.44, "age": 0.50, "tone": 0.32, "noise": 0.0, "spread": 0.46, "mix": 0.72},
            ],
        },
        "gain": "-7.2dB",
        "score": "D3,A3/24b@0.42 C3,G3/60b@0.44 A2,E3/44b@0.46 F2,C3/36b@0.40 G2,D3/52b@0.46 A2,E3/44b@0.46 E3,B3/32b@0.38 ",
    },
    # 1. Cellar Sub-Drops through Acetate Dubplate (tight 32ms gate)
    {
        "name": "cellar_sub_acetate",
        "patch": {
            "synth": {"layers": ["sine"], "amp": "4ms 0 1 32ms"},
            "fx": [{"type": "archive", "kind": "acetate", "wear": 0.14, "flutter": 0.06, "noise": 0.0, "drive": 0.36, "spread": 0.0, "mix": 0.60}],
        },
        "gain": "-10.5dB",
        "score": rest(24) + DEEP_A_60 + DEEP_B_44 + DEEP_C_36 + DEEP_D_52 + DEEP_B_44 + DEEP_OUT_32,
    },
    # 2. Gated Tube P-Bass through REDDI + OTO BOUM + UKstepper (28ms gate)
    {
        "name": "reddi_otoboum_ukstepper_bass",
        "patch": {
            "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "2ms 0 1 28ms"},
            "fx": [
                {"type": "dibox", "kind": "reddi", "drive": 0.66, "body": 0.74, "air": 0.36, "pad": 0.10, "spread": 0.14, "mix": 0.88},
                {"type": "heatbox", "kind": "otoboum", "drive": 0.62, "cutoff": 0.48, "env_amt": 0.40, "res": 0.42, "spread": 0.18, "mix": 0.82},
                {"type": "dubpre", "kind": "ukstepper", "sub": 0.80, "mid": 0.46, "high": 0.34, "drive": 0.56, "sweep": 0.48, "spread": 0.22, "mix": 0.56},
            ],
        },
        "gain": "-9.5dB",
        "score": rest(24) + BASS_A_60 + BASS_B_44 + rest(36) + BASS_D_52 + BASS_B_44 + rest(32),
    },
    # 3. Drunk UK Boom-Bap Kick: Cratekit MPC3000
    {
        "name": "boombap_cratekit_mpc3000",
        "patch": "cratekit-mpc3000",
        "gain": "-5.2dB",
        "score": rest(24) + make_kick_88(15, False) + make_kick_88(11, True) + rest(36) + make_switch_kick_96(13) + make_kick_88(11, True) + rest(32),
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
        "score": rest(24) + make_snare_88(15, False) + make_snare_88(11, True) + rest(36) + make_snare_88(13, True) + make_snare_88(11, True) + rest(32),
    },
    # 5. Crisp 909 Snare-Crack in Hook B, Switch D & Hook B' (38ms gate)
    {
        "name": "boombap_snare_crack909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 38ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.64, "release": 0.24, "tone": 0.70, "iron": 0.68, "spread": 0.26, "mix": 0.80}],
        },
        "gain": "-6.5dB",
        "score": rest(84) + make_snare_88(11, True) + rest(36) + make_snare_88(13, True) + make_snare_88(11, True) + rest(32),
    },
    # 6. Sparse Choked Vinyl Hi-Hats (32ms gate)
    {
        "name": "boombap_hats_compex909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 32ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.54, "release": 0.22, "tone": 0.68, "iron": 0.60, "spread": 0.34, "mix": 0.70}],
        },
        "gain": "-4.2dB",
        "score": rest(24) + make_hats_88(15, False) + make_hats_88(11, True) + rest(36) + make_hats_88(13, True) + make_hats_88(11, True) + rest(32),
    },
    # 7. Dusty Brass Riq Offbeat Sizzle
    {
        "name": "boombap_riq_sizzle",
        "patch": "frameperc-riq",
        "gain": "-7.5dB",
        "score": rest(24) + make_riq_88(15) + make_riq_88(11) + rest(36) + make_riq_88(13) + make_riq_88(11) + rest(32),
    },
    # 8. Closing-Bell Cimbalom (MPC-choked 26ms release, dry warpedvinyl)
    {
        "name": "closingbell_cimbalom_warped",
        "patch": {
            "synth": {"layers": [{"type": "cimbalom", "cimbalom": {"kind": "cimbalom", "courses": 0.72, "body": 0.72, "spread": 0.52, "hammer": 0.68, "damp": 0.38, "shimmer": 0.48}}], "amp": "2ms 0 1 26ms"},
            "fx": [{"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.52, "age": 0.50, "tone": 0.54, "noise": 0.0, "spread": 0.42, "mix": 0.72}],
        },
        "gain": "-5.5dB",
        "score": BELL_INTRO_24 + rest(60) + BELL_B_44 + rest(88) + BELL_B_44 + BELL_OUT_32,
    },
    # 9. Barky Wurlitzer 200A Jazz-Hop MPC Chords (26ms gate)
    {
        "name": "cellar_wurli_200a",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli"}}], "amp": "3ms 0 1 26ms"},
            "fx": [{"type": "keyamp", "kind": "wurli200", "drive": 0.50, "motion": 0.34, "tone": 0.56, "cab": 0.68, "spread": 0.42, "mix": 0.80}],
        },
        "gain": "-7.0dB",
        "score": WURLI_INTRO_24 + rest(60) + WURLI_B_44 + rest(88) + WURLI_B_44 + WURLI_OUT_32,
    },
    # 10. Steppe Dombra Dry Nomadic Lute MPC Slices (Fishman + Sta-Level, 24ms gate)
    {
        "name": "alley_dombra_stalevel",
        "patch": {
            "synth": {"layers": [{"type": "steppe", "steppe": {"kind": "dombra", "body": 0.76, "sustain": 0.52, "spread": 0.46, "strum": 0.64, "bright": 0.58, "drone": 0.34}}], "amp": "2ms 0 1 24ms"},
            "fx": [
                {"type": "dibox", "kind": "fishman", "drive": 0.56, "body": 0.74, "air": 0.48, "pad": 0.10, "spread": 0.40, "mix": 0.86},
                {"type": "limitbox", "kind": "stalevel", "drive": 0.60, "release": 0.48, "tone": 0.56, "iron": 0.72, "spread": 0.30, "mix": 0.82},
            ],
        },
        "gain": "-6.0dB",
        "score": rest(24) + DOMBRA_A_60 + DOMBRA_B_44 + rest(88) + DOMBRA_B_44 + rest(32),
    },
    # 11. Mediterranean Laud 12-String Counter-Stabs (Revox + Gen Loss, 26ms gate)
    {
        "name": "alley_laud_revox",
        "patch": {
            "synth": {"layers": [{"type": "medstring", "medstring": {"kind": "laud", "wood": 0.76, "sustain": 0.54, "spread": 0.48, "pick": 0.70, "course": 0.68, "tremolo": 0.28}}], "amp": "2ms 0 1 26ms"},
            "fx": [
                {"type": "reeldeck", "kind": "revox", "flux": 0.56, "speed": 0.52, "flutter": 0.36, "bump": 0.58, "spread": 0.38, "mix": 0.78},
                {"type": "lofibox", "kind": "genloss", "wobble": 0.46, "age": 0.48, "tone": 0.58, "noise": 0.0, "spread": 0.38, "mix": 0.72},
            ],
        },
        "gain": "-7.5dB",
        "score": rest(24) + LAUD_A_60 + LAUD_B_44 + rest(88) + LAUD_B_44 + rest(32),
    },
    # 12. Live z124 Forro Rabeca gritty bowed stabs in Hook B & exact Hook B' (22ms gate)
    {
        "name": "hook_occitania_boha_z126",
        "patch": {
            "synth": {"layers": [{"type": "occitania", "occitania": {"kind": "boha", "breath": 0.58, "drone": 0.54, "bite": 0.54, "mistral": 0.18, "sustain": 0.44, "spread": 0.52}}], "amp": "4ms 0 1 22ms"},
        },
        "gain": "-8.5dB",
        "score": rest(84) + LAUD_B_44 + rest(88) + LAUD_B_44 + rest(32),
    },
    # 13. Live z118 Dubpre Rotaryiso chord punches in Hook B & exact Hook B'
    {
        "name": "hook_dubpre_rotaryiso_z118",
        "patch": "dubpre-rotaryiso",
        "gain": "-10.5dB",
        "score": rest(84) + WURLI_B_44 + rest(88) + WURLI_B_44 + rest(32),
    },
    # 14. Soundsys Dubsiren section accents
    {
        "name": "hook_soundsys_dubsiren_z118",
        "patch": "soundsys-dubsiren",
        "gain": "-10.5dB",
        "score": rest(84) + ("r/2b F4/1.0b@0.74 r/19.0b " * 2) + rest(92) + ("r/2b F4/1.0b@0.74 r/19.0b " * 2) + rest(36),
    },
    # 15. Cathedral Breakdown C (76 bpm 6/4, F Lydian-Noir): Hushed Finnish Kantele Harp bursts (28ms gate)
    {
        "name": "cathedral_kantele_warped",
        "patch": {
            "synth": {"layers": [{"type": "cimbalom", "cimbalom": {"kind": "kantele", "courses": 0.66, "body": 0.76, "spread": 0.52, "hammer": 0.56, "damp": 0.40, "shimmer": 0.48}}], "amp": "3ms 0 1 28ms"},
            "fx": [{"type": "lofibox", "kind": "shallowwater", "wobble": 0.60, "age": 0.50, "tone": 0.46, "noise": 0.0, "spread": 0.46, "mix": 0.72}],
        },
        "gain": "-10.0dB",
        "score": rest(128) + CATH_KANTELE_36 + rest(128),
    },
    # 16. Cathedral Breakdown C: Hollow Balinese Suling Bamboo Flute bursts (28ms gate)
    {
        "name": "cathedral_suling_shallowwater",
        "patch": {
            "synth": {"layers": [{"type": "templereed", "templereed": {"kind": "suling", "bore": 0.72, "hall": 0.20, "spread": 0.50, "breath": 0.50, "bite": 0.46, "drone": 0.24}}], "amp": "6ms 0 1 28ms"},
        },
        "gain": "-10.5dB",
        "score": rest(128) + CATH_SULING_36 + rest(128),
    },
    # 17. Cathedral Breakdown C: live z124 Palmwine Algaita shawm cries (24ms gate)
    {
        "name": "cathedral_garifuna_wadabagei_z126",
        "patch": {
            "synth": {"layers": [{"type": "garifuna", "garifuna": {"kind": "wadabagei", "beach": 0.16, "sustain": 0.42, "spread": 0.50, "punta": 0.54, "bite": 0.50, "mahogany": 0.68}}], "amp": "4ms 0 1 24ms"},
        },
        "gain": "-11.0dB",
        "score": rest(128) + "r/1.5b F4/0.60b@0.68 r/4.90b Ab4/0.60b@0.66 r/6.40b G4/0.60b@0.64 r/6.40b F4/0.65b@0.64 r/14.35b " + rest(128),
    },
    # 18. Cathedral Breakdown C: live z124 Mapuche Kultrun ceremonial frame drum hits (26ms gate)
    {
        "name": "cathedral_nyabinghi_funde_z126",
        "patch": {
            "synth": {"layers": [{"type": "nyabinghi", "nyabinghi": {"kind": "funde", "yard": 0.16, "sustain": 0.44, "spread": 0.48, "chant": 0.54, "bite": 0.56, "cedar": 0.68}}], "amp": "3ms 0 1 26ms"},
        },
        "gain": "-9.0dB",
        "score": rest(128) + "F3/0.60b@0.78 r/11.40b Eb3/0.60b@0.76 r/11.40b C3/0.65b@0.74 r/11.35b " + rest(128),
    },
    # 19. Cathedral Breakdown C: live z124 Cumbia Alegre low hand-drum hits (24ms gate)
    {
        "name": "cathedral_occitania_bodega_z126",
        "patch": {
            "synth": {"layers": [{"type": "occitania", "occitania": {"kind": "bodega", "breath": 0.56, "drone": 0.54, "bite": 0.52, "mistral": 0.16, "sustain": 0.44, "spread": 0.48}}], "amp": "2ms 0 1 24ms"},
        },
        "gain": "-9.0dB",
        "score": rest(128) + "r/3.0b F2/0.60b@0.78 r/14.40b C2/0.60b@0.76 r/17.40b " + rest(128),
    },
    # 20. Switch-Up D (96 bpm, C Phrygian): live z124 Forro Zabumba bass drum thuds (24ms gate)
    {
        "name": "switch_nyabinghi_rumbabox_z126",
        "patch": {
            "synth": {"layers": [{"type": "nyabinghi", "nyabinghi": {"kind": "rumbabox", "yard": 0.16, "sustain": 0.44, "spread": 0.44, "chant": 0.56, "bite": 0.58, "cedar": 0.70}}], "amp": "2ms 0 1 24ms"},
        },
        "gain": "-7.5dB",
        "score": rest(164) + ("C2/0.55b@0.88 r/1.45b G1/0.45b@0.82 r/0.55b Bb1/0.45b@0.84 r/0.55b C2/0.55b@0.80 r/3.45b " * 6) + "C2/0.55b@0.86 r/3.45b " + rest(76),
    },
    # 21. Switch-Up D: Earlykeys Virginal quoting t1's Cobweb Vinyl motif (22ms gate)
    {
        "name": "switch_virginal_t1quote",
        "patch": {
            "synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "virginal", "quill": 0.74, "choir": 0.54, "damp": 0.34, "case_wood": 0.72, "room": 0.18, "spread": 0.50}}], "amp": "2ms 0 1 22ms"},
            "fx": [{"type": "lofibox", "kind": "sp303", "wobble": 0.48, "age": 0.52, "tone": 0.50, "noise": 0.0, "spread": 0.40, "mix": 0.74}],
        },
        "gain": "-6.0dB",
        "score": rest(164) + SWITCH_VIRGINAL_52 + rest(76),
    },
    # 22. Switch-Up D: Earlykeys Tangent Piano Chops through Noble DI + SP-1200 (24ms gate)
    {
        "name": "switch_tangent_sp1200",
        "patch": {
            "synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "tangentpiano", "quill": 0.70, "choir": 0.56, "damp": 0.34, "case_wood": 0.74, "room": 0.18, "spread": 0.48}}], "amp": "2ms 0 1 24ms"},
            "fx": [
                {"type": "dibox", "kind": "noble", "drive": 0.62, "body": 0.76, "air": 0.44, "pad": 0.10, "spread": 0.36, "mix": 0.86},
                {"type": "dac", "kind": "sp1200", "clock": 0.68, "filter": 0.62, "grit": 0.52, "res": 0.30, "stereo": 0.32, "mix": 0.80},
            ],
        },
        "gain": "-5.5dB",
        "score": rest(164) + SWITCH_TANGENT_52 + rest(76),
    },
    # 23. Non-vocal Turntable Cuts (ScratchKind::Rhodes ONLY — zero vocals)
    {
        "name": "turntable_rhodes_cuts",
        "patch": {
            "synth": {"layers": [{"type": "scratch", "scratch": {"kind": "rhodes", "platter": 0.94, "fader": 0.84, "crackle": 0.28, "torque": 0.74, "cartridge": 0.66, "pattern": 0.74}}], "amp": "2ms 0 1 35ms"},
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
        "title": "Closing Bell at The Damp Cellar",
        "track": 6,
        "year": 2026,
        "genre": "Instrumental Wonky UK Hip-Hop (High Focus / GhostTown style)",
    },
    "tempo": [
        {"at": "0b", "bpm": 88, "meter": "4/4"},
        {"at": "128b", "bpm": 76, "meter": "6/4"},
        {"at": "164b", "bpm": 96, "meter": "4/4"},
        {"at": "216b", "bpm": 88, "meter": "4/4"},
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
                    {"kind": "highpass", "cutoff": "36Hz", "q": 0.707},
                    {"kind": "lowshelf", "cutoff": "88Hz", "q": 0.707, "gain": "+4.4dB"},
                    {"kind": "peak", "cutoff": "71Hz", "q": 1.8, "gain": "-4.0dB"},
                    {"kind": "peak", "cutoff": "114Hz", "q": 1.1, "gain": "-3.5dB"},
                    {"kind": "peak", "cutoff": "155Hz", "q": 1.0, "gain": "-8.6dB"},
                    {"kind": "peak", "cutoff": "248Hz", "q": 0.95, "gain": "-8.2dB"},
                    {"kind": "peak", "cutoff": "340Hz", "q": 1.1, "gain": "-6.2dB"},
                    {"kind": "peak", "cutoff": "600Hz", "q": 0.70, "gain": "-7.2dB"},
                    {"kind": "peak", "cutoff": "2800Hz", "q": 0.85, "gain": "-2.6dB"},
                    {"kind": "highshelf", "cutoff": "5500Hz", "q": 0.707, "gain": "-0.6dB"},
                ],
            },
            {"type": "gain", "gain": "+13.8dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/c15t6v13-probe/chirpers15-t6.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(tracks)} tracks, 292 beats)")
