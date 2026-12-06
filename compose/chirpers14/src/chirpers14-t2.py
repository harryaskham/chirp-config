#!/usr/bin/env python3
"""Generate chirpers14-t2 v7 'Flutes, Reeds & Zero Cutoff' on live z78 pin a875cddc."""
import json
from pathlib import Path

OUT = Path.home() / ".config/chirp/songs/chirpers14-t2.yaml"


def pad(toks, target):
    """Build score string summing to exact beat count (toks are (note, dur, vel) or ('~', dur, None))."""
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


# Shared Demo Tape D-Dorian Atlas motif (M1a): D4 F4 G4 A4 C5 A4 G4 F4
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

# Total song = 324 beats:
# S1: 0..56 (56b @ 74 bpm 4/4)  Alto Flute, Concert Flute, Zero-Cutoff CS-80 & Cristal
# S2: 56..116 (60b @ 112 bpm 4/4) Blues Harp, Melodica, Fretless & Samba Pocket
# S3: 116..176 (60b @ 126 bpm 3/4) Baroque Recorder, Piccolo, Chromatic Harp & Mandolin Scherzo
# S4: 176..232 (56b @ 92 bpm 4/4) Festival Suona, Tremolo Harp, Bass Harmonica & CS-80
# S5: 232..324 (92b @ 114 -> 74 bpm 4/4) Summit Trade-offs & 24-beat Alto Flute / Zero-Cutoff CS-80 Coda

tracks = []


def add_track(name, patch, gain, pan, events):
    tracks.append({
        "name": name,
        "patch": patch,
        "gain": gain,
        "pan": pan,
        "score": pad(events, 324.0),
    })


def harm_patch(kind, breath_val=0.72, bend_val=0.0, cup_val=0.55, cup_lfo=0.35, bend_lfo=0.0, vibrato=0.38, bullet=0.18):
    lfo = {"cp": {"rate": 0.32, "wave": "sine"}}
    cup = {"value": cup_val, "mod": [{"src": "lfo.cp", "amount": cup_lfo}]} if cup_lfo > 0 else cup_val
    if bend_lfo > 0:
        lfo["bd"] = {"rate": 0.23, "wave": "tri"}
        bend = {"value": bend_val, "mod": [{"src": "lfo.bd", "amount": bend_lfo}]}
    else:
        bend = bend_val
    return {
        "synth": {
            "lfo": lfo,
            "layers": [{
                "type": "harmonica",
                "harmonica": {
                    "kind": kind,
                    "breath": breath_val,
                    "bend": bend,
                    "cup": cup,
                    "vibrato": vibrato,
                    "bullet": bullet,
                },
            }],
            "amp": "22ms 0 1 180ms",
        },
        "fx": [{"type": "aura", "kind": "iron", "amount": 0.35, "freq": 1800, "mix": 0.50}],
    }


# 1. Alto Flute (S1 lead + S4 warm counter + S5 coda)
alto_ev = (
    [("D3", 4, 0.70), ("F3", 2, 0.72), ("G3", 2, 0.76)]
    + [("A3", 4, 0.78), ("G3", 2, 0.72), ("F3", 2, 0.70)]
    + [("D3", 3, 0.74), ("E3", 1, 0.68), ("F3", 2, 0.74), ("A3", 2, 0.78)]
    + [("C4", 3, 0.80), ("A3", 1, 0.74), ("G3", 2, 0.72), ("F3", 2, 0.68)]
    + [("D3", 4, 0.72), ("A3", 4, 0.76), ("G3", 4, 0.72), ("F3", 4, 0.68), ("D3", 8, 0.66)]  # 56b
    + rest(120)  # S2 + S3
    + rep([("D3", 4, 0.68), ("A3", 4, 0.72), ("G3", 4, 0.68), ("F3", 2, 0.66), ("D3", 2, 0.64)], 3)
    + [("D3", 4, 0.66), ("A3", 4, 0.68)]  # 56b -> 232b
    + rest(68)
    + [("D3", 4, 0.72), ("F3", 2, 0.74), ("G3", 2, 0.76), ("A3", 4, 0.78), ("G3", 2, 0.70), ("F3", 2, 0.66), ("D3", 8, 0.60)]
)
add_track("flute_alto", "flute-alto", "-8dB", -0.25, alto_ev)

# 2. Concert Flute (S1 answer + S2 flutter call + S5 solo #1 & coda)
conc_ev = (
    rest(16) + M1A_4 + M1A_VAR + rest(8) + M1A_4 + rest(8)  # 56b
    + rest(16) + M1A_4 + rest(12) + M1A_VAR + rest(16)  # 60b -> 116b
    + rest(60)  # S3
    + rest(56)  # S4 -> 232b
    + M1A_4 + rest(40) + M1A_VAR + rest(12)
    + [("A4", 4, 0.72), ("G4", 2, 0.68), ("F4", 2, 0.64), ("D4", 4, 0.60), ("~", 12)]
)
add_track("flute_concert", "flute-concert", "-7dB", 0.28, conc_ev)

# 3. Piccolo (S3 3/4 sparkle + S5 solo #4)
pic_ev = (
    rest(116)
    + rest(12)
    + rep([("D5", 1, 0.70), ("F5", 0.5, 0.68), ("G5", 0.5, 0.72), ("A5", 1, 0.74),
           ("C6", 1, 0.76), ("A5", 0.5, 0.70), ("G5", 0.5, 0.68), ("F5", 1, 0.66)], 4)
    + rest(24)  # 60b -> 176b
    + rest(56)  # S4 -> 232b
    + rest(32)
    + [("D5", 0.5, 0.72), ("F5", 0.5, 0.74), ("G5", 0.5, 0.76), ("A5", 0.5, 0.78),
       ("C6", 1, 0.80), ("A5", 1, 0.74), ("G5", 1, 0.72), ("F5", 1, 0.70), ("D5", 2, 0.68)]
    + rest(52)
)
add_track("flute_piccolo", "flute-piccolo", "-12dB", 0.42, pic_ev)

# 4. Baroque Recorder (S3 3/4 melody + S5 solo #3)
rec_ev = (
    rest(116)
    + rep(M1A_34, 4)
    + rep([("A4", 1, 0.76), ("G4", 0.5, 0.72), ("F4", 0.5, 0.70), ("E4", 1, 0.68),
           ("F4", 1, 0.72), ("G4", 1, 0.74), ("D4", 1, 0.70)], 4)
    + M1A_34 + M1A_34  # 60b -> 176b
    + rest(56)  # S4 -> 232b
    + rest(24) + M1A_4 + rest(60)
)
add_track("flute_recorder", "flute-recorder", "-8dB", -0.35, rec_ev)

# 5. Chinese Suona (S4 bold festival lead + S5 solo #5)
suo_ev = (
    rest(176)
    + [("D4", 1.5, 0.82), ("F4", 0.5, 0.78), ("G4", 1, 0.84), ("A4", 1, 0.86),
       ("C5", 2, 0.88), ("A4", 1, 0.82), ("G4", 1, 0.78)]
    + [("F4", 1, 0.76), ("G4", 1, 0.80), ("A4", 2, 0.84), ("D5", 2, 0.88), ("C5", 1, 0.80), ("A4", 1, 0.78)]
    + rest(8)
    + [("A4", 1, 0.84), ("C5", 1, 0.86), ("D5", 1.5, 0.88), ("C5", 0.5, 0.82),
       ("A4", 1, 0.80), ("G4", 1, 0.78), ("F4", 1, 0.76), ("D4", 1, 0.74)]
    + rest(8) + M1A_4 + rest(8)  # 56b -> 232b
    + rest(40) + M1A_VAR + rest(44)
)
add_track("flute_suona", "flute-suona", "-11dB", 0.12, suo_ev)

# 6. Yamaha CS-80 Zero-Cutoff Pad (S1 + S4 + S5 summit & coda — sweeps cutoff cleanly to 0.0!)
cs80_ev = (
    [("D3", 8, 0.74), ("C3", 8, 0.72), ("Bb2", 8, 0.74), ("A2", 8, 0.72),
     ("D3", 8, 0.74), ("G2", 8, 0.72), ("D3", 8, 0.68)]  # 56b
    + rest(120)
    + [("D3", 8, 0.72), ("G2", 8, 0.74), ("C3", 8, 0.72), ("A2", 8, 0.74),
       ("Bb2", 8, 0.72), ("A2", 8, 0.70), ("D3", 8, 0.72)]  # 56b -> 232b
    + [("D3", 8, 0.76), ("C3", 8, 0.74), ("Bb2", 8, 0.76), ("A2", 8, 0.74),
       ("D3", 8, 0.78), ("G2", 8, 0.76), ("A2", 8, 0.76), ("D3", 12, 0.74),
       ("C3", 8, 0.68), ("Bb2", 8, 0.64), ("D3", 8, 0.58)]  # 92b -> 324b
)
add_track("analog_cs80_zero", "analog-cs80-zero", "-9dB", 0.0, cs80_ev)

# 7. Blues Harmonica (inline z78 harmonica: blues with live cup wah & draw bend — S2 lead + S5 solo #2)
blues_ev = (
    rest(56)
    + [("D4", 1.5, 0.80), ("F4", 0.5, 0.76), ("G4", 1, 0.82), ("A4", 1, 0.84),
       ("C5", 1.5, 0.86), ("A4", 0.5, 0.78), ("G4", 1, 0.76), ("F4", 1, 0.74)]
    + [("D4", 2, 0.78), ("~", 2), ("A4", 1, 0.82), ("G4", 1, 0.78), ("F4", 1, 0.74), ("D4", 1, 0.76)]
    + rest(8)
    + M1A_4 + M1A_VAR
    + [("G4", 1.5, 0.82), ("F4", 0.5, 0.76), ("D4", 2, 0.80), ("C4", 1, 0.74), ("D4", 3, 0.76)]
    + rest(12)  # 60b -> 116b
    + rest(116)  # S3 + S4 -> 232b
    + rest(8) + M1A_4 + rest(40) + [("D4", 2, 0.80), ("F4", 1, 0.78), ("G4", 1, 0.82), ("A4", 4, 0.84)] + rest(28)
)
add_track("harm_blues", harm_patch("blues", 0.78, -0.5, 0.52, 0.44, 0.95, 0.42, 0.48), "-8dB", -0.18, blues_ev)

# 8. Dub Melodica (inline z78 harmonica: melodica — S2 chord stabs + S5 groove)
mel_ev = (
    rest(56)
    + rep([("~", 1), ("D4", 0.5, 0.72), ("~", 1.5), ("F4", 0.5, 0.70), ("~", 0.5),
           ("~", 1), ("A4", 0.5, 0.74), ("~", 1.5), ("G4", 0.5, 0.70), ("~", 0.5)], 7)
    + [("~", 1), ("D4", 0.5, 0.70), ("~", 2.5)]  # 60b -> 116b
    + rest(116)
    + rep([("~", 1), ("D4", 0.5, 0.72), ("~", 1.5), ("F4", 0.5, 0.70), ("~", 0.5)], 14)
    + rest(36)
)
add_track("harm_melodica", harm_patch("melodica", 0.70, 0.0, 0.62, 0.25, 0.0, 0.22, 0.12), "-11dB", 0.36, mel_ev)

# 9. Chromatic Harmonica (inline z78 harmonica: chromatic — S3 silky jazz counterpoint)
chro_ev = (
    rest(116)
    + rest(24)
    + rep([("A4", 2, 0.76), ("C5", 1, 0.78), ("G4", 2, 0.74), ("F4", 1, 0.72)], 4)
    + [("E4", 2, 0.72), ("G4", 1, 0.74), ("F4", 2, 0.72), ("D4", 1, 0.70)]
    + rest(6)  # 60b -> 176b
    + rest(148)
)
add_track("harm_chromatic", harm_patch("chromatic", 0.74, 0.0, 0.70, 0.20, 0.0, 0.45, 0.08), "-9dB", -0.32, chro_ev)

# 10. Folk Tremolo Harmonica (inline z78 harmonica: tremolo — S4 answer to Suona)
trem_ev = (
    rest(176)
    + rest(16)
    + [("F4", 2, 0.74), ("G4", 2, 0.76), ("A4", 2, 0.78), ("G4", 2, 0.74)]
    + rest(8)
    + [("C5", 2, 0.78), ("A4", 2, 0.74), ("G4", 2, 0.72), ("F4", 2, 0.70)]
    + rest(8)
    + [("A4", 2, 0.76), ("G4", 2, 0.74), ("F4", 2, 0.72), ("D4", 2, 0.70)]  # 56b -> 232b
    + rest(92)
)
add_track("harm_tremolo", harm_patch("tremolo", 0.72, 0.0, 0.66, 0.22, 0.0, 0.34, 0.10), "-10dB", -0.38, trem_ev)

# 11. Bass Harmonica (inline z78 harmonica: bass — S4 deep brass harmonica pedal)
bh_ev = (
    rest(176)
    + rep([("D2", 2, 0.78), ("A1", 2, 0.74), ("G1", 2, 0.76), ("A1", 2, 0.74)], 7)  # 56b -> 232b
    + rest(92)
)
add_track("harm_bass", harm_patch("bass", 0.80, 0.0, 0.40, 0.15, 0.0, 0.18, 0.14), "-7dB", 0.0, bh_ev)

# 12. Upright Jazz Double Bass (S1 + S3 + S5)
uj_ev = (
    rep([("D2", 2, 0.72), ("A1", 2, 0.68), ("C2", 2, 0.70), ("G1", 2, 0.68)], 7)  # 56b
    + rest(60)  # S2 (fretless takes S2)
    + rep([("D2", 1, 0.76), ("A1", 1, 0.70), ("F2", 1, 0.72), ("C2", 1, 0.74), ("G1", 1, 0.70), ("A1", 1, 0.72)], 10)  # 60b -> 176b
    + rest(56)  # S4 (bass harmonica takes S4)
    + rep([("D2", 1, 0.78), ("F2", 1, 0.72), ("G2", 1, 0.74), ("A2", 1, 0.76),
           ("C2", 1, 0.74), ("A1", 1, 0.72), ("G1", 1, 0.72), ("A1", 1, 0.74)], 8)
    + [("D2", 4, 0.70), ("A1", 4, 0.66), ("Bb1", 4, 0.66), ("A1", 4, 0.64), ("D2", 12, 0.60)]  # 92b -> 324b
)
add_track("upright_jazz", "upright-jazz", "-6dB", -0.05, uj_ev)

# 13. Fretless Bass (S2 singing groove)
fr_ev = (
    rest(56)
    + rep([("D2", 1.5, 0.76), ("A2", 0.5, 0.72), ("G2", 1, 0.74), ("F2", 1, 0.72),
           ("C2", 1.5, 0.74), ("G2", 0.5, 0.70), ("F2", 1, 0.72), ("A1", 1, 0.70)], 7)
    + [("D2", 2, 0.74), ("A1", 2, 0.70)]  # 60b -> 116b
    + rest(208)
)
add_track("upright_fretless", "upright-fretless", "-8dB", 0.08, fr_ev)

# 14. Baschet Cristal (S1 halo + S5 coda)
cr_ev = (
    [("A4", 8, 0.56), ("G4", 8, 0.54), ("F4", 8, 0.54), ("E4", 8, 0.52),
     ("A4", 8, 0.56), ("C5", 8, 0.54), ("D5", 8, 0.50)]  # 56b
    + rest(244)
    + [("A4", 8, 0.52), ("G4", 8, 0.48), ("D5", 8, 0.44)]  # 24b -> 324b
)
add_track("litho_cristal", "litho-cristal", "-13dB", -0.45, cr_ev)

# 15. Mandolin F-5 (S3 3/4 comp + S5)
mf_ev = (
    rest(116)
    + rep([("D4", 1, 0.72), ("A4", 0.5, 0.68), ("F4", 0.5, 0.68), ("A4", 1, 0.70),
           ("C4", 1, 0.70), ("G4", 0.5, 0.66), ("E4", 0.5, 0.66), ("G4", 1, 0.68)], 10)  # 60b -> 176b
    + rest(56)
    + rep([("D4", 0.5, 0.70), ("A4", 0.5, 0.66), ("F4", 0.5, 0.68), ("A4", 0.5, 0.66)], 32)
    + rest(28)
)
add_track("mandolin_f5", "mandolin-f5", "-10dB", 0.34, mf_ev)

# 16. Cuban Tres (S2 montuno + S4 rhythm)
tr_ev = (
    rest(56)
    + rep([("D4", 0.5, 0.74), ("F4", 0.5, 0.70), ("A4", 1, 0.76), ("F4", 0.5, 0.70), ("G4", 0.5, 0.72), ("A4", 1, 0.74)], 15)  # 60b -> 116b
    + rest(60)
    + rep([("D4", 1, 0.72), ("A4", 0.5, 0.68), ("F4", 0.5, 0.70), ("G4", 1, 0.72), ("F4", 1, 0.68)], 14)  # 56b -> 232b
    + rest(92)
)
add_track("mandolin_tres", "mandolin-tres", "-10dB", -0.28, tr_ev)

# 17. Samba Cabasa (S2 + S4 + S5 groove)
cab_ev = (
    rest(56)
    + rep([("A4", 0.5, 0.64), ("A4", 0.5, 0.50), ("A4", 0.5, 0.72), ("A4", 0.5, 0.52)], 30)  # 60b -> 116b
    + rest(60)
    + rep([("A4", 0.5, 0.62), ("A4", 0.5, 0.48), ("A4", 0.5, 0.68), ("A4", 0.5, 0.50)], 28)  # 56b -> 232b
    + rep([("A4", 0.5, 0.66), ("A4", 0.5, 0.52), ("A4", 0.5, 0.74), ("A4", 0.5, 0.54)], 32)
    + rest(28)
)
add_track("aux_cabasa", "auxperc-cabasa", "-11dB", 0.38, cab_ev)

# 18. Tambourine (S3 3/4 + S5 backbeat)
tam_ev = (
    rest(116)
    + rep([("D5", 1, 0.68), ("~", 0.5), ("D5", 0.5, 0.54), ("D5", 1, 0.62)], 20)  # 60b -> 176b
    + rest(56)
    + rep([("~", 1), ("D5", 1, 0.74), ("~", 1), ("D5", 1, 0.78)], 16)
    + rest(28)
)
add_track("aux_tambourine", "auxperc-tambourine", "-10dB", -0.40, tam_ev)

# 19. Cuica (S2 playful whoops + S5 accents)
cui_ev = (
    rest(56)
    + rep([("~", 1.5), ("A3", 0.5, 0.66), ("D4", 1, 0.70), ("~", 1), ("~", 1.5), ("G3", 0.5, 0.64), ("C4", 1, 0.68), ("~", 1)], 7)
    + rest(4)  # 60b -> 116b
    + rest(116)
    + rep([("~", 2), ("A3", 0.5, 0.66), ("D4", 1.5, 0.70)], 16)
    + rest(28)
)
add_track("aux_cuica", "auxperc-cuica", "-12dB", 0.22, cui_ev)

song = {
    "about": (
        "Demo Tape track 2 v7 'Flutes, Reeds & Zero Cutoff' on live z78 pin a875cddc: "
        "showcases all five flute kinds (concert, piccolo, alto, recorder, suona), all five harmonica "
        "kinds (blues, chromatic, melodica, tremolo, bass), and the fixed analog CS-80 sweeping cutoff "
        "cleanly down to 0.0, over returning z77 upright, auxperc, mandolin, cristal, and aura FX."
    ),
    "tempo": [
        {"at": 0, "bpm": 74, "meter": "4/4"},
        {"at": 56, "bpm": 112, "meter": "4/4"},
        {"at": 116, "bpm": 126, "meter": "3/4"},
        {"at": 176, "bpm": 92, "meter": "4/4"},
        {"at": 232, "bpm": 114, "meter": "4/4"},
        {"at": 296, "bpm": 74, "meter": "4/4"},
    ],
    "tail": "2.4s",
    "master": {
        "fx": [
            {"type": "aura", "kind": "pultec", "amount": 0.35, "freq": 80, "mix": 0.45},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 324 beats)")
