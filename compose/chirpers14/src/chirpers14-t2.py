#!/usr/bin/env python3
"""Generate chirpers14-t2 v8 'Drums, Consort & Curios' on live z79 pin."""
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

# Total song = 324 beats across 5 contrasting movements:
# S1: 0..56 (56b @ 74 bpm 4/4)  Renaissance Consort (Viol, Cornett, Serpent) + Gran Cassa Roll
# S2: 56..116 (60b @ 114 bpm 4/4) Taiko Festival & Afro-Cuban Battery (O-Daiko, Timbale, Bendir, Tom) + Crumhorn & Regal
# S3: 116..176 (60b @ 126 bpm 3/4) Curio Toybox Waltz (Toypiano, Omnichord Strum, Stylophone, Flexatone, Kazoo)
# S4: 176..232 (56b @ 90 bpm 4/4) Resonator & Freqshift Showcase (Erhu inline + Toypiano->Resonator + Bendir->Freqshift)
# S5: 232..324 (92b @ 116 -> 74 bpm 4/4) Full z79 Summit Trade-offs & Viol/Serpent/Omnichord Coda

tracks = []


def add_track(name, patch, gain, pan, events):
    tracks.append({
        "name": name,
        "patch": patch,
        "gain": gain,
        "pan": pan,
        "score": pad(events, 324.0),
    })


# 1. Consort Viol da Gamba (S1 lead + S4 warm counter + S5 coda; trimmed -11dB as probe ran hot)
viol_ev = (
    [("D3", 4, 0.70), ("F3", 2, 0.72), ("G3", 2, 0.76)]
    + [("A3", 4, 0.78), ("G3", 2, 0.72), ("F3", 2, 0.70)]
    + [("D3", 3, 0.74), ("E3", 1, 0.68), ("F3", 2, 0.74), ("A3", 2, 0.78)]
    + [("C4", 3, 0.80), ("A3", 1, 0.74), ("G3", 2, 0.72), ("F3", 2, 0.68)]
    + [("D3", 4, 0.72), ("A3", 4, 0.76), ("G3", 4, 0.72), ("F3", 4, 0.68), ("D3", 8, 0.64)]  # 56b
    + rest(120)
    + [("D3", 8, 0.66), ("A3", 8, 0.68), ("G3", 8, 0.66), ("F3", 8, 0.64),
       ("D3", 8, 0.66), ("C3", 8, 0.64), ("D3", 8, 0.66)]  # 56b -> 232b
    + rest(68)
    + [("D3", 4, 0.70), ("F3", 2, 0.72), ("G3", 2, 0.74), ("A3", 4, 0.76), ("G3", 2, 0.70), ("F3", 2, 0.66), ("D3", 8, 0.58)]
)
add_track("consort_viol", "consort-viol", "-11dB", -0.26, viol_ev)

# 2. Consort Cornett (S1 answer + S5 solo #1)
cor_ev = (
    rest(16) + M1A_4 + M1A_VAR + rest(8) + M1A_4 + rest(8)  # 56b
    + rest(176)
    + M1A_4 + rest(48) + M1A_VAR + rest(28)
)
add_track("consort_cornett", "consort-cornett", "-10dB", 0.24, cor_ev)

# 3. Consort Serpent Bass (S1 + S5 bass; trimmed -11dB as probe ran -8.0 dB)
ser_ev = (
    rep([("D2", 4, 0.70), ("C2", 4, 0.68), ("Bb1", 4, 0.70), ("A1", 4, 0.68)], 3)
    + [("D2", 8, 0.66)]  # 56b
    + rest(176)
    + rep([("D2", 2, 0.72), ("A1", 2, 0.68), ("G1", 2, 0.70), ("A1", 2, 0.68)], 8)
    + [("D2", 4, 0.66), ("C2", 4, 0.64), ("Bb1", 4, 0.64), ("A1", 4, 0.62), ("D2", 12, 0.56)]
)
add_track("consort_serpent", "consort-serpent", "-11dB", 0.0, ser_ev)

# 4. Consort Crumhorn (S2 festival lead + S5 solo #2)
cru_ev = (
    rest(56)
    + M1A_4 + M1A_VAR + rest(8) + M1A_4 + M1A_VAR + rest(20)  # 60b -> 116b
    + rest(116)
    + rest(8) + M1A_4 + rest(76)
)
add_track("consort_crumhorn", "consort-crumhorn", "-9dB", -0.20, cru_ev)

# 5. Consort Bible Regal (S2 rhythmic organ stabs + S5 comp)
reg_ev = (
    rest(56)
    + rep([("D3", 1, 0.76), ("r", 1), ("A3", 1, 0.74), ("r", 1), ("G3", 1, 0.72), ("r", 1), ("F3", 1, 0.70), ("r", 1)], 7)
    + [("D3", 2, 0.74), ("A3", 2, 0.72)]  # 60b -> 116b
    + rest(116)
    + rep([("D3", 1, 0.74), ("r", 1), ("A3", 1, 0.72), ("r", 1)], 16)
    + rest(28)
)
add_track("consort_regal", "consort-regal", "-8dB", 0.30, reg_ev)

# 6. Japanese O-Daiko (S2 thunderous center/rim groove + S5 summit)
oda_ev = (
    rest(56)
    + rep([("D2", 1.5, 0.86), ("D2", 0.5, 0.66), ("D2", 1, 0.80), ("D2", 1, 0.74)], 15)  # 60b -> 116b
    + rest(116)
    + rep([("D2", 1.5, 0.86), ("D2", 0.5, 0.68), ("D2", 1, 0.82), ("D2", 1, 0.74)], 16)
    + rest(28)
)
add_track("taiko_odaiko", "taiko-odaiko", "-5dB", 0.0, oda_ev)

# 7. Symphonic Gran Cassa Roll (S1 swells + S4 ominous roll + S5 climax)
gc_ev = (
    [("G1", 8, 0.56), ("r", 8), ("G1", 8, 0.62), ("r", 8), ("G1", 8, 0.68), ("r", 16)]  # 56b
    + rest(120)
    + [("G1", 8, 0.62), ("r", 8), ("G1", 8, 0.66), ("r", 8), ("G1", 8, 0.64), ("r", 16)]  # 56b -> 232b
    + rest(48) + [("G1", 16, 0.70)] + rest(28)
)
add_track("taiko_grancassa", "taiko-grancassa", "-9dB", 0.0, gc_ev)

# 8. Studio Maple Tom (S2 fills + S5 trade-off pulse)
tom_ev = (
    rest(56)
    + rep([("r", 3), ("A2", 0.5, 0.74), ("F2", 0.5, 0.76), ("r", 3), ("G2", 0.5, 0.72), ("D2", 0.5, 0.78)], 7)
    + [("A2", 1, 0.76), ("G2", 1, 0.74), ("F2", 1, 0.72), ("D2", 1, 0.80)]  # 60b -> 116b
    + rest(116)
    + rep([("r", 2), ("A2", 0.5, 0.74), ("F2", 0.5, 0.74), ("D2", 1, 0.78)], 16)
    + rest(28)
)
add_track("taiko_tom", "taiko-tom", "-7dB", -0.34, tom_ev)

# 9. Sufi Bendir Frame Drum (S2 + S3 3/4 + S5)
ben_ev = (
    rest(56)
    + rep([("G2", 1, 0.76), ("G2", 0.5, 0.64), ("G2", 0.5, 0.70), ("G2", 1, 0.74), ("G2", 1, 0.66)], 15)  # 60b -> 116b
    + rep([("G2", 1, 0.72), ("G2", 0.5, 0.58), ("G2", 0.5, 0.62), ("G2", 1, 0.68)], 20)  # 60b -> 176b
    + rest(56)
    + rep([("G2", 1, 0.76), ("G2", 0.5, 0.64), ("G2", 0.5, 0.70), ("G2", 1, 0.74), ("G2", 1, 0.68)], 16)
    + rest(28)
)
add_track("taiko_bendir", "taiko-bendir", "-7dB", 0.34, ben_ev)

# 10. Afro-Cuban Timbale (S2 cascara + S5 accents)
tim_ev = (
    rest(56)
    + rep([("G3", 0.5, 0.72), ("A3", 0.5, 0.68), ("r", 0.5), ("G3", 0.5, 0.76), ("A3", 0.5, 0.72), ("r", 0.5), ("G3", 1, 0.78)], 15)  # 60b -> 116b
    + rest(116)
    + rep([("G3", 0.5, 0.74), ("A3", 0.5, 0.70), ("G3", 1, 0.78)], 32)
    + rest(28)
)
add_track("taiko_timbale", "taiko-timbale", "-6dB", 0.42, tim_ev)

# 11. Schoenhut Toy Piano (S3 3/4 musicbox-style waltz + S5 solo #3)
tp_ev = (
    rest(116)
    + rep(M1A_34, 4)
    + rep([("D5", 0.5, 0.74), ("A4", 0.5, 0.70), ("F4", 0.5, 0.70), ("A4", 0.5, 0.72), ("C5", 1, 0.76),
           ("G4", 0.5, 0.70), ("E4", 0.5, 0.68), ("A4", 1, 0.74), ("F4", 1, 0.70)], 4)
    + M1A_34 + M1A_34  # 60b -> 176b
    + rest(56)
    + rest(16) + M1A_4 + rest(68)
)
add_track("curio_toypiano", "curio-toypiano", "-5dB", -0.32, tp_ev)

# 12. Suzuki Omnichord Strumplate (S3 lush 3/4 harp chords + S5 coda shimmer)
om_ev = (
    rest(116)
    + rep([("D3", 6, 0.72), ("C3", 6, 0.70), ("Bb2", 6, 0.72), ("A2", 6, 0.70)], 2)
    + [("D3", 6, 0.72), ("G2", 6, 0.70)]  # 60b -> 176b
    + rest(56)
    + [("D3", 8, 0.72), ("C3", 8, 0.70), ("Bb2", 8, 0.72), ("A2", 8, 0.70),
       ("D3", 8, 0.74), ("G2", 8, 0.72), ("A2", 8, 0.72), ("D3", 12, 0.70),
       ("C3", 8, 0.64), ("Bb2", 8, 0.60), ("D3", 8, 0.54)]
)
add_track("curio_omnichord", "curio-omnichord", "-9dB", 0.28, om_ev)

# 13. Dubreq Stylophone (S3 cheeky pocket-synth counter + S5 solo #4)
st_ev = (
    rest(116)
    + rest(18)
    + rep([("A4", 1, 0.72), ("G4", 1, 0.70), ("F4", 1, 0.72), ("E4", 1, 0.68), ("F4", 1, 0.70), ("D4", 1, 0.72)], 5)
    + rest(12)  # 60b -> 176b
    + rest(56)
    + rest(24) + M1A_VAR + rest(60)
)
add_track("curio_stylophone", "curio-stylophone", "-11dB", 0.38, st_ev)

# 14. Bending Flexatone (S3 spooky accents + S4 atmospheric bend)
flx_ev = (
    rest(116)
    + rest(12)
    + rep([("A4", 3, 0.66), ("r", 9)], 4)  # 60b -> 176b
    + rest(16) + [("D4", 4, 0.64), ("r", 12), ("A4", 4, 0.66), ("r", 20)]  # 56b -> 232b
    + rest(92)
)
add_track("curio_flexatone", "curio-flexatone", "-12dB", -0.44, flx_ev)

# 15. Mouth-Wah Kazoo (S3 playful break + S5 solo #5)
kaz_ev = (
    rest(116)
    + rest(36) + M1A_34 + M1A_34 + rest(12)  # 60b -> 176b
    + rest(56)
    + rest(32) + M1A_4 + rest(52)
)
add_track("curio_kazoo", "curio-kazoo", "-12dB", -0.14, kaz_ev)

# 16. Inline z79 Fiddle: Erhu singing solo in S4 (with live bow & microtonal slide)
erhu_patch = {
    "synth": {
        "lfo": {
            "bw": {"rate": 0.24, "wave": "sine"},
            "sl": {"rate": 0.36, "wave": "sine"},
        },
        "layers": [{
            "type": "fiddle",
            "fiddle": {
                "kind": "erhu",
                "bow": {"value": 0.74, "mod": [{"src": "lfo.bw", "amount": 0.20}]},
                "slide": {"value": 0.0, "mod": [{"src": "lfo.sl", "amount": 0.65}]},
                "symp": 0.45,
                "vibrato": 0.55,
                "rosin": 0.38,
                "body": 0.80,
                "drone": 0.0,
            },
        }],
        "amp": "32ms 0 1 260ms",
    },
    "fx": [{"type": "freqshift", "kind": "dual", "shift": 4.5, "feedback": 0.0, "mix": 0.35}],
}
erhu_ev = (
    rest(176)
    + M1A_4 + M1A_VAR + rest(8) + M1A_4 + M1A_VAR + rest(16)  # 56b -> 232b
    + rest(40) + M1A_4 + rest(44)
)
add_track("z79_erhu_dual", erhu_patch, "-9dB", 0.16, erhu_ev)

# 17. Inline z79 Resonator & Freqshift showcase: Bendir percussion spun into pitched marimba chord cloud in S4
res_patch = {
    "synth": {
        "layers": [{
            "type": "taiko",
            "taiko": {"kind": "bendir", "shell": 0.74, "tension": 0.66, "decay": "0.6s", "spread": 0.65, "rim": 0.40},
        }],
        "amp": "2ms 0 1 220ms",
    },
    "fx": [
        {"type": "resonator", "kind": "marimba", "freq": 146.83, "tune": 0.0, "decay": 0.72, "bright": 0.62, "spread": 0.82, "mix": 0.78},
        {"type": "freqshift", "kind": "echo", "shift": 36.0, "feedback": 0.32, "delay_ms": 220.0, "spread": 0.75, "mix": 0.32},
    ],
}
res_ev = (
    rest(176)
    + rep([("D2", 1, 0.76), ("r", 1), ("A2", 0.5, 0.70), ("r", 1.5), ("G2", 1, 0.72), ("r", 3)], 7)  # 56b -> 232b
    + rest(92)
)
add_track("z79_bendir_resonator", res_patch, "-8dB", -0.22, res_ev)

song = {
    "about": (
        "Demo Tape track 2 v8 'Drums, Consort & Curios' on live z79 pin: showcases all five taiko "
        "concert/world drums (taiko, grancassa, tom, bendir, timbale), all five Renaissance/Baroque "
        "consort instruments (viol, crumhorn, cornett, regal, serpent), all five curio instruments "
        "(toypiano, omnichord, stylophone, flexatone, kazoo), plus z79 fiddle (erhu), resonator "
        "(marimba chord bank), and freqshift (dual & echo)."
    ),
    "tempo": [
        {"at": 0, "bpm": 74, "meter": "4/4"},
        {"at": 56, "bpm": 114, "meter": "4/4"},
        {"at": 116, "bpm": 126, "meter": "3/4"},
        {"at": 176, "bpm": 90, "meter": "4/4"},
        {"at": 232, "bpm": 116, "meter": "4/4"},
        {"at": 296, "bpm": 74, "meter": "4/4"},
    ],
    "tail": "2.4s",
    "master": {
        "fx": [
            {"type": "aura", "kind": "pultec", "amount": 0.32, "freq": 80, "mix": 0.40},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 324 beats)")
