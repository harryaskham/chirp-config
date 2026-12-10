#!/usr/bin/env python3
"""Generate chirpers14-t8 v3: 'A Lydian-Dominant Silk-Road Fugue — Silkroad Strings, Classical Hand Drums, Folk Harps & Shimmer Reverbs' (live z114 pin fe006e7a).

Keeps chirpers14-t8's unique 347-beat (~187 s) 5/4 + 15/8 + 4/4 + 6/4 A-B-C-D-B'-A' rondo in
A Lydian Dominant / C# Dorian / F# Minor-9th / E Whole-Tone while showcasing all 4 newly live
z114 engines (all 20 modes):
- 10 new libguard-clean additive library patches:
  - silkroad-* (x5: santur, kamancheh, rebab, tanbur, cumbus)
  - frameperc-* (x5: ghatam, tombak, riq, kanjira, pakhawaj)
- 5 inline folkharp modes (clarsach, paraguayan, konghou, saung, baroqueharp)
- 5 inline shimmerbox reverb pedals (bigsky, mercury7, polara, slo, afterneath),
  anchored by a walking P-Bass, TR-909 upper hats in B/B', and a smooth hushed E Whole-Tone sine valley in D.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t8v3-probe/chirpers14-t8.yaml")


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
A_PERC_45 = (
    "A2/0.5b@0.74 E3/1b@0.72 E3/0.5b@0.68 C#3/0.5b@0.72 G3/1b@0.74 A3/0.5b@0.70 E3/1b@0.70 " * 9
)
A_PERC_60 = A_PERC_45 + (
    "A2/0.5b@0.74 E3/1b@0.72 E3/0.5b@0.68 C#3/0.5b@0.72 G3/1b@0.74 A3/0.5b@0.70 E3/1b@0.70 " * 3
)

# B section: 75 beats = 10 bars of 15/8 (each bar = 7.5 quarter beats), EXACT repeat in B'
B_TOMBAK_75 = (
    "C#3/0.5b@0.86 G#3/0.5b@0.78 C#3/0.5b@0.84 E3/0.5b@0.76 "
    "C#3/0.5b@0.86 B2/0.5b@0.80 F#3/0.5b@0.84 G#3/0.5b@0.78 "
    "C#3/0.5b@0.86 E3/0.5b@0.78 C#3/0.5b@0.84 B2/0.5b@0.76 "
    "C#3/0.5b@0.86 G#3/0.5b@0.82 B3/0.5b@0.80 "
) * 10
B_RIQ_75 = (
    "r/0.5b C#4/0.5b@0.82 G#4/0.5b@0.78 r/0.5b "
    "B4/0.5b@0.82 r/0.5b F#4/0.5b@0.80 E4/0.5b@0.78 "
    "r/0.5b G#4/0.5b@0.82 C#5/0.5b@0.84 r/0.5b "
    "B4/0.5b@0.82 G#4/0.5b@0.80 E4/0.5b@0.82 "
) * 10
B_KANJIRA_75 = (
    "C#3/1b@0.86 G#3/0.5b@0.82 r/0.5b "
    "C#3/0.5b@0.84 E3/0.5b@0.80 G#3/1b@0.84 "
    "C#3/1b@0.86 B3/0.5b@0.82 r/0.5b "
    "C#3/0.5b@0.84 G#3/0.5b@0.84 C#4/0.5b@0.82 "
) * 10
B_PAKHAWAJ_75 = (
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
B_SHIM_75 = (
    "r/1b C#4,G#4/1b@0.84 r/1b F#4,C#5/1b@0.82 r/1b B3,F#4/1b@0.84 G#4/0.5b@0.82 B4/0.5b@0.84 C#5/0.5b@0.86 "
    * 10
)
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

# C section: 56 beats (14 bars of 4/4 at 124 bpm) — Drumless F# Minor-9th Silkroad & Folkharp Counterpoint Fugue
C_ARP_56 = (
    "F#3/0.5b@0.80 A3/0.5b@0.74 C#4/0.5b@0.78 G#4/0.5b@0.82 E4/0.5b@0.78 C#4/0.5b@0.74 A3/0.5b@0.74 G#3/0.5b@0.72 "
    "D3/0.5b@0.80 F#3/0.5b@0.74 A3/0.5b@0.78 E4/0.5b@0.80 C#4/0.5b@0.76 A3/0.5b@0.74 F#3/0.5b@0.74 E3/0.5b@0.72 "
) * 7
C_MEL_56 = (
    "C#5/1b@0.78 A4/0.5b@0.74 G#4/0.5b@0.74 F#4/1b@0.76 E4/1b@0.74 "
    "A4/1b@0.78 F#4/0.5b@0.74 E4/0.5b@0.74 D4/1b@0.76 C#4/1b@0.74 "
) * 7
C_DRONE_56 = (
    "F#2,C#3,A3/2b@0.76 E2,B2,G#3/2b@0.74 D2,A2,F#3/2b@0.76 C#2,G#2,E#3/2b@0.74 " * 7
)
C_PAD_56 = (
    "F#3,A3,C#4,E4,G#4/4b@0.72 D3,F#3,A3,C#4,E4/4b@0.70 " * 7
)
C_BASS_56 = (
    "F#1/2b@0.82 C#2/2b@0.78 D2/2b@0.80 C#2/2b@0.78 " * 7
)

tracks = [
    # 1. Preamp UA 610 P-Bass walking 5/4 entering after 20-beat acoustic prelude (beat 20..60), B, C, B', A'
    {
        "name": "preamp_ua610_bass",
        "patch": "preamp-ua610",
        "gain": "-6.0dB",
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
    # 2. Silkroad Santur — Persian 72-string hammered dulcimer A Lydian-Dominant theme in A, C & A'
    {
        "name": "silkroad_santur_theme",
        "patch": "silkroad-santur",
        "gain": "-8.5dB",
        "score": A_MOTIF_60 + rest(75) + C_ARP_56 + rest(111) + A_MOTIF_45,
    },
    # 3. Silkroad Kamancheh — Persian spherical spike fiddle entering after 20b prelude, hushed D & A'
    {
        "name": "silkroad_kamancheh_duet",
        "patch": "silkroad-kamancheh",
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
            + "E4/3b@0.42 r/3b F#4/3b@0.44 r/3b G#4/3b@0.44 r/3b A#4/3b@0.42 r/3b C5/3b@0.40 r/3b G#4/3b@0.38 r/3b "
            + rest(75)
            + A_MOTIF_45
        ),
    },
    # 4. Silkroad Tanbur — Kurdish/Persian sacred mystical drone lute in A, C & A'
    {
        "name": "silkroad_tanbur_drone",
        "patch": "silkroad-tanbur",
        "gain": "-9.5dB",
        "score": A_COMP_60 + rest(75) + C_DRONE_56 + rest(111) + A_COMP_45,
    },
    # 5. Inline Folkharp Clarsach — Celtic brass-wire harp entering after 20b prelude & A'
    {
        "name": "z114_folkharp_clarsach",
        "patch": {"synth": {"layers": [{"type": "folkharp", "folkharp": {"kind": "clarsach", "pluck": 0.72, "shimmer": 0.62, "damp": 0.16, "body": 0.68, "hall": 0.44, "spread": 0.76}}], "amp": "4ms 0 1 300ms"}},
        "gain": "-9.5dB",
        "score": (
            rest(20)
            + (
                "r/1b A3,E4,B4/2b@0.74 r/2b "
                "r/1.5b B3,F#4,D#5/1.5b@0.76 r/2b "
                "r/1.5b C#4,G4,D#5/1.5b@0.76 r/2b "
            ) * 2
            + "r/1b A3,E4,B4/2b@0.74 r/2b r/1.5b G3,D#4,B4/2b@0.74 r/1.5b "
            + rest(242)
            + A_COMP_45
        ),
    },
    # 6. Inline Folkharp Baroqueharp — 17th-c. triple gut harp chords entering after 20b prelude, C & A'
    {
        "name": "z114_folkharp_baroqueharp",
        "patch": {"synth": {"layers": [{"type": "folkharp", "folkharp": {"kind": "baroqueharp", "pluck": 0.56, "shimmer": 0.50, "damp": 0.18, "body": 0.70, "hall": 0.46, "spread": 0.74}}], "amp": "6ms 0 1 320ms"}},
        "gain": "-10.0dB",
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
    # 7. Inline Shimmerbox BigSky — Strymon Cloud/Shimmer velvet hall on Rhodes entering after 20b prelude & A'
    {
        "name": "z114_shimmerbox_bigsky",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes"}}], "amp": "8ms 0 1 280ms"},
            "fx": [{"type": "shimmerbox", "kind": "bigsky", "shimmer": 0.64, "decay": 0.68, "tone": 0.68, "mod_rate": 0.46, "spread": 0.80, "mix": 0.72}],
        },
        "gain": "-9.5dB",
        "score": (
            rest(20)
            + "F#3,A3,C#4,E4/5b@0.70 G3,B3,D#4,F#4/5b@0.72 A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 "
            + "G3,B3,D#4,F#4/5b@0.72 A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 E3,G3,B3,D#4/5b@0.70 "
            + rest(242)
            + A_CHORD_45
        ),
    },
    # 8. Inline Shimmerbox Slo — Walrus Dark/Dream sub-octave wash in A prelude, hushed D & A'
    {
        "name": "z114_shimmerbox_slo",
        "patch": {
            "synth": {"layers": [{"type": "analog", "analog": {"kind": "juno"}}], "amp": "24ms 0 1 360ms"},
            "fx": [{"type": "shimmerbox", "kind": "slo", "shimmer": 0.58, "decay": 0.74, "tone": 0.48, "mod_rate": 0.42, "spread": 0.80, "mix": 0.76}],
        },
        "gain": "-12.5dB",
        "score": A_CHORD_60 + rest(131) + "E3,G#3,B3/18b@0.32 D3,F#3,A#3/18b@0.30 " + rest(75) + A_CHORD_45,
    },
    # 9. Frameperc Ghatam — South Indian terracotta clay pot 5/4 percussion entering after 20b prelude & A'
    {
        "name": "frameperc_ghatam_5_4",
        "patch": "frameperc-ghatam",
        "gain": "-9.5dB",
        "score": (
            rest(20)
            + ("A2/0.5b@0.74 E3/1b@0.72 E3/0.5b@0.68 C#3/0.5b@0.72 G3/1b@0.74 A3/0.5b@0.70 E3/1b@0.70 " * 8)
            + rest(242)
            + A_PERC_45
        ),
    },
    # 10. Frameperc Pakhawaj — North Indian Dhrupad wet-dough barrel bass drum entering after 20b prelude, B, B' & A'
    {
        "name": "frameperc_pakhawaj_bass",
        "patch": "frameperc-pakhawaj",
        "gain": "-8.5dB",
        "score": (
            rest(20)
            + ("A2/2.5b@0.82 E2/2.5b@0.78 " * 8)
            + B_PAKHAWAJ_75
            + rest(92)
            + B_PAKHAWAJ_75
            + ("A2/2.5b@0.82 E2/2.5b@0.78 " * 9)
        ),
    },
    # 11. Frameperc Tombak — Persian carved walnut goblet zarb 15/8 drive in B & exact B'
    {
        "name": "frameperc_tombak_15_8",
        "patch": "frameperc-tombak",
        "gain": "-8.5dB",
        "score": rest(60) + B_TOMBAK_75 + rest(92) + B_TOMBAK_75 + rest(45),
    },
    # 12. Frameperc Riq — Arabic rosewood tambourine with brass zills in B & exact B'
    {
        "name": "frameperc_riq_15_8",
        "patch": "frameperc-riq",
        "gain": "-10.5dB",
        "score": rest(60) + B_RIQ_75 + rest(92) + B_RIQ_75 + rest(45),
    },
    # 13. Frameperc Kanjira — South Indian jackfruit gumki hand drum in B & exact B'
    {
        "name": "frameperc_kanjira_15_8",
        "patch": "frameperc-kanjira",
        "gain": "-9.5dB",
        "score": rest(60) + B_KANJIRA_75 + rest(92) + B_KANJIRA_75 + rest(45),
    },
    # 14. Preamp Portico TR-909 — crisp upper-band air hats in B & exact B'
    {
        "name": "preamp_portico_hats",
        "patch": "preamp-portico",
        "gain": "-6.5dB",
        "score": rest(60) + B_909_75 + rest(92) + B_909_75 + rest(45),
    },
    # 15. Silkroad Cumbus — 1930 Turkish spinning aluminum banjo-oud blazing 15/8 riff in B & exact B'
    {
        "name": "silkroad_cumbus_riff",
        "patch": "silkroad-cumbus",
        "gain": "-9.0dB",
        "score": rest(60) + B_RIFF1_75 + rest(92) + B_RIFF1_75 + rest(45),
    },
    # 16. Inline Folkharp Paraguayan — bright cedar arpa paraguaya counter-riff in B & exact B'
    {
        "name": "z114_folkharp_paraguayan",
        "patch": {"synth": {"layers": [{"type": "folkharp", "folkharp": {"kind": "paraguayan", "pluck": 0.80, "shimmer": 0.64, "damp": 0.16, "body": 0.66, "hall": 0.38, "spread": 0.76}}], "amp": "4ms 0 1 240ms"}},
        "gain": "-9.5dB",
        "score": rest(60) + B_RIFF2_75 + rest(92) + B_RIFF2_75 + rest(45),
    },
    # 17. Inline Shimmerbox Polara — DigiTech Halo angelic choral shimmer on Telecaster in B & exact B'
    {
        "name": "z114_shimmerbox_polara",
        "patch": {
            "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "tele", "pickup": 0.64, "mute": 0.10, "tone": 0.74, "pick": 0.66, "sustain": 0.68, "spread": 0.54}}], "amp": "4ms 0 1 200ms"},
            "fx": [{"type": "shimmerbox", "kind": "polara", "shimmer": 0.66, "decay": 0.62, "tone": 0.72, "mod_rate": 0.50, "spread": 0.80, "mix": 0.68}],
        },
        "gain": "-9.5dB",
        "score": rest(60) + B_COMP_75 + rest(92) + B_COMP_75 + rest(45),
    },
    # 18. Inline Shimmerbox Afterneath — EQD cave-tap swarm on Strat accents in B & exact B'
    {
        "name": "z114_shimmerbox_afterneath",
        "patch": {
            "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "strat", "pickup": 0.44, "mute": 0.08, "tone": 0.72, "pick": 0.58, "sustain": 0.72, "spread": 0.54}}], "amp": "4ms 0 1 220ms"},
            "fx": [{"type": "shimmerbox", "kind": "afterneath", "shimmer": 0.62, "decay": 0.66, "tone": 0.66, "mod_rate": 0.52, "spread": 0.82, "mix": 0.70}],
        },
        "gain": "-10.5dB",
        "score": rest(60) + B_SHIM_75 + rest(92) + B_SHIM_75 + rest(45),
    },
    # 19. Silkroad Rebab — Arab/Malay hollow bowed coconut-shell fiddle singing in C F#m9 fugue
    {
        "name": "silkroad_rebab_fugue",
        "patch": "silkroad-rebab",
        "gain": "-9.5dB",
        "score": rest(135) + C_MEL_56 + rest(156),
    },
    # 20. Inline Folkharp Konghou — Tang-dynasty arched-bridge Chinese silk harp purely in C fugue
    {
        "name": "z114_folkharp_konghou",
        "patch": {"synth": {"layers": [{"type": "folkharp", "folkharp": {"kind": "konghou", "pluck": 0.64, "shimmer": 0.58, "damp": 0.18, "body": 0.68, "hall": 0.46, "spread": 0.76}}], "amp": "5ms 0 1 280ms"}},
        "gain": "-9.0dB",
        "score": rest(135) + C_ARP_56 + rest(156),
    },
    # 21. Inline Folkharp Saung — Burmese classical arched silk boat-harp purely in C & hushed D
    {
        "name": "z114_folkharp_saung",
        "patch": {"synth": {"layers": [{"type": "folkharp", "folkharp": {"kind": "saung", "pluck": 0.52, "shimmer": 0.48, "damp": 0.16, "body": 0.72, "hall": 0.48, "spread": 0.74}}], "amp": "6ms 0 1 320ms"}},
        "gain": "-9.5dB",
        "score": rest(135) + C_MEL_56 + "E4/6b@0.38 r/6b G#4/6b@0.36 r/6b C5/6b@0.36 r/6b " + rest(120),
    },
    # 22. Inline Shimmerbox Mercury7 — Meris Cathedra fifth/octave cathedral on Prophet-5 purely in C
    {
        "name": "z114_shimmerbox_mercury7",
        "patch": {
            "synth": {"layers": [{"type": "analog", "analog": {"kind": "prophet5"}}], "amp": "14ms 0 1 320ms"},
            "fx": [{"type": "shimmerbox", "kind": "mercury7", "shimmer": 0.68, "decay": 0.72, "tone": 0.64, "mod_rate": 0.48, "spread": 0.82, "mix": 0.74}],
        },
        "gain": "-11.0dB",
        "score": rest(135) + C_PAD_56 + rest(156),
    },
    # 23. Hushed E Whole-Tone smooth zero-tremulant sine sanctuary valley purely in D (191..227b @ 66 bpm 6/4)
    {
        "name": "valley_wholetone_sine",
        "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}},
        "gain": "-15.5dB",
        "score": rest(191) + "E2,B2/18b@0.52 D2,A#2/18b@0.48 " + rest(120),
    },
]

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "A Lydian-Dominant Silk-Road Fugue — Silkroad Strings, Classical Hand Drums, Folk Harps & Shimmer Reverbs",
        "track": 8,
        "year": 2026,
        "genre": "Silk-Road 15/8 Fugue & Shimmer Rondo",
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
