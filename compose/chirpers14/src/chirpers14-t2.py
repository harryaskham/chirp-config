#!/usr/bin/env python3
"""Generate chirpers14-t2 v10 'Circuits, Octaves & Friction' on live z81 pin."""
import json
from pathlib import Path

OUT = Path.home() / ".config/chirp/songs/chirpers14-t2.yaml"


def pad(toks, target):
    s = []
    tot = 0.0
    for item in toks:
        if len(item) == 2:
            n, d = item
            v = None
        else:
            n, d, v = item
        tot += d
        if n in ("~", "r"):
            s.append(f"r/{d:g}b")
        elif v is None:
            s.append(f"{n}/{d:g}b")
        else:
            s.append(f"{n}/{d:g}b@{v:.2f}")
    rem = round(target - tot, 6)
    assert rem >= -1e-4, f"overflow {tot} > {target}"
    if rem > 1e-4:
        s.append(f"r/{rem:g}b")
    return " ".join(s)


def rest(beats):
    return [("r", beats)]


def rep(seq, times):
    return seq * times


# Shared Demo Tape D-Dorian motif (M1a): D4 F4 G4 A4 C5 A4 G4 F4
M1A_4 = [
    ("D4", 1, 0.78), ("F4", 0.5, 0.72), ("G4", 0.5, 0.76),
    ("A4", 1, 0.82), ("C5", 0.5, 0.84), ("A4", 0.5, 0.76),
    ("G4", 1, 0.74), ("F4", 1, 0.70), ("D4", 2, 0.68),
]  # 8b

M1A_VAR = [
    ("A4", 1, 0.80), ("C5", 0.5, 0.84), ("D5", 0.5, 0.86),
    ("C5", 1, 0.80), ("A4", 0.5, 0.74), ("G4", 0.5, 0.72),
    ("F4", 1, 0.70), ("E4", 1, 0.68), ("D4", 2, 0.72),
]  # 8b

M1A_34 = [
    ("D4", 1, 0.78), ("F4", 0.5, 0.74), ("G4", 0.5, 0.76), ("A4", 1, 0.82),
    ("C5", 1, 0.84), ("A4", 0.5, 0.76), ("G4", 0.5, 0.72), ("F4", 1, 0.70),
]  # 6b

# Total = 324 beats across 5 contrasting movements showcasing all 4 z81 engines:
# S1 (0..56b @ 74 bpm 4/4): Suborgan Cathedral & Bowed Friction Sculptures (octaver-suborgan, octaver-oc2, inline friction daxophone/bowcymbal)
# S2 (56..116b @ 116 bpm 4/4): Circuit-Bent DIY Funk & Octavia/Mu-Tron Pedals (APC, Lunetta, Bent ROM, Mu-Tron Clav, Octavia Lead, OC-2 Bass)
# S3 (116..176b @ 126 bpm 3/4): R-2R Ladder, Speak-&-Spell & POG 12-String 3/4 Waltz (circuit-speak, circuit-r2r, octaver-pog, taiko-bendir)
# S4 (176..232b @ 92 bpm 4/4): Spectral Delay Rainbows & Bowed Daxophone (inline specdelay rise/prism + daxophone + R-2R)
# S5 (232..324b @ 116 -> 74 bpm 4/4): Full z81 Summit Trade-offs & Suborgan/OC-2/Speak Coda

tracks = []


def add_track(name, patch, gain, pan, events):
    tracks.append({
        "name": name,
        "patch": patch,
        "gain": gain,
        "pan": pan,
        "score": pad(events, 324.0),
    })


# 1. Octaver Suborgan Flute (S1 cathedral lead + S5 coda)
so_ev = (
    [("D4", 4, 0.74), ("F4", 2, 0.72), ("G4", 2, 0.76)]
    + [("A4", 4, 0.78), ("G4", 2, 0.72), ("F4", 2, 0.70)]
    + M1A_4 + M1A_VAR
    + [("D4", 8, 0.74), ("A4", 8, 0.76), ("D4", 8, 0.68)]  # 56b
    + rest(244)
    + [("D4", 4, 0.72), ("F4", 2, 0.70), ("G4", 2, 0.74), ("A4", 4, 0.76), ("F4", 4, 0.68), ("D4", 8, 0.60)]
)
add_track("octaver_suborgan", "octaver-suborgan", "-7dB", 0.14, so_ev)

# 2. Octaver OC-2 Analog Sub Bass (S1 + S2 + S3 + S5 foundation)
oc2_ev = (
    rep([("D2", 4, 0.74), ("C2", 4, 0.70), ("Bb1", 4, 0.72), ("A1", 4, 0.70)], 3)
    + [("D2", 8, 0.68)]  # 56b
    + rep([("D2", 1.5, 0.80), ("D2", 0.5, 0.68), ("A1", 1, 0.76), ("C2", 1, 0.74)], 15)  # 60b -> 116b
    + rep([("D2", 3, 0.74), ("C2", 3, 0.70), ("Bb1", 3, 0.72), ("A1", 3, 0.70)], 5)  # 60b -> 176b
    + rest(56)
    + rep([("D2", 2, 0.80), ("A1", 2, 0.74), ("G1", 2, 0.76), ("A1", 2, 0.74)], 8)
    + [("D2", 8, 0.70), ("C2", 8, 0.66), ("D2", 12, 0.58)]
)
add_track("octaver_oc2", "octaver-oc2", "-6dB", 0.0, oc2_ev)

# 3. Circuit APC Stepped-Tone Synth (S2 funk lead + S5 solo #1)
apc_ev = (
    rest(56)
    + M1A_4 + M1A_VAR + rest(20) + M1A_4 + rest(16)  # 60b -> 116b
    + rest(116)
    + M1A_4 + rest(84)
)
add_track("circuit_apc", "circuit-apc", "-11dB", -0.24, apc_ev)

# 4. Circuit Lunetta CMOS Logic Synth (S2 rhythmic XOR bass/lead + S5 solo #2)
lun_ev = (
    rest(56)
    + rep([("D3", 1, 0.74), ("r", 1), ("A3", 1, 0.72), ("G3", 1, 0.70)], 15)  # 60b -> 116b
    + rest(116)
    + rest(8) + M1A_VAR + rest(76)
)
add_track("circuit_lunetta", "circuit-lunetta", "-11dB", 0.28, lun_ev)

# 5. Circuit Bent Battery-Starved ROM (S2 syncopated glitches + S5 accents)
bnt_ev = (
    rest(56)
    + rest(16) + rep([("F3", 0.5, 0.70), ("r", 1.5), ("C4", 0.5, 0.74), ("r", 1.5)], 11)  # 60b -> 116b
    + rest(116)
    + rest(16) + M1A_4 + rest(68)
)
add_track("circuit_bent", "circuit-bent", "-12dB", -0.36, bnt_ev)

# 6. Octaver Mu-Tron Clavinet (S2 funky chord stabs + S5 comp)
mut_ev = (
    rest(56)
    + rep([("D3", 0.5, 0.78), ("r", 0.5), ("F3", 0.5, 0.74), ("G3", 0.5, 0.76), ("A3", 1, 0.80), ("r", 1)], 15)  # 60b -> 116b
    + rest(116)
    + rep([("D3", 1, 0.76), ("r", 1), ("A3", 1, 0.74), ("G3", 1, 0.72)], 16)
    + rest(28)
)
add_track("octaver_mutron", "octaver-mutron", "-8dB", 0.32, mut_ev)

# 7. Octaver Octavia Singing Fuzz Lead (S2 break + S5 solo #3; trimmed -11dB as probe ran hot)
oct_ev = (
    rest(56)
    + rest(24) + M1A_4 + M1A_VAR + rest(20)  # 60b -> 116b
    + rest(116)
    + rest(24) + M1A_4 + rest(60)
)
add_track("octaver_octavia", "octaver-octavia", "-11dB", -0.18, oct_ev)

# 8. Circuit Speak-&-Spell TMS5220 Voice (S3 3/4 talking melody + S5 solo #4 + coda)
spk_ev = (
    rest(116)
    + rep(M1A_34, 4) + rest(24) + M1A_34 + M1A_34  # 60b -> 176b
    + rest(56)
    + rest(32) + M1A_VAR + rest(36)
    + [("D4", 4, 0.68), ("A4", 4, 0.66), ("D4", 8, 0.56)]
)
add_track("circuit_speak", "circuit-speak", "-6dB", 0.22, spk_ev)

# 9. Circuit R-2R Ladder DAC Synth (S3 warm 3/4 chords + S4 pad + S5)
r2r_ev = (
    rest(116)
    + rep([("D3", 6, 0.72), ("C3", 6, 0.70), ("Bb2", 6, 0.72), ("A2", 6, 0.70)], 2)
    + [("D3", 6, 0.72), ("G2", 6, 0.70)]  # 60b -> 176b
    + [("D3", 16, 0.68), ("C3", 16, 0.66), ("Bb2", 16, 0.68), ("A2", 8, 0.64)]  # 56b -> 232b
    + rest(64)
    + [("D3", 12, 0.64), ("A2", 8, 0.60), ("D3", 8, 0.54)]
)
add_track("circuit_r2r", "circuit-r2r", "-9dB", -0.26, r2r_ev)

# 10. Octaver POG Polyphonic 12-String Mandolin (S3 shimmering 3/4 + S5 solo #5)
pog_ev = (
    rest(116)
    + rest(18) + rep([("D4", 1, 0.74), ("F4", 1, 0.72), ("A4", 1, 0.76), ("C5", 1, 0.78), ("A4", 1, 0.72), ("G4", 1, 0.70)], 7)  # 60b -> 176b
    + rest(56)
    + rest(40) + M1A_4 + rest(44)
)
add_track("octaver_pog", "octaver-pog", "-8dB", 0.34, pog_ev)

# 11. Percussion Bed (Taiko O-Daiko + Bendir supporting S2/S3/S5)
dr_ev = (
    rest(56)
    + rep([("D2", 1.5, 0.84), ("D2", 0.5, 0.66), ("D2", 1, 0.78), ("D2", 1, 0.72)], 15)  # 60b -> 116b
    + rep([("D2", 1, 0.70), ("r", 1), ("D2", 1, 0.64)], 20)  # 60b -> 176b
    + rest(56)
    + rep([("D2", 1.5, 0.84), ("D2", 0.5, 0.68), ("D2", 1, 0.80), ("D2", 1, 0.74)], 16)
    + rest(28)
)
add_track("taiko_foundation", "taiko-odaiko", "-6dB", 0.0, dr_ev)

# 12. Inline z81 Friction Daxophone + Specdelay Rise (S1 + S4 talking bowed sculpture!)
dax_patch = {
    "synth": {
        "lfo": {
            "bw": {"rate": 0.24, "wave": "sine"},
            "fm": {"rate": 0.32, "wave": "tri"},
        },
        "layers": [{
            "type": "friction",
            "friction": {
                "kind": "daxophone",
                "bow": {"value": 0.68, "mod": [{"src": "lfo.bw", "amount": 0.22}]},
                "bend": 0.0,
                "formant": {"value": 0.52, "mod": [{"src": "lfo.fm", "amount": 0.36}]},
                "rosin": 0.32,
                "body": 0.82,
                "decay": 0.62,
            },
        }],
        "amp": "28ms 0 1 280ms",
    },
    "fx": [{"type": "specdelay", "kind": "rise", "time_ms": 280.0, "feedback": 0.52, "tilt": 0.15, "spread": 0.82, "mix": 0.48}],
}
dax_ev = (
    rest(16) + [("D3", 8, 0.68), ("F3", 4, 0.70), ("G3", 4, 0.72), ("A3", 8, 0.74), ("D3", 16, 0.64)]  # 56b
    + rest(120)
    + M1A_4 + M1A_VAR + rest(8) + M1A_4 + M1A_VAR + rest(16)  # 56b -> 232b
    + rest(48) + M1A_4 + rest(36)
)
add_track("z81_dax_specdelay", dax_patch, "-7dB", -0.20, dax_ev)

# 13. Inline z81 Specdelay Prism Percussion Cloud in S4
spd_patch = {
    "synth": {
        "layers": [{"type": "taiko", "taiko": {"kind": "bendir", "shell": 0.74, "tension": 0.68, "decay": "0.5s", "spread": 0.55, "rim": 0.44}}],
        "amp": "2ms 0 1 200ms",
    },
    "fx": [{"type": "specdelay", "kind": "prism", "time_ms": 340.0, "feedback": 0.62, "tilt": 0.25, "spread": 0.90, "mix": 0.72}],
}
spd_ev = (
    rest(176)
    + rep([("D2", 1, 0.76), ("r", 1), ("A2", 0.5, 0.70), ("r", 1.5), ("G2", 1, 0.72), ("r", 3)], 7)  # 56b -> 232b
    + rest(92)
)
add_track("z81_specdelay_prism", spd_patch, "-7dB", 0.26, spd_ev)

song = {
    "about": (
        "Demo Tape track 2 v10 'Circuits, Octaves & Friction' on live z81 pin: showcases all five "
        "circuit-bent/CMOS/DAC topologies (apc, lunetta, bent, speak, r2r), all five octaver pedals "
        "(oc2, octavia, mutron, pog, suborgan), plus z81 friction (daxophone) and specdelay (rise, prism)."
    ),
    "tempo": [
        {"at": 0, "bpm": 74, "meter": "4/4"},
        {"at": 56, "bpm": 116, "meter": "4/4"},
        {"at": 116, "bpm": 126, "meter": "3/4"},
        {"at": 176, "bpm": 92, "meter": "4/4"},
        {"at": 232, "bpm": 116, "meter": "4/4"},
        {"at": 296, "bpm": 74, "meter": "4/4"},
    ],
    "tail": "2.4s",
    "master": {
        "fx": [
            {"type": "aura", "kind": "pultec", "amount": 0.30, "freq": 80, "mix": 0.38},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 324 beats)")
