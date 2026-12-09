#!/usr/bin/env python3
"""chirpers14-t6 v6 generator — B Phrygian Altiplano Industrial — Andean Winds, Distortion Pedals, Drone Synths & Modern FM (z111 pin 6a40a223).

Keeps chirpers14-t6's B Phrygian Dominant (B-C-D#-E-F#-G-A) 6-movement 296-beat (7/4 + 4/4 + 5/8 + 12/8)
A-B-C-D-B'-A' rondo while showcasing all 4 newly live z111 engines (all 20 modes):
- 10 new libguard-clean additive library patches:
  - distbox-* (x5: ds1, guvnor, mt2, shredmaster, bd2)
  - andean-* (x5: siku, tarka, moxeno, pinkillo, rondador)
- 5 inline dronesynth modes (lyra8, strega, solar42, elmyra, hydrasynth)
- 5 inline modernfm modes (digitone, opsix, monomachine, op1, medusa)
plus a warm P-Bass / TR-909 pocket and smooth hushed D midnight sanctuary halo.
"""
import json, pathlib, sys


def rest(beats):
    out = []
    rem = float(beats)
    while rem >= 4.0 - 1e-9:
        out.append("r/4b")
        rem -= 4.0
    if rem > 1e-6:
        out.append(f"r/{rem:g}b")
    return " ".join(out) + (" " if out else "")


# Section beats (296 total):
# A  :   0.. 56 (56b @ 68 bpm, 7/4)
# B  :  56..120 (64b @ 98 bpm, 4/4)
# C  : 120..170 (50b @116 bpm, 5/8)
# D  : 170..202 (32b @ 62 bpm, 12/8 — hushed zero-tremulant Altiplano midnight valley)
# B' : 202..266 (64b @ 98 bpm, 4/4 — exact repeat of B)
# A' : 266..296 (30b @ 68 bpm, 7/4 — faithful reprise of A)

A_CHORD_56 = (
    "B2,F#3,D#4/7b@0.72 C3,G3,E4/7b@0.70 B2,F#3,D#4/7b@0.72 A2,E3,C4/7b@0.68 "
    "B2,F#3,D#4/7b@0.74 G2,D3,B3/7b@0.70 F#2,C#3,A#3/7b@0.72 B2,F#3,D#4/7b@0.74 "
)
A_CHORD_30 = "B2,F#3,D#4/7b@0.74 C3,G3,E4/7b@0.72 B2,F#3,D#4/8b@0.74 F#2,D#3,B3/8b@0.70 "

A_MEL_56 = (
    "B4/2b@0.82 C5/1b@0.78 D#5/2b@0.84 E5/2b@0.80 "
    "D#5/2b@0.80 C5/1b@0.76 B4/2b@0.82 A4/2b@0.76 "
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 E5/1b@0.80 D#5/2b@0.82 B4/2b@0.80 "
    "B4/2b@0.84 C5/1b@0.80 D#5/2b@0.86 F#5/2b@0.84 "
    "E5/2b@0.80 D#5/1b@0.78 C5/2b@0.80 B4/2b@0.78 "
    "A4/2b@0.78 G4/1b@0.76 F#4/2b@0.80 A4/2b@0.78 "
    "B4/3b@0.84 D#5/2b@0.82 B4/2b@0.80 "
)
A_MEL_30 = (
    "B4/2b@0.82 C5/1b@0.78 D#5/2b@0.84 E5/2b@0.80 "
    "D#5/2b@0.80 C5/1b@0.76 B4/2b@0.82 A4/2b@0.76 "
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 B4/3b@0.82 B4/4b@0.78 "
)

A_PED_56 = "B1/7b@0.84 C2/7b@0.82 B1/7b@0.84 A1/7b@0.80 B1/7b@0.86 G1/7b@0.82 F#1/7b@0.84 B1/7b@0.86 "
A_PED_30 = "B1/7b@0.86 C2/7b@0.84 B1/8b@0.86 B1/8b@0.82 "

A_ROND_56 = (
    "B3/7b@0.70 r/7b D#4/7b@0.68 r/7b "
    "F#4/7b@0.70 r/7b B3/7b@0.72 r/7b "
)
A_ROND_30 = "B3/7b@0.70 r/7b D#4/8b@0.70 B3/8b@0.66 "

# Section B (64 beats, exact repeat in B')
B_LEAD_64 = (
    "B4/1b@0.84 C5/0.5b@0.78 D#5/1.5b@0.86 E5/1b@0.82 "
    "D#5/1b@0.82 C5/0.5b@0.76 B4/1.5b@0.84 A4/1b@0.78 " * 8
)
B_CHORD_64 = (
    "B3,D#4,F#4/4b@0.82 C4,E4,G4/4b@0.80 D#4,F#4,B4/4b@0.84 A3,C4,E4/4b@0.78 " * 4
)
B_RIFF_64 = (
    "B2,F#3/1.5b@0.86 B2,F#3/0.5b@0.78 C3,G3/1b@0.84 D#3,A#3/1b@0.82 "
    "E3,B3/1.5b@0.84 D#3,A#3/0.5b@0.78 C3,G3/1b@0.82 B2,F#3/1b@0.84 " * 8
)
B_STAB_64 = (
    "r/1b D#4,F#4,B4/0.5b@0.80 r/0.5b E4,G4,C5/0.5b@0.78 r/1.5b "
    "r/1b C4,E4,A4/0.5b@0.78 r/0.5b B3,D#4,F#4/0.5b@0.82 r/1.5b " * 8
)
B_SYNC_64 = (
    "B3/0.5b@0.78 r/0.5b F#4/0.5b@0.80 G4/0.5b@0.78 B3/0.5b@0.80 D#4/0.5b@0.82 E4/0.5b@0.78 F#4/0.5b@0.80 " * 16
)
B_BASS_64 = (
    "B1/1b@0.88 B1/0.5b@0.80 F#2/0.5b@0.84 C2/1b@0.86 G2/1b@0.84 "
    "B1/1b@0.88 A1/0.5b@0.82 G1/0.5b@0.82 F#1/1b@0.86 A1/1b@0.84 " * 8
)
B_909_64 = (
    "C2,F#2/0.5b@0.86 F#2/0.5b@0.72 D2,F#2/0.5b@0.84 F#2/0.5b@0.74 "
    "C2,F#2/0.5b@0.86 C2,F#2/0.5b@0.78 D2,A#2/0.5b@0.86 F#2/0.5b@0.74 " * 16
)

# Section C (50 beats @ 116 bpm, 5/8 agile Altiplano-FM scherzo)
C_TARKA_50 = (
    "B3/1b@0.80 C4/0.5b@0.74 D#4/1b@0.82 E4/1b@0.78 F#4/1.5b@0.82 "
    "G4/1b@0.80 F#4/0.5b@0.74 E4/1b@0.78 D#4/1b@0.80 B3/1.5b@0.80 " * 5
)
C_CHORD_50 = (
    "B3,D#4,F#4/2.5b@0.72 C4,E4,G4/2.5b@0.70 A3,C4,E4/2.5b@0.70 B3,D#4,F#4/2.5b@0.72 " * 5
)
C_BD2_50 = (
    "B3/0.5b@0.80 D#4/0.5b@0.76 F#4/0.5b@0.82 E4/0.5b@0.76 D#4/0.5b@0.78 "
    "C4/0.5b@0.76 B3/0.5b@0.78 A3/0.5b@0.74 G3/0.5b@0.76 F#3/0.5b@0.78 " * 10
)
C_PINK_50 = (
    "B4/1.5b@0.76 D#5/1b@0.78 F#5/1.5b@0.80 E5/1b@0.76 " * 10
)
C_BASS_50 = (
    "B1/1b@0.86 F#2/0.5b@0.78 B2/1b@0.82 C2/1b@0.82 G2/1.5b@0.80 "
    "A1/1b@0.82 E2/0.5b@0.78 G1/1b@0.80 F#1/1b@0.82 A1/1.5b@0.80 " * 5
)
C_OP1_50 = (
    "B4/0.5b@0.74 D#5/0.5b@0.72 F#5/0.5b@0.76 r/1b "
    "E5/0.5b@0.74 D#5/0.5b@0.72 C5/0.5b@0.72 r/1b " * 10
)

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "B Phrygian Altiplano Industrial — Andean Winds, Distortion Pedals, Drone Synths & Modern FM",
        "track": 6,
        "year": 2026,
        "genre": "Altiplano Industrial Phrygian Noir",
    },
    "tempo": [
        {"at": "0b", "bpm": 68, "meter": "7/4"},
        {"at": "56b", "bpm": 98, "meter": "4/4"},
        {"at": "120b", "bpm": 116, "meter": "5/8"},
        {"at": "170b", "bpm": 62, "meter": "12/8"},
        {"at": "202b", "bpm": 98, "meter": "4/4"},
        {"at": "266b", "bpm": 68, "meter": "7/4"},
    ],
    "tail": "2.8s",
    "master": {
        "fx": [
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. Distbox ShredMaster — Marshall creamy shoegaze wall in A & A'
        {
            "name": "distbox_shredmaster_wall",
            "patch": "distbox-shredmaster",
            "gain": "-11.5dB",
            "score": A_CHORD_56 + rest(210) + A_CHORD_30,
        },
        # 2. Inline Dronesynth Solar 42F — microtonal poly-drone canopy in A & A'
        {
            "name": "z111_dronesynth_solar42",
            "patch": {"synth": {"layers": [{"type": "dronesynth", "dronesynth": {"kind": "solar42", "warp": 0.48, "cutoff": 0.56, "drift": 0.46, "sub": 0.52, "drive": 0.36, "spread": 0.78}}], "amp": "80ms 0 1 420ms"}},
            "gain": "-13.0dB",
            "score": (
                "B3/7b@0.70 C4/7b@0.68 B3/7b@0.70 A3/7b@0.66 "
                "B3/7b@0.72 G3/7b@0.68 F#3/7b@0.70 B3/7b@0.72 "
                + rest(210)
                + "B3/7b@0.70 C4/7b@0.68 B3/8b@0.70 A3/8b@0.66 "
            ),
        },
        # 3. Inline Modernfm Medusa — Polyend/Dreadbox dark hybrid FM bed in A & A'
        {
            "name": "z111_modernfm_medusa",
            "patch": {"synth": {"layers": [{"type": "modernfm", "modernfm": {"kind": "medusa", "algo": 0.46, "cutoff": 0.52, "detune": 0.42, "fold": 0.44, "drive": 0.46, "spread": 0.72}}], "amp": "24ms 0 1 320ms"}},
            "gain": "-12.0dB",
            "score": A_CHORD_56 + rest(210) + A_CHORD_30,
        },
        # 4. Andean Siku — interlocking double-row bamboo panpipe B Phrygian motif in A & A'
        {
            "name": "andean_siku_motif",
            "patch": "andean-siku",
            "gain": "-8.5dB",
            "score": A_MEL_56 + rest(210) + A_MEL_30,
        },
        # 5. Andean Moxeno — giant Bolivian bass bamboo duct flute pedal in A, C & A'
        {
            "name": "andean_moxeno_bass",
            "patch": "andean-moxeno",
            "gain": "-8.0dB",
            "score": A_PED_56 + rest(64) + C_BASS_50 + rest(96) + A_PED_30,
        },
        # 6. Andean Rondador — Ecuadorian chordal bamboo panpipe shimmer in A, hushed D & A'
        {
            "name": "andean_rondador_shimmer",
            "patch": "andean-rondador",
            "gain": "-10.5dB",
            "score": (
                A_ROND_56
                + rest(114)
                + "B3/4b@0.40 r/4b D#4/4b@0.42 r/4b F#4/4b@0.40 r/4b B3/4b@0.38 r/4b "
                + rest(64)
                + A_ROND_30
            ),
        },
        # 7. Warm P-Bass foundation in A, B, B', A' for low-end punch & album cohesion
        {
            "name": "ebass_pbass_anchor",
            "patch": {"synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "6ms 0 1 220ms"}},
            "gain": "-6.0dB",
            "score": A_PED_56 + B_BASS_64 + rest(82) + B_BASS_64 + A_PED_30,
        },
        # 8. Inline Modernfm Digitone — Elektron 4-op harmonic FM lead in B & exact B'
        {
            "name": "z111_modernfm_digitone",
            "patch": {"synth": {"layers": [{"type": "modernfm", "modernfm": {"kind": "digitone", "algo": 0.64, "cutoff": 0.72, "detune": 0.36, "fold": 0.50, "drive": 0.52, "spread": 0.74}}], "amp": "4ms 0 1 200ms"}},
            "gain": "-10.5dB",
            "score": rest(56) + B_LEAD_64 + rest(82) + B_LEAD_64 + rest(30),
        },
        # 9. Distbox Guv'nor — 1988 Marshall red-LED crunch Les Paul chords in B & exact B'
        {
            "name": "distbox_guvnor_chords",
            "patch": "distbox-guvnor",
            "gain": "-11.5dB",
            "score": rest(56) + B_CHORD_64 + rest(82) + B_CHORD_64 + rest(30),
        },
        # 10. Distbox DS-1 — 1978 Boss silicon hard-clipper Strat power riff in B & exact B'
        {
            "name": "distbox_ds1_riff",
            "patch": "distbox-ds1",
            "gain": "-11.5dB",
            "score": rest(56) + B_RIFF_64 + rest(82) + B_RIFF_64 + rest(30),
        },
        # 11. Distbox MT-2 — 1991 Boss Metal Zone dual-gyrator Jaguar stabs in B & exact B'
        {
            "name": "distbox_mt2_stabs",
            "patch": "distbox-mt2",
            "gain": "-12.5dB",
            "score": rest(56) + B_STAB_64 + rest(82) + B_STAB_64 + rest(30),
        },
        # 12. Inline Modernfm Monomachine — Elektron sharp Swedish 12-bit electro FM in B & exact B'
        {
            "name": "z111_modernfm_monomachine",
            "patch": {"synth": {"layers": [{"type": "modernfm", "modernfm": {"kind": "monomachine", "algo": 0.68, "cutoff": 0.76, "detune": 0.32, "fold": 0.56, "drive": 0.48, "spread": 0.72}}], "amp": "3ms 0 1 160ms"}},
            "gain": "-12.0dB",
            "score": rest(56) + B_SYNC_64 + rest(82) + B_SYNC_64 + rest(30),
        },
        # 13. Inline Dronesynth Lyra-8 — SOMA coupled hyper-LFO organismic drone in B & exact B'
        {
            "name": "z111_dronesynth_lyra8",
            "patch": {"synth": {"layers": [{"type": "dronesynth", "dronesynth": {"kind": "lyra8", "warp": 0.58, "cutoff": 0.56, "drift": 0.48, "sub": 0.60, "drive": 0.56, "spread": 0.74}}], "amp": "12ms 0 1 220ms"}},
            "gain": "-13.0dB",
            "score": rest(56) + B_CHORD_64 + rest(82) + B_CHORD_64 + rest(30),
        },
        # 14. Inline Dronesynth Elmyra 2 — Neutral Labs industrial sub-harmonic growl in B & exact B'
        {
            "name": "z111_dronesynth_elmyra",
            "patch": {"synth": {"layers": [{"type": "dronesynth", "dronesynth": {"kind": "elmyra", "warp": 0.54, "cutoff": 0.48, "drift": 0.38, "sub": 0.68, "drive": 0.60, "spread": 0.66}}], "amp": "6ms 0 1 180ms"}},
            "gain": "-10.5dB",
            "score": rest(56) + B_BASS_64 + rest(82) + B_BASS_64 + rest(30),
        },
        # 15. TR-909 pocket purely in B & exact B'
        {
            "name": "drumbox_tr909_pocket",
            "patch": {"synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 140ms"}},
            "gain": "-5.5dB",
            "score": rest(56) + B_909_64 + rest(82) + B_909_64 + rest(30),
        },
        # 16. Andean Tarka — square-bore carved-wood festival duct flute with tara buzz purely in C
        {
            "name": "andean_tarka_5_8",
            "patch": "andean-tarka",
            "gain": "-9.0dB",
            "score": rest(120) + C_TARKA_50 + rest(126),
        },
        # 17. Andean Pinkillo — high carnival cane duct flute soaring purely in C
        {
            "name": "andean_pinkillo_5_8",
            "patch": "andean-pinkillo",
            "gain": "-10.0dB",
            "score": rest(120) + C_PINK_50 + rest(126),
        },
        # 18. Distbox BD-2 — 1995 Boss Blues Driver dynamic JFET Telecaster run purely in C
        {
            "name": "distbox_bd2_5_8",
            "patch": "distbox-bd2",
            "gain": "-11.5dB",
            "score": rest(120) + C_BD2_50 + rest(126),
        },
        # 19. Inline Modernfm Opsix — Korg Altered-FM crystalline 5/8 shimmer purely in C
        {
            "name": "z111_modernfm_opsix",
            "patch": {"synth": {"layers": [{"type": "modernfm", "modernfm": {"kind": "opsix", "algo": 0.66, "cutoff": 0.76, "detune": 0.40, "fold": 0.58, "drive": 0.42, "spread": 0.78}}], "amp": "6ms 0 1 240ms"}},
            "gain": "-11.5dB",
            "score": rest(120) + C_CHORD_50 + rest(126),
        },
        # 20. Inline Modernfm OP-1 — Teenage Engineering Stockholm cluster bells purely in C
        {
            "name": "z111_modernfm_op1",
            "patch": {"synth": {"layers": [{"type": "modernfm", "modernfm": {"kind": "op1", "algo": 0.58, "cutoff": 0.72, "detune": 0.48, "fold": 0.44, "drive": 0.36, "spread": 0.74}}], "amp": "4ms 0 1 200ms"}},
            "gain": "-11.0dB",
            "score": rest(120) + C_OP1_50 + rest(126),
        },
        # 21. Inline Dronesynth Strega — Make Noise alchemical wavefold bed purely in C
        {
            "name": "z111_dronesynth_strega",
            "patch": {"synth": {"layers": [{"type": "dronesynth", "dronesynth": {"kind": "strega", "warp": 0.52, "cutoff": 0.54, "drift": 0.44, "sub": 0.46, "drive": 0.44, "spread": 0.74}}], "amp": "20ms 0 1 280ms"}},
            "gain": "-13.5dB",
            "score": rest(120) + C_CHORD_50 + rest(126),
        },
        # 22. Inline Dronesynth Hydrasynth — ASM WaveScan crystal pad in C & hushed D
        {
            "name": "z111_dronesynth_hydrasynth",
            "patch": {"synth": {"layers": [{"type": "dronesynth", "dronesynth": {"kind": "hydrasynth", "warp": 0.46, "cutoff": 0.56, "drift": 0.36, "sub": 0.42, "drive": 0.30, "spread": 0.76}}], "amp": "60ms 0 1 420ms"}},
            "gain": "-13.0dB",
            "score": rest(120) + C_CHORD_50 + "B2,F#3,D#4/16b@0.36 C3,G3,E4/16b@0.34 " + rest(94),
        },
        # 23. Hushed B Phrygian smooth sine midnight Altiplano valley purely in D (170..202b @ 62 bpm)
        {
            "name": "valley_altiplano_sine",
            "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}},
            "gain": "-15.5dB",
            "score": rest(170) + "B1,F#2/16b@0.54 C2,G2/16b@0.50 " + rest(94),
        },
    ],
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t6v6-probe/chirpers14-t6.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(song['tracks'])} tracks, 296 beats)")
