#!/usr/bin/env python3
"""Generate chirpers14-t4 v10: 'Solo Concert Strings, Flagship Analog Polysynths, Acoustic Amp Feedback & Oil-Can Echoes' (z100).

Keeps chirpers14-t4's Eb Mixolydian / C Dorian 6-movement 6/8 + 4/4 A-B-C-D-B'-A' rondo arc
while showcasing all 4 newly live z100 engines (all 20 modes):
- 15 new libguard-clean additive patches: solostrings-* (x5), freqout-* (x5), polysynth-* (x5);
- 5 inline oilcan tracks (telray, cooper, wire, tube, mercury), grounded by clean EPROM percussion in B/B'.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (
    pathlib.Path.home() / ".config" / "chirp" / "songs" / "chirpers14-t4.yaml"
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


# 360 beats (~216 s) in Eb Mixolydian / C Dorian across clear A - B - C - D - B' - A' rondo:
# A  (  0.. 60b,  84 bpm 6/8): Cremona & Jupiter-8 Dawn — Goffriller Cello, Stradivarius motif, Viola, Jupiter-8, Polysix, FreqOut Second
# B  ( 60..132b, 118 bpm 4/4): Memorymoog, Chroma, FreqOut & Oil-Can Funk — Memorymoog bass, Chroma hook, Matrix-12 chords, FreqOut Natural/Sub/Fifth/BossDF2, Tel-Ray/Cooper/Wire oil-can echoes, EPROM pocket
# C  (132..192b, 132 bpm 6/8): Virtuosic Spiccato, Col Legno & Acoustic-Tube/Mercury 6/8 Scherzo
# D  (192..240b,  82 bpm 4/4): Hushed C-Dorian Chamber Nocturne (deliberate quiet contrast!)
# B' (240..312b, 118 bpm 4/4): Exact 72-beat reprise of B funk!
# A' (312..360b,  84 bpm 6/8): Warm 48-beat closing dawn coda

A_CELLO_48 = "Eb2/6b@0.76 Bb1/6b@0.74 Db2/6b@0.74 Ab1/6b@0.74 C2/6b@0.74 G1/6b@0.72 Ab1/6b@0.76 Bb1/6b@0.74 "  # 48b
A_CELLO_60 = A_CELLO_48 + "Eb2/6b@0.76 Bb1/6b@0.74 "  # 60b
A_STRAD_48 = (
    "Eb4/2b@0.80 F4/1b@0.78 G4/2b@0.82 Bb4/1b@0.84 C5/3b@0.86 Bb4/3b@0.82 "
    "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
    "Eb4/2b@0.80 G4/1b@0.80 Bb4/2b@0.84 Db5/1b@0.86 C5/3b@0.84 Bb4/3b@0.80 "
    "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.76 Eb4/6b@0.76 "
)  # 48b
A_STRAD_60 = A_STRAD_48 + "Bb4/3b@0.80 Ab4/3b@0.76 G4/3b@0.76 F4/3b@0.74 "  # 60b
A_VIOLA_48 = (
    "Bb3/3b@0.76 C4/3b@0.76 Db4/3b@0.78 C4/3b@0.76 "
    "Bb3/3b@0.76 C4/1.5b@0.74 Db4/1.5b@0.78 C4/3b@0.76 Bb3/3b@0.74 "
    "G3/3b@0.74 Ab3/3b@0.76 Bb3/6b@0.78 "
    "Eb4/3b@0.78 Db4/1.5b@0.76 C4/1.5b@0.74 Bb3/3b@0.74 Eb3/3b@0.72 "
)  # 48b
A_VIOLA_60 = A_VIOLA_48 + "G3/3b@0.74 F3/3b@0.72 Eb3/6b@0.72 "  # 60b
A_JUP_48 = (
    "Eb3,G3,Bb3/6b@0.74 Db3,F3,Ab3/6b@0.72 C3,Eb3,G3/6b@0.74 Bb2,D3,F3/6b@0.72 "
    "Eb3,G3,Bb3/6b@0.74 Ab2,C3,Eb3/6b@0.72 Bb2,D3,F3/6b@0.72 Eb3,G3,Bb3/6b@0.74 "
)  # 48b
A_JUP_60 = A_JUP_48 + "Db3,F3,Ab3/6b@0.72 Bb2,D3,F3/6b@0.72 "  # 60b
A_POLY_48 = "Eb3,Bb3/12b@0.74 Db3,Ab3/12b@0.72 C3,G3/12b@0.74 Ab2,Eb3/12b@0.72 "  # 48b
A_POLY_60 = A_POLY_48 + "Bb2,F3/12b@0.72 "  # 60b
A_FQ2_48 = "Eb4/12b@0.68 Db4/12b@0.66 C4/12b@0.68 Ab3/12b@0.66 "  # 48b
A_FQ2_60 = A_FQ2_48 + "Bb3/12b@0.64 "  # 60b

# B section: 72 beats (18 bars of 4/4 at 118 bpm)
B_MEM_72 = (
    "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.80 G2/1b@0.84 Ab2/1b@0.84 "
    "Bb2/1b@0.86 r/0.5b Ab2/0.5b@0.80 G2/1b@0.82 F2/1b@0.82 "
) * 9  # 72b
B_CHROMA_72 = (
    "Eb4/0.5b@0.84 F4/0.5b@0.82 G4/1b@0.86 Bb4/0.5b@0.88 C5/0.5b@0.84 Db5/1b@0.88 "
    "C5/0.5b@0.84 Bb4/0.5b@0.82 Ab4/1b@0.84 G4/1b@0.82 F4/1b@0.80 Eb4/1b@0.84 "
) * 9  # 72b
B_MAT_72 = (
    "Eb3,G3,Bb3/0.75b@0.82 r/1.25b Db3,F3,Ab3/0.75b@0.80 r/1.25b "
    "C3,Eb3,G3/1b@0.82 r/1b Bb2,D3,F3/0.75b@0.80 r/1.25b "
) * 9  # 72b
B_FQ_NAT_72 = (
    "Eb3/2b@0.82 G3/1b@0.80 Bb3/1b@0.84 C4/2b@0.84 Bb3/2b@0.80 " * 9
)  # 72b
B_FQ_SUB_72 = "Eb2/2b@0.82 Db2/2b@0.80 C2/2b@0.80 Bb1/2b@0.78 " * 9  # 72b
B_FQ_FIFTH_72 = (
    "r/2b Bb4/1b@0.82 C5/1b@0.84 r/2b Db5/1b@0.84 Bb4/1b@0.80 " * 9
)  # 72b
B_FQ_DF2_72 = (
    "r/1b G4/1.5b@0.80 r/1.5b Ab4/1.5b@0.80 r/2.5b " * 9
)  # 72b
B_TELRAY_72 = (
    "Eb3/0.5b@0.80 G3/0.5b@0.76 Bb3/0.5b@0.82 C4/0.5b@0.78 Db4/0.5b@0.82 C4/0.5b@0.78 Bb3/0.5b@0.80 G3/0.5b@0.76 "
    * 18
)  # 72b
B_COOPER_72 = (
    "r/0.5b Eb4/0.5b@0.78 Bb4/0.5b@0.80 G4/0.5b@0.76 r/1b F4/0.5b@0.78 Eb4/0.5b@0.76 " * 18
)  # 72b
B_WIRE_72 = "Eb3,Bb3/1.5b@0.78 r/2.5b Db3,Ab3/1.5b@0.76 r/2.5b " * 9  # 72b

B_DMX_72 = "Eb2/1b@0.88 r/1b Eb2/0.5b@0.82 r/1.5b " * 18  # 72b
B_LINN_72 = "r/1b Bb3/0.5b@0.84 r/1.5b Bb3/0.5b@0.82 r/0.5b " * 18  # 72b
B_SP12_72 = "r/0.5b G3/0.5b@0.78 r/0.5b G3/0.5b@0.76 r/1b G3/0.5b@0.80 r/0.5b " * 18  # 72b

tracks = [
    # 1. Solostrings Cello — 1700 Goffriller cello pedal in A, hushed D, A'
    {
        "name": "solostrings_cello_anchor",
        "patch": "solostrings-cello",
        "gain": "-9.5dB",
        "score": (
            A_CELLO_60
            + rest(132)
            + "C2/12b@0.54 Bb1/12b@0.52 Ab1/12b@0.52 G1/12b@0.50 "
            + rest(72)
            + A_CELLO_48
        ),
    },
    # 2. Solostrings Strad — 1715 Cremona Stradivarius violin in A, C 6/8 scherzo, A'
    {
        "name": "solostrings_strad_motif",
        "patch": "solostrings-strad",
        "gain": "-9.5dB",
        "score": (
            A_STRAD_60
            + rest(72)
            + ("Eb5/1.5b@0.84 Db5/1.5b@0.80 C5/1.5b@0.82 Bb4/1.5b@0.80 Ab4/1.5b@0.80 G4/1.5b@0.78 F4/1.5b@0.78 Eb4/1.5b@0.80 " * 5)
            + rest(120)
            + A_STRAD_48
        ),
    },
    # 3. Solostrings Viola — 1690 Venetian alto viola in A, hushed D solo, A'
    {
        "name": "solostrings_viola_nocturne",
        "patch": "solostrings-viola",
        "gain": "-10.0dB",
        "score": (
            A_VIOLA_60
            + rest(132)
            + "C4/4b@0.58 Eb4/2b@0.56 F4/2b@0.58 G4/4b@0.62 Bb4/4b@0.60 "
            "Ab4/4b@0.58 G4/2b@0.56 F4/2b@0.54 Eb4/4b@0.54 D4/4b@0.52 "
            "C4/4b@0.54 G4/4b@0.56 F4/4b@0.52 Eb4/4b@0.48 "
            + rest(72)
            + A_VIOLA_48
        ),
    },
    # 4. Solostrings Spiccato — virtuosic bouncing off-the-string 6/8 scherzo ostinato in C
    {
        "name": "solostrings_spiccato_scherzo",
        "patch": "solostrings-spiccato",
        "gain": "-10.0dB",
        "score": (
            rest(132)
            + ("Eb4/0.5b@0.84 Bb4/0.5b@0.80 G4/0.5b@0.82 Db5/0.5b@0.86 C5/0.5b@0.82 Bb4/0.5b@0.80 " * 20)
            + rest(168)
        ),
    },
    # 5. Solostrings Col Legno — rhythmic wood-stick film-score pulse in C 6/8 scherzo
    {
        "name": "solostrings_collegno_pulse",
        "patch": "solostrings-collegno",
        "gain": "-10.5dB",
        "score": (
            rest(132)
            + (
                "Eb4/1b@0.84 G4/0.5b@0.80 Ab4/1b@0.82 Bb4/0.5b@0.84 C5/1b@0.86 Bb4/0.5b@0.82 Ab4/1b@0.80 G4/0.5b@0.78 "
                "F4/1b@0.82 G4/0.5b@0.80 Ab4/1b@0.82 G4/0.5b@0.80 F4/1b@0.80 Eb4/0.5b@0.78 D4/1b@0.78 Eb4/0.5b@0.80 "
                * 5
            )
            + rest(168)
        ),
    },
    # 6. Polysynth Jupiter-8 — glossy 1981 X-MOD pad in A & A'
    {
        "name": "polysynth_jupiter8_pad",
        "patch": "polysynth-jupiter8",
        "gain": "-10.0dB",
        "score": (
            A_JUP_60
            + rest(252)
            + A_JUP_48
        ),
    },
    # 7. Polysynth Polysix — warm SSM2044 + BBD Ensemble velvet bed in A, hushed D, A'
    {
        "name": "polysynth_polysix_bed",
        "patch": "polysynth-polysix",
        "gain": "-10.5dB",
        "score": (
            A_POLY_60
            + rest(132)
            + "C3,Eb3,G3/12b@0.50 Bb2,D3,F3/12b@0.48 Ab2,C3,Eb3/12b@0.50 G2,Bb2,D3/12b@0.48 "
            + rest(72)
            + A_POLY_48
        ),
    },
    # 8. Polysynth Memorymoog — massive 3-VCO transistor-ladder bass in B, C 6/8, and exact B'
    {
        "name": "polysynth_memorymoog_bass",
        "patch": "polysynth-memorymoog",
        "gain": "-9.0dB",
        "score": (
            rest(60)
            + B_MEM_72
            + ("Eb2/1.5b@0.86 Bb2/1.5b@0.82 Db2/1.5b@0.84 Ab2/1.5b@0.80 C2/1.5b@0.84 G2/1.5b@0.80 Bb1/1.5b@0.84 F2/1.5b@0.80 " * 5)
            + rest(48)
            + B_MEM_72
            + rest(48)
        ),
    },
    # 9. Polysynth Chroma — 1982 Rhodes Chroma hard-sync/ring-mod hook in B & exact B'
    {
        "name": "polysynth_chroma_hook",
        "patch": "polysynth-chroma",
        "gain": "-11.5dB",
        "score": rest(60) + B_CHROMA_72 + rest(108) + B_CHROMA_72 + rest(48),
    },
    # 10. Polysynth Matrix-12 — 1985 Oberheim multimode stabs in B & exact B'
    {
        "name": "polysynth_matrix12_stabs",
        "patch": "polysynth-matrix12",
        "gain": "-11.0dB",
        "score": rest(60) + B_MAT_72 + rest(108) + B_MAT_72 + rest(48),
    },
    # 11. FreqOut Natural — 2017 pitch-tracked amp feedback lead in B & B'
    {
        "name": "freqout_natural_lead",
        "patch": "freqout-natural",
        "gain": "-10.0dB",
        "score": rest(60) + B_FQ_NAT_72 + rest(108) + B_FQ_NAT_72 + rest(48),
    },
    # 12. FreqOut Sub — Santana/Gary Moore warm sub-harmonic feedback bass in B & B'
    {
        "name": "freqout_sub_warm",
        "patch": "freqout-sub",
        "gain": "-10.5dB",
        "score": rest(60) + B_FQ_SUB_72 + rest(108) + B_FQ_SUB_72 + rest(48),
    },
    # 13. FreqOut Fifth — Hendrix/Gilmour +19 st musical twelfth feedback in B & B'
    {
        "name": "freqout_fifth_riff",
        "patch": "freqout-fifth",
        "gain": "-11.5dB",
        "score": rest(60) + B_FQ_FIFTH_72 + rest(108) + B_FQ_FIFTH_72 + rest(48),
    },
    # 14. FreqOut Second — shoegaze upper-harmonic feedback halo in A, hushed D, A'
    {
        "name": "freqout_second_halo",
        "patch": "freqout-second",
        "gain": "-11.5dB",
        "score": (
            A_FQ2_60
            + rest(132)
            + "C4/12b@0.46 Bb3/12b@0.44 Ab3/12b@0.46 G3/12b@0.44 "
            + rest(72)
            + A_FQ2_48
        ),
    },
    # 15. FreqOut Boss DF-2 — 1985 Super Feedbacker sustain lead in B & B'
    {
        "name": "freqout_bossdf2_sustain",
        "patch": "freqout-bossdf2",
        "gain": "-12.0dB",
        "score": rest(60) + B_FQ_DF2_72 + rest(108) + B_FQ_DF2_72 + rest(48),
    },
    # 16. Inline Oilcan Tel-Ray — 1960 syrupy electrostatic oil-can echo on clavinet in B & B'
    {
        "name": "z100_oilcan_telray",
        "patch": {
            "synth": {"layers": [{"type": "struck", "struck": {"kind": "clavinet", "strike_pos": 0.24, "hardness": 0.72, "pickup": 0.56, "damper": 0.24, "mech": 0.30, "decay": 1.2}}], "amp": "3ms 0 1 180ms"},
            "fx": [{"type": "oilcan", "kind": "telray", "time_ms": 165.0, "feedback": 0.54, "wobble": 0.62, "tone": 0.52, "spread": 0.80, "mix": 0.52}],
        },
        "gain": "-11.0dB",
        "score": rest(60) + B_TELRAY_72 + rest(108) + B_TELRAY_72 + rest(48),
    },
    # 17. Inline Oilcan Cooper — 1971 UREI Cooper Time Cube acoustic hose slapback in B & B'
    {
        "name": "z100_oilcan_cooper",
        "patch": {
            "synth": {"layers": [{"type": "guitar", "guitar": {"kind": "electric", "pickup": 0.52, "body": 0.50}}], "amp": "3ms 0 1 180ms"},
            "fx": [{"type": "oilcan", "kind": "cooper", "time_ms": 48.0, "feedback": 0.36, "wobble": 0.28, "tone": 0.64, "spread": 0.88, "mix": 0.55}],
        },
        "gain": "-11.5dB",
        "score": rest(60) + B_COOPER_72 + rest(108) + B_COOPER_72 + rest(48),
    },
    # 18. Inline Oilcan Wire — 1949 Webster-Chicago stainless wire echo on Rhodes in B & B'
    {
        "name": "z100_oilcan_wire",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes"}}], "amp": "4ms 0 1 200ms"},
            "fx": [{"type": "oilcan", "kind": "wire", "time_ms": 140.0, "feedback": 0.48, "wobble": 0.52, "tone": 0.46, "spread": 0.72, "mix": 0.52}],
        },
        "gain": "-11.5dB",
        "score": rest(60) + B_WIRE_72 + rest(108) + B_WIRE_72 + rest(48),
    },
    # 19. Inline Oilcan Tube — 1956 coiled acoustic-pipe delay on vibes in C 6/8 scherzo
    {
        "name": "z100_oilcan_tube",
        "patch": {
            "synth": {"layers": [{"type": "bar", "bar": {"kind": "vibraphone"}}], "amp": "3ms 0 1 260ms"},
            "fx": [{"type": "oilcan", "kind": "tube", "time_ms": 190.0, "feedback": 0.52, "wobble": 0.40, "tone": 0.56, "spread": 0.82, "mix": 0.55}],
        },
        "gain": "-10.5dB",
        "score": (
            rest(132)
            + ("Eb4,G4/1.5b@0.82 F4,Ab4/1.5b@0.80 G4,Bb4/1.5b@0.84 Bb4,Db5/1.5b@0.84 C5,Eb5/3b@0.86 Bb4,Db5/3b@0.82 " * 5)
            + rest(168)
        ),
    },
    # 20. Inline Oilcan Mercury — 1951 ultrasonic piezoelectric mercury waveguide in C 6/8 scherzo
    {
        "name": "z100_oilcan_mercury",
        "patch": {
            "synth": {"layers": [{"type": "bar", "bar": {"kind": "celesta"}}], "amp": "2ms 0 1 240ms"},
            "fx": [{"type": "oilcan", "kind": "mercury", "time_ms": 120.0, "feedback": 0.56, "wobble": 0.58, "tone": 0.68, "spread": 0.86, "mix": 0.56}],
        },
        "gain": "-11.0dB",
        "score": (
            rest(132)
            + ("Eb5/3b@0.78 Db5/3b@0.76 C5/3b@0.76 Bb4/3b@0.78 " * 5)
            + rest(168)
        ),
    },
    # 21..23. Clean EPROM drums anchoring B / B' funk pocket
    {
        "name": "eprom_dmx_kick",
        "patch": "eprom-dmx",
        "gain": "-9.5dB",
        "score": rest(60) + B_DMX_72 + rest(108) + B_DMX_72 + rest(48),
    },
    {
        "name": "eprom_linndrum_snare",
        "patch": "eprom-linndrum",
        "gain": "-10.5dB",
        "score": rest(60) + B_LINN_72 + rest(108) + B_LINN_72 + rest(48),
    },
    {
        "name": "eprom_sp12_perc",
        "patch": "eprom-sp12",
        "gain": "-11.5dB",
        "score": rest(60) + B_SP12_72 + rest(108) + B_SP12_72 + rest(48),
    },
]

song = {
    "meta": {
        "title": "Solo Concert Strings, Flagship Analog Polysynths, Acoustic Amp Feedback & Oil-Can Echoes",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 84,  "meter": "6/8"},
        {"at": "60b",  "bpm": 118, "meter": "4/4"},
        {"at": "132b", "bpm": 132, "meter": "6/8"},
        {"at": "192b", "bpm": 82,  "meter": "4/4"},
        {"at": "240b", "bpm": 118, "meter": "4/4"},
        {"at": "312b", "bpm": 84,  "meter": "6/8"},
    ],
    "tail": "2.8s",
    "master": {
        "fx": [
            {"type": "gain", "gain": "+2.6dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
