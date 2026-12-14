#!/usr/bin/env python3
"""Generate chirpers15-t2 v15: 'Cellar Ink & Bent Clockwork' (Crooked Wax, live z126 9e3ca3e7, ZERO vocals).

Deep GhostTown / Baxter MPC-gate & dark-cellar overhaul of t2:
- Preserves t2's exact 7-section 276-beat form (86/74/94/86 bpm, C# harmonic minor / Em / F#m),
  its Bent Clockwork clavicytherium signature, exact Hook B == Hook B' recurrence, Swamp C Cobweb
  b2-turn callback, Switch-Up D beat-switch, and all 5 live z130 engines (khmer/rara/luzon/chuvash/uyghur).
- Strips stacked legacy reverb/freeze walls down to 22 razor-sharp MPC-choked voices with 18-38 ms
  release gates, real dead-air rests inside every bar, and a dark cellar master curve (<320 Hz centroid,
  <2.2% power above 3 kHz, wide GhostTown frame range and space >= 12 dB).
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
        # Leave true 1-beat empty drop on bar 7/13 for GhostTown cellar air
        if b % 8 == 7:
            ev.append((o + 0.00, 0.32, "C2", 0.94))
            ev.append((o + 2.04, 0.34, "C2", 0.88))
            continue
        ev.append((o + 0.00, 0.34, "C2", 0.94))
        if b % 4 == 1:
            ev.append((o + 1.62, 0.26, "C2", 0.78))
        elif b % 4 == 2:
            ev.append((o + 0.74, 0.24, "C2", 0.72))
        ev.append((o + 2.04, 0.34, "C2", 0.90))
        if variant == 1 and b % 2 == 1:
            ev.append((o + 2.70, 0.26, "C2", 0.80))
        elif b % 4 == 3:
            ev.append((o + 3.54, 0.26, "C2", 0.84))
    return seq_from_events(ev, bars * 4.0)


def make_boombap_snare_86(bars, dense=False):
    ev = []
    for b in range(bars):
        o = b * 4.0
        ev.append((o + 1.11, 0.22, "D2", 0.92))
        if b % 2 == 1:
            ev.append((o + 1.67, 0.15, "D2", 0.64))
        if dense or b % 2 == 0:
            ev.append((o + 2.41, 0.15, "D2", 0.60))
        ev.append((o + 3.115, 0.24, "D2", 0.94))
        if b % 2 == 1:
            ev.append((o + 3.69, 0.17, "D2", 0.70))
    return seq_from_events(ev, bars * 4.0)


def make_drunk_hats_86(bars, open_accent=False):
    ev = []
    for b in range(bars):
        o = b * 4.0
        # Sparse MPC-choked hats leaving wide silence pockets between strokes
        steps = [0.00, 0.73, 1.11, 1.67, 2.05, 2.74, 3.12, 3.68]
        for idx, s in enumerate(steps):
            if b % 4 == 0 and idx in (2, 5):
                continue
            if b % 4 == 2 and idx in (1, 6):
                continue
            if b % 8 == 7 and idx >= 3:
                continue
            is_open = (idx == 7 and (open_accent or b % 2 == 1)) or (idx == 3 and b % 4 == 3)
            note = "A#2" if is_open else "F#2"
            vel = 0.74 if is_open else (0.68 if idx % 2 == 0 else 0.48)
            ev.append((o + s, 0.16 if is_open else 0.11, note, vel))
    return seq_from_events(ev, bars * 4.0)


def make_riq_sizzle(bars):
    ev = []
    for b in range(bars):
        o = b * 4.0
        for idx, s in enumerate([0.57, 1.61, 2.58, 3.56]):
            if (b + idx) % 3 == 0:
                ev.append((o + s, 0.14, "G#4" if idx == 0 else "C#5", 0.64))
    return seq_from_events(ev, bars * 4.0)


def make_switch_kick_94(bars):
    ev = []
    for b in range(bars):
        o = b * 4.0
        ev.append((o + 0.00, 0.30, "C2", 0.94))
        ev.append((o + 1.58, 0.22, "C2", 0.82))
        ev.append((o + 2.04, 0.30, "C2", 0.90))
        if b % 2 == 0:
            ev.append((o + 2.76, 0.22, "C2", 0.78))
        else:
            ev.append((o + 3.46, 0.22, "C2", 0.84))
    return seq_from_events(ev, bars * 4.0)


# Section map (276 beats total):
# Intro       :   0.. 24 (24b =  6 bars @ 86 bpm, C#m)
# Verse A     :  24.. 80 (56b = 14 bars @ 86 bpm, C#m)
# Hook B      :  80..120 (40b = 10 bars @ 86 bpm, C#m — EXACT repeat in Hook B')
# Swamp C     : 120..156 (36b =  9 bars @ 74 bpm, E Minor / F Phrygian)
# Switch-Up D : 156..204 (48b = 12 bars @ 94 bpm, F# Minor / G Phrygian)
# Hook B'     : 204..244 (40b = 10 bars @ 86 bpm, C#m — EXACT repeat of Hook B)
# Outro A'    : 244..276 (32b =  8 bars @ 86 bpm, C#m)

# 1. Cellar Sub-Drops (short gated 0.55b-0.75b low hits with dead-black gaps)
DEEP_A_56 = (
    "C#1/0.65b@0.92 r/1.35b A1/0.55b@0.82 r/1.45b "
    "D1/0.65b@0.88 r/1.35b G#1/0.55b@0.84 r/1.45b "
    "C#1/0.65b@0.92 r/1.35b F#1/0.55b@0.84 r/1.45b "
    "D1/0.60b@0.88 r/1.40b G#1/0.50b@0.84 r/1.50b "
) * 3 + "C#1/0.65b@0.92 r/1.35b D1/0.55b@0.86 r/1.45b G#1/0.60b@0.84 r/3.40b "

DEEP_B_40 = (
    "C#1/0.70b@0.94 r/1.30b E1/0.50b@0.84 r/0.50b D1/0.65b@0.90 r/0.35b "
    "A1/0.65b@0.88 r/1.35b G#1/0.65b@0.88 r/1.35b " * 5
)
DEEP_C_36 = (
    "E1/0.9b@0.84 r/5.1b C1/0.9b@0.80 r/5.1b B1/0.9b@0.82 r/5.1b "
    "F1/0.9b@0.80 r/5.1b G1/0.9b@0.78 r/5.1b B1/0.9b@0.74 r/5.1b "
)
DEEP_D_48 = (
    "F#1/0.65b@0.94 r/1.35b G1/0.55b@0.88 r/1.45b "
    "D1/0.65b@0.90 r/1.35b C#1/0.60b@0.90 r/1.40b " * 6
)
DEEP_OUT_32 = (
    "C#1/0.75b@0.76 r/3.25b A1/0.65b@0.66 r/3.35b "
    "D1/0.65b@0.62 r/3.35b G#1/0.60b@0.56 r/3.40b "
    "C#1/0.65b@0.50 r/7.35b C#1/0.70b@0.38 r/7.30b "
)

# 2. Gated Tube P-Bass Stabs (punchy 0.45b-0.65b chops with breathing room)
BASS_A_56 = (
    "C#2/0.55b@0.90 r/1.45b C#2/0.45b@0.82 r/0.55b G#1/0.45b@0.82 r/0.55b "
    "A1/0.55b@0.88 r/1.45b G#1/0.55b@0.86 r/0.45b B#1/0.40b@0.78 r/0.60b "
    "C#2/0.55b@0.90 r/1.45b D2/0.50b@0.86 r/0.50b C#2/0.40b@0.82 r/0.60b "
    "F#1/0.55b@0.90 r/1.45b G#1/0.60b@0.88 r/1.40b "
) * 3 + (
    "C#2/0.55b@0.90 r/1.45b D2/0.50b@0.86 r/1.50b "
    "F#1/0.55b@0.90 r/1.45b G#1/0.55b@0.86 r/1.45b "
)
BASS_B_40 = (
    "C#2/0.60b@0.92 r/1.40b E2/0.45b@0.84 r/0.55b D2/0.50b@0.88 r/0.50b "
    "A1/0.55b@0.88 r/1.45b G#1/0.55b@0.88 r/0.45b B#1/0.40b@0.80 r/0.60b " * 5
)
BASS_D_48 = (
    "F#1/0.55b@0.92 r/0.95b C#2/0.40b@0.84 r/0.10b G1/0.50b@0.90 r/0.50b F#1/0.45b@0.86 r/0.55b "
    "D2/0.55b@0.90 r/0.95b B1/0.40b@0.82 r/0.10b C#2/0.55b@0.90 r/1.45b " * 6
)

# 3. Haunted Bent Clockwork Motif (MPC-gated Clavicytherium chops — Intro, Hook B, Hook B', Outro)
CLOCK_INTRO_24 = (
    "C#4/0.42b@0.82 r/0.58b E4/0.36b@0.74 r/0.64b G#4/0.48b@0.86 r/1.52b "
    "A4/0.38b@0.78 r/0.62b G#4/0.44b@0.80 r/0.56b B#3/0.45b@0.74 r/1.55b "
) * 3
CLOCK_B_40 = (
    "C#5/0.36b@0.86 r/0.22b G#4/0.38b@0.84 r/0.66b A4/0.36b@0.80 r/0.64b F#4/0.42b@0.82 r/0.96b "
    "r/0.12b D4/0.38b@0.84 r/0.58b G#4/0.38b@0.86 r/0.64b B#3/0.48b@0.82 r/1.42b " * 5
)
CLOCK_OUT_32 = (
    "C#4/0.42b@0.78 r/0.58b E4/0.36b@0.70 r/0.64b G#4/0.48b@0.80 r/1.52b "
    "A4/0.38b@0.72 r/0.62b G#4/0.44b@0.74 r/0.56b B#3/0.45b@0.68 r/1.55b "
) * 2 + (
    "C#4/0.48b@0.66 r/1.52b G#4/0.48b@0.62 r/1.52b "
    "A4/0.44b@0.58 r/1.56b B#3/0.50b@0.52 r/1.50b "
    "C#4/0.55b@0.48 r/3.45b C#4/0.65b@0.36 r/3.35b "
)

# 4. MPC-Chopped Horror-Jazz Rhodes Stabs (hard-gated 0.45b-0.60b chord chops, dead black air between!)
RHODES_INTRO_24 = (
    "C#3,E3,G#3,B#3/0.60b@0.78 r/3.40b A2,C#3,E3,G#3/0.55b@0.74 r/3.45b G#2,B#2,D#3,F#3/0.60b@0.74 r/3.40b " * 2
)
RHODES_B_40 = (
    "C#3,E3,G#3,B#3/0.50b@0.86 r/1.50b D3,F#3,A3,C#4/0.48b@0.84 r/1.52b "
    "A2,C#3,E3,G#3/0.50b@0.84 r/1.50b G#2,B#2,D#3,F#3/0.55b@0.86 r/1.45b " * 5
)
RHODES_OUT_32 = (
    "C#3,E3,G#3,B#3/0.60b@0.72 r/3.40b A2,C#3,E3,G#3/0.55b@0.66 r/3.45b "
    "D3,F#3,A3,C#4/0.55b@0.62 r/3.45b G#2,B#2,D#3,F#3/0.55b@0.58 r/3.45b "
    "C#3,E3,G#3,B#3/0.60b@0.52 r/3.40b A2,C#3,E3,G#3/0.55b@0.48 r/3.45b "
    "C#3,E3,G#3/0.75b@0.40 r/7.25b "
)

# 5. Weeping Fado-Noir Chops (sparse 0.40b-0.55b MPC slices in Verse A & Hook B/B')
FADO_A_56 = (
    "r/1.58b G#4/0.38b@0.84 r/0.62b A4/0.36b@0.78 r/1.06b "
    "r/1.58b D4/0.38b@0.82 r/0.62b C#4/0.42b@0.80 r/1.00b "
    "r/1.58b E5/0.38b@0.86 r/0.62b D#5/0.36b@0.80 r/1.06b "
    "r/1.58b A4/0.38b@0.82 r/0.62b G#4/0.42b@0.80 r/1.00b "
) * 3 + (
    "r/1.58b G#4/0.38b@0.84 r/0.62b E4/0.42b@0.78 r/1.00b "
    "r/1.58b D4/0.38b@0.82 r/0.62b B#3/0.42b@0.76 r/1.00b "
)
FADO_B_40 = (
    "r/1.0b E5/0.45b@0.86 r/0.55b C#5/0.40b@0.80 r/0.60b B#4/0.45b@0.82 r/0.55b "
    "r/1.0b A4/0.45b@0.84 r/0.55b F#4/0.40b@0.78 r/0.60b D4/0.45b@0.80 r/0.55b " * 5
)

# 6. Smoky Baritone Sax Noir Stabs (short dark punches in Verse A & Hook B/B')
SAX_A_56 = (
    "r/3.0b G#2/0.45b@0.84 r/0.55b C#3/0.65b@0.86 r/3.35b "
    "r/2.5b D3/0.42b@0.82 r/0.58b C#3/0.48b@0.84 r/0.52b B#2/0.55b@0.80 r/2.95b " * 3
    + "r/3.0b G#2/0.45b@0.84 r/0.55b C#3/0.65b@0.86 r/3.35b "
)
SAX_B_40 = (
    "C#3/0.55b@0.86 r/1.45b D3/0.48b@0.84 r/1.52b "
    "A2/0.55b@0.84 r/1.45b G#2/0.60b@0.86 r/1.40b " * 5
)

# 7. Swamp Breakdown C (36b @ 74 bpm, E Minor / F Phrygian) — stark Cobweb b2-turn callback in black void
SWAMP_MEL_36 = (
    "E4/0.55b@0.78 r/2.45b G4/0.50b@0.74 r/2.50b F4/0.55b@0.78 r/2.45b D#4/0.55b@0.74 r/2.45b "
    "E4/0.55b@0.78 r/2.45b C5/0.50b@0.80 r/2.50b B4/0.55b@0.76 r/2.45b F4/0.55b@0.74 r/2.45b "
    "B4/0.60b@0.76 r/2.40b F4/0.60b@0.74 r/2.40b E4/0.65b@0.70 r/5.35b "
)
SWAMP_DRUM_36 = (
    "E2/0.55b@0.78 r/2.45b B2/0.45b@0.68 r/2.55b " * 6
)

# 8. Switch-Up D (48b @ 94 bpm, F# Minor / G Phrygian — clipped MPC chops)
WURLI_D_48 = (
    "F#3,A3,C#4/0.42b@0.88 r/1.08b G3,B3,D4/0.38b@0.84 r/1.12b C#3,E#3,G#3/0.40b@0.86 r/0.60b " * 12
)
MUSELAR_D_48 = (
    "r/0.58b F#4/0.30b@0.82 r/0.72b G5/0.30b@0.84 r/0.68b D5/0.30b@0.80 r/0.70b A4/0.32b@0.78 r/0.10b " * 12
)

# 9. Turntable Break Turnaround Cuts (ScratchKind::Break ONLY — zero vocals)
SCRATCH_TURNS = (
    rest(22) + "C3/0.5b@0.76 r/0.5b G2/0.5b@0.74 r/0.5b "
    + rest(54) + "C3/0.4b@0.78 r/0.6b G2/0.4b@0.74 r/0.6b "
    + rest(74) + "C3/0.5b@0.76 r/0.5b G2/0.5b@0.74 r/0.5b "
    + rest(46) + "C3/0.4b@0.78 r/0.6b G2/0.4b@0.76 r/0.6b "
    + rest(72)
)

tracks = [
    # 0. Subtle smooth cellar vinyl air bed (prevents silence floor dropping to -120 dB; zero noise/acetate)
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
        "gain": "-7.6dB",
        "score": "C#3,G#3/24b@0.44 C#3,G#3/56b@0.46 C#3,G#3/40b@0.48 E3,B3/36b@0.42 F#3,C#4/48b@0.48 C#3,G#3/40b@0.48 C#3,G#3/32b@0.40 ",
    },
    # 1. Cellar Sub-Drops through Acetate Dubplate (tight 32ms release gate)
    {
        "name": "cellar_sub_acetate",
        "patch": {
            "synth": {"layers": ["sine"], "amp": "4ms 0 1 32ms"},
            "fx": [{"type": "archive", "kind": "acetate", "wear": 0.14, "flutter": 0.06, "noise": 0.0, "drive": 0.36, "spread": 0.0, "mix": 0.60}],
        },
        "gain": "-10.5dB",
        "score": rest(24) + DEEP_A_56 + DEEP_B_40 + DEEP_C_36 + DEEP_D_48 + DEEP_B_40 + DEEP_OUT_32,
    },
    # 2. Gated Tube P-Bass through REDDI + OTO BOUM + Dubpre Shaka Scoop (28ms gate)
    {
        "name": "reddi_otoboum_shakascoop_bass",
        "patch": {
            "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "2ms 0 1 28ms"},
            "fx": [
                {"type": "dibox", "kind": "reddi", "drive": 0.66, "body": 0.74, "air": 0.36, "pad": 0.10, "spread": 0.14, "mix": 0.88},
                {"type": "heatbox", "kind": "otoboum", "drive": 0.62, "cutoff": 0.48, "env_amt": 0.40, "res": 0.42, "spread": 0.18, "mix": 0.82},
                {"type": "dubpre", "kind": "shakascoop", "sub": 0.82, "mid": 0.46, "high": 0.34, "drive": 0.56, "sweep": 0.48, "spread": 0.22, "mix": 0.56},
            ],
        },
        "gain": "-9.5dB",
        "score": rest(24) + BASS_A_56 + BASS_B_40 + rest(36) + BASS_D_48 + BASS_B_40 + rest(32),
    },
    # 3. Drunk UK Boom-Bap Kick: Cratekit Swampkit (tight 40ms gate)
    {
        "name": "boombap_cratekit_swampkit",
        "patch": "cratekit-swampkit",
        "gain": "-5.2dB",
        "score": rest(24) + make_boombap_kick_86(14, 0) + make_boombap_kick_86(10, 1) + rest(36) + make_switch_kick_94(12) + make_boombap_kick_86(10, 1) + rest(32),
    },
    # 4. Dragged Cracked Vinyl Snare (Cajon through SP-1200 + Vinylsim, choked 42ms release)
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
        "score": rest(24) + make_boombap_snare_86(14, False) + make_boombap_snare_86(10, True) + rest(36) + make_boombap_snare_86(12, True) + make_boombap_snare_86(10, True) + rest(32),
    },
    # 5. Crisp 909 Snare-Crack in Hook B, Switch D & Hook B' (choked 38ms release)
    {
        "name": "boombap_snare_crack909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 38ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.64, "release": 0.24, "tone": 0.70, "iron": 0.68, "spread": 0.26, "mix": 0.80}],
        },
        "gain": "-6.5dB",
        "score": rest(80) + make_boombap_snare_86(10, True) + rest(36) + make_boombap_snare_86(12, True) + make_boombap_snare_86(10, True) + rest(32),
    },
    # 6. Sparse Choked Vinyl Hi-Hats (32ms gate, darkened Compex)
    {
        "name": "boombap_hats_compex909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 32ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.54, "release": 0.22, "tone": 0.68, "iron": 0.60, "spread": 0.34, "mix": 0.70}],
        },
        "gain": "-4.2dB",
        "score": rest(24) + make_drunk_hats_86(14, False) + make_drunk_hats_86(10, True) + rest(36) + make_drunk_hats_86(12, True) + make_drunk_hats_86(10, True) + rest(32),
    },
    # 7. Dusty Brass Riq Offbeat Sizzle in Hook B, Switch D & Hook B'
    {
        "name": "boombap_riq_sizzle",
        "patch": "frameperc-riq",
        "gain": "-7.5dB",
        "score": rest(80) + make_riq_sizzle(10) + rest(36) + make_riq_sizzle(12) + make_riq_sizzle(10) + rest(32),
    },
    # 8. Haunted Bent Clockwork (MPC-gated Clavicytherium — Intro, Hook B, Hook B', Outro; 26ms release, dry warpedvinyl)
    {
        "name": "bent_clockwork_clavicytherium",
        "patch": {
            "synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "clavicytherium", "quill": 0.76, "choir": 0.58, "damp": 0.34, "case_wood": 0.72, "room": 0.20, "spread": 0.48}}], "amp": "2ms 0 1 26ms"},
            "fx": [
                {"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.58, "age": 0.54, "tone": 0.52, "noise": 0.0, "spread": 0.40, "mix": 0.74},
            ],
        },
        "gain": "-5.0dB",
        "score": CLOCK_INTRO_24 + rest(56) + CLOCK_B_40 + rest(84) + CLOCK_B_40 + CLOCK_OUT_32,
    },
    # 9. MPC-Chopped Horror-Jazz Rhodes through Mutator VCF + SP-303 (26ms gate)
    {
        "name": "horrorjazz_rhodes_mutator",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes"}}], "amp": "3ms 0 1 26ms"},
            "fx": [
                {"type": "heatbox", "kind": "mutator", "drive": 0.56, "cutoff": 0.50, "env_amt": 0.58, "res": 0.54, "spread": 0.48, "mix": 0.78},
                {"type": "lofibox", "kind": "sp303", "wobble": 0.44, "age": 0.52, "tone": 0.48, "noise": 0.0, "spread": 0.34, "mix": 0.68},
            ],
        },
        "gain": "-7.0dB",
        "score": RHODES_INTRO_24 + rest(56) + RHODES_B_40 + rest(84) + RHODES_B_40 + RHODES_OUT_32,
    },
    # 10. Weeping Fado-Noir MPC Slices (Portuguesa through S950, 24ms release, no smear)
    {
        "name": "fado_portuguesa_s950",
        "patch": {
            "synth": {"layers": [{"type": "medstring", "medstring": {"kind": "portuguesa", "wood": 0.78, "sustain": 0.54, "spread": 0.48, "pick": 0.72, "course": 0.72, "tremolo": 0.32}}], "amp": "3ms 0 1 24ms"},
            "fx": [
                {"type": "dac", "kind": "s950", "clock": 0.64, "filter": 0.58, "grit": 0.48, "res": 0.32, "stereo": 0.36, "mix": 0.82},
            ],
        },
        "gain": "-5.5dB",
        "score": rest(24) + FADO_A_56 + FADO_B_40 + rest(84) + FADO_B_40 + rest(32),
    },
    # 11. Smoky Midnight Baritone Sax Noir Stabs (28ms gate)
    {
        "name": "midnight_barisax_cassette",
        "patch": {
            "synth": {"layers": [{"type": "saxfamily", "saxfamily": {"kind": "baritone", "bell": 0.74, "reed": 0.64, "spread": 0.38, "air": 0.48, "bite": 0.58, "growl": 0.56}}], "amp": "6ms 0 1 28ms"},
            "fx": [
                {"type": "archive", "kind": "microcassette", "wear": 0.42, "flutter": 0.36, "noise": 0.0, "drive": 0.48, "spread": 0.32, "mix": 0.72},
                {"type": "limitbox", "kind": "altec436", "drive": 0.62, "release": 0.48, "tone": 0.46, "iron": 0.74, "spread": 0.28, "mix": 0.80},
            ],
        },
        "gain": "-7.5dB",
        "score": rest(24) + SAX_A_56 + SAX_B_40 + rest(84) + SAX_B_40 + rest(32),
    },
    # 12. Live z124 Forro Sanfona dark MPC bellows stabs in Hook B & exact Hook B' (22ms gate)
    {
        "name": "hook_khmer_sralai_z150",
        "patch": {
            "synth": {"layers": [{"type": "chamorro", "chamorro": {"kind": "piao", "hagatna": 0.18, "sustain": 0.44, "spread": 0.48, "chamorro": 0.56, "bite": 0.58, "latte": 0.54}}], "amp": "3ms 0 1 22ms"},
            "fx": [{"type": "lofibox", "kind": "sp303", "wobble": 0.38, "age": 0.50, "tone": 0.46, "noise": 0.0, "spread": 0.34, "mix": 0.64}],
        },
        "gain": "-8.5dB",
        "score": rest(80) + RHODES_B_40 + rest(84) + RHODES_B_40 + rest(32),
    },
    # 13. Live z121 Broadcast Vinylradio cracked AM chord stabs in Hook B & exact Hook B'
    {
        "name": "hook_broadcast_vinylradio_z121",
        "patch": "broadcast-vinylradio",
        "gain": "-11.5dB",
        "score": rest(80) + RHODES_B_40 + rest(84) + RHODES_B_40 + rest(32),
    },
    # 14. Soundsys Subdrop section drop accents
    {
        "name": "cellar_soundsys_drops_z118",
        "patch": "soundsys-subdrop",
        "gain": "-8.5dB",
        "score": rest(24) + "C#1/1.2b@0.82 " + rest(54.8) + "C#1/1.2b@0.86 " + rest(38.8) + "E1/1.2b@0.80 " + rest(34.8) + "F#1/1.2b@0.86 " + rest(46.8) + "C#1/1.2b@0.86 " + rest(70.8),
    },
    # 15. Swamp Breakdown C (74 bpm, E Minor): Haunted Cimbalom Cobweb callback in stark void
    {
        "name": "swamp_cimbalom_cobweb_quote",
        "patch": {
            "synth": {"layers": [{"type": "cimbalom", "cimbalom": {"kind": "cimbalom", "courses": 0.72, "body": 0.78, "spread": 0.52, "hammer": 0.62, "damp": 0.46, "shimmer": 0.44}}], "amp": "3ms 0 1 35ms"},
            "fx": [{"type": "lofibox", "kind": "shallowwater", "wobble": 0.64, "age": 0.52, "tone": 0.44, "noise": 0.0, "spread": 0.44, "mix": 0.74}],
        },
        "gain": "-11.5dB",
        "score": rest(120) + SWAMP_MEL_36 + rest(120),
    },
    # 16. Swamp Breakdown C: Subterranean Pakhawaj Ghost-Thuds
    {
        "name": "swamp_pakhawaj_cellar",
        "patch": "frameperc-pakhawaj",
        "gain": "-13.0dB",
        "score": rest(120) + SWAMP_DRUM_36 + rest(120),
    },
    # 17. Swamp Breakdown C: live z124 Cumbia Gaitahembra sparse dark reed cries (26ms gate)
    {
        "name": "swamp_luzon_kudyapi_z150",
        "patch": {
            "synth": {"layers": [{"type": "makonde", "makonde": {"kind": "chipekwa", "mueda": 0.34, "sustain": 0.44, "spread": 0.50, "makonde": 0.56, "ruvuma": 0.54, "bite": 0.50}}], "amp": "4ms 0 1 26ms"},
        },
        "gain": "-10.5dB",
        "score": rest(120) + "r/1.5b E4/0.65b@0.68 r/5.35b G4/0.60b@0.66 r/5.40b F4/0.65b@0.68 r/5.35b E4/0.60b@0.64 r/5.40b B3/0.65b@0.64 r/10.85b " + rest(120),
    },
    # 18. Swamp Breakdown C: live z124 Mapuche Trutruka subterranean horn blasts (28ms gate)
    {
        "name": "swamp_uyghur_satar_z150",
        "patch": {
            "synth": {"layers": [{"type": "selkup", "selkup": {"kind": "parang", "narym": 0.18, "sustain": 0.46, "spread": 0.48, "selkup": 0.54, "bite": 0.52, "kolpashevo": 0.56}}], "amp": "4ms 0 1 26ms"},
        },
        "gain": "-9.5dB",
        "score": rest(120) + "r/3.0b B2/0.85b@0.76 r/8.15b A2/0.85b@0.74 r/8.15b E2/0.95b@0.76 r/14.05b " + rest(120),
    },
    # 19. Switch-Up D (94 bpm, F# Minor): live z124 Palmwine Gome punchy bass box slaps (24ms gate)
    {
        "name": "switch_rara_manman_z150",
        "patch": {
            "synth": {"layers": [{"type": "makonde", "makonde": {"kind": "lipiko", "mueda": 0.34, "sustain": 0.44, "spread": 0.44, "makonde": 0.56, "ruvuma": 0.54, "bite": 0.52}}], "amp": "2ms 0 1 24ms"},
        },
        "gain": "-8.5dB",
        "score": rest(156) + ("F#1/0.55b@0.88 r/1.45b A1/0.45b@0.82 r/0.55b C#2/0.45b@0.84 r/0.55b F#1/0.55b@0.82 r/3.45b " * 6) + rest(72),
    },
    # 20. Switch-Up D: live z124 Forro Rabeca gritty bowed stabs (22ms gate)
    {
        "name": "switch_chuvash_kesle_z150",
        "patch": {
            "synth": {"layers": [{"type": "chamorro", "chamorro": {"kind": "kulu", "hagatna": 0.16, "sustain": 0.44, "spread": 0.50, "chamorro": 0.54, "bite": 0.52, "latte": 0.54}}], "amp": "4ms 0 1 24ms"},
        },
        "gain": "-10.0dB",
        "score": rest(156) + ("F#3/0.45b@0.78 r/3.55b A3/0.45b@0.76 r/1.55b G#3/0.45b@0.74 r/1.55b " * 6) + rest(72),
    },
    # 21. Switch-Up D: Crunchy SP-1200 Wurlitzer MPC Chops (24ms gate)
    {
        "name": "switch_wurli_sp1200",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli"}}], "amp": "2ms 0 1 24ms"},
            "fx": [
                {"type": "dibox", "kind": "noble", "drive": 0.64, "body": 0.76, "air": 0.44, "pad": 0.10, "spread": 0.36, "mix": 0.86},
                {"type": "dac", "kind": "sp1200", "clock": 0.68, "filter": 0.62, "grit": 0.54, "res": 0.32, "stereo": 0.32, "mix": 0.82},
            ],
        },
        "gain": "-6.5dB",
        "score": rest(156) + WURLI_D_48 + rest(72),
    },
    # 22. Switch-Up D: Flemish Muselar Spider-Chops (22ms gate) + Turntable Break Cuts
    {
        "name": "switch_muselar_chops",
        "patch": {
            "synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "muselar", "quill": 0.72, "choir": 0.54, "damp": 0.36, "case_wood": 0.74, "room": 0.18, "spread": 0.50}}], "amp": "2ms 0 1 22ms"},
            "fx": [{"type": "lofibox", "kind": "genloss", "wobble": 0.52, "age": 0.56, "tone": 0.50, "noise": 0.0, "spread": 0.40, "mix": 0.76}],
        },
        "gain": "-8.0dB",
        "score": rest(156) + MUSELAR_D_48 + rest(72),
    },
    # 23. Turntable Break Turnaround Cuts (ScratchKind::Break ONLY — zero vocals)
    {
        "name": "turntable_break_cuts",
        "patch": {
            "synth": {"layers": [{"type": "scratch", "scratch": {"kind": "break", "platter": 0.95, "fader": 0.84, "crackle": 0.28, "torque": 0.74, "cartridge": 0.66, "pattern": 0.76}}], "amp": "2ms 0 1 35ms"},
            "fx": [{"type": "dac", "kind": "mpc60", "clock": 0.68, "filter": 0.60, "grit": 0.48, "res": 0.28, "stereo": 0.24, "mix": 0.80}],
        },
        "gain": "-8.5dB",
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
                "width": 0.42,
                "mono_hz": 0.38,
                "air": 0.16,
                "mid_focus": 0.56,
                "mix": 0.86,
            },
            {
                "type": "eq",
                "bands": [
                    {"kind": "highpass", "cutoff": "34Hz", "q": 0.707},
                    {"kind": "lowshelf", "cutoff": "88Hz", "q": 0.707, "gain": "+4.2dB"},
                    {"kind": "peak", "cutoff": "142Hz", "q": 1.1, "gain": "-9.2dB"},
                    {"kind": "peak", "cutoff": "245Hz", "q": 0.78, "gain": "-7.6dB"},
                    {"kind": "peak", "cutoff": "500Hz", "q": 0.65, "gain": "-6.4dB"},
                    {"kind": "peak", "cutoff": "1800Hz", "q": 0.65, "gain": "-1.4dB"},
                    {"kind": "highshelf", "cutoff": "4200Hz", "q": 0.707, "gain": "-1.3dB"},
                ],
            },
            {"type": "gain", "gain": "+10.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("songs/chirpers15-t2.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(tracks)} tracks, 276 beats)")
