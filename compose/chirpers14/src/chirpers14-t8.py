#!/usr/bin/env python3
"""Generate chirpers14-t8 v4: 'A Lydian-Dominant Pacific & Crystallophone Fugue — Polynesian Aerophones, Synth Pedals & Singing Glass Harps' (live z116 pin 68a98dc2).

Upgrades chirpers14-t8 from z114 straight to live z116 while keeping its signature 347-beat (~187 s)
5/4 + 15/8 + 4/4 + 6/4 A-B-C-D-B'-A' rondo in A Lydian Dominant / C# Dorian / F#m9 / E Whole-Tone
and showcasing all 15 newly live z116 modes:
- 10 new libguard-verified additive library patches:
  - polynesia-* x5 (putorino, koauau, noseflute, toere, pate)
  - synthpedal-* x5 (microsynth, bluebox, bitcommander, syb3, datacorrupter)
- 5 inline glassharp crystallophone & singing-flame modes (glassharp, verrophone, glassmarimba, icebell, pyrophone)
plus walking REDDI P-Bass, TR-909 upper hats in B/B', and hushed E Whole-Tone sine sanctuary valley in D.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t8v4-probe/chirpers14-t8.yaml")


def rest(beats):
    out = []
    n = beats
    while n >= 4:
        out.append("r/4b")
        n -= 4
    if n > 0:
        out.append(f"r/{n}b")
    return " ".join(out) + (" " if out else "")


A_BASS_45 = (
    "A1/1b@0.82 C#2/1b@0.78 D#2/1b@0.80 E2/1b@0.82 G2/1b@0.80 "
    "F#1/1b@0.80 A1/1b@0.78 B1/1b@0.80 C#2/1b@0.82 E2/1b@0.78 "
    "G1/1b@0.82 B1/1b@0.78 D#2/1b@0.80 E2/1b@0.82 F#2/1b@0.78 "
) * 3

A_MOTIF_45 = (
    "A4/1.5b@0.84 C#5/1b@0.82 D#5/1.5b@0.86 E5/1b@0.84 "
    "G5/2b@0.86 F#5/1.5b@0.82 E5/1.5b@0.80 "
    "D#5/1.5b@0.82 C#5/1b@0.80 B4/1.5b@0.82 A4/1b@0.78 "
    "E4/2b@0.80 G4/1.5b@0.82 A4/1.5b@0.80 "
    "C#5/1.5b@0.84 D#5/1.5b@0.84 F#5/1.5b@0.86 E5/1b@0.82 "
    "G5/2b@0.86 E5/1.5b@0.82 D#5/1.5b@0.80 "
    "C#5/1.5b@0.82 B4/1b@0.80 A4/1.5b@0.82 G4/1b@0.78 "
    "A4/2b@0.82 C#5/1.5b@0.80 E5/1.5b@0.78 "
    "D#5/1.5b@0.82 B4/1.5b@0.80 A4/2b@0.78 "
)
A_MOTIF_60 = A_MOTIF_45 + (
    "E5/1.5b@0.82 D#5/1b@0.80 C#5/1.5b@0.82 B4/1b@0.78 "
    "G4/2b@0.80 B4/1.5b@0.82 C#5/1.5b@0.80 "
    "E5/2.5b@0.82 D#5/2.5b@0.78 "
)

A_CHORD_45 = "A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 G3,B3,D#4,F#4/5b@0.72 " * 3
A_CHORD_60 = A_CHORD_45 + "A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 E3,G3,B3,D#4/5b@0.70 "
A_COMP_45 = (
    "r/1.5b C#4,G4,D#5/1.5b@0.76 r/2b "
    "r/1b A3,E4,B4/2b@0.74 r/2b "
    "r/1.5b B3,F#4,D#5/1.5b@0.76 r/2b "
) * 3
A_COMP_60 = A_COMP_45 + (
    "r/1.5b C#4,G4,D#5/1.5b@0.76 r/2b "
    "r/1b A3,E4,B4/2b@0.74 r/2b "
    "r/1.5b G3,D#4,B4/2b@0.74 r/1.5b "
)
A_PERC_45 = ("A2/0.5b@0.74 E3/1b@0.72 E3/0.5b@0.68 C#3/0.5b@0.72 G3/1b@0.74 A3/0.5b@0.70 E3/1b@0.70 " * 9)

B_TOERE_75 = (
    "C#4/0.5b@0.86 G#4/0.5b@0.78 C#4/0.5b@0.84 E4/0.5b@0.76 "
    "C#4/0.5b@0.86 B3/0.5b@0.80 F#4/0.5b@0.84 G#4/0.5b@0.78 "
    "C#4/0.5b@0.86 E4/0.5b@0.78 C#4/0.5b@0.84 B3/0.5b@0.76 "
    "C#4/0.5b@0.86 G#4/0.5b@0.82 B4/0.5b@0.80 "
) * 10
B_PATE_75 = (
    "C#2/1b@0.88 r/1b C#2/0.5b@0.84 G#2/1b@0.84 r/0.5b "
    "C#2/1b@0.86 F#2/1b@0.84 C#2/0.5b@0.82 B2/0.5b@0.82 G#2/0.5b@0.84 "
) * 10
B_909_75 = (
    "C2/0.5b@0.88 F#5/0.5b@0.80 D2/0.5b@0.84 F#5/0.5b@0.78 "
    "C2/0.5b@0.86 F#5/0.5b@0.82 D2/0.5b@0.86 A#5/0.5b@0.80 "
    "C2/0.5b@0.88 F#5/0.5b@0.80 D2/0.5b@0.84 F#5/0.5b@0.78 "
    "C2/0.5b@0.86 D2/0.5b@0.84 A#5/0.5b@0.82 "
) * 10
B_BASS_75 = (
    "C#1/1b@0.88 r/0.5b E1/0.5b@0.84 F#1/1b@0.86 G#1/1b@0.86 "
    "B1/1b@0.88 A#1/0.5b@0.84 G#1/0.5b@0.84 F#1/0.5b@0.84 E1/0.5b@0.84 B0/0.5b@0.86 "
) * 10
B_COMP_75 = (
    "C#3,E3,G#3,B3/0.75b@0.84 r/0.25b C#3,E3,G#3/0.5b@0.78 r/0.5b "
    "F#3,A#3,C#4/1b@0.82 r/1b "
    "B2,D#3,F#3,A3/0.75b@0.84 r/0.25b B2,D#3,F#3/0.5b@0.78 r/0.5b "
    "G#2,B2,D#3/0.75b@0.84 r/0.25b C#3,E3,G#3/0.5b@0.84 "
) * 10
B_SHIM_75 = ("r/1b C#4,G#4/1b@0.84 r/1b F#4,C#5/1b@0.82 r/1b B3,F#4/1b@0.84 G#4/0.5b@0.82 B4/0.5b@0.84 C#5/0.5b@0.86 " * 10)
B_RIFF1_75 = (
    "C#4/0.5b@0.86 E4/0.5b@0.82 F#4/0.5b@0.86 G#4/0.5b@0.88 "
    "B4/0.5b@0.88 A#4/0.5b@0.84 G#4/0.5b@0.86 F#4/0.5b@0.82 "
    "E4/0.5b@0.84 F#4/0.5b@0.84 G#4/0.5b@0.88 B4/0.5b@0.86 "
    "C#5/0.5b@0.90 B4/0.5b@0.86 G#4/0.5b@0.84 "
) * 10
B_RIFF2_75 = (
    "C#5/0.5b@0.82 B4/0.5b@0.78 G#4/0.5b@0.80 F#4/0.5b@0.78 "
    "E4/0.5b@0.80 G#4/0.5b@0.82 B4/0.5b@0.84 C#5/0.5b@0.86 "
    "E5/0.5b@0.86 D#5/0.5b@0.82 C#5/0.5b@0.84 B4/0.5b@0.80 "
    "G#4/0.5b@0.82 F#4/0.5b@0.80 E4/0.5b@0.82 "
) * 10

C_ARP_56 = (
    "F#3/0.5b@0.80 A3/0.5b@0.74 C#4/0.5b@0.78 G#4/0.5b@0.82 E4/0.5b@0.78 C#4/0.5b@0.74 A3/0.5b@0.74 G#3/0.5b@0.72 "
    "D3/0.5b@0.80 F#3/0.5b@0.74 A3/0.5b@0.78 E4/0.5b@0.80 C#4/0.5b@0.76 A3/0.5b@0.74 F#3/0.5b@0.74 E3/0.5b@0.72 "
) * 7
C_MEL_56 = (
    "C#5/1b@0.78 A4/0.5b@0.74 G#4/0.5b@0.74 F#4/1b@0.76 E4/1b@0.74 "
    "A4/1b@0.78 F#4/0.5b@0.74 E4/0.5b@0.74 D4/1b@0.76 C#4/1b@0.74 "
) * 7
C_DRONE_56 = ("F#2,C#3,A3/2b@0.76 E2,B2,G#3/2b@0.74 D2,A2,F#3/2b@0.76 C#2,G#2,E#3/2b@0.74 " * 7)
C_PAD_56 = ("F#3,A3,C#4,E4,G#4/4b@0.72 D3,F#3,A3,C#4,E4/4b@0.70 " * 7)
C_BASS_56 = ("F#1/2b@0.82 C#2/2b@0.78 D2/2b@0.80 C#2/2b@0.78 " * 7)

tracks = [
    # 1. Dibox REDDI P-Bass entering after 20-beat acoustic prelude (beat 20..60), B, C, B', A'
    {
        "name": "dibox_reddi_bass",
        "patch": "dibox-reddi",
        "gain": "-6.5dB",
        "score": (
            rest(20)
            + (
                "F#1/1b@0.80 A1/1b@0.78 B1/1b@0.80 C#2/1b@0.82 E2/1b@0.78 "
                "G1/1b@0.82 B1/1b@0.78 D#2/1b@0.80 E2/1b@0.82 F#2/1b@0.78 "
                "A1/1b@0.82 C#2/1b@0.78 D#2/1b@0.80 E2/1b@0.82 G2/1b@0.80 "
            ) * 2
            + "F#1/1b@0.80 A1/1b@0.78 B1/1b@0.80 C#2/1b@0.82 E2/1b@0.78 "
            + "E1/2b@0.82 G1/1.5b@0.80 B1/1.5b@0.80 "
            + B_BASS_75
            + C_BASS_56
            + rest(36)
            + B_BASS_75
            + A_BASS_45
        ),
    },
    # 2. Polynesia Putorino — Maori wooden bugle-flute singing A Lydian-Dominant theme in A, C & A'
    {"name": "polynesia_putorino_theme", "patch": "polynesia-putorino", "gain": "-8.5dB", "score": A_MOTIF_60 + rest(75) + C_MEL_56 + rest(111) + A_MOTIF_45},
    # 3. Polynesia Koauau — Maori intimate breathy wooden flute entering after 20b prelude, hushed D & A'
    {
        "name": "polynesia_koauau_duet",
        "patch": "polynesia-koauau",
        "gain": "-10.5dB",
        "score": (
            rest(20)
            + (
                "C#5/1.5b@0.84 D#5/1.5b@0.84 F#5/1.5b@0.86 E5/1b@0.82 "
                "G5/2b@0.86 E5/1.5b@0.82 D#5/1.5b@0.80 "
                "C#5/1.5b@0.82 B4/1b@0.80 A4/1.5b@0.82 G4/1b@0.78 "
                "A4/2b@0.82 C#5/1.5b@0.80 E5/1.5b@0.78 "
                "D#5/1.5b@0.82 B4/1.5b@0.80 A4/2b@0.78 "
                "E5/1.5b@0.82 D#5/1b@0.80 C#5/1.5b@0.82 B4/1b@0.78 "
                "G4/2b@0.80 B4/1.5b@0.82 C#5/1.5b@0.80 "
                "E5/2.5b@0.82 D#5/2.5b@0.78 "
            )
            + rest(131)
            + "E4/3b@0.28 r/3b F#4/3b@0.30 r/3b G#4/3b@0.28 r/3b A#4/3b@0.28 r/3b C5/3b@0.26 r/3b G#4/3b@0.24 r/3b "
            + rest(75)
            + A_MOTIF_45
        ),
    },
    # 4. Inline Glassharp (Glassharp) — wet-finger singing crystal rims in A prelude, C & A'
    {
        "name": "z116_glassharp_crystal",
        "patch": {"synth": {"layers": [{"type": "glassharp", "glassharp": {"kind": "glassharp", "touch": 0.72, "shimmer": 0.66, "damp": 0.14, "vessel": 0.70, "hall": 0.48, "spread": 0.76}}], "amp": "18ms 0 1 360ms"}},
        "gain": "-9.5dB",
        "score": A_CHORD_60 + rest(75) + C_PAD_56 + rest(111) + A_CHORD_45,
    },
    # 5. Inline Glassharp Glassmarimba — percussive struck glass bars in A (after 20b prelude), C & A'
    {
        "name": "z116_glassharp_glassmarimba",
        "patch": {"synth": {"layers": [{"type": "glassharp", "glassharp": {"kind": "glassmarimba", "touch": 0.76, "shimmer": 0.58, "damp": 0.20, "vessel": 0.66, "hall": 0.42, "spread": 0.74}}], "amp": "4ms 0 1 260ms"}},
        "gain": "-9.0dB",
        "score": (
            rest(20)
            + (
                "r/1b A3,E4,B4/2b@0.74 r/2b "
                "r/1.5b B3,F#4,D#5/1.5b@0.76 r/2b "
                "r/1.5b C#4,G4,D#5/1.5b@0.76 r/2b "
            ) * 2
            + "r/1b A3,E4,B4/2b@0.74 r/2b r/1.5b G3,D#4,B4/2b@0.74 r/1.5b "
            + rest(75)
            + C_ARP_56
            + rest(111)
            + A_COMP_45
        ),
    },
    # 6. Inline Glassharp Pyrophone — thermo-acoustic singing-flame glass pipes entering after 20b prelude, C & A'
    {
        "name": "z116_glassharp_pyrophone",
        "patch": {"synth": {"layers": [{"type": "glassharp", "glassharp": {"kind": "pyrophone", "touch": 0.68, "shimmer": 0.62, "damp": 0.18, "vessel": 0.72, "hall": 0.48, "spread": 0.74}}], "amp": "22ms 0 1 340ms"}},
        "gain": "-11.0dB",
        "score": (
            rest(20)
            + "F#3,A3,C#4,E4/5b@0.70 G3,B3,D#4,F#4/5b@0.72 A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 "
            + "G3,B3,D#4,F#4/5b@0.72 A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 E3,G3,B3,D#4/5b@0.70 "
            + rest(75)
            + C_DRONE_56
            + rest(111)
            + A_CHORD_45
        ),
    },
    # 7. Synthpedal SYB-3 — Boss resonant bass synth pedal sub-counterpoint in A (after 20b), B, B' & A'
    {
        "name": "synthpedal_syb3_bass",
        "patch": "synthpedal-syb3",
        "gain": "-11.5dB",
        "score": (
            rest(20)
            + ("A1/2.5b@0.78 E1/2.5b@0.74 " * 8)
            + B_BASS_75
            + rest(92)
            + B_BASS_75
            + ("A1/2.5b@0.78 E1/2.5b@0.74 " * 9)
        ),
    },
    # 8. Polynesia Pate — Samoan deep hollow log slit percussion entering after 20b prelude, B, B' & A'
    {
        "name": "polynesia_pate_log",
        "patch": "polynesia-pate",
        "gain": "-8.5dB",
        "score": (
            rest(20)
            + ("A2/2.5b@0.82 E2/2.5b@0.78 " * 8)
            + B_PATE_75
            + rest(92)
            + B_PATE_75
            + ("A2/2.5b@0.82 E2/2.5b@0.78 " * 9)
        ),
    },
    # 9. Polynesia Toere — Tahitian carved hardwood slit drum 5/4 & 15/8 drive
    {
        "name": "polynesia_toere_slit",
        "patch": "polynesia-toere",
        "gain": "-8.5dB",
        "score": (
            rest(20)
            + ("A2/0.5b@0.74 E3/1b@0.72 E3/0.5b@0.68 C#3/0.5b@0.72 G3/1b@0.74 A3/0.5b@0.70 E3/1b@0.70 " * 8)
            + B_TOERE_75
            + rest(92)
            + B_TOERE_75
            + A_PERC_45
        ),
    },
    # 10. TR-909 pocket through Compex in B & exact B'
    {
        "name": "limitbox_compex_tr909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 140ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.66, "release": 0.32, "tone": 0.78, "iron": 0.68, "spread": 0.42, "mix": 0.84}],
        },
        "gain": "-6.0dB",
        "score": rest(60) + B_909_75 + rest(92) + B_909_75 + rest(45),
    },
    # 11. Synthpedal Microsynth — 1980 EHX sub-octave & resonant filter sweep lead in B & exact B'
    {"name": "synthpedal_microsynth_lead", "patch": "synthpedal-microsynth", "gain": "-10.5dB", "score": rest(60) + B_RIFF1_75 + rest(92) + B_RIFF1_75 + rest(45)},
    # 12. Synthpedal Bit Commander — EQD four-voice square-wave synth counter-riff in B & exact B'
    {"name": "synthpedal_bitcommander_riff", "patch": "synthpedal-bitcommander", "gain": "-11.5dB", "score": rest(60) + B_RIFF2_75 + rest(92) + B_RIFF2_75 + rest(45)},
    # 13. Synthpedal Blue Box — 1974 MXR two-octave-down CMOS glitch fuzz comp in B & exact B'
    {"name": "synthpedal_bluebox_comp", "patch": "synthpedal-bluebox", "gain": "-12.0dB", "score": rest(60) + B_COMP_75 + rest(92) + B_COMP_75 + rest(45)},
    # 14. Synthpedal Data Corrupter — EQD PLL master/sub/oscillator accents in B & exact B'
    {"name": "synthpedal_datacorrupter_acc", "patch": "synthpedal-datacorrupter", "gain": "-12.0dB", "score": rest(60) + B_SHIM_75 + rest(92) + B_SHIM_75 + rest(45)},
    # 15. Inline Glassharp Icebell — shimmering high-partial frozen crystal bells in B & exact B'
    {
        "name": "z116_glassharp_icebell",
        "patch": {"synth": {"layers": [{"type": "glassharp", "glassharp": {"kind": "icebell", "touch": 0.78, "shimmer": 0.72, "damp": 0.14, "vessel": 0.64, "hall": 0.44, "spread": 0.76}}], "amp": "3ms 0 1 260ms"}},
        "gain": "-10.5dB",
        "score": rest(60) + B_SHIM_75 + rest(92) + B_SHIM_75 + rest(45),
    },
    # 16. Polynesia Noseflute — Hawaiian/Polynesian bamboo nose flute singing purely in C F#m9 fugue
    {"name": "polynesia_noseflute_fugue", "patch": "polynesia-noseflute", "gain": "-9.0dB", "score": rest(135) + C_MEL_56 + rest(156)},
    # 17. Inline Glassharp Verrophone — vertical tuned glass tube organ purely in C & hushed D whispers
    {
        "name": "z116_glassharp_verrophone",
        "patch": {"synth": {"layers": [{"type": "glassharp", "glassharp": {"kind": "verrophone", "touch": 0.64, "shimmer": 0.68, "damp": 0.14, "vessel": 0.74, "hall": 0.50, "spread": 0.76}}], "amp": "20ms 0 1 380ms"}},
        "gain": "-9.5dB",
        "score": rest(135) + C_ARP_56 + "E4/6b@0.26 r/6b G#4/6b@0.24 r/6b C5/6b@0.24 r/6b " + rest(120),
    },
    # 18. Hushed E Whole-Tone smooth zero-tremulant sine sanctuary valley purely in D (191..227b @ 66 bpm 6/4)
    {
        "name": "valley_wholetone_sine",
        "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}},
        "gain": "-18.0dB",
        "score": rest(191) + "E2,B2/18b@0.48 D2,A#2/18b@0.44 " + rest(120),
    },
]

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "A Lydian-Dominant Pacific & Crystallophone Fugue — Polynesian Aerophones, Synth Pedals & Singing Glass Harps",
        "track": 8,
        "year": 2026,
        "genre": "Pacific Aerophone, Crystallophone & Synth-Pedal 15/8 Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 102, "meter": "5/4"},
        {"at": "60b", "bpm": 144, "meter": "15/8"},
        {"at": "135b", "bpm": 124, "meter": "4/4"},
        {"at": "191b", "bpm": 66, "meter": "6/4"},
        {"at": "227b", "bpm": 144, "meter": "15/8"},
        {"at": "302b", "bpm": 102, "meter": "5/4"},
    ],
    "tail": "3.0s",
    "master": {
        "fx": [
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 347 beats)")
