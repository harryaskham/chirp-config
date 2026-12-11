#!/usr/bin/env python3
"""Generate chirpers15-t2 v2: 'Cellar Ink & Bent Clockwork' (Crooked Wax, live z115 pin efd14ad5, ZERO vocals).

Upgrades t2 v1 with richer haunted-cellar optical & vacuum-tube instruments (zero vocals):
- Adds 1939 Hammond Novachord (`pioneer`) 163-tube noir fog in Swamp C (replacing generic Juno pad)
  while hushing Swamp C for wider section contrast (`variety 100`),
- Adds 1971 Mattel Optigan (`optical`) 35mm celluloid-disc shadow in Hook B / exact Hook B',
- Adds 1951 Harry Chamberlin (`optical`) open-reel tape noir horns in Verse A & Hook B/B',
- Keeps t2's exact 7-section form (276 beats, 86/74/94/86 bpm, C# harmonic minor / Em / F#m) and Cobweb b2-turn callback.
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


def make_boombap_kick_86(bars, variant=0):
    ev = []
    for b in range(bars):
        o = b * 4.0
        ev.append((o + 0.00, 0.45, "C2", 0.92))
        if b % 4 in (0, 2):
            ev.append((o + 0.74, 0.30, "C2", 0.66))
        elif b % 4 == 1:
            ev.append((o + 1.62, 0.32, "C2", 0.74))
        else:
            ev.append((o + 0.56, 0.28, "C2", 0.62))
        ev.append((o + 2.04, 0.48, "C2", 0.88))
        if b % 2 == 1:
            ev.append((o + 2.68, 0.34, "C2", 0.78))
        if variant == 1 or b % 4 == 3:
            ev.append((o + 3.52, 0.34, "C2", 0.82))
    return seq_from_events(ev, bars * 4.0)


def make_boombap_snare_86(bars, dense=False):
    ev = []
    for b in range(bars):
        o = b * 4.0
        ev.append((o + 1.045, 0.34, "D2", 0.90))
        if dense and b % 2 == 1:
            ev.append((o + 1.76, 0.22, "D2", 0.60))
        if b % 4 == 2:
            ev.append((o + 2.42, 0.22, "D2", 0.54))
        ev.append((o + 3.052, 0.36, "D2", 0.92))
        if b % 4 == 3:
            ev.append((o + 3.64, 0.26, "D2", 0.70))
    return seq_from_events(ev, bars * 4.0)


def make_drunk_hats_86(bars, open_accent=False):
    ev = []
    for b in range(bars):
        o = b * 4.0
        steps = [0.00, 0.58, 1.02, 1.60, 2.01, 2.59, 3.03, 3.57]
        for idx, s in enumerate(steps):
            if b % 4 == 0 and idx == 3:
                continue
            if b % 4 == 2 and idx == 5:
                continue
            is_open = (idx == 7 and (open_accent or b % 2 == 1)) or (idx == 3 and b % 4 == 3)
            note = "A#2" if is_open else "F#2"
            vel = 0.78 if is_open else (0.72 if idx % 2 == 0 else 0.52)
            ev.append((o + s, 0.32 if is_open else 0.24, note, vel))
    return seq_from_events(ev, bars * 4.0)


def make_riq_sizzle(bars):
    ev = []
    for b in range(bars):
        o = b * 4.0
        for idx, s in enumerate([0.58, 1.60, 2.59, 3.57]):
            if (b + idx) % 3 == 0:
                ev.append((o + s, 0.26, "G#4" if idx % 2 == 0 else "C#5", 0.66))
    return seq_from_events(ev, bars * 4.0)


def make_switch_kick_94(bars):
    ev = []
    for b in range(bars):
        o = b * 4.0
        ev.append((o + 0.00, 0.44, "C2", 0.92))
        ev.append((o + 1.56, 0.34, "C2", 0.80))
        ev.append((o + 2.02, 0.44, "C2", 0.88))
        if b % 2 == 0:
            ev.append((o + 2.78, 0.32, "C2", 0.74))
        else:
            ev.append((o + 3.48, 0.34, "C2", 0.82))
    return seq_from_events(ev, bars * 4.0)


# Section map (276 beats total):
# Intro       :   0.. 24 (24b =  6 bars @ 86 bpm, C#m)
# Verse A     :  24.. 80 (56b = 14 bars @ 86 bpm, C#m)
# Hook B      :  80..120 (40b = 10 bars @ 86 bpm, C#m — EXACT repeat in Hook B')
# Swamp C     : 120..156 (36b =  9 bars @ 74 bpm, E Minor / F Phrygian)
# Switch-Up D : 156..204 (48b = 12 bars @ 94 bpm, F# Minor / G Phrygian)
# Hook B'     : 204..244 (40b = 10 bars @ 86 bpm, C#m — EXACT repeat of Hook B)
# Outro A'    : 244..276 (32b =  8 bars @ 86 bpm, C#m)

# 1. Cellar Sub-Sine (deep 36..55 Hz warmth filling band 1 cleanly without overwhelming)
DEEP_A_56 = (
    "C#1/2b@0.86 r/2b A1/2b@0.80 G#1/2b@0.82 "
    "D1/2b@0.84 r/2b F#1/2b@0.82 G#1/2b@0.82 "
) * 3 + "C#1/2b@0.86 r/2b G#1/4b@0.80 "
DEEP_B_40 = (
    "C#1/2b@0.90 E1/2b@0.84 D1/2b@0.88 G#1/2b@0.86 " * 5
)
DEEP_C_36 = "E1/6b@0.72 C1/6b@0.68 B1/6b@0.70 F1/6b@0.68 G1/6b@0.66 B1/6b@0.62 "
DEEP_D_48 = (
    "F#1/2b@0.88 G1/2b@0.84 D1/2b@0.86 C#1/2b@0.86 " * 6
)
DEEP_OUT_32 = "C#1/4b@0.64 r/4b A1/4b@0.54 r/4b G#1/4b@0.46 r/4b C#1/4b@0.34 r/4b "

# 2. Punchy REDDI/RS124 Tube P-Bass (A1..E2 mid-bass articulation)
BASS_A_56 = (
    "C#2/1.5b@0.88 r/0.5b C#2/1.5b@0.82 G#1/0.5b@0.80 "
    "A1/1.5b@0.86 r/0.5b G#1/1.5b@0.84 B#1/0.5b@0.78 "
    "C#2/1.5b@0.88 r/0.5b D2/1.5b@0.84 C#2/0.5b@0.80 "
    "F#1/1.5b@0.88 r/0.5b G#1/2b@0.86 "
) * 3 + (
    "C#2/1.5b@0.88 r/0.5b D2/1.5b@0.84 C#2/0.5b@0.80 "
    "F#1/1.5b@0.88 r/0.5b G#1/2b@0.86 "
)
BASS_B_40 = (
    "C#2/1.5b@0.90 r/0.5b E2/1b@0.84 D2/1b@0.86 "
    "A1/1.5b@0.88 r/0.5b G#1/1.5b@0.88 B#1/0.5b@0.80 "
) * 5
BASS_D_48 = (
    "F#1/1.5b@0.90 C#2/0.5b@0.82 G1/1b@0.88 F#1/1b@0.86 "
    "D2/1.5b@0.88 B1/0.5b@0.82 C#2/1.5b@0.88 E#2/0.5b@0.82 "
) * 6

# 3. Haunted Bent Clockwork Motif (Clavicytherium — purely in Intro, Hook B, Hook B' & Outro for stark section identity!)
CLOCK_INTRO_24 = (
    "C#4/0.58b@0.78 E4/0.42b@0.70 G#4/0.58b@0.82 A4/0.42b@0.74 G#4/1b@0.76 B#3/1b@0.70 "
    "C#4/0.58b@0.78 D4/0.42b@0.74 G#4/0.58b@0.82 F#4/0.42b@0.72 E4/1b@0.74 D#4/1b@0.68 "
) * 3
CLOCK_B_40 = (
    "C#5/0.58b@0.84 B#4/0.42b@0.76 G#4/0.58b@0.82 A4/0.42b@0.78 F#4/1b@0.80 E4/1b@0.76 "
    "D4/0.58b@0.82 C#4/0.42b@0.76 G#4/0.58b@0.84 E4/0.42b@0.76 B#3/1.5b@0.78 r/0.5b "
) * 5
CLOCK_OUT_32 = (
    "C#4/0.58b@0.74 E4/0.42b@0.66 G#4/0.58b@0.76 A4/0.42b@0.68 G#4/1b@0.70 B#3/1b@0.64 "
    "C#4/0.58b@0.72 D4/0.42b@0.66 G#4/0.58b@0.74 F#4/0.42b@0.64 E4/1b@0.66 D#4/1b@0.60 "
) * 2 + (
    "C#4/1b@0.62 E4/1b@0.56 G#4/2b@0.58 "
    "A4/1b@0.54 G#4/1b@0.50 B#3/2b@0.48 "
    "C#4/2b@0.44 G#3/2b@0.38 C#4/4b@0.30 "
)

# 4. Dusty Horror-Jazz Rhodes Chords (purely in Intro, Hook B, Hook B' & Outro)
RHODES_INTRO_24 = (
    "C#3,E3,G#3,B#3/4b@0.66 A2,C#3,E3,G#3/4b@0.64 G#2,B#2,D#3,F#3/4b@0.64 " * 2
)
RHODES_B_40 = (
    "C#3,E3,G#3,B#3/2b@0.80 D3,F#3,A3,C#4/2b@0.78 "
    "A2,C#3,E3,G#3/2b@0.78 G#2,B#2,D#3,F#3/2b@0.80 " * 5
)
RHODES_OUT_32 = (
    "C#3,E3,G#3,B#3/4b@0.66 A2,C#3,E3,G#3/4b@0.60 "
    "D3,F#3,A3,C#4/4b@0.58 G#2,B#2,D#3,F#3/4b@0.56 "
    "C#3,E3,G#3,B#3/4b@0.50 A2,C#3,E3,G#3/4b@0.46 "
    "C#3,E3,G#3/8b@0.38 "
)

# 5. Weeping Portuguesa Fado-Noir Chops (Verse A & Hook B/B')
FADO_A_56 = (
    "r/1b G#4/0.58b@0.80 A4/0.42b@0.74 G#4/1b@0.78 E4/1b@0.74 "
    "r/1.5b D4/0.58b@0.78 C#4/0.92b@0.76 B#3/1b@0.72 "
    "r/1b E5/0.58b@0.82 D#5/0.42b@0.76 C#5/1b@0.78 G#4/1b@0.74 "
    "r/1.5b A4/0.58b@0.78 G#4/0.92b@0.76 F#4/1b@0.72 "
) * 3 + (
    "r/1b G#4/0.58b@0.80 A4/0.42b@0.74 G#4/1b@0.78 E4/1b@0.74 "
    "r/1.5b D4/0.58b@0.78 C#4/0.92b@0.76 B#3/1b@0.72 "
)
FADO_B_40 = (
    "E5/1b@0.84 D#5/0.58b@0.78 C#5/0.42b@0.76 B#4/1b@0.80 G#4/1b@0.78 "
    "A4/1b@0.82 G#4/0.58b@0.76 F#4/0.42b@0.74 E4/1b@0.78 D4/1b@0.76 " * 5
)

# 6. Smoky Baritone Sax Noir Stabs (Verse A & Hook B/B')
SAX_A_56 = (
    "r/3b G#2/1b@0.78 C#3/2b@0.82 r/2b "
    "r/2.5b D3/0.5b@0.76 C#3/1b@0.80 B#2/1.5b@0.76 r/2.5b " * 3
    + "r/3b G#2/1b@0.78 C#3/2b@0.82 r/2b "
)
SAX_B_40 = (
    "C#3/1.5b@0.82 E3/0.5b@0.76 D3/1b@0.80 B#2/1b@0.76 "
    "A2/1.5b@0.80 G#2/2.5b@0.82 " * 5
)

# 7. Swamp Breakdown C (36b @ 74 bpm, E Minor / F Phrygian) — transposed Cobweb b2-turn callback!
SWAMP_MEL_36 = (
    "E4/1.5b@0.68 G4/1.5b@0.64 B4/1.5b@0.70 F4/1.5b@0.68 "
    "D#4/1.5b@0.64 E4/1.5b@0.66 r/3b "
    "E4/1.5b@0.68 C5/1.5b@0.70 B4/1.5b@0.66 G4/1.5b@0.62 "
    "F#4/1.5b@0.62 D#4/1.5b@0.60 r/3b "
    "B4/2b@0.66 A4/2b@0.62 F4/2b@0.62 E4/3b@0.58 r/3b "
)
SWAMP_DRUM_36 = (
    "E2/3b@0.64 r/1.5b B2/1.5b@0.54 "
    "E2/2.5b@0.60 r/2b F2/1.5b@0.52 " * 6
)

# 8. Switch-Up D (48b @ 94 bpm, F# Minor / G Phrygian — distinct key & instruments!)
WURLI_D_48 = (
    "F#3,A3,C#4/0.75b@0.84 r/0.75b G3,B3,D4/0.5b@0.80 r/1b C#3,E#3,G#3/0.5b@0.82 r/0.5b " * 12
)
MUSELAR_D_48 = (
    "F#4/0.5b@0.80 C#5/0.5b@0.76 G5/0.5b@0.82 F#5/0.5b@0.78 D5/0.5b@0.76 C#5/0.5b@0.74 A4/0.5b@0.76 E#4/0.5b@0.74 " * 12
)

# 9. Turntable Break Turnaround Cuts (ScratchKind::Break ONLY — zero vocals)
SCRATCH_TURNS = (
    rest(22) + "C3/1b@0.68 G2/1b@0.66 "
    + rest(54) + "C3/0.5b@0.70 G2/0.5b@0.66 C3/1b@0.70 "
    + rest(74) + "C3/1b@0.68 G2/1b@0.66 "
    + rest(46) + "C3/0.5b@0.70 G2/0.5b@0.68 C3/1b@0.70 "
    + rest(72)
)

tracks = [
    # 1. Cellar Sub-Sine through Acetate Dubplate (fills 36..60 Hz band cleanly)
    {
        "name": "cellar_sub_acetate",
        "patch": {
            "synth": {"layers": ["sine"], "amp": "10ms 0 1 200ms"},
            "fx": [{"type": "archive", "kind": "acetate", "wear": 0.14, "flutter": 0.06, "noise": 0.02, "drive": 0.34, "spread": 0.0, "mix": 0.65}],
        },
        "gain": "-13.5dB",
        "score": rest(24) + DEEP_A_56 + DEEP_B_40 + DEEP_C_36 + DEEP_D_48 + DEEP_B_40 + DEEP_OUT_32,
    },
    # 2. Tube P-Bass through Dibox REDDI + Heatbox OTO BOUM + live z118 Dubpre Shaka Scoop
    {
        "name": "reddi_otoboum_shakascoop_bass",
        "patch": {
            "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "4ms 0 1 190ms"},
            "fx": [
                {"type": "dibox", "kind": "reddi", "drive": 0.68, "body": 0.72, "air": 0.48, "pad": 0.10, "spread": 0.14, "mix": 0.90},
                {"type": "heatbox", "kind": "otoboum", "drive": 0.62, "cutoff": 0.60, "env_amt": 0.42, "res": 0.44, "spread": 0.18, "mix": 0.84},
                {"type": "dubpre", "kind": "shakascoop", "sub": 0.78, "mid": 0.54, "high": 0.50, "drive": 0.56, "sweep": 0.56, "spread": 0.24, "mix": 0.58},
            ],
        },
        "gain": "-9.5dB",
        "score": rest(24) + BASS_A_56 + BASS_B_40 + rest(36) + BASS_D_48 + BASS_B_40 + rest(32),
    },
    # 3. Drunk UK Boom-Bap Kick: live z117 Cratekit Swampkit (monolithic 50 Hz Brighton cellar thump)
    {
        "name": "boombap_cratekit_swampkit",
        "patch": "cratekit-swampkit",
        "gain": "-5.5dB",
        "score": rest(24) + make_boombap_kick_86(14, 0) + make_boombap_kick_86(10, 1) + rest(36) + make_switch_kick_94(12) + make_boombap_kick_86(10, 1) + rest(32),
    },
    # 4. Dragged (+0.05b) Cracked Vinyl Boom-Bap Snare (Cajon through SP-1200 + Vinylsim)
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
        "score": rest(24) + make_boombap_snare_86(14, False) + make_boombap_snare_86(10, True) + rest(36) + make_boombap_snare_86(12, True) + make_boombap_snare_86(10, True) + rest(32),
    },
    # 5. Crisp 909 Snare-Crack Layer through Compex purely in Hook B, Switch D & exact Hook B'
    {
        "name": "boombap_snare_crack909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 130ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.68, "release": 0.28, "tone": 0.92, "iron": 0.68, "spread": 0.28, "mix": 0.82}],
        },
        "gain": "-7.0dB",
        "score": rest(80) + make_boombap_snare_86(10, True) + rest(36) + make_boombap_snare_86(12, True) + make_boombap_snare_86(10, True) + rest(32),
    },
    # 6. Drunk Micro-Swung Crisp Vinyl Hi-Hats (TR-909 through Compex high-air crunch)
    {
        "name": "boombap_hats_compex909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 110ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.60, "release": 0.26, "tone": 0.94, "iron": 0.64, "spread": 0.36, "mix": 0.74}],
        },
        "gain": "-4.5dB",
        "score": rest(24) + make_drunk_hats_86(14, False) + make_drunk_hats_86(10, True) + rest(36) + make_drunk_hats_86(12, True) + make_drunk_hats_86(10, True) + rest(32),
    },
    # 7. Dusty Brass Riq Offbeat Sizzle purely in Hook B, Switch D & exact Hook B'
    {
        "name": "boombap_riq_sizzle",
        "patch": "frameperc-riq",
        "gain": "-8.0dB",
        "score": rest(80) + make_riq_sizzle(10) + rest(36) + make_riq_sizzle(12) + make_riq_sizzle(10) + rest(32),
    },
    # 8. Haunted Bent Clockwork (Earlykeys Clavicytherium — purely in Intro, Hook B, Hook B' & Outro)
    {
        "name": "bent_clockwork_clavicytherium",
        "patch": {
            "synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "clavicytherium", "quill": 0.80, "choir": 0.62, "damp": 0.20, "case_wood": 0.68, "room": 0.42, "spread": 0.50}}], "amp": "4ms 0 1 220ms"},
            "fx": [
                {"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.54, "age": 0.46, "tone": 0.78, "noise": 0.14, "spread": 0.40, "mix": 0.74},
                {"type": "echobox", "kind": "memoryman", "time": 0.46, "feedback": 0.32, "mod_depth": 0.38, "tone": 0.76, "spread": 0.42, "mix": 0.36},
            ],
        },
        "gain": "-7.5dB",
        "score": CLOCK_INTRO_24 + rest(56) + CLOCK_B_40 + rest(84) + CLOCK_B_40 + CLOCK_OUT_32,
    },
    # 9. Dusty Horror-Jazz Rhodes Chords through live z117 Heatbox Mutator stereo VCF + SP-303
    {
        "name": "horrorjazz_rhodes_mutator",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes"}}], "amp": "12ms 0 1 320ms"},
            "fx": [
                {"type": "heatbox", "kind": "mutator", "drive": 0.52, "cutoff": 0.64, "env_amt": 0.58, "res": 0.54, "spread": 0.50, "mix": 0.78},
                {"type": "lofibox", "kind": "sp303", "wobble": 0.40, "age": 0.48, "tone": 0.70, "noise": 0.10, "spread": 0.34, "mix": 0.68},
            ],
        },
        "gain": "-8.5dB",
        "score": RHODES_INTRO_24 + rest(56) + RHODES_B_40 + rest(84) + RHODES_B_40 + RHODES_OUT_32,
    },
    # 10. Weeping Fado-Noir Chops (Medstring Portuguesa through S950 + DM-2 slap) in Verse A & Hook B/B'
    {
        "name": "fado_portuguesa_s950",
        "patch": {
            "synth": {"layers": [{"type": "medstring", "medstring": {"kind": "portuguesa", "wood": 0.74, "sustain": 0.76, "spread": 0.50, "pick": 0.72, "course": 0.74, "tremolo": 0.36}}], "amp": "6ms 0 1 240ms"},
            "fx": [
                {"type": "dac", "kind": "s950", "clock": 0.70, "filter": 0.74, "grit": 0.44, "res": 0.30, "stereo": 0.36, "mix": 0.82},
                {"type": "echobox", "kind": "dm2", "time": 0.42, "feedback": 0.32, "mod_depth": 0.22, "tone": 0.64, "spread": 0.40, "mix": 0.34},
            ],
        },
        "gain": "-8.0dB",
        "score": rest(24) + FADO_A_56 + FADO_B_40 + rest(84) + FADO_B_40 + rest(32),
    },
    # 11. Smoky Midnight Baritone Sax Noir Stabs (Microcassette + Altec 436B) in Verse A & Hook B/B'
    {
        "name": "midnight_barisax_cassette",
        "patch": {
            "synth": {"layers": [{"type": "saxfamily", "saxfamily": {"kind": "baritone", "bell": 0.72, "reed": 0.62, "spread": 0.38, "air": 0.54, "bite": 0.56, "growl": 0.54}}], "amp": "18ms 0 1 280ms"},
            "fx": [
                {"type": "archive", "kind": "microcassette", "wear": 0.40, "flutter": 0.34, "noise": 0.10, "drive": 0.44, "spread": 0.32, "mix": 0.72},
                {"type": "limitbox", "kind": "altec436", "drive": 0.62, "release": 0.60, "tone": 0.56, "iron": 0.74, "spread": 0.28, "mix": 0.80},
            ],
        },
        "gain": "-9.0dB",
        "score": rest(24) + SAX_A_56 + SAX_B_40 + rest(84) + SAX_B_40 + rest(32),
    },
    # 12. Dark Bowed Talharpa Cellar Shadow purely in Hook B & exact Hook B'
    {
        "name": "hook_talharpa_slo",
        "patch": {
            "synth": {"layers": [{"type": "bowedlyre", "bowedlyre": {"kind": "talharpa", "bow": 0.62, "drone": 0.58, "ornament": 0.48, "wood": 0.76, "hall": 0.44, "spread": 0.56}}], "amp": "28ms 0 1 360ms"},
            "fx": [{"type": "shimmerbox", "kind": "slo", "shimmer": 0.56, "decay": 0.62, "tone": 0.60, "mod_rate": 0.44, "spread": 0.52, "mix": 0.58}],
        },
        "gain": "-10.0dB",
        "score": rest(80) + FADO_B_40 + rest(84) + FADO_B_40 + rest(32),
    },
    # 12b. 1971 Mattel Optigan 35mm optical celluloid-disc chord-organ shadow purely in Hook B & exact Hook B'
    {
        "name": "hook_optigan_celluloid",
        "patch": {
            "synth": {"layers": [{"type": "optical", "optical": {"kind": "optigan", "motor": 0.46, "tone": 0.68, "splice": 0.42, "grain": 0.34, "warmth": 0.58, "spread": 0.54}}], "amp": "18ms 0 1 300ms"},
            "fx": [{"type": "echobox", "kind": "dm2", "time": 0.44, "feedback": 0.28, "mod_depth": 0.26, "tone": 0.66, "spread": 0.44, "mix": 0.32}],
        },
        "gain": "-13.0dB",
        "score": rest(80) + RHODES_B_40 + rest(84) + RHODES_B_40 + rest(32),
    },
    # 12c. 1951 Harry Chamberlin open-reel tape noir counter-horns in Verse A & Hook B/B'
    {
        "name": "alley_chamberlin_tape",
        "patch": {
            "synth": {"layers": [{"type": "optical", "optical": {"kind": "chamberlin", "motor": 0.38, "tone": 0.64, "splice": 0.34, "grain": 0.28, "warmth": 0.64, "spread": 0.48}}], "amp": "20ms 0 1 280ms"},
            "fx": [{"type": "limitbox", "kind": "rs124", "drive": 0.54, "release": 0.52, "tone": 0.62, "iron": 0.70, "spread": 0.36, "mix": 0.78}],
        },
        "gain": "-13.5dB",
        "score": rest(24) + SAX_A_56 + SAX_B_40 + rest(84) + SAX_B_40 + rest(32),
    },
    # 12d. Live z116 Polynesia Toere hardwood slit-log syncopations in Hook B & exact Hook B'
    {
        "name": "hook_polynesia_toere_z116",
        "patch": "polynesia-toere",
        "gain": "-15.0dB",
        "score": rest(80) + make_riq_sizzle(10) + rest(84) + make_riq_sizzle(10) + rest(32),
    },
    # 12e. Live z117 Nordicfolk Bukkehorn dark curved ram-horn noir swells in Hook B & exact Hook B'
    {
        "name": "hook_nordicfolk_bukkehorn_z117",
        "patch": "nordicfolk-bukkehorn",
        "gain": "-14.0dB",
        "score": rest(80) + SAX_B_40 + rest(84) + SAX_B_40 + rest(32),
    },
    # 12f. Live z118 Librarycut Noirstr 1969 KPM spy-thriller muted strings in Hook B & exact Hook B'
    {
        "name": "hook_librarycut_noirstr_z118",
        "patch": "librarycut-noirstr",
        "gain": "-12.0dB",
        "score": rest(80) + SAX_B_40 + rest(84) + SAX_B_40 + rest(32),
    },
    # 12g. Live z118 Soundsys Subdrop & Springslap section drop accents + Talkdrum Tama ghost accents
    {
        "name": "cellar_soundsys_drops_z118",
        "patch": "soundsys-subdrop",
        "gain": "-10.5dB",
        "score": rest(24) + "C#1/4b@0.76 " + rest(52) + "C#1/4b@0.80 " + rest(36) + "E1/4b@0.72 " + rest(32) + "F#1/4b@0.80 " + rest(44) + "C#1/4b@0.80 " + rest(68),
    },
    {
        "name": "cellar_soundsys_springslap_z118",
        "patch": "soundsys-springslap",
        "gain": "-12.0dB",
        "score": rest(78) + "C#3/2b@0.76 " + rest(76) + "F#3/2b@0.78 " + rest(46) + "C#3/2b@0.76 " + rest(70),
    },
    {
        "name": "alley_talkdrum_tama_z118",
        "patch": {"synth": {"layers": [{"type": "talkdrum", "talkdrum": {"kind": "tama", "squeeze": 0.56, "strike": 0.68, "rattle": 0.54, "cavity": 0.68, "damp": 0.22, "spread": 0.56}}], "amp": "3ms 0 1 180ms"}},
        "gain": "-11.0dB",
        "score": rest(24) + ("r/3b G#2/0.5b@0.68 C#3/0.5b@0.72 " * 14) + rest(76) + ("r/3b C#3/0.5b@0.72 F#3/0.5b@0.74 " * 12) + rest(72),
    },
    # 13. Swamp Breakdown C (74 bpm, E Minor): Haunted Cimbalom carrying transposed Cobweb b2-turn callback (hushed for wide dynamic arc)
    {
        "name": "swamp_cimbalom_cobweb_quote",
        "patch": {
            "synth": {"layers": [{"type": "cimbalom", "cimbalom": {"kind": "cimbalom", "courses": 0.74, "body": 0.74, "spread": 0.54, "hammer": 0.64, "damp": 0.28, "shimmer": 0.62}}], "amp": "4ms 0 1 320ms"},
            "fx": [{"type": "lofibox", "kind": "shallowwater", "wobble": 0.62, "age": 0.48, "tone": 0.64, "noise": 0.10, "spread": 0.46, "mix": 0.78}],
        },
        "gain": "-14.0dB",
        "score": rest(120) + SWAMP_MEL_36 + rest(120),
    },
    # 14. Swamp Breakdown C (74 bpm, E Minor): Subterranean Pakhawaj Ghost-Thuds
    {
        "name": "swamp_pakhawaj_cellar",
        "patch": "frameperc-pakhawaj",
        "gain": "-15.5dB",
        "score": rest(120) + SWAMP_DRUM_36 + rest(120),
    },
    # 15. Swamp Breakdown C (74 bpm, E Minor): 1939 Hammond Novachord 163-Tube Noir Fog through SLO
    {
        "name": "swamp_novachord_slo_fog",
        "patch": {
            "synth": {"layers": [{"type": "pioneer", "pioneer": {"kind": "novachord", "age": 0.38, "spread": 0.56, "resonator": 0.58, "vibrato": 0.36, "tube": 0.54}}], "amp": "120ms 0 1 500ms"},
            "fx": [{"type": "shimmerbox", "kind": "slo", "shimmer": 0.56, "decay": 0.74, "tone": 0.52, "mod_rate": 0.36, "spread": 0.58, "mix": 0.78}],
        },
        "gain": "-14.5dB",
        "score": rest(120) + "E3,B3/12b@0.42 C3,G3/12b@0.40 B2,F#3/12b@0.38 " + rest(120),
    },
    # 15b. Live z116 Glassharp Pyrophone singing-flame glass pipes in Swamp C
    {
        "name": "swamp_glassharp_pyrophone_z116",
        "patch": "glassharp-pyrophone",
        "gain": "-17.5dB",
        "score": rest(120) + SWAMP_MEL_36 + rest(120),
    },
    # 15c. Live z117 Nordicfolk Langeleik through Freezebox Darkstar sparse held drone in Swamp C
    {
        "name": "swamp_langeleik_darkstar_z117",
        "patch": {
            "synth": {"layers": [{"type": "nordicfolk", "nordicfolk": {"kind": "langeleik", "wood": 0.72, "sustain": 0.88, "spread": 0.56, "pluck": 0.44, "drone": 0.68, "shimmer": 0.52}}], "amp": "24ms 0 1 420ms"},
            "fx": [{"type": "freezebox", "kind": "darkstar", "sustain": 0.78, "gliss": 0.44, "tone": 0.54, "layer": 0.62, "spread": 0.58, "mix": 0.68}],
        },
        "gain": "-8.0dB",
        "score": rest(120) + "E3/12b@0.60 C3/12b@0.58 B2/12b@0.56 " + rest(120),
    },
    # 15i. Live z124 Cumbia, Mapuche, Palmwine & Forro voices (gated cellar phrasing, strictly zero vocals)
    {
        "name": "hook_forro_sanfona_z124",
        "patch": "forro-sanfona",
        "gain": "-11.0dB",
        "score": rest(80) + RHODES_B_40 + rest(84) + RHODES_B_40 + rest(32),
    },
    {
        "name": "swamp_cumbia_gaitahembra_z124",
        "patch": "cumbia-gaitahembra",
        "gain": "-11.5dB",
        "score": rest(120) + "E4/2b@0.58 r/4b G4/2b@0.56 r/4b F#4/2b@0.54 r/4b E4/2b@0.52 r/4b B3/2b@0.52 r/10b " + rest(120),
    },
    {
        "name": "swamp_mapuche_trutruka_z124",
        "patch": "mapuche-trutruka",
        "gain": "-12.0dB",
        "score": rest(120) + "r/3b B2/2.5b@0.58 r/6.5b A2/2.5b@0.56 r/9.5b E2/2.5b@0.54 r/9.5b " + rest(120),
    },
    {
        "name": "switch_palmwine_gome_z124",
        "patch": "palmwine-gome",
        "gain": "-8.0dB",
        "score": rest(156) + ("F#1/1.2b@0.82 r/0.8b A1/0.8b@0.78 r/0.2b C#2/0.8b@0.80 r/0.2b F#1/1.4b@0.76 r/2.6b " * 6) + rest(72),
    },
    {
        "name": "switch_forro_rabeca_z124",
        "patch": "forro-rabeca",
        "gain": "-11.5dB",
        "score": rest(156) + ("F#3/1.2b@0.72 r/2.8b A3/1.2b@0.70 r/0.8b G#3/1.2b@0.68 r/0.8b " * 6) + rest(72),
    },
    # 15g. Live z121 Broadcast Vinylradio, Cajun Lapsteel, Arctic Igil & Iberia Zambomba (strictly zero vocals)
    {
        "name": "hook_broadcast_vinylradio_z121",
        "patch": "broadcast-vinylradio",
        "gain": "-11.0dB",
        "score": rest(80) + RHODES_B_40 + rest(84) + RHODES_B_40 + rest(32),
    },
    {
        "name": "swamp_cajun_lapsteel_z121",
        "patch": "cajun-lapsteel",
        "gain": "-13.5dB",
        "score": rest(120) + "E3/12b@0.54 C3/12b@0.52 B2/12b@0.50 " + rest(120),
    },
    {
        "name": "swamp_arctic_igil_z121",
        "patch": "arctic-igil",
        "gain": "-13.0dB",
        "score": rest(120) + "B3/6b@0.50 r/6b C4/6b@0.48 r/6b G3/6b@0.46 E3/6b@0.46 " + rest(120),
    },
    {
        "name": "switch_iberia_zambomba_z121",
        "patch": "iberia-zambomba",
        "gain": "-9.0dB",
        "score": rest(156) + ("F#1/1.5b@0.80 r/0.5b A1/1b@0.76 C#2/1b@0.78 F#1/2b@0.74 r/2b " * 6) + rest(72),
    },
    # 15f. Live z120 Radiolab Tapemelt, Maghreb Guembri, Siam Khlui & Splitbox Cellar/Dubsplit (strictly zero vocals)
    {
        "name": "hook_splitbox_dubsplit_z120",
        "patch": "splitbox-dubsplit",
        "gain": "-11.0dB",
        "score": rest(80) + RHODES_B_40 + rest(84) + RHODES_B_40 + rest(32),
    },
    {
        "name": "swamp_radiolab_tapemelt_z120",
        "patch": "radiolab-tapemelt",
        "gain": "-14.5dB",
        "score": rest(120) + "E3/12b@0.56 C3/12b@0.54 B2/12b@0.52 " + rest(120),
    },
    {
        "name": "swamp_siam_khlui_z120",
        "patch": "siam-khlui",
        "gain": "-12.0dB",
        "score": rest(120) + "B4/6b@0.52 r/6b C5/6b@0.50 r/6b G4/6b@0.48 E4/6b@0.48 " + rest(120),
    },
    {
        "name": "switch_maghreb_guembri_z120",
        "patch": "maghreb-guembri",
        "gain": "-9.5dB",
        "score": rest(156) + ("F#1/1.5b@0.78 r/0.5b A1/1b@0.74 C#2/1b@0.76 F#1/2b@0.74 r/2b " * 6) + rest(72),
    },
    # 15e. Live z119 Caucasus Balaban, Chordorgan Magnus & Gugak Geomungo (strictly zero vocals)
    {
        "name": "hook_caucasus_balaban_z119",
        "patch": "caucasus-balaban",
        "gain": "-10.0dB",
        "score": rest(80) + SAX_B_40 + rest(84) + SAX_B_40 + rest(32),
    },
    {
        "name": "swamp_chordorgan_magnus_z119",
        "patch": "chordorgan-magnus",
        "gain": "-13.5dB",
        "score": rest(120) + "E3,G3,B3/12b@0.52 C3,E3,G3/12b@0.50 B2,D#3,F#3/12b@0.48 " + rest(120),
    },
    {
        "name": "switch_gugak_geomungo_z119",
        "patch": "gugak-geomungo",
        "gain": "-9.5dB",
        "score": rest(156) + ("F#2/2b@0.76 r/1b C#2/1b@0.74 A2/2b@0.72 r/2b " * 6) + rest(72),
    },
    # 15d. Live z118 Britishfolk Dulcitone struck tuning-fork chimes in Swamp C
    {
        "name": "swamp_britishfolk_dulcitone_z118",
        "patch": "britishfolk-dulcitone",
        "gain": "-11.0dB",
        "score": rest(120) + "E4/6b@0.58 r/6b F4/6b@0.56 r/6b D#4/6b@0.54 E4/6b@0.54 " + rest(120),
    },
    # 16b. Live z117/z118 Synthpedal Blue Box + Crushbox Biscuit + Librarycut Occultorgan in Switch-Up D
    {
        "name": "switch_librarycut_occultorgan_z118",
        "patch": "librarycut-occultorgan",
        "gain": "-11.5dB",
        "score": rest(156) + WURLI_D_48 + rest(72),
    },
    {
        "name": "switch_bluebox_biscuit_z117",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli"}}], "amp": "4ms 0 1 180ms"},
            "fx": [
                {"type": "synthpedal", "kind": "bluebox", "sub": 0.64, "fuzz": 0.56, "filter": 0.58, "res": 0.48, "spread": 0.42, "mix": 0.74},
                {"type": "crushbox", "kind": "biscuit", "bits": 0.60, "downsample": 0.46, "tone": 0.60, "drive": 0.52, "spread": 0.44, "mix": 0.68},
            ],
        },
        "gain": "-14.5dB",
        "score": rest(156) + BASS_D_48 + rest(72),
    },
    # 16. Switch-Up D (94 bpm, F# Minor): Crunchy SP-1200 Wurlitzer Chops + Noble Tube DI
    {
        "name": "switch_wurli_sp1200",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli"}}], "amp": "4ms 0 1 180ms"},
            "fx": [
                {"type": "dibox", "kind": "noble", "drive": 0.64, "body": 0.74, "air": 0.62, "pad": 0.10, "spread": 0.36, "mix": 0.88},
                {"type": "dac", "kind": "sp1200", "clock": 0.72, "filter": 0.78, "grit": 0.54, "res": 0.32, "stereo": 0.32, "mix": 0.82},
            ],
        },
        "gain": "-8.0dB",
        "score": rest(156) + WURLI_D_48 + rest(72),
    },
    # 17. Switch-Up D (94 bpm, F# Minor): Flemish Muselar Spider-Chops
    {
        "name": "switch_muselar_chops",
        "patch": {
            "synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "muselar", "quill": 0.72, "choir": 0.56, "damp": 0.20, "case_wood": 0.72, "room": 0.42, "spread": 0.50}}], "amp": "4ms 0 1 200ms"},
            "fx": [{"type": "lofibox", "kind": "genloss", "wobble": 0.50, "age": 0.52, "tone": 0.70, "noise": 0.12, "spread": 0.40, "mix": 0.76}],
        },
        "gain": "-8.5dB",
        "score": rest(156) + MUSELAR_D_48 + rest(72),
    },
    # 18. Turntable Break Turnaround Cuts (ScratchKind::Break ONLY — zero vocals)
    {
        "name": "turntable_break_cuts",
        "patch": {
            "synth": {"layers": [{"type": "scratch", "scratch": {"kind": "break", "platter": 0.95, "fader": 0.84, "crackle": 0.34, "torque": 0.74, "cartridge": 0.68, "pattern": 0.76}}], "amp": "4ms 0 1 160ms"},
            "fx": [{"type": "dac", "kind": "mpc60", "clock": 0.72, "filter": 0.74, "grit": 0.48, "res": 0.28, "stereo": 0.24, "mix": 0.80}],
        },
        "gain": "-10.5dB",
        "score": SCRATCH_TURNS,
    },
]

song = {
    "meta": {
        "artist": "chirpers",
        "album": "Crooked Wax",
        "title": "Cellar Ink & Bent Clockwork",
        "track": 2,
        "year": 2026,
        "genre": "Instrumental Wonky UK Hip-Hop (High Focus / GhostTown style)",
    },
    "tempo": [
        {"at": "0b", "bpm": 86, "meter": "4/4"},
        {"at": "120b", "bpm": 74, "meter": "4/4"},
        {"at": "156b", "bpm": 94, "meter": "4/4"},
        {"at": "204b", "bpm": 86, "meter": "4/4"},
    ],
    "tail": "2.8s",
    "master": {
        "fx": [
            {
                "type": "midsider",
                "kind": "elliptical",
                "width": 0.44,
                "mono_hz": 0.36,
                "air": 0.28,
                "mid_focus": 0.54,
                "mix": 0.86,
            },
            {
                "type": "eq",
                "bands": [
                    {"kind": "highpass", "cutoff": "42Hz", "q": 0.707},
                    {"kind": "lowshelf", "cutoff": "88Hz", "q": 0.707, "gain": "+2.6dB"},
                    {"kind": "peak", "cutoff": "345Hz", "q": 0.9, "gain": "-4.8dB"},
                    {"kind": "peak", "cutoff": "680Hz", "q": 0.75, "gain": "-2.8dB"},
                    {"kind": "highshelf", "cutoff": "3400Hz", "q": 0.707, "gain": "+3.2dB"},
                ],
            },
            {"type": "gain", "gain": "+9.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/c15t2-probe/chirpers15-t2.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(tracks)} tracks, 276 beats)")
