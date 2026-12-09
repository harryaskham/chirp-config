#!/usr/bin/env python3
"""Generate chirpers14-t8 v2: 'A Lydian-Dominant Acid-Jazz, 15/8 Synth-Drum Breakbeat & Steppe-Lute Fugue' (z110 pin cfeff1e9).

Keeps chirpers14-t8's unique 347-beat (~187 s) 5/4 + 15/8 + 4/4 + 6/4 A-B-C-D-B'-A' rondo in
A Lydian Dominant / C# Dorian / F# Minor-9th / E Whole-Tone while showcasing all 3 newly live
z110 engines (all 15 modes):
- 10 new libguard-clean additive library patches:
  - keyamp-* (x5: leslie122, leslie147, wurli200, polytone, rolandkc)
  - steppe-* (x5: dombra, komuz, sape, yueqin, sanshin)
- 5 inline synthdrum modes (dfam, machinedrum, norddrum, tempest, pulsar23),
  supported by z109 preamp-ua610 / preamp-portico / saxfamily-tenor anchors and a smooth
  hushed E Whole-Tone sine valley in D.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t8v2-probe/chirpers14-t8.yaml")


def rest(beats):
    out = []
    n = beats
    while n >= 4:
        out.append("r/4b")
        n -= 4
    if n > 0:
        out.append(f"r/{n}b")
    return " ".join(out) + (" " if out else "")


# A section: 60 beats (12 bars of 5/4 at 102 bpm); A' takes exact 45-beat (9-bar) prefix.
A_BASS_45 = (
    "A1/1b@0.82 C#2/1b@0.78 D#2/1b@0.80 E2/1b@0.82 G2/1b@0.80 "
    "F#1/1b@0.80 A1/1b@0.78 B1/1b@0.80 C#2/1b@0.82 E2/1b@0.78 "
    "G1/1b@0.82 B1/1b@0.78 D#2/1b@0.80 E2/1b@0.82 F#2/1b@0.78 "
) * 3
A_BASS_60 = A_BASS_45 + (
    "A1/1b@0.82 C#2/1b@0.78 D#2/1b@0.80 E2/1b@0.82 G2/1b@0.80 "
    "F#1/1b@0.80 A1/1b@0.78 B1/1b@0.80 C#2/1b@0.82 E2/1b@0.78 "
    "E1/2b@0.82 G1/1.5b@0.80 B1/1.5b@0.80 "
)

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

A_CHORD_45 = (
    "A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 G3,B3,D#4,F#4/5b@0.72 " * 3
)
A_CHORD_60 = A_CHORD_45 + (
    "A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 E3,G3,B3,D#4/5b@0.70 "
)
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
A_NORD_45 = (
    "A2/0.5b@0.74 E4/1b@0.72 E4/0.5b@0.68 C#3/0.5b@0.72 G4/1b@0.74 A4/0.5b@0.70 E4/1b@0.70 "
    * 9
)
A_NORD_60 = A_NORD_45 + (
    "A2/0.5b@0.74 E4/1b@0.72 E4/0.5b@0.68 C#3/0.5b@0.72 G4/1b@0.74 A4/0.5b@0.70 E4/1b@0.70 "
    * 3
)

# B section: 75 beats = 10 bars of 15/8 (each bar = 7.5 quarter beats = 2 + 2 + 2 + 1.5), EXACT repeat in B'
B_DFAM_75 = (
    "C#2/0.5b@0.88 G#2/0.5b@0.80 C#2/0.5b@0.86 E2/0.5b@0.78 "
    "C#2/0.5b@0.88 B1/0.5b@0.82 F#2/0.5b@0.86 G#2/0.5b@0.80 "
    "C#2/0.5b@0.88 E2/0.5b@0.80 C#2/0.5b@0.86 B1/0.5b@0.78 "
    "C#2/0.5b@0.88 G#2/0.5b@0.84 B2/0.5b@0.82 "
) * 10
B_MD_75 = (
    "r/0.5b C#4/0.5b@0.82 G#4/0.5b@0.78 r/0.5b "
    "B4/0.5b@0.82 r/0.5b F#4/0.5b@0.80 E4/0.5b@0.78 "
    "r/0.5b G#4/0.5b@0.82 C#5/0.5b@0.84 r/0.5b "
    "B4/0.5b@0.82 G#4/0.5b@0.80 E4/0.5b@0.82 "
) * 10
B_TEMPEST_75 = (
    "C#2/1b@0.86 G#3/0.5b@0.84 r/0.5b "
    "C#2/0.5b@0.84 E3/0.5b@0.82 G#3/1b@0.86 "
    "C#2/1b@0.86 B3/0.5b@0.84 r/0.5b "
    "C#2/0.5b@0.84 G#3/0.5b@0.86 C#4/0.5b@0.84 "
) * 10
B_PULSAR_75 = (
    "C#1/1b@0.88 r/1b C#1/0.5b@0.84 G#1/1b@0.84 r/0.5b "
    "C#1/1b@0.86 F#1/1b@0.84 C#1/0.5b@0.82 B1/0.5b@0.82 G#1/0.5b@0.84 "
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
B_WURLI_75 = (
    "C#3,E3,G#3,B3/0.75b@0.84 r/0.25b C#3,E3,G#3/0.5b@0.78 r/0.5b "
    "F#3,A#3,C#4/1b@0.82 r/1b "
    "B2,D#3,F#3,A3/0.75b@0.84 r/0.25b B2,D#3,F#3/0.5b@0.78 r/0.5b "
    "G#2,B2,D#3/0.75b@0.84 r/0.25b C#3,E3,G#3/0.5b@0.84 "
) * 10
B_L147_75 = (
    "r/1b C#4,G#4/1b@0.84 r/1b F#4,C#5/1b@0.82 r/1b B3,F#4/1b@0.84 G#4/0.5b@0.82 B4/0.5b@0.84 C#5/0.5b@0.86 "
    * 10
)
B_DOMBRA_75 = (
    "C#4/0.5b@0.86 E4/0.5b@0.82 F#4/0.5b@0.86 G#4/0.5b@0.88 "
    "B4/0.5b@0.88 A#4/0.5b@0.84 G#4/0.5b@0.86 F#4/0.5b@0.82 "
    "E4/0.5b@0.84 F#4/0.5b@0.84 G#4/0.5b@0.88 B4/0.5b@0.86 "
    "C#5/0.5b@0.90 B4/0.5b@0.86 G#4/0.5b@0.84 "
) * 10
B_KOMUZ_75 = (
    "C#5/0.5b@0.82 B4/0.5b@0.78 G#4/0.5b@0.80 F#4/0.5b@0.78 "
    "E4/0.5b@0.80 G#4/0.5b@0.82 B4/0.5b@0.84 C#5/0.5b@0.86 "
    "E5/0.5b@0.86 D#5/0.5b@0.82 C#5/0.5b@0.84 B4/0.5b@0.80 "
    "G#4/0.5b@0.82 F#4/0.5b@0.80 E4/0.5b@0.82 "
) * 10

# C section: 56 beats (14 bars of 4/4 at 124 bpm) — Drumless F# Minor-9th Steppe-Lute Counterpoint Fugue
C_YUEQIN_56 = (
    "F#3/0.5b@0.80 A3/0.5b@0.74 C#4/0.5b@0.78 G#4/0.5b@0.82 E4/0.5b@0.78 C#4/0.5b@0.74 A3/0.5b@0.74 G#3/0.5b@0.72 "
    "D3/0.5b@0.80 F#3/0.5b@0.74 A3/0.5b@0.78 E4/0.5b@0.80 C#4/0.5b@0.76 A3/0.5b@0.74 F#3/0.5b@0.74 E3/0.5b@0.72 "
) * 7
C_SANSHIN_56 = (
    "C#5/1b@0.78 A4/0.5b@0.74 G#4/0.5b@0.74 F#4/1b@0.76 E4/1b@0.74 "
    "A4/1b@0.78 F#4/0.5b@0.74 E4/0.5b@0.74 D4/1b@0.76 C#4/1b@0.74 "
) * 7
C_SAPE_56 = (
    "F#2,C#3,A3/2b@0.76 E2,B2,G#3/2b@0.74 D2,A2,F#3/2b@0.76 C#2,G#2,E#3/2b@0.74 " * 7
)
C_KC_56 = (
    "F#3,A3,C#4,E4,G#4/4b@0.72 D3,F#3,A3,C#4,E4/4b@0.70 " * 7
)
C_BASS_56 = (
    "F#1/2b@0.82 C#2/2b@0.78 D2/2b@0.80 C#2/2b@0.78 " * 7
)

tracks = [
    # 1. Preamp UA 610 — Tokyo Acid-Jazz walking 5/4 P-Bass in A, B, C, B', A'
    {
        "name": "preamp_ua610_bass",
        "patch": "preamp-ua610",
        "gain": "-6.0dB",
        "score": A_BASS_60 + B_BASS_75 + C_BASS_56 + rest(36) + B_BASS_75 + A_BASS_45,
    },
    # 2. Steppe Sape — Borneo carved river boat-lute A Lydian-Dominant theme in A, C bass-harp, hushed D, A'
    {
        "name": "steppe_sape_theme",
        "patch": "steppe-sape",
        "gain": "-8.5dB",
        "score": (
            A_MOTIF_60
            + rest(75)
            + C_SAPE_56
            + "E4/3b@0.42 r/3b F#4/3b@0.44 r/3b G#4/3b@0.44 r/3b A#4/3b@0.42 r/3b C5/3b@0.40 r/3b G#4/3b@0.38 r/3b "
            + rest(75)
            + A_MOTIF_45
        ),
    },
    # 3. Saxfamily Tenor — Tokyo acid-jazz tenor doubling A & A'
    {
        "name": "saxfamily_tenor_noir",
        "patch": "saxfamily-tenor",
        "gain": "-11.0dB",
        "score": A_MOTIF_60 + rest(242) + A_MOTIF_45,
    },
    # 4. Keyamp Leslie 122 — 6550 walnut cabinet swirling Rhodes chords in A & A'
    {
        "name": "keyamp_leslie122_rhodes",
        "patch": "keyamp-leslie122",
        "gain": "-9.0dB",
        "score": A_CHORD_60 + rest(242) + A_CHORD_45,
    },
    # 5. Keyamp Polytone — Mini-Brute IV dark velvet Gibson L-5 jazz comping in A & A'
    {
        "name": "keyamp_polytone_l5",
        "patch": "keyamp-polytone",
        "gain": "-9.5dB",
        "score": A_COMP_60 + rest(242) + A_COMP_45,
    },
    # 6. Inline Synthdrum Nord Drum — Clavia virtual-analog 5/4 acid-jazz percussion in A & A'
    {
        "name": "z110_synthdrum_norddrum",
        "patch": {
            "synth": {"layers": [{"type": "synthdrum", "synthdrum": {"kind": "norddrum", "pitch_env": 0.44, "fm_grit": 0.46, "decay": 0.42, "snap": 0.72, "drive": 0.46, "spread": 0.74}}], "amp": "2ms 0 1 160ms"},
        },
        "gain": "-11.0dB",
        "score": A_NORD_60 + rest(242) + A_NORD_45,
    },
    # 7. Inline Synthdrum Moog DFAM — industrial cross-FM 15/8 kick/tom engine in B & exact B'
    {
        "name": "z110_synthdrum_dfam",
        "patch": {
            "synth": {"layers": [{"type": "synthdrum", "synthdrum": {"kind": "dfam", "pitch_env": 0.78, "fm_grit": 0.62, "decay": 0.56, "snap": 0.68, "drive": 0.66, "spread": 0.68}}], "amp": "2ms 0 1 180ms"},
        },
        "gain": "-9.0dB",
        "score": rest(60) + B_DFAM_75 + rest(92) + B_DFAM_75 + rest(45),
    },
    # 8. Inline Synthdrum Elektron Machinedrum — 12-bit EFM crunch 15/8 IDM perc in B & exact B'
    {
        "name": "z110_synthdrum_machinedrum",
        "patch": {
            "synth": {"layers": [{"type": "synthdrum", "synthdrum": {"kind": "machinedrum", "pitch_env": 0.58, "fm_grit": 0.76, "decay": 0.36, "snap": 0.78, "drive": 0.56, "spread": 0.76}}], "amp": "1ms 0 1 140ms"},
        },
        "gain": "-10.5dB",
        "score": rest(60) + B_MD_75 + rest(92) + B_MD_75 + rest(45),
    },
    # 9. Inline Synthdrum Tempest — Curtis LP 15/8 punchy snare/tom hits in B & exact B'
    {
        "name": "z110_synthdrum_tempest",
        "patch": {
            "synth": {"layers": [{"type": "synthdrum", "synthdrum": {"kind": "tempest", "pitch_env": 0.66, "fm_grit": 0.52, "decay": 0.48, "snap": 0.74, "drive": 0.62, "spread": 0.70}}], "amp": "2ms 0 1 160ms"},
        },
        "gain": "-9.5dB",
        "score": rest(60) + B_TEMPEST_75 + rest(92) + B_TEMPEST_75 + rest(45),
    },
    # 10. Inline Synthdrum SOMA Pulsar-23 — organismic warped-diode sub-perc in B & exact B'
    {
        "name": "z110_synthdrum_pulsar23",
        "patch": {
            "synth": {"layers": [{"type": "synthdrum", "synthdrum": {"kind": "pulsar23", "pitch_env": 0.74, "fm_grit": 0.68, "decay": 0.66, "snap": 0.58, "drive": 0.64, "spread": 0.72}}], "amp": "2ms 0 1 200ms"},
        },
        "gain": "-9.0dB",
        "score": rest(60) + B_PULSAR_75 + rest(92) + B_PULSAR_75 + rest(45),
    },
    # 11. Preamp Portico TR-909 — crisp upper-band air hats in B & exact B'
    {
        "name": "preamp_portico_hats",
        "patch": "preamp-portico",
        "gain": "-6.5dB",
        "score": rest(60) + B_909_75 + rest(92) + B_909_75 + rest(45),
    },
    # 12. Keyamp Wurli 200A — optical-vibrato barking clavinet in B & exact B'
    {
        "name": "keyamp_wurli200_clav",
        "patch": "keyamp-wurli200",
        "gain": "-9.5dB",
        "score": rest(60) + B_WURLI_75 + rest(92) + B_WURLI_75 + rest(45),
    },
    # 13. Keyamp Leslie 147 — brighter gospel/rock horn Prophet-5 stabs in B & exact B'
    {
        "name": "keyamp_leslie147_stabs",
        "patch": "keyamp-leslie147",
        "gain": "-10.0dB",
        "score": rest(60) + B_L147_75 + rest(92) + B_L147_75 + rest(45),
    },
    # 14. Steppe Dombra — Kazakh horse-gallop kui 15/8 lead in B & exact B'
    {
        "name": "steppe_dombra_15_8",
        "patch": "steppe-dombra",
        "gain": "-9.0dB",
        "score": rest(60) + B_DOMBRA_75 + rest(92) + B_DOMBRA_75 + rest(45),
    },
    # 15. Steppe Komuz — Kyrgyz fretless apricot-wood counter-run in B & exact B'
    {
        "name": "steppe_komuz_15_8",
        "patch": "steppe-komuz",
        "gain": "-9.5dB",
        "score": rest(60) + B_KOMUZ_75 + rest(92) + B_KOMUZ_75 + rest(45),
    },
    # 16. Steppe Yueqin — Chinese moon-guitar crisp F#m9 fugue subject purely in C
    {
        "name": "steppe_yueqin_fugue",
        "patch": "steppe-yueqin",
        "gain": "-8.5dB",
        "score": rest(135) + C_YUEQIN_56 + rest(156),
    },
    # 17. Steppe Sanshin — Okinawan python-skin tropical counterpoint purely in C
    {
        "name": "steppe_sanshin_fugue",
        "patch": "steppe-sanshin",
        "gain": "-9.0dB",
        "score": rest(135) + C_SANSHIN_56 + rest(156),
    },
    # 18. Keyamp Roland KC-550 — full-range keyboard stage monitor Juno chords in C & hushed D
    {
        "name": "keyamp_rolandkc_pad",
        "patch": "keyamp-rolandkc",
        "gain": "-10.5dB",
        "score": (
            rest(135)
            + C_KC_56
            + "E3,G#3,B3,D#4/12b@0.36 F#3,A#3,C4,E4/12b@0.34 E3,G#3,C4,D#4/12b@0.32 "
            + rest(120)
        ),
    },
    # 19. Smooth hushed E Whole-Tone sine nocturne valley purely in D (191..227b, 6/4 @ 66 bpm)
    {
        "name": "valley_wholetone_sine",
        "patch": {"synth": {"layers": ["sine"], "amp": "80ms 0 1 600ms"}},
        "gain": "-15.5dB",
        "score": rest(191) + "E2,B2/12b@0.54 F#2,C3/12b@0.52 E2,G#2/12b@0.50 " + rest(120),
    },
]

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "A Lydian-Dominant Acid-Jazz, 15/8 Synth-Drum Breakbeat & Steppe-Lute Fugue",
        "track": 8,
        "year": 2026,
        "genre": "Acid-Jazz, Synth-Drum Math-Funk & Steppe-Lute Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 102, "meter": "5/4"},
        {"at": "60b", "bpm": 144, "meter": "15/8"},
        {"at": "135b", "bpm": 124, "meter": "4/4"},
        {"at": "191b", "bpm": 66, "meter": "6/4"},
        {"at": "227b", "bpm": 144, "meter": "15/8"},
        {"at": "302b", "bpm": 102, "meter": "5/4"},
    ],
    "tail": "2.8s",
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
