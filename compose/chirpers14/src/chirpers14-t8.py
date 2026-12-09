#!/usr/bin/env python3
"""Generate chirpers14-t8 v1: 'A Lydian-Dominant Tokyo Acid-Jazz, 5/4 Chamber Nocturne & 15/8 Anatolian Breakbeat' (z106).

Built for Harry's request for two additional Demo Tape slots completely different from t1-t6 (and t7)
in style, key, meter, form, and instrument/FX demands:
- Keys: A Lydian Dominant (A-B-C#-D#-E-F#-G), C# Dorian-Mixolydian, F# Minor-9th, E Whole-Tone / Maj7#11.
- Form: 347-beat (~187 s) 6-movement 5/4 + 15/8 + 4/4 + 6/4 A-B-C-D-B'-A' rondo:
  - A  (  0.. 60b, 102 bpm 5/4):  Tokyo Acid-Jazz Noir — walking Drawmer P-Bass, Uni-Vibe ES-335,
    LFO-swept Vox846 & Q-Zone Rhodes, Concert Cimbalom jazz-vibes motif, SPL brushed 5/4 ride.
  - B  ( 60..135b, 144 bpm 15/8): 15/8 (4+4+4+3) Asymmetric Math-Funk Breakbeat — SSL Listen-Mic &
    SPL smashed drums, NY-Comp timbales, Crybaby & WH10 funk guitars, SonicMax clavinet, Yangqin &
    Baglama unison runs, Darkglass bass (EXACT 75b reprise in B').
  - C  (135..191b, 124 bpm 4/4):  Drumless F# Minor-9th Neo-Baroque Acoustic Counterpoint Fugue —
    GML-8200 Martin D-28, OM-28 & Blanca flamenco guitars, Bandura, Kantele, Psaltery, Maag EQ4 Air
    Rhodes, Morley optical bass.
  - D  (191..227b,  66 bpm 6/4):  Hushed E Whole-Tone / Maj7#11 Midnight Chamber Nocturne —
    smooth Baxandall sine halo + sparse Kantele & Massive Passive chords.
  - B' (227..302b, 144 bpm 15/8): Exact 75-beat reprise of B.
  - A' (302..347b, 102 bpm 5/4):  Faithful 45-beat Tokyo Acid-Jazz closing coda.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (
    pathlib.Path.home() / ".config" / "chirp" / "songs" / "chirpers14-t8.yaml"
)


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
A_BASS_BAR = "A1/1b@0.82 C#2/1b@0.78 D#2/1b@0.80 E2/1b@0.82 G2/1b@0.80 "  # 5b
A_BASS_45 = (
    "A1/1b@0.82 C#2/1b@0.78 D#2/1b@0.80 E2/1b@0.82 G2/1b@0.80 "
    "F#1/1b@0.80 A1/1b@0.78 B1/1b@0.80 C#2/1b@0.82 E2/1b@0.78 "
    "G1/1b@0.82 B1/1b@0.78 D#2/1b@0.80 E2/1b@0.82 F#2/1b@0.78 "
) * 3  # 45b
A_BASS_60 = A_BASS_45 + (
    "A1/1b@0.82 C#2/1b@0.78 D#2/1b@0.80 E2/1b@0.82 G2/1b@0.80 "
    "F#1/1b@0.80 A1/1b@0.78 B1/1b@0.80 C#2/1b@0.82 E2/1b@0.78 "
    "E1/2b@0.82 G1/1.5b@0.80 B1/1.5b@0.80 "
)  # 60b

A_MOTIF_45 = (
    "A4/1.5b@0.84 C#5/1b@0.82 D#5/1.5b@0.86 E5/1b@0.84 "
    "G5/2b@0.86 F#5/1.5b@0.82 E5/1.5b@0.80 "
    "D#5/1.5b@0.82 C#5/1b@0.80 B4/1.5b@0.82 A4/1b@0.78 "
    "E4/2b@0.80 G4/1.5b@0.82 A4/1.5b@0.80 "
    "C#5/1.5b@0.84 D#5/1b@0.84 F#5/1.5b@0.86 E5/1b@0.82 "
    "G5/2b@0.86 E5/1.5b@0.82 D#5/1.5b@0.80 "
    "C#5/1.5b@0.82 B4/1b@0.80 A4/1.5b@0.82 G4/1b@0.78 "
    "A4/2b@0.82 C#5/1.5b@0.80 E5/1.5b@0.78 "
    "D#5/1.5b@0.82 B4/1.5b@0.80 A4/2b@0.78 "
)  # 45b
A_MOTIF_60 = A_MOTIF_45 + (
    "E5/1.5b@0.82 D#5/1b@0.80 C#5/1.5b@0.82 B4/1b@0.78 "
    "G4/2b@0.80 B4/1.5b@0.82 C#5/1.5b@0.80 "
    "E5/2.5b@0.82 D#5/2.5b@0.78 "
)  # 60b

A_CHORD_45 = (
    "A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 G3,B3,D#4,F#4/5b@0.72 " * 3
)  # 45b
A_VOX_45 = (
    "r/1.5b C#4,G4,D#5/1.5b@0.76 r/2b "
    "r/1b A3,E4,B4/2b@0.74 r/2b "
    "r/1.5b B3,F#4,D#5/1.5b@0.76 r/2b "
) * 3  # 45b
A_VOX_60 = A_VOX_45 + (
    "r/1.5b C#4,G4,D#5/1.5b@0.76 r/2b "
    "r/1b A3,E4,B4/2b@0.74 r/2b "
    "r/1.5b G3,D#4,B4/2b@0.74 r/1.5b "
)  # 60b

A_RIDE_45 = (
    "C2/0.5b@0.74 F#5/1b@0.72 F#5/0.5b@0.68 D2/0.5b@0.72 F#5/1b@0.74 A#5/0.5b@0.70 F#5/1b@0.70 "
    * 9
)  # 45b
A_RIDE_60 = A_RIDE_45 + (
    "C2/0.5b@0.74 F#5/1b@0.72 F#5/0.5b@0.68 D2/0.5b@0.72 F#5/1b@0.74 A#5/0.5b@0.70 F#5/1b@0.70 "
    * 3
)  # 60b

# B section: 75 beats = 10 bars of 15/8 (each bar = 7.5 quarter beats = 2 + 2 + 2 + 1.5!)
B_DRUM909_75 = (
    "C2/0.5b@0.90 F#5/0.5b@0.80 D2/0.5b@0.86 F#5/0.5b@0.78 "
    "C2/0.5b@0.88 F#5/0.5b@0.82 D2/0.5b@0.88 A#5/0.5b@0.80 "
    "C2/0.5b@0.90 F#5/0.5b@0.80 D2/0.5b@0.86 F#5/0.5b@0.78 "
    "C2/0.5b@0.88 D2/0.5b@0.86 A#5/0.5b@0.84 "
) * 10  # 75b
B_DRUM808_75 = (
    "C#1/1b@0.88 r/1b C#1/0.5b@0.84 D2/1b@0.84 r/0.5b "
    "C#1/1b@0.86 D2/1b@0.86 C#1/0.5b@0.82 F#5/0.5b@0.80 D2/0.5b@0.86 "
) * 10  # 75b
B_TIMB_75 = (
    "C#3/0.5b@0.84 G#3/0.5b@0.80 C#4/0.5b@0.86 r/0.5b "
    "B3/0.5b@0.82 C#4/0.5b@0.84 E3/1b@0.80 "
    "C#3/0.5b@0.84 G#3/0.5b@0.80 B3/0.5b@0.84 r/0.5b "
    "C#4/0.5b@0.86 G#3/0.5b@0.82 E4/0.5b@0.86 "
) * 10  # 75b
B_BASS_75 = (
    "C#1/1b@0.88 r/0.5b E1/0.5b@0.84 F#1/1b@0.86 G#1/1b@0.86 "
    "B1/1b@0.88 A#1/0.5b@0.84 G#1/0.5b@0.84 F#1/0.5b@0.84 E1/0.5b@0.84 B0/0.5b@0.86 "
) * 10  # 75b
B_CLAV_75 = (
    "C#3,E3,G#3,B3/0.75b@0.84 r/0.25b C#3,E3,G#3/0.5b@0.78 r/0.5b "
    "F#3,A#3,C#4/1b@0.82 r/1b "
    "B2,D#3,F#3,A3/0.75b@0.84 r/0.25b B2,D#3,F#3/0.5b@0.78 r/0.5b "
    "G#2,B2,D#3/0.75b@0.84 r/0.25b C#3,E3,G#3/0.5b@0.84 "
) * 10  # 75b
B_WAH_GTR_75 = (
    "C#4/0.5b@0.86 E4/0.5b@0.82 F#4/0.5b@0.86 G#4/0.5b@0.88 "
    "B4/0.5b@0.88 A#4/0.5b@0.84 G#4/0.5b@0.86 F#4/0.5b@0.82 "
    "E4/0.5b@0.84 F#4/0.5b@0.84 G#4/0.5b@0.88 B4/0.5b@0.86 "
    "C#5/0.5b@0.90 B4/0.5b@0.86 G#4/0.5b@0.84 "
) * 10  # 75b
B_WH10_75 = (
    "r/1b C#4,G#4/1b@0.84 r/1b F#4,C#5/1b@0.82 r/1b B3,F#4/1b@0.84 G#4/0.5b@0.82 B4/0.5b@0.84 C#5/0.5b@0.86 "
    * 10
)  # 75b
B_RUN_75 = (
    "C#5/0.5b@0.82 B4/0.5b@0.78 G#4/0.5b@0.80 F#4/0.5b@0.78 "
    "E4/0.5b@0.80 G#4/0.5b@0.82 B4/0.5b@0.84 C#5/0.5b@0.86 "
    "E5/0.5b@0.86 D#5/0.5b@0.82 C#5/0.5b@0.84 B4/0.5b@0.80 "
    "G#4/0.5b@0.82 F#4/0.5b@0.80 E4/0.5b@0.82 "
) * 10  # 75b

# C section: 56 beats (14 bars of 4/4 at 124 bpm) — Drumless F# Minor-9th Neo-Baroque Acoustic Counterpoint Fugue!
C_D28_56 = (
    "F#3/0.5b@0.80 A3/0.5b@0.74 C#4/0.5b@0.78 G#4/0.5b@0.82 E4/0.5b@0.78 C#4/0.5b@0.74 A3/0.5b@0.74 G#3/0.5b@0.72 "
    "D3/0.5b@0.80 F#3/0.5b@0.74 A3/0.5b@0.78 E4/0.5b@0.80 C#4/0.5b@0.76 A3/0.5b@0.74 F#3/0.5b@0.74 E3/0.5b@0.72 "
) * 7  # 56b
C_BANDURA_56 = (
    "F#2,C#3,A3/2b@0.76 E2,B2,G#3/2b@0.74 D2,A2,F#3/2b@0.76 C#2,G#2,E#3/2b@0.74 " * 7
)  # 56b
C_KANTELE_56 = (
    "C#5/1b@0.78 A4/0.5b@0.74 G#4/0.5b@0.74 F#4/1b@0.76 E4/1b@0.74 "
    "A4/1b@0.78 F#4/0.5b@0.74 E4/0.5b@0.74 D4/1b@0.76 C#4/1b@0.74 "
) * 7  # 56b
C_PSALT_56 = (
    "r/1b F#5/1b@0.74 E5/1b@0.72 C#5/1b@0.74 "
    "r/1b E5/1b@0.74 D5/1b@0.72 B4/1b@0.72 "
) * 7  # 56b
C_MORLEY_56 = (
    "F#1/2b@0.84 C#2/2b@0.80 D2/2b@0.82 C#2/2b@0.80 " * 7
)  # 56b
C_MAAG_56 = (
    "F#3,A3,C#4,E4,G#4/4b@0.72 D3,F#3,A3,C#4,E4/4b@0.70 " * 7
)  # 56b

tracks = [
    # 1. Transbox Drawmer — Tokyo Acid-Jazz walking P-Bass in A & A'
    {
        "name": "transbox_drawmer_jazzbass",
        "patch": "transbox-drawmer",
        "gain": "-6.5dB",
        "score": A_BASS_60 + rest(242) + A_BASS_45,
    },
    # 2. Cimbalom Concert — Jazz-vibes A Lydian Dominant theme in A, sparse hushed D nocturne, A'
    {
        "name": "cimbalom_jazz_lead",
        "patch": "cimbalom-cimbalom",
        "gain": "-8.5dB",
        "score": (
            A_MOTIF_60
            + rest(131)
            + "E4/3b@0.42 r/3b F#4/3b@0.44 r/3b G#4/3b@0.44 r/3b A#4/3b@0.42 r/3b "
            "C5/3b@0.40 r/3b G#4/3b@0.38 r/3b "
            + rest(75)
            + A_MOTIF_45
        ),
    },
    # 3. Mastereq Massive — Manley Massive Passive velvety chords entering bar 6 (beat 25) of A, sparse D, & A'
    {
        "name": "mastereq_massive_noir",
        "patch": "mastereq-massive",
        "gain": "-10.5dB",
        "score": (
            rest(25)
            + "F#3,A3,C#4,E4/5b@0.70 G3,B3,D#4,F#4/5b@0.72 "
            + "A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 G3,B3,D#4,F#4/5b@0.72 "
            + "E3,G3,B3,D#4/10b@0.70 "
            + rest(131)
            + "E3,G#3,B3,D#4/12b@0.40 F#3,A#3,C4,E4/12b@0.38 E3,G#3,C4,D#4/12b@0.36 "
            + rest(75)
            + A_CHORD_45
        ),
    },
    # 4. Inline Vibepedal Uni-Vibe ES-335 jazz chords in A & A'
    {
        "name": "z104_vibepedal_es335_jazz",
        "patch": {
            "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "es335", "pickup": 0.24, "mute": 0.06, "tone": 0.62, "pick": 0.46, "sustain": 0.78, "spread": 0.56}}], "amp": "8ms 0 1 260ms"},
            "fx": [{"type": "vibepedal", "kind": "univibe", "rate": 0.34, "depth": 0.62, "tone": 0.60, "throb": 0.68, "spread": 0.72, "mix": 0.74}],
        },
        "gain": "-10.5dB",
        "score": A_VOX_60 + rest(242) + A_VOX_45,
    },
    # 5. Inline Wahbox Vox846 LFO-swept vocal Rhodes comps in A & A'
    {
        "name": "z106_wahbox_vox846_jazz",
        "lfo": {"wah": "sine rate=0.35Hz"},
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes"}}], "amp": "10ms 0 1 260ms"},
            "fx": [{"type": "wahbox", "kind": "vox846", "pedal": {"value": 0.52, "mod": [{"src": "lfo.wah", "amount": 0.28}]}, "q": 0.58, "drive": 0.28, "range": 0.70, "spread": 0.70, "mix": 0.76}],
        },
        "gain": "-10.0dB",
        "score": A_VOX_60 + rest(242) + A_VOX_45,
    },
    # 6. Transbox SPL TR-909 — crisp 5/4 jazz ride in A/A' + blistering 15/8 breakbeat in B & exact B'
    {
        "name": "transbox_spl_drums",
        "patch": "transbox-spl",
        "gain": "-6.0dB",
        "score": A_RIDE_60 + B_DRUM909_75 + rest(92) + B_DRUM909_75 + A_RIDE_45,
    },
    # 7. Transbox ListenMic TR-808 — SSL room-smashed 15/8 breakbeat sub/snare in B & exact B'
    {
        "name": "transbox_listenmic_break",
        "patch": "transbox-listenmic",
        "gain": "-7.5dB",
        "score": rest(60) + B_DRUM808_75 + rest(92) + B_DRUM808_75 + rest(45),
    },
    # 8. Transbox NYComp Timbales — 15/8 Anatolian/Afrobeat syncopation in B & exact B'
    {
        "name": "transbox_nycomp_15_8",
        "patch": "transbox-nycomp",
        "gain": "-9.0dB",
        "score": rest(60) + B_TIMB_75 + rest(92) + B_TIMB_75 + rest(45),
    },
    # 9. Inline Bassamp Darkglass B7K — snarling 15/8 math-funk bass in B & exact B'
    {
        "name": "z104_bassamp_darkglass_15_8",
        "patch": {
            "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "walbass"}}], "amp": "3ms 0 1 180ms"},
            "fx": [{"type": "bassamp", "kind": "darkglass", "drive": 0.62, "tone": 0.74, "punch": 0.78, "cab": 0.64, "spread": 0.44, "mix": 0.90}],
        },
        "gain": "-6.5dB",
        "score": rest(60) + B_BASS_75 + rest(92) + B_BASS_75 + rest(45),
    },
    # 10. Mastereq SonicMax — hyper-crisp BBE phase-aligned 15/8 clavinet in B & exact B'
    {
        "name": "mastereq_sonicmax_15_8",
        "patch": "mastereq-sonicmax",
        "gain": "-9.5dB",
        "score": rest(60) + B_CLAV_75 + rest(92) + B_CLAV_75 + rest(45),
    },
    # 11. Transbox Envelope Telecaster — stinging 15/8 riff in B & exact B'
    {
        "name": "transbox_envelope_15_8",
        "patch": "transbox-envelope",
        "gain": "-9.5dB",
        "score": rest(60) + B_WAH_GTR_75 + rest(92) + B_WAH_GTR_75 + rest(45),
    },
    # 12. Inline Wahbox Crybaby — LFO-swept Red Fasel funk Strat in B & exact B'
    {
        "name": "z106_wahbox_crybaby_15_8",
        "lfo": {"wah": "sine rate=1.10Hz"},
        "patch": {
            "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "strat", "pickup": 0.64, "mute": 0.14, "tone": 0.82, "pick": 0.74, "sustain": 0.58, "spread": 0.54}}], "amp": "3ms 0 1 170ms"},
            "fx": [{"type": "wahbox", "kind": "crybaby", "pedal": {"value": 0.54, "mod": [{"src": "lfo.wah", "amount": 0.36}]}, "q": 0.66, "drive": 0.44, "range": 0.80, "spread": 0.68, "mix": 0.88}],
        },
        "gain": "-10.0dB",
        "score": rest(60) + B_WAH_GTR_75 + rest(92) + B_WAH_GTR_75 + rest(45),
    },
    # 13. Inline Wahbox WH10 — screaming op-amp wah Prophet-5 stabs in B & exact B'
    {
        "name": "z106_wahbox_wh10_15_8",
        "lfo": {"wah": "sine rate=1.35Hz"},
        "patch": {
            "synth": {"layers": [{"type": "analog", "analog": {"kind": "prophet5", "cutoff": 0.78, "res": 0.24, "drive": 0.28, "spread": 0.52}}], "amp": "4ms 0 1 170ms"},
            "fx": [{"type": "wahbox", "kind": "wh10", "pedal": {"value": 0.56, "mod": [{"src": "lfo.wah", "amount": 0.34}]}, "q": 0.70, "drive": 0.46, "range": 0.84, "spread": 0.70, "mix": 0.86}],
        },
        "gain": "-10.5dB",
        "score": rest(60) + B_WH10_75 + rest(92) + B_WH10_75 + rest(45),
    },
    # 14. Cimbalom Yangqin — high-speed bamboo-hammered 15/8 Anatolian run in B & exact B'
    {
        "name": "cimbalom_yangqin_15_8",
        "patch": "cimbalom-yangqin",
        "gain": "-9.5dB",
        "score": rest(60) + B_RUN_75 + rest(92) + B_RUN_75 + rest(45),
    },
    # 15. Ragastring Baglama — Anatolian long-neck saz unison drive in B & exact B'
    {
        "name": "ragastring_baglama_15_8",
        "patch": "ragastring-baglama",
        "gain": "-10.5dB",
        "score": rest(60) + B_RUN_75 + rest(92) + B_RUN_75 + rest(45),
    },
    # 16. Mastereq GML 8200 Martin D-28 — F#m9 Neo-Baroque fugue lead purely in C
    {
        "name": "mastereq_gml8200_fugue",
        "patch": "mastereq-gml8200",
        "gain": "-9.0dB",
        "score": rest(135) + C_D28_56 + rest(156),
    },
    # 17. Cimbalom Bandura — Ukrainian 65-string harp-lute counterpoint purely in C
    {
        "name": "cimbalom_bandura_fugue",
        "patch": "cimbalom-bandura",
        "gain": "-9.5dB",
        "score": rest(135) + C_BANDURA_56 + rest(156),
    },
    # 18. Cimbalom Kantele — Finnish birch kantele upper voice purely in C
    {
        "name": "cimbalom_kantele_fugue",
        "patch": "cimbalom-kantele",
        "gain": "-9.5dB",
        "score": rest(135) + C_KANTELE_56 + rest(156),
    },
    # 19. Cimbalom Psaltery — Medieval spruce psaltery shimmer purely in C
    {
        "name": "cimbalom_psaltery_fugue",
        "patch": "cimbalom-psaltery",
        "gain": "-10.5dB",
        "score": rest(135) + C_PSALT_56 + rest(156),
    },
    # 20. Mastereq Maag EQ4 — 40 kHz Air Band Rhodes harmonic canopy purely in C
    {
        "name": "mastereq_maag_fugue",
        "patch": "mastereq-maag",
        "gain": "-10.0dB",
        "score": rest(135) + C_MAAG_56 + rest(156),
    },
    # 21. Inline Wahbox Morley — clean optical bass pedal foundation purely in C
    {
        "name": "z106_wahbox_morley_fugue",
        "lfo": {"wah": "sine rate=0.45Hz"},
        "patch": {
            "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "4ms 0 1 200ms"},
            "fx": [{"type": "wahbox", "kind": "morley", "pedal": {"value": 0.46, "mod": [{"src": "lfo.wah", "amount": 0.22}]}, "q": 0.48, "drive": 0.26, "range": 0.58, "spread": 0.50, "mix": 0.78}],
        },
        "gain": "-8.0dB",
        "score": rest(135) + C_MORLEY_56 + rest(156),
    },
    # 22. Inline Wahbox Q-Zone — vocal formant shimmer accents purely in C
    {
        "name": "z106_wahbox_qzone_fugue",
        "lfo": {"wah": "sine rate=0.38Hz"},
        "patch": {
            "synth": {"layers": [{"type": "acguitar", "acguitar": {"kind": "blanca", "pickpos": 0.32, "mute": 0.0, "body": 0.72, "pick": 0.68, "sustain": 0.66, "spread": 0.64}}], "amp": "4ms 0 1 220ms"},
            "fx": [{"type": "wahbox", "kind": "qzone", "pedal": {"value": 0.52, "mod": [{"src": "lfo.wah", "amount": 0.26}]}, "q": 0.62, "drive": 0.30, "range": 0.74, "spread": 0.72, "mix": 0.80}],
        },
        "gain": "-10.5dB",
        "score": rest(135) + C_KANTELE_56 + rest(156),
    },
    # 23. Hushed E Whole-Tone / Maj7#11 Baxandall sine midnight nocturne halo in D (zero-tremulant stillness)
    {
        "name": "mastereq_baxandall_nocturne",
        "patch": {
            "synth": {"layers": [{"type": "osc", "wave": "sine"}], "amp": "70ms 0 1 560ms"},
            "fx": [{"type": "mastereq", "kind": "baxandall", "low": 0.60, "mid": 0.44, "air": 0.26, "drive": 0.14, "spread": 0.54, "mix": 0.86}],
        },
        "gain": "-14.5dB",
        "score": rest(191) + "E2,B2/12b@0.52 F#2,C3/12b@0.50 E2,B2/12b@0.48 " + rest(120),
    },
]

song = {
    "meta": {
        "title": "A Lydian-Dominant Tokyo Acid-Jazz, 5/4 Chamber Nocturne & 15/8 Anatolian Breakbeat",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 102, "meter": "5/4"},
        {"at": "60b",  "bpm": 144, "meter": "15/8"},
        {"at": "135b", "bpm": 124, "meter": "4/4"},
        {"at": "191b", "bpm": 66,  "meter": "6/4"},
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
