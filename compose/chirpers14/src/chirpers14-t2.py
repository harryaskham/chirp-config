#!/usr/bin/env python3
"""Generate chirpers14-t2 v9 'Filters, Weather & Rooms' on live z80 pin."""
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

# Total = 324 beats across 5 contrasting movements showcasing all 6 z80 engines:
# S1 (0..56b @ 74 bpm 4/4): Kinetic Weather & Abbey/Catacomb Stone Rooms (Windchime, Ocean, Thunder, Cornett-Catacomb, Vowel Bank)
# S2 (56..116b @ 116 bpm 4/4): Fixed Filter Bank Modular Funk (Moog 914, Buchla 296, Bark Bass, Clockwork & Stairwell Reflect)
# S3 (116..176b @ 126 bpm 3/4): Prepared Piano, Prism Bank & Rainstick 3/4 Scherzo (inline prepared bolt/tack + filterbank-prism + rainstick)
# S4 (176..232b @ 90 bpm 4/4): Pulsar Formants & Swarm Cathedral (inline pulsar vocal/brass + swarm supersaw + thunder + ocean)
# S5 (232..324b @ 116 -> 74 bpm 4/4): Full z80 Summit Trade-offs & Windchime/Vowel/Catacomb Coda

tracks = []


def add_track(name, patch, gain, pan, events):
    tracks.append({
        "name": name,
        "patch": patch,
        "gain": gain,
        "pan": pan,
        "score": pad(events, 324.0),
    })


# 1. Kinetic Windchime (S1 + S3 accents + S5 coda)
wc_ev = (
    [("D4", 8, 0.74), ("A4", 8, 0.76), ("F4", 8, 0.72), ("C5", 8, 0.76),
     ("G4", 8, 0.74), ("D4", 8, 0.70), ("A4", 8, 0.68)]  # 56b
    + rest(60)
    + rep([("D5", 6, 0.66), ("r", 6)], 5)  # 60b -> 176b
    + rest(124)
    + [("D4", 8, 0.72), ("A4", 8, 0.68), ("D4", 8, 0.60)]
)
add_track("kinetic_windchime", "kinetic-windchime", "-8dB", -0.32, wc_ev)

# 2. Kinetic Ocean Surf (S1 + S4 swell + S5 coda)
oc_ev = (
    [("D3", 16, 0.72), ("A2", 16, 0.74), ("G2", 16, 0.70), ("D3", 8, 0.66)]  # 56b
    + rest(120)
    + [("D3", 16, 0.72), ("C3", 16, 0.70), ("Bb2", 16, 0.72), ("D3", 8, 0.66)]  # 56b -> 232b
    + rest(68)
    + [("D3", 24, 0.62)]
)
add_track("kinetic_ocean", "kinetic-ocean", "-8dB", 0.30, oc_ev)

# 3. Kinetic Thunder Sheet (S1 distant rumble + S4 dramatic roll + S5 peak; trimmed -12dB as probe ran hot)
th_ev = (
    [("r", 8), ("D2", 8, 0.62), ("r", 16), ("A1", 8, 0.66), ("r", 16)]  # 56b
    + rest(120)
    + [("D2", 8, 0.64), ("r", 16), ("G1", 8, 0.66), ("r", 24)]  # 56b -> 232b
    + rest(48) + [("D2", 16, 0.68)] + rest(28)
)
add_track("kinetic_thunder", "kinetic-thunder", "-12dB", 0.0, th_ev)

# 4. Kinetic Rainstick (S2 shaker layer + S3 3/4 texture + S5)
rs_ev = (
    rest(56)
    + rep([("A3", 2, 0.68), ("r", 2)], 15)  # 60b -> 116b
    + rep([("D4", 3, 0.72), ("r", 3)], 10)  # 60b -> 176b
    + rest(56)
    + rep([("A3", 2, 0.70), ("r", 2)], 16)
    + rest(28)
)
add_track("kinetic_rainstick", "kinetic-rainstick", "-7dB", 0.42, rs_ev)

# 5. Kinetic Clockwork Escapement (S2 mechanical pulse + S3 + S5)
cw_ev = (
    rest(56)
    + rep([("D4", 1, 0.74), ("A3", 1, 0.68), ("F4", 1, 0.72), ("A3", 1, 0.66)], 15)  # 60b -> 116b
    + rep([("D4", 1, 0.68), ("A3", 1, 0.62), ("F4", 1, 0.66)], 20)  # 60b -> 176b
    + rest(56)
    + rep([("D4", 1, 0.74), ("A3", 1, 0.68), ("F4", 1, 0.72), ("A3", 1, 0.66)], 16)
    + rest(28)
)
add_track("kinetic_clockwork", "kinetic-clockwork", "-6dB", -0.38, cw_ev)

# 6. Reflect Catacomb Cornett (S1 stone cathedral lead + S5 coda)
cat_ev = (
    rest(8) + M1A_4 + M1A_VAR + rest(8) + M1A_4 + rest(16)  # 56b
    + rest(176)
    + M1A_4 + rest(60)
    + [("D4", 4, 0.72), ("F4", 2, 0.70), ("G4", 2, 0.72), ("A4", 4, 0.74), ("F4", 4, 0.66), ("D4", 8, 0.58)]
)
add_track("reflect_catacomb", "reflect-catacomb", "-9dB", 0.14, cat_ev)

# 7. Reflect Stairwell Timbale (S2 reverberant stone percussion + S5 summit)
stw_ev = (
    rest(56)
    + rep([("G3", 1, 0.78), ("r", 0.5), ("A3", 0.5, 0.72), ("G3", 1, 0.76), ("r", 1)], 15)  # 60b -> 116b
    + rest(116)
    + rep([("G3", 1, 0.78), ("r", 0.5), ("A3", 0.5, 0.72), ("G3", 1, 0.76), ("r", 1)], 16)
    + rest(28)
)
add_track("reflect_stairwell", "reflect-stairwell", "-8dB", 0.36, stw_ev)

# 8. Filterbank Moog 914 Brass (S2 lead + S5 solo #1)
m914_ev = (
    rest(56)
    + M1A_4 + M1A_VAR + rest(8) + M1A_4 + M1A_VAR + rest(20)  # 60b -> 116b
    + rest(116)
    + rest(8) + M1A_4 + rest(76)
)
add_track("fb_moog914", "filterbank-moog914", "-10dB", -0.22, m914_ev)

# 9. Filterbank Buchla 296 Odd/Even Pulse (S2 funky counter + S5 solo #2)
b296_ev = (
    rest(56)
    + rep([("D3", 1, 0.74), ("r", 0.5), ("F3", 0.5, 0.72), ("A3", 1, 0.76), ("G3", 1, 0.70)], 15)  # 60b -> 116b
    + rest(116)
    + rest(16) + M1A_VAR + rest(68)
)
add_track("fb_buchla296", "filterbank-buchla296", "-10dB", 0.24, b296_ev)

# 10. Filterbank Bark Bass (S2 + S3 + S5 foundation)
bark_ev = (
    rest(56)
    + rep([("D2", 2, 0.78), ("A1", 1, 0.72), ("C2", 1, 0.74), ("D2", 2, 0.78), ("G1", 2, 0.74)], 7)
    + [("D2", 2, 0.76), ("A1", 2, 0.72)]  # 60b -> 116b
    + rep([("D2", 3, 0.72), ("C2", 3, 0.70), ("Bb1", 3, 0.72), ("A1", 3, 0.70)], 5)  # 60b -> 176b
    + rest(56)
    + rep([("D2", 2, 0.78), ("A1", 2, 0.74), ("G1", 2, 0.76), ("A1", 2, 0.74)], 8)
    + [("D2", 8, 0.68), ("C2", 8, 0.64), ("D2", 12, 0.56)]
)
add_track("fb_bark_bass", "filterbank-bark", "-9dB", 0.0, bark_ev)

# 11. Filterbank Vowel Pad (S1 cathedral bed + S4 halo + S5 coda)
vow_ev = (
    [("D3", 16, 0.68), ("C3", 16, 0.66), ("Bb2", 16, 0.68), ("A2", 8, 0.64)]  # 56b
    + rest(120)
    + [("D3", 16, 0.66), ("A2", 16, 0.68), ("G2", 16, 0.66), ("D3", 8, 0.64)]  # 56b -> 232b
    + rest(64)
    + [("D3", 12, 0.64), ("A2", 8, 0.60), ("D3", 8, 0.54)]
)
add_track("fb_vowel_pad", "filterbank-vowel", "-11dB", -0.18, vow_ev)

# 12. Filterbank Prism Pluck (S3 sparkling 3/4 + S5 solo #3)
pri_ev = (
    rest(116)
    + rep(M1A_34, 4)
    + rest(24) + M1A_34 + M1A_34  # 60b -> 176b
    + rest(56)
    + rest(24) + M1A_4 + rest(60)
)
add_track("fb_prism", "filterbank-prism", "-8dB", 0.30, pri_ev)

# 13. Inline z80 Prepared Piano (bolt Cage percussion piano in S3 3/4 + S5)
prep_patch = {
    "synth": {
        "layers": [{
            "type": "prepared",
            "prepared": {"kind": "bolt", "prep": 0.78, "rattle": 0.62, "damp": 0.12, "mech": 0.55, "body": 0.78, "decay": 2.2},
        }],
        "amp": "2ms 0 1 320ms",
    },
    "fx": [{"type": "reflect", "kind": "abbey", "size": 0.66, "damp": 0.30, "distance": 0.52, "width": 0.80, "mix": 0.45}],
}
prep_ev = (
    rest(116)
    + rep([("D3", 1, 0.76), ("A3", 1, 0.72), ("F4", 1, 0.74), ("C4", 1, 0.70), ("G3", 1, 0.72), ("A3", 1, 0.74)], 10)  # 60b -> 176b
    + rest(56)
    + rest(32) + M1A_VAR + rest(52)
)
add_track("z80_prepared_bolt", prep_patch, "-8dB", -0.26, prep_ev)

# 14. Inline z80 Pulsar Formant Synth (live duty sweep vocal lead in S4 + S5 solo #4)
pul_patch = {
    "synth": {
        "lfo": {"du": {"rate": 0.28, "wave": "sine"}},
        "layers": [{
            "type": "pulsar",
            "pulsar": {
                "kind": "vocal",
                "duty": {"value": 0.45, "mod": [{"src": "lfo.du", "amount": 0.36}]},
                "mask": 0.25,
                "morph": 0.42,
                "window": 0.60,
                "jitter": 0.15,
                "drive": 0.28,
            },
        }],
        "amp": "18ms 0 1 260ms",
    },
    "fx": [{"type": "reflect", "kind": "tiled", "size": 0.64, "damp": 0.24, "distance": 0.50, "width": 0.82, "mix": 0.46}],
}
pul_ev = (
    rest(176)
    + M1A_4 + M1A_VAR + rest(8) + M1A_4 + M1A_VAR + rest(16)  # 56b -> 232b
    + rest(40) + M1A_4 + rest(44)
)
add_track("z80_pulsar_vocal", pul_patch, "-8dB", 0.20, pul_ev)

# 15. Inline z80 Swarm JP-8000 (lush animated supersaw cloud in S4 + S5 climax)
sw_patch = {
    "synth": {
        "lfo": {"dt": {"rate": 0.22, "wave": "sine"}},
        "layers": [{
            "type": "swarm",
            "swarm": {
                "kind": "jp8000",
                "detune": {"value": 0.55, "mod": [{"src": "lfo.dt", "amount": 0.25}]},
                "cutoff": 0.68,
                "mix": 0.80,
                "res": 0.30,
                "sub": 0.28,
                "drive": 0.25,
                "drift": 0.42,
            },
        }],
        "amp": "45ms 0 1 420ms",
    },
}
sw_ev = (
    rest(176)
    + [("D3", 8, 0.72), ("C3", 8, 0.70), ("Bb2", 8, 0.72), ("A2", 8, 0.70),
       ("D3", 8, 0.74), ("G2", 8, 0.72), ("A2", 8, 0.70)]  # 56b -> 232b
    + rest(48) + [("D3", 16, 0.74)] + rest(28)
)
add_track("z80_swarm_supersaw", sw_patch, "-12dB", 0.0, sw_ev)

song = {
    "about": (
        "Demo Tape track 2 v9 'Filters, Weather & Rooms' on live z80 pin: showcases all five "
        "kinetic physical environmental instruments (windchime, rainstick, thunder, ocean, clockwork), "
        "all five 12-band filterbank topologies (moog914, buchla296, bark, vowel, prism), 3D shoebox "
        "reflect early reflections (abbey, stairwell, tiled, catacomb), plus z80 prepared piano (bolt), "
        "pulsar synthesis (vocal), and swarm (supersaw)."
    ),
    "tempo": [
        {"at": 0, "bpm": 74, "meter": "4/4"},
        {"at": 56, "bpm": 116, "meter": "4/4"},
        {"at": 116, "bpm": 126, "meter": "3/4"},
        {"at": 176, "bpm": 90, "meter": "4/4"},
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
