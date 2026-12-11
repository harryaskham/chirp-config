#!/usr/bin/env python3
"""Generate chirpers15-t6 v1: 'Closing Bell at The Damp Cellar' (Crooked Wax finale, live z115 pin efd14ad5, ZERO vocals).

Grand finale of Crooked Wax (High Focus / GhostTown instrumental wonky UK hip-hop, strictly zero vocals):
- Distinct key & tempo from t1..t5:
  - A Phrygian-Noir (88 bpm 4/4) -> F Lydian-Shadow Cathedral Breakdown C (76 bpm 6/4)
  - -> C Phrygian Brighton Basement Finale Flip D (96 bpm 4/4, quoting t1's Cobweb Vinyl motif!)
  - -> exact Hook B' repeat (88 bpm 4/4) -> hushed Closing Bell Outro (88 bpm 4/4).
- Completely fresh lead ensemble (zero vocals, all field names verified against z115 spec.rs):
  - cimbalom (cimbalom + kantele) through bigsky/warpedvinyl/mercury7,
  - epiano (wurli) through wurli200/pcm42,
  - steppe (dombra + sape) through fishman/stalevel,
  - medstring (laud + tzouras) through revox/genloss,
  - templereed (suling + launeddas) through mercury7/sp1200,
  - earlykeys (virginal + tangentpiano) quoting t1's Cobweb motif transposed into C Phrygian,
  - non-vocal scratch (rhodes) turnaround cuts, acetate sub, reddi/rs124 pbass, MPC 16th-note boom-bap.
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
        ev.append((o + 0.00, 0.44, "C2", 0.94))
        ev.append((o + 0.75, 0.25, "C2", 0.74))
        if b % 2 == 1:
            ev.append((o + 1.75, 0.25, "C2", 0.78))
        ev.append((o + 2.00, 0.44, "C2", 0.88))
        if heavy or b % 2 == 0:
            ev.append((o + 2.75, 0.25, "C2", 0.80))
        if b % 4 == 3:
            ev.append((o + 3.75, 0.25, "C2", 0.84))
    return seq_from_events(ev, bars * 4.0)


def make_snare_88(bars, dense=False):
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


def make_hats_88(bars, open_accent=False):
    ev = []
    for b in range(bars):
        o = b * 4.0
        steps = [0.00, 0.25, 0.50, 0.75, 1.00, 1.50, 1.75, 2.00, 2.25, 2.50, 2.75, 3.00, 3.50, 3.75]
        for s in steps:
            if b % 4 == 0 and s in (0.25, 2.25):
                continue
            if b % 4 == 2 and s in (1.75, 2.25):
                continue
            is_open = (s == 3.75 and (open_accent or b % 2 == 0)) or (s == 1.75 and b % 4 == 3)
            note = "A#2" if is_open else "F#2"
            vel = 0.86 if is_open else (0.76 if (s * 2) % 1 == 0 else 0.62)
            ev.append((o + s, 0.24 if is_open else 0.18, note, vel))
    return seq_from_events(ev, bars * 4.0)


def make_riq_88(bars):
    ev = []
    for b in range(bars):
        o = b * 4.0
        for idx, s in enumerate([0.25, 0.75, 1.75, 2.25, 2.75, 3.75]):
            if (b + idx) % 2 == 0:
                ev.append((o + s, 0.22, "A4" if idx % 2 == 0 else "E5", 0.78))
    return seq_from_events(ev, bars * 4.0)


def make_switch_kick_96(bars):
    ev = []
    for b in range(bars):
        o = b * 4.0
        ev.append((o + 0.00, 0.42, "C2", 0.92))
        ev.append((o + 0.75, 0.25, "C2", 0.76))
        ev.append((o + 1.75, 0.25, "C2", 0.80))
        ev.append((o + 2.00, 0.42, "C2", 0.88))
        if b % 2 == 1:
            ev.append((o + 2.75, 0.25, "C2", 0.78))
            ev.append((o + 3.75, 0.25, "C2", 0.82))
        else:
            ev.append((o + 3.50, 0.25, "C2", 0.74))
    return seq_from_events(ev, bars * 4.0)


# Section map (292 beats total, ~205 s):
# Intro         :   0.. 24 (24b =  6 bars of 4/4 @ 88 bpm, A Phrygian-Noir)
# Verse A       :  24.. 84 (60b = 15 bars of 4/4 @ 88 bpm, A Phrygian-Noir)
# Hook B        :  84..128 (44b = 11 bars of 4/4 @ 88 bpm, A Phrygian-Noir — EXACT repeat in Hook B')
# Cathedral C   : 128..164 (36b =  6 bars of 6/4 @ 76 bpm, F Lydian-Noir hushed bell breakdown)
# Switch-Up D   : 164..216 (52b = 13 bars of 4/4 @ 96 bpm, C Phrygian — quotes t1 Cobweb Vinyl!)
# Hook B'       : 216..260 (44b = 11 bars of 4/4 @ 88 bpm, A Phrygian-Noir — EXACT repeat of Hook B)
# Outro A'      : 260..292 (32b =  8 bars of 4/4 @ 88 bpm, A Phrygian-Noir — hushed closing bell)

# 1. Cellar Sub-Sine (safe A1/F1/E1/C2 register, zero 35 Hz boom!)
DEEP_A_60 = (
    "A1/2b@0.88 r/2b Bb1/2b@0.82 G1/2b@0.84 "
    "F1/2b@0.86 r/2b E1/2b@0.84 G1/2b@0.82 "
) * 3 + "A1/2b@0.88 r/2b Bb1/2b@0.82 E1/2b@0.84 A1/2b@0.86 r/2b "
DEEP_B_44 = "A1/2b@0.90 C2/2b@0.84 Bb1/2b@0.88 E1/2b@0.86 " * 5 + "A1/2b@0.88 E1/2b@0.84 "
DEEP_C_36 = "F1/6b@0.48 B1/6b@0.46 A1/6b@0.48 G1/6b@0.46 F1/6b@0.44 E1/6b@0.40 "
DEEP_D_52 = "C2/2b@0.88 Db2/2b@0.84 G1/2b@0.86 Bb1/2b@0.86 " * 6 + "C2/2b@0.86 G1/2b@0.84 "
DEEP_OUT_32 = "A1/4b@0.62 r/4b Bb1/4b@0.52 r/4b G1/4b@0.44 r/4b A1/2b@0.32 r/6b "

# 2. Tube P-Bass through Dibox REDDI + Limitbox RS124
BASS_A_60 = (
    "A1/1.5b@0.88 r/0.5b E2/1.5b@0.82 Bb1/0.5b@0.80 "
    "G1/1.5b@0.86 r/0.5b F1/1.5b@0.84 E1/0.5b@0.78 "
    "A1/1.5b@0.88 r/0.5b C2/1.5b@0.84 Bb1/0.5b@0.80 "
    "F1/1.5b@0.88 r/0.5b E1/2b@0.86 "
) * 3 + (
    "A1/1.5b@0.88 r/0.5b C2/1.5b@0.84 Bb1/0.5b@0.80 "
    "F1/1.5b@0.88 r/0.5b E1/2b@0.86 "
    "A1/2b@0.88 E1/2b@0.84 "
)
BASS_B_44 = (
    "A1/1.5b@0.90 r/0.5b C2/1b@0.84 Bb1/1b@0.86 "
    "G1/1.5b@0.88 r/0.5b E1/1.5b@0.88 F1/0.5b@0.80 "
) * 5 + "A1/1.5b@0.90 r/0.5b E1/2b@0.86 "
BASS_D_52 = (
    "C2/1.5b@0.90 G2/0.5b@0.82 Db2/1b@0.88 C2/1b@0.86 "
    "Bb1/1.5b@0.88 Ab1/0.5b@0.82 G1/1.5b@0.88 B1/0.5b@0.82 "
) * 6 + "C2/1.5b@0.88 r/0.5b G1/2b@0.84 "

# 3. Closing-Bell Cimbalom Arpeggios (Intro, Hook B, Hook B' & Outro)
BELL_INTRO_24 = (
    "A4/0.5b@0.78 C5/0.5b@0.72 E5/0.5b@0.80 F5/0.5b@0.74 E5/0.5b@0.72 Bb4/0.5b@0.68 A4/1b@0.74 "
    "G4/0.5b@0.76 Bb4/0.5b@0.70 D5/0.5b@0.78 C5/0.5b@0.72 Bb4/0.5b@0.70 E4/1.5b@0.68 "
) * 3
BELL_B_44 = (
    "A5/0.5b@0.84 G5/0.5b@0.76 F5/0.5b@0.82 E5/0.5b@0.78 C5/1b@0.80 Bb4/1b@0.76 "
    "A4/0.5b@0.82 E5/0.5b@0.76 Bb4/0.5b@0.80 G4/0.5b@0.74 E4/1.5b@0.76 r/0.5b "
) * 5 + "A5/0.5b@0.84 E5/0.5b@0.78 C5/1b@0.80 Bb4/1b@0.76 A4/1b@0.74 "
BELL_OUT_32 = (
    "A4/0.5b@0.72 C5/0.5b@0.66 E5/0.5b@0.74 F5/0.5b@0.68 E5/0.5b@0.66 Bb4/0.5b@0.62 A4/1b@0.66 "
    "G4/0.5b@0.68 Bb4/0.5b@0.62 D5/0.5b@0.70 C5/0.5b@0.64 Bb4/0.5b@0.62 E4/1.5b@0.60 "
) * 3 + (
    "A4/1b@0.56 C5/1b@0.50 E5/1.5b@0.48 "
    "Bb4/1b@0.44 A4/1.5b@0.38 r/2b "
)

# 4. Barky Wurlitzer 200A Jazz-Hop Chords (Intro, Hook B, Hook B' & Outro)
WURLI_INTRO_24 = "A3,C4,E4,G4/4b@0.68 Bb3,D4,F4,A4/4b@0.66 G3,Bb3,D4,F4/4b@0.64 F3,A3,C4,E4/4b@0.64 E3,G#3,B3,D4/4b@0.66 A3,C4,E4/4b@0.62 "
WURLI_B_44 = (
    "A3,C4,E4,G4/2b@0.82 Bb3,D4,F4,A4/2b@0.80 "
    "G3,Bb3,D4,F4/2b@0.80 E3,G#3,B3,D4/2b@0.82 " * 5
    + "A3,C4,E4,G4/2b@0.80 E3,G#3,B3,D4/2b@0.78 "
)
WURLI_OUT_32 = (
    "A3,C4,E4,G4/4b@0.64 Bb3,D4,F4,A4/4b@0.58 "
    "G3,Bb3,D4,F4/4b@0.54 F3,A3,C4,E4/4b@0.50 "
    "E3,G#3,B3,D4/4b@0.46 A3,C4,E4/4b@0.40 A3,C4,E4/2b@0.34 r/6b "
)

# 5. Steppe Dombra Dry Nomadic Lute Riff (Verse A & Hook B/B')
DOMBRA_A_60 = (
    "r/0.75b A3/0.5b@0.82 C4/0.5b@0.76 Bb3/0.75b@0.80 A3/0.5b@0.74 G3/1b@0.76 "
    "r/1b F3/0.5b@0.78 G3/0.5b@0.74 E3/1b@0.80 r/1b "
    "r/0.75b E4/0.5b@0.84 F4/0.5b@0.76 E4/0.75b@0.80 C4/0.5b@0.74 Bb3/1b@0.76 "
    "r/1b A3/0.5b@0.80 G3/0.5b@0.74 E3/1b@0.78 r/1b "
) * 3 + (
    "r/0.75b A3/0.5b@0.82 C4/0.5b@0.76 Bb3/0.75b@0.80 A3/0.5b@0.74 G3/1b@0.76 "
    "r/1b F3/0.5b@0.78 G3/0.5b@0.74 E3/1b@0.80 r/1b "
    "r/0.75b A3/0.5b@0.80 Bb3/0.75b@0.76 E3/1b@0.78 r/1b "
)
DOMBRA_B_44 = (
    "A3/0.75b@0.84 C4/0.5b@0.78 E4/0.75b@0.82 F4/1b@0.80 E4/1b@0.78 "
    "Bb3/0.75b@0.82 C4/0.5b@0.76 G3/0.75b@0.78 E3/2b@0.80 " * 5
    + "A3/0.75b@0.82 C4/0.5b@0.78 Bb3/0.75b@0.76 E3/2b@0.78 "
)

# 6. Mediterranean Laud Street-Alley Counter-Chops (Verse A & Hook B/B')
LAUD_A_60 = (
    "r/2b E4/0.5b@0.78 F4/0.5b@0.74 E4/1b@0.76 "
    "r/2b D4/0.5b@0.76 C4/0.5b@0.74 Bb3/1b@0.78 " * 7
    + "r/2b A3/0.5b@0.78 Bb3/0.5b@0.74 E3/1b@0.76 "
)
LAUD_B_44 = (
    "E4/1b@0.82 F4/0.5b@0.76 E4/0.5b@0.74 C4/1b@0.78 Bb3/1b@0.76 "
    "G3/1b@0.80 A3/0.5b@0.76 Bb3/0.5b@0.74 E3/2b@0.80 " * 5
    + "E4/1b@0.80 C4/1b@0.76 Bb3/1b@0.74 A3/1b@0.74 "
)

# 7. Cathedral Breakdown C (36b = 6 bars of 6/4 @ 76 bpm, F Lydian-Noir, hushed!)
CATH_KANTELE_36 = (
    "F4/1b@0.56 A4/1b@0.52 B4/1b@0.58 C5/1.5b@0.56 E5/1.5b@0.54 "
    "D5/1b@0.54 C5/1b@0.50 B4/1b@0.54 A4/1.5b@0.52 G4/1.5b@0.50 "
    "F4/1b@0.54 G4/1b@0.50 A4/1b@0.54 B4/1.5b@0.54 E5/1.5b@0.52 "
    "C5/1b@0.52 B4/1b@0.48 A4/1b@0.50 G4/1.5b@0.48 E4/1.5b@0.46 "
    "F4/1.5b@0.52 B4/1.5b@0.50 A4/1.5b@0.48 G4/1.5b@0.46 "
    "F4/2b@0.46 E4/4b@0.42 "
)
CATH_SULING_36 = (
    "r/1.5b B4/2b@0.54 A4/2.5b@0.50 "
    "r/1.5b G4/2b@0.52 E4/2.5b@0.48 "
    "r/1.5b C5/2b@0.54 B4/2.5b@0.50 "
    "r/1.5b A4/2b@0.50 G4/2.5b@0.46 "
    "r/1.5b F4/2b@0.48 E4/2.5b@0.44 "
    "r/2b E4/4b@0.40 "
)
CATH_SAPE_36 = "F3/6b@0.50 B3/6b@0.48 A3/6b@0.50 G3/6b@0.48 F3/6b@0.46 E3/6b@0.42 "

# 8. Switch-Up D (52b = 13 bars of 4/4 @ 96 bpm, C Phrygian): Quotes t1's Cobweb Vinyl motif transposed into C Phrygian!
SWITCH_VIRGINAL_52 = (
    "C4/0.75b@0.84 Eb4/0.5b@0.78 G4/0.75b@0.86 Db4/0.5b@0.80 B3/0.75b@0.82 C4/0.75b@0.80 "
    "C4/0.75b@0.84 Ab4/0.5b@0.80 G4/0.75b@0.84 Eb4/0.5b@0.78 D4/0.75b@0.80 B3/0.75b@0.76 " * 6
    + "C4/0.75b@0.84 Eb4/0.5b@0.78 G4/0.75b@0.84 Db4/1b@0.80 C4/1b@0.78 "
)
SWITCH_TANGENT_52 = (
    "C3,Eb3,G3/0.75b@0.82 r/0.75b Db3,F3,Ab3/0.5b@0.80 r/1b G2,B2,D3/0.5b@0.82 r/0.5b " * 13
)
SWITCH_LAUNEDDAS_52 = "C3/4b@0.64 Db3/4b@0.62 Bb2/4b@0.64 G2/4b@0.62 " * 3 + "C3/4b@0.60 "

# 9. Non-vocal Turntable Cuts (ScratchKind::Rhodes ONLY — zero vocals)
SCRATCH_TURNS = (
    rest(22) + "A3/1b@0.68 E3/1b@0.66 "
    + rest(58) + "A3/0.5b@0.70 E3/0.5b@0.66 A3/1b@0.70 "
    + rest(78) + "C4/1b@0.68 G3/1b@0.66 "
    + rest(50) + "A3/0.5b@0.70 E3/0.5b@0.68 A3/1b@0.70 "
    + rest(76)
)

tracks = [
    # 1. Cellar Sub-Sine through Acetate Dubplate
    {
        "name": "cellar_sub_acetate",
        "patch": {
            "synth": {"layers": ["sine"], "amp": "10ms 0 1 200ms"},
            "fx": [{"type": "archive", "kind": "acetate", "wear": 0.14, "flutter": 0.06, "noise": 0.02, "drive": 0.34, "spread": 0.0, "mix": 0.65}],
        },
        "gain": "-11.5dB",
        "score": rest(24) + DEEP_A_60 + DEEP_B_44 + DEEP_C_36 + DEEP_D_52 + DEEP_B_44 + DEEP_OUT_32,
    },
    # 2. Tube P-Bass through Dibox REDDI + Heatbox OTO BOUM + live z118 Dubpre UKstepper
    {
        "name": "reddi_otoboum_ukstepper_bass",
        "patch": {
            "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "4ms 0 1 190ms"},
            "fx": [
                {"type": "dibox", "kind": "reddi", "drive": 0.68, "body": 0.72, "air": 0.48, "pad": 0.10, "spread": 0.14, "mix": 0.90},
                {"type": "heatbox", "kind": "otoboum", "drive": 0.62, "cutoff": 0.60, "env_amt": 0.42, "res": 0.44, "spread": 0.18, "mix": 0.84},
                {"type": "dubpre", "kind": "ukstepper", "sub": 0.76, "mid": 0.56, "high": 0.50, "drive": 0.56, "sweep": 0.58, "spread": 0.22, "mix": 0.56},
            ],
        },
        "gain": "-9.5dB",
        "score": rest(24) + BASS_A_60 + BASS_B_44 + rest(36) + BASS_D_52 + BASS_B_44 + rest(32),
    },
    # 3. MPC 16th-Note Boom-Bap Kick: live z117 Cratekit MPC3000 warm woody boom-bap kit
    {
        "name": "boombap_cratekit_mpc3000",
        "patch": "cratekit-mpc3000",
        "gain": "-5.5dB",
        "score": rest(24) + make_kick_88(15, False) + make_kick_88(11, True) + rest(36) + make_switch_kick_96(13) + make_kick_88(11, True) + rest(32),
    },
    # 4. Crisp Vinyl Snare (Cajon through SP-1200 + Vinylsim)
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
        "score": rest(24) + make_snare_88(15, False) + make_snare_88(11, True) + rest(36) + make_snare_88(13, True) + make_snare_88(11, True) + rest(32),
    },
    # 5. Crisp 909 Snare-Crack in Hook B, Switch D & exact Hook B'
    {
        "name": "boombap_snare_crack909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 130ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.68, "release": 0.28, "tone": 0.92, "iron": 0.68, "spread": 0.28, "mix": 0.82}],
        },
        "gain": "-7.0dB",
        "score": rest(84) + make_snare_88(11, True) + rest(36) + make_snare_88(13, True) + make_snare_88(11, True) + rest(32),
    },
    # 6. MPC 16th-Note Crisp Vinyl Hi-Hats (TR-909 air shimmer)
    {
        "name": "boombap_hats_compex909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 110ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.54, "release": 0.24, "tone": 0.96, "iron": 0.62, "spread": 0.36, "mix": 0.60}],
        },
        "gain": "-2.5dB",
        "score": rest(24) + make_hats_88(15, False) + make_hats_88(11, True) + rest(36) + make_hats_88(13, True) + make_hats_88(11, True) + rest(32),
    },
    # 7. Dusty Brass Riq Offbeat Sizzle across Verse A, Hook B, Switch D & Hook B'
    {
        "name": "boombap_riq_sizzle",
        "patch": "frameperc-riq",
        "gain": "-6.0dB",
        "score": rest(24) + make_riq_88(15) + make_riq_88(11) + rest(36) + make_riq_88(13) + make_riq_88(11) + rest(32),
    },
    # 8. Closing-Bell Cimbalom through BigSky + Warped Vinyl (Intro, Hook B/B' & Outro)
    {
        "name": "closingbell_cimbalom_bigsky",
        "patch": {
            "synth": {"layers": [{"type": "cimbalom", "cimbalom": {"kind": "cimbalom", "courses": 0.72, "body": 0.68, "spread": 0.54, "hammer": 0.68, "damp": 0.14, "shimmer": 0.74}}], "amp": "4ms 0 1 280ms"},
            "fx": [
                {"type": "shimmerbox", "kind": "bigsky", "shimmer": 0.54, "decay": 0.58, "tone": 0.74, "mod_rate": 0.44, "spread": 0.54, "mix": 0.46},
                {"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.44, "age": 0.42, "tone": 0.76, "noise": 0.10, "spread": 0.40, "mix": 0.70},
            ],
        },
        "gain": "-7.5dB",
        "score": BELL_INTRO_24 + rest(60) + BELL_B_44 + rest(88) + BELL_B_44 + BELL_OUT_32,
    },
    # 9. Barky Wurlitzer 200A Jazz-Hop Chords through Wurli200 + PCM42 (Intro, Hook B/B' & Outro)
    {
        "name": "cellar_wurli_pcm42",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli"}}], "amp": "8ms 0 1 280ms"},
            "fx": [
                {"type": "keyamp", "kind": "wurli200", "drive": 0.48, "motion": 0.36, "tone": 0.70, "cab": 0.68, "spread": 0.42, "mix": 0.80},
                {"type": "echobox", "kind": "pcm42", "time": 0.42, "feedback": 0.30, "mod_depth": 0.28, "tone": 0.72, "spread": 0.40, "mix": 0.32},
            ],
        },
        "gain": "-8.0dB",
        "score": WURLI_INTRO_24 + rest(60) + WURLI_B_44 + rest(88) + WURLI_B_44 + WURLI_OUT_32,
    },
    # 10. Steppe Dombra Dry Wooden Plucks through Fishman DI + Sta-Level (Verse A & Hook B/B')
    {
        "name": "alley_dombra_stalevel",
        "patch": {
            "synth": {"layers": [{"type": "steppe", "steppe": {"kind": "dombra", "body": 0.76, "sustain": 0.74, "spread": 0.46, "strum": 0.62, "bright": 0.68, "drone": 0.38}}], "amp": "4ms 0 1 220ms"},
            "fx": [
                {"type": "dibox", "kind": "fishman", "drive": 0.56, "body": 0.74, "air": 0.64, "pad": 0.10, "spread": 0.40, "mix": 0.86},
                {"type": "limitbox", "kind": "stalevel", "drive": 0.60, "release": 0.52, "tone": 0.66, "iron": 0.72, "spread": 0.30, "mix": 0.82},
            ],
        },
        "gain": "-8.5dB",
        "score": rest(24) + DOMBRA_A_60 + DOMBRA_B_44 + rest(88) + DOMBRA_B_44 + rest(32),
    },
    # 11. Mediterranean Laud 12-String Counter-Chops through Revox + Gen Loss (Verse A & Hook B/B')
    {
        "name": "alley_laud_revox",
        "patch": {
            "synth": {"layers": [{"type": "medstring", "medstring": {"kind": "laud", "wood": 0.76, "sustain": 0.76, "spread": 0.48, "pick": 0.68, "course": 0.70, "tremolo": 0.32}}], "amp": "4ms 0 1 240ms"},
            "fx": [
                {"type": "reeldeck", "kind": "revox", "flux": 0.56, "speed": 0.54, "flutter": 0.36, "bump": 0.58, "spread": 0.38, "mix": 0.78},
                {"type": "lofibox", "kind": "genloss", "wobble": 0.46, "age": 0.46, "tone": 0.74, "noise": 0.10, "spread": 0.38, "mix": 0.72},
            ],
        },
        "gain": "-9.0dB",
        "score": rest(24) + LAUD_A_60 + LAUD_B_44 + rest(88) + LAUD_B_44 + rest(32),
    },
    # 12. Aegean Tzouras High Counter-Shadow purely in Hook B & exact Hook B'
    {
        "name": "hook_tzouras_mercury7",
        "patch": {
            "synth": {"layers": [{"type": "medstring", "medstring": {"kind": "tzouras", "wood": 0.72, "sustain": 0.74, "spread": 0.54, "pick": 0.74, "course": 0.68, "tremolo": 0.44}}], "amp": "4ms 0 1 240ms"},
            "fx": [{"type": "shimmerbox", "kind": "mercury7", "shimmer": 0.50, "decay": 0.58, "tone": 0.70, "mod_rate": 0.40, "spread": 0.52, "mix": 0.50}],
        },
        "gain": "-10.5dB",
        "score": rest(84) + LAUD_B_44 + rest(88) + LAUD_B_44 + rest(32),
    },
    # 12b. 1977 Birotron B90 (`optical`) 8-track tape-loop melancholic string-flute purely in Hook B & exact Hook B'
    {
        "name": "hook_birotron_8track",
        "patch": {
            "synth": {"layers": [{"type": "optical", "optical": {"kind": "birotron", "motor": 0.42, "tone": 0.66, "splice": 0.36, "grain": 0.30, "warmth": 0.60, "spread": 0.56}}], "amp": "20ms 0 1 320ms"},
            "fx": [{"type": "echobox", "kind": "pcm42", "time": 0.44, "feedback": 0.28, "mod_depth": 0.28, "tone": 0.68, "spread": 0.46, "mix": 0.32}],
        },
        "gain": "-13.0dB",
        "score": rest(84) + WURLI_B_44 + rest(88) + WURLI_B_44 + rest(32),
    },
    # 12c. Live z116 Glassharp Verrophone tuned glass tubes in Intro, Hook B/B' & Outro
    {
        "name": "cellar_glassharp_verrophone_z116",
        "patch": "glassharp-verrophone",
        "gain": "-16.5dB",
        "score": WURLI_INTRO_24 + rest(60) + WURLI_B_44 + rest(88) + WURLI_B_44 + WURLI_OUT_32,
    },
    # 12d. Live z117 Nordicfolk Hummel Swedish box zither chord-and-drone shadow in Hook B & exact Hook B'
    {
        "name": "hook_nordicfolk_hummel_z117",
        "patch": "nordicfolk-hummel",
        "gain": "-15.5dB",
        "score": rest(84) + WURLI_B_44 + rest(88) + WURLI_B_44 + rest(32),
    },
    # 12e. Live z118 Dubpre Rotaryiso + Soundsys Dubsiren + Talkdrum Dundun in Hook B, Switch D & exact Hook B'
    {
        "name": "hook_dubpre_rotaryiso_z118",
        "patch": "dubpre-rotaryiso",
        "gain": "-12.0dB",
        "score": rest(84) + WURLI_B_44 + rest(88) + WURLI_B_44 + rest(32),
    },
    {
        "name": "hook_soundsys_dubsiren_z118",
        "patch": "soundsys-dubsiren",
        "gain": "-13.0dB",
        "score": rest(84) + ("r/2b F4/2b@0.68 r/18b " * 2) + rest(88) + ("r/2b F4/2b@0.68 r/18b " * 2) + rest(32),
    },
    {
        "name": "estate_talkdrum_dundun_z118",
        "patch": "talkdrum-dundun",
        "gain": "-11.0dB",
        "score": rest(24) + ("r/3b C2/0.5b@0.72 F2/0.5b@0.74 " * 15) + rest(80) + ("r/3b G2/0.5b@0.72 C3/0.5b@0.74 " * 13) + rest(76),
    },
    # 13. Cathedral Breakdown C (76 bpm 6/4, F Lydian-Noir): Hushed Finnish Kantele Harp Whispers
    {
        "name": "cathedral_kantele_mercury7",
        "patch": {
            "synth": {"layers": [{"type": "cimbalom", "cimbalom": {"kind": "kantele", "courses": 0.66, "body": 0.72, "spread": 0.54, "hammer": 0.54, "damp": 0.14, "shimmer": 0.72}}], "amp": "12ms 0 1 340ms"},
            "fx": [{"type": "shimmerbox", "kind": "mercury7", "shimmer": 0.54, "decay": 0.62, "tone": 0.68, "mod_rate": 0.42, "spread": 0.54, "mix": 0.54}],
        },
        "gain": "-14.0dB",
        "score": rest(128) + CATH_KANTELE_36 + rest(128),
    },
    # 14. Cathedral Breakdown C: Hollow Balinese Suling Bamboo Flute Sighs
    {
        "name": "cathedral_suling_shallowwater",
        "patch": {
            "synth": {"layers": [{"type": "templereed", "templereed": {"kind": "suling", "bore": 0.70, "hall": 0.52, "spread": 0.50, "breath": 0.52, "bite": 0.46, "drone": 0.34}}], "amp": "22ms 0 1 340ms"},
            "fx": [{"type": "lofibox", "kind": "shallowwater", "wobble": 0.56, "age": 0.46, "tone": 0.66, "noise": 0.08, "spread": 0.46, "mix": 0.74}],
        },
        "gain": "-14.5dB",
        "score": rest(128) + CATH_SULING_36 + rest(128),
    },
    # 15. Cathedral Breakdown C: Warm Bornean Sape Drone Foundation
    {
        "name": "cathedral_sape_drone",
        "patch": {"synth": {"layers": [{"type": "steppe", "steppe": {"kind": "sape", "body": 0.78, "sustain": 0.84, "spread": 0.48, "strum": 0.48, "bright": 0.52, "drone": 0.66}}], "amp": "16ms 0 1 360ms"}},
        "gain": "-16.5dB",
        "score": rest(128) + CATH_SAPE_36 + rest(128),
    },
    # 15b. Cathedral Breakdown C: 1952 Baschet Cristal (`litho`) Wet-Finger Bowed Glass Rods
    {
        "name": "cathedral_cristal_litho",
        "patch": {
            "synth": {"layers": [{"type": "litho", "litho": {"kind": "cristal", "mallet": 0.52, "cavity": 0.72, "decay": "2.4s", "spread": 0.58, "bow": 0.68, "shake": 0.14, "damp": 0.08}}], "amp": "30ms 0 1 420ms"},
            "fx": [{"type": "shimmerbox", "kind": "mercury7", "shimmer": 0.52, "decay": 0.62, "tone": 0.66, "mod_rate": 0.40, "spread": 0.54, "mix": 0.52}],
        },
        "gain": "-9.5dB",
        "score": rest(128) + CATH_SULING_36 + rest(128),
    },
    # 15c. Live z116 Polynesia Pate deep hollow log accents in 6/4 Cathedral C & Switch-Up D
    {
        "name": "cellar_polynesia_pate_z116",
        "patch": "polynesia-pate",
        "gain": "-16.5dB",
        "score": rest(128) + "F2/6b@0.34 r/6b C2/6b@0.32 r/6b E2/6b@0.32 r/6b " + BASS_D_52 + rest(76),
    },
    # 15d. Live z117 Nordicfolk Hummel through Freezebox Infinite sparse held sustain in 6/4 Cathedral C
    {
        "name": "cathedral_hummel_infinite_z117",
        "patch": {
            "synth": {"layers": [{"type": "nordicfolk", "nordicfolk": {"kind": "hummel", "wood": 0.74, "sustain": 0.84, "spread": 0.56, "pluck": 0.48, "drone": 0.62, "shimmer": 0.56}}], "amp": "24ms 0 1 420ms"},
            "fx": [{"type": "freezebox", "kind": "infinite", "sustain": 0.76, "gliss": 0.40, "tone": 0.58, "layer": 0.60, "spread": 0.56, "mix": 0.66}],
        },
        "gain": "-8.0dB",
        "score": rest(128) + "F3/12b@0.56 C3/12b@0.54 E3/12b@0.54 " + rest(128),
    },
    # 15j. Live z124 Cumbia, Mapuche, Palmwine & Forro voices (gated Cathedral C phrasing, strictly zero vocals)
    {
        "name": "hook_forro_rabeca_z124",
        "patch": "forro-rabeca",
        "gain": "-11.5dB",
        "score": rest(84) + LAUD_B_44 + rest(88) + LAUD_B_44 + rest(32),
    },
    {
        "name": "cathedral_palmwine_algaita_z124",
        "patch": "palmwine-algaita",
        "gain": "-12.5dB",
        "score": rest(128) + "F4/2b@0.56 r/4b Ab4/2b@0.54 r/4b G4/2b@0.52 r/10b F4/2b@0.50 r/10b " + rest(128),
    },
    {
        "name": "cathedral_mapuche_kultrun_z124",
        "patch": "mapuche-kultrun",
        "gain": "-12.0dB",
        "score": rest(128) + "F3/1.8b@0.56 r/10.2b Eb3/1.8b@0.54 r/10.2b C3/1.8b@0.52 r/10.2b " + rest(128),
    },
    {
        "name": "cathedral_cumbia_alegre_z124",
        "patch": "cumbia-alegre",
        "gain": "-12.0dB",
        "score": rest(128) + "r/3b F2/1.8b@0.56 r/13.2b C2/1.8b@0.54 r/16.2b " + rest(128),
    },
    {
        "name": "switch_forro_zabumba_z124",
        "patch": "forro-zabumba",
        "gain": "-8.5dB",
        "score": rest(164) + ("C2/1.2b@0.82 r/2.8b Bb1/1.2b@0.78 r/2.8b " * 6) + rest(80),
    },
    # 15h. Live z121 Broadcast Dubcast, Cajun Frottoir, Arctic Shoor & Iberia Rabel (strictly zero vocals)
    {
        "name": "hook_cajun_frottoir_z121",
        "patch": "cajun-frottoir",
        "gain": "-20.0dB",
        "score": rest(84) + LAUD_B_44 + rest(88) + LAUD_B_44 + rest(32),
    },
    {
        "name": "cathedral_arctic_shoor_z121",
        "patch": "arctic-shoor",
        "gain": "-15.5dB",
        "score": rest(128) + "F4/6b@0.52 r/6b E4/6b@0.50 r/6b C4/6b@0.48 F4/6b@0.48 " + rest(128),
    },
    {
        "name": "cathedral_iberia_rabel_z121",
        "patch": "iberia-rabel",
        "gain": "-15.5dB",
        "score": rest(128) + "F3/12b@0.50 G3/12b@0.48 E3/12b@0.46 " + rest(128),
    },
    {
        "name": "switch_broadcast_dubcast_z121",
        "patch": "broadcast-dubcast",
        "gain": "-10.0dB",
        "score": rest(164) + ("C2/2b@0.76 r/2b Bb1/2b@0.74 r/2b " * 6) + rest(80),
    },
    # 15g. Live z120 Maghreb Mandole, Radiolab Testbank, Alpen Buechel & Splitbox UKgarage (strictly zero vocals)
    {
        "name": "hook_maghreb_mandole_z120",
        "patch": "maghreb-mandole",
        "gain": "-11.5dB",
        "score": rest(84) + LAUD_B_44 + rest(88) + LAUD_B_44 + rest(32),
    },
    {
        "name": "cathedral_radiolab_testbank_z120",
        "patch": "radiolab-testbank",
        "gain": "-15.5dB",
        "score": rest(128) + "F4/6b@0.52 r/6b E4/6b@0.50 r/6b C4/6b@0.48 F4/6b@0.48 " + rest(128),
    },
    {
        "name": "cathedral_alpen_buechel_z120",
        "patch": "alpen-buechel",
        "gain": "-15.5dB",
        "score": rest(128) + "F2/12b@0.52 G2/12b@0.50 E2/12b@0.48 " + rest(128),
    },
    {
        "name": "switch_splitbox_ukgarage_z120",
        "patch": "splitbox-ukgarage",
        "gain": "-11.0dB",
        "score": rest(164) + ("C3,G3/2b@0.68 r/2b Bb2,F3/2b@0.66 r/2b " * 6) + rest(80),
    },
    # 15f. Live z119 Caucasus Kamancha, Chordorgan Estey & Gugak Daegeum (strictly zero vocals)
    {
        "name": "hook_caucasus_kamancha_z119",
        "patch": "caucasus-kamancha",
        "gain": "-12.0dB",
        "score": rest(84) + LAUD_B_44 + rest(88) + LAUD_B_44 + rest(32),
    },
    {
        "name": "cathedral_chordorgan_estey_z119",
        "patch": "chordorgan-estey",
        "gain": "-15.0dB",
        "score": rest(128) + "F3,A3,C4/12b@0.52 G3,B3,D4/12b@0.50 E3,G3,B3/12b@0.48 " + rest(128),
    },
    {
        "name": "cathedral_gugak_daegeum_z119",
        "patch": "gugak-daegeum",
        "gain": "-15.5dB",
        "score": rest(128) + "C5/6b@0.54 r/6b B4/6b@0.52 r/6b A4/6b@0.50 G4/6b@0.48 " + rest(128),
    },
    # 15e. Live z118 Librarycut Crimevibes + Britishfolk Hammerdulcimer in 6/4 Cathedral C
    {
        "name": "cathedral_librarycut_crimevibes_z118",
        "patch": "librarycut-crimevibes",
        "gain": "-11.0dB",
        "score": rest(128) + "F4/6b@0.58 r/6b B4/6b@0.56 r/6b A4/6b@0.54 E4/6b@0.52 " + rest(128),
    },
    {
        "name": "cathedral_britishfolk_hammerdulcimer_z118",
        "patch": "britishfolk-hammerdulcimer",
        "gain": "-11.5dB",
        "score": rest(128) + "F3,A3,C4/6b@0.56 r/6b G3,B3,D4/6b@0.54 r/6b E3,G3,B3/12b@0.52 " + rest(128),
    },
    # 16b. Live z117 Synthpedal SYB-3 + Crushbox BugCrusher clock-starved crunch under Switch-Up D
    {
        "name": "switch_syb3_bugcrusher_z117",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli"}}], "amp": "4ms 0 1 180ms"},
            "fx": [
                {"type": "synthpedal", "kind": "syb3", "sub": 0.62, "fuzz": 0.50, "filter": 0.58, "res": 0.48, "spread": 0.40, "mix": 0.70},
                {"type": "crushbox", "kind": "bugcrusher", "bits": 0.60, "downsample": 0.44, "tone": 0.58, "drive": 0.50, "spread": 0.42, "mix": 0.64},
            ],
        },
        "gain": "-15.0dB",
        "score": rest(164) + BASS_D_52 + rest(76),
    },
    # 16. Switch-Up D (96 bpm, C Phrygian): Earlykeys Virginal quoting t1's Cobweb Vinyl motif!
    {
        "name": "switch_virginal_t1quote",
        "patch": {
            "synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "virginal", "quill": 0.76, "choir": 0.58, "damp": 0.16, "case_wood": 0.70, "room": 0.40, "spread": 0.50}}], "amp": "4ms 0 1 200ms"},
            "fx": [{"type": "lofibox", "kind": "sp303", "wobble": 0.48, "age": 0.44, "tone": 0.78, "noise": 0.10, "spread": 0.40, "mix": 0.74}],
        },
        "gain": "-8.0dB",
        "score": rest(164) + SWITCH_VIRGINAL_52 + rest(76),
    },
    # 17. Switch-Up D (96 bpm, C Phrygian): Earlykeys Tangent Piano Chops + Sardinian Launeddas Pipes
    {
        "name": "switch_tangent_sp1200",
        "patch": {
            "synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "tangentpiano", "quill": 0.70, "choir": 0.60, "damp": 0.18, "case_wood": 0.74, "room": 0.42, "spread": 0.48}}], "amp": "4ms 0 1 200ms"},
            "fx": [
                {"type": "dibox", "kind": "noble", "drive": 0.62, "body": 0.74, "air": 0.62, "pad": 0.10, "spread": 0.36, "mix": 0.86},
                {"type": "dac", "kind": "sp1200", "clock": 0.74, "filter": 0.80, "grit": 0.52, "res": 0.30, "stereo": 0.32, "mix": 0.80},
            ],
        },
        "gain": "-8.5dB",
        "score": rest(164) + SWITCH_TANGENT_52 + rest(76),
    },
    # 18. Switch-Up D: Sardinian Launeddas Triple-Pipe Chord Bed
    {
        "name": "switch_launeddas_bed",
        "patch": {
            "synth": {"layers": [{"type": "templereed", "templereed": {"kind": "launeddas", "bore": 0.72, "hall": 0.46, "spread": 0.48, "breath": 0.46, "bite": 0.58, "drone": 0.62}}], "amp": "16ms 0 1 260ms"},
            "fx": [{"type": "dac", "kind": "s950", "clock": 0.72, "filter": 0.74, "grit": 0.44, "res": 0.28, "stereo": 0.34, "mix": 0.76}],
        },
        "gain": "-13.5dB",
        "score": rest(164) + SWITCH_LAUNEDDAS_52 + rest(76),
    },
    # 19. Non-vocal Turntable Cuts (ScratchKind::Rhodes ONLY — zero vocals)
    {
        "name": "turntable_rhodes_cuts",
        "patch": {
            "synth": {"layers": [{"type": "scratch", "scratch": {"kind": "rhodes", "platter": 0.94, "fader": 0.84, "crackle": 0.30, "torque": 0.74, "cartridge": 0.68, "pattern": 0.74}}], "amp": "4ms 0 1 160ms"},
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
                    {"kind": "peak", "cutoff": "38Hz", "q": 1.4, "gain": "-1.8dB"},
                    {"kind": "peak", "cutoff": "58Hz", "q": 1.0, "gain": "+5.5dB"},
                    {"kind": "peak", "cutoff": "140Hz", "q": 0.9, "gain": "-2.2dB"},
                    {"kind": "peak", "cutoff": "250Hz", "q": 1.2, "gain": "-1.2dB"},
                    {"kind": "peak", "cutoff": "345Hz", "q": 1.1, "gain": "-7.4dB"},
                    {"kind": "peak", "cutoff": "650Hz", "q": 0.72, "gain": "-5.5dB"},
                    {"kind": "peak", "cutoff": "1200Hz", "q": 1.1, "gain": "+2.4dB"},
                    {"kind": "highshelf", "cutoff": "3200Hz", "q": 0.707, "gain": "+4.4dB"},
                    {"kind": "highshelf", "cutoff": "9500Hz", "q": 0.707, "gain": "+1.0dB"},
                ],
            },
            {"type": "gain", "gain": "+10.0dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/c15t6-probe/chirpers15-t6.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(tracks)} tracks, 292 beats)")
