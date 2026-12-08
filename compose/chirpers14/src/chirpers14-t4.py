#!/usr/bin/env python3
"""Generate chirpers14-t4 v9: 'Big-Band Horn Sections, MuRF Step-Filters & Virtual Acoustic Modeling' (z97).

Keeps chirpers14-t4's Eb Mixolydian / C Dorian 6-movement 6/8 + 4/4 A-B-C-D-B'-A' rondo arc
while showcasing all 3 newly live z97 engines (all 15 modes):
- 10 new libguard-clean additive patches: bigband-* (x5), murf-* (x5);
- 5 inline vam tracks covering vl1, prophecy, wsa1, vsynth, nordg2;
- grounded by live z96 eprom percussion (dmx, linndrum, sp12) for studio groove punch.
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
# A  (  0.. 60b,  84 bpm 6/8): Warm Brass & Virtual-Acoustic Dawn — Filmbrass bed, Saxsoli melody, VL1 reed solo, MuRF Moog105 pad, V-Synth shimmer
# B  ( 60..132b, 118 bpm 4/4): Memphis Stax & MuRF Step-Filter Funk — Stax horns, Fanfare stabs, Seek-Wah clavinet, Obi-Wah bass, AdrenaLinn guitar, Slicer Juno, Prophecy lead, NordG2 pluck, EPROM kit
# C  (132..192b, 132 bpm 6/8): Balkan Brass & WSA1 Acoustic Dance — Balkan fanfare, Fanfare twin trumpets, WSA1 acoustic chime/mallet, VL1 countermelody, Obi-Wah pulse
# D  (192..240b,  82 bpm 4/4): Symphonic C-Dorian Nocturne — Filmbrass choir, Saxsoli quartet, V-Synth VariPhrase vocal-formant pad, VL1 expressive solo, Moog105 slow shimmer
# B' (240..312b, 118 bpm 4/4): Exact 72-beat return of B Stax/MuRF/Prophecy/NordG2 funk!
# A' (312..360b,  84 bpm 6/8): Clean 48-beat reprise of A Filmbrass/Saxsoli/VL1/Moog105 closing coda

A_FILM_60 = (
    "Eb2,Bb2,G3/12b@0.76 Db2,Ab2,F3/12b@0.74 C2,G2,Eb3/12b@0.74 "
    "Ab1,Eb2,C3/12b@0.76 Bb1,F2,D3/12b@0.74 "
)  # 60b

A_MOOG_60 = (
    "Eb3,G3,Bb3/6b@0.74 Db3,F3,Ab3/6b@0.72 C3,Eb3,G3/6b@0.74 Bb2,D3,F3/6b@0.72 "
    "Eb3,G3,Bb3/6b@0.74 Ab2,C3,Eb3/6b@0.72 Bb2,D3,F3/6b@0.72 Eb3,G3,Bb3/6b@0.74 "
    "Db3,F3,Ab3/6b@0.72 Bb2,D3,F3/6b@0.72 "
)  # 60b

A_SAX_60 = (
    rest(6)
    + "Eb4/2b@0.80 F4/1b@0.78 G4/2b@0.82 Bb4/1b@0.84 C5/3b@0.86 Bb4/3b@0.82 "
    "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
    "Eb4/2b@0.80 G4/1b@0.80 Bb4/2b@0.84 Db5/1b@0.86 C5/3b@0.84 Bb4/3b@0.80 "
    "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.76 Eb4/6b@0.76 "
    "Bb4/3b@0.80 Ab4/3b@0.76 G4/3b@0.74 F4/3b@0.72 "
)  # 60b

A_VL1_60 = (
    rest(12)
    + "Bb4/3b@0.82 C5/1.5b@0.80 Db5/1.5b@0.84 C5/3b@0.82 Bb4/3b@0.78 "
    "G4/3b@0.78 Ab4/3b@0.80 Bb4/6b@0.82 "
    "Eb5/3b@0.84 Db5/1.5b@0.82 C5/1.5b@0.80 Bb4/3b@0.78 Ab4/3b@0.76 "
    "G4/3b@0.76 F4/3b@0.74 Eb4/6b@0.74 "
)  # 60b

# B section: 72 beats (18 bars of 4/4 at 118 bpm)
B_OBI_72 = (
    "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.80 G2/1b@0.84 Ab2/1b@0.84 "
    "Bb2/1b@0.86 r/0.5b Ab2/0.5b@0.80 G2/1b@0.82 F2/1b@0.82 "
) * 9  # 72b

B_STAX_72 = (
    "Eb3,G3,Bb3/0.75b@0.86 r/1.25b Db3,F3,Ab3/0.75b@0.84 r/1.25b "
    "C3,Eb3,G3/1b@0.86 r/1b Bb2,D3,F3/0.75b@0.84 r/1.25b "
) * 9  # 72b

B_FAN_72 = (
    "r/2b Bb4,D5/0.5b@0.86 C5,Eb5/0.5b@0.84 r/1b "
    "r/2.5b Db5,F5/0.5b@0.86 C5,Eb5/0.5b@0.84 Bb4,D5/0.5b@0.82 "
) * 9  # 72b

B_SEEK_72 = (
    "Eb3/0.5b@0.82 G3/0.5b@0.78 Bb3/0.5b@0.84 C4/0.5b@0.80 Db4/0.5b@0.84 C4/0.5b@0.80 Bb3/0.5b@0.82 G3/0.5b@0.78 "
    * 18
)  # 72b

B_ADREN_72 = (
    "Eb4/0.5b@0.80 r/0.5b G4/0.5b@0.82 Bb4/0.5b@0.84 r/0.5b Ab4/0.5b@0.80 G4/0.5b@0.82 F4/0.5b@0.78 "
    * 18
)  # 72b

B_SLICE_72 = (
    "Eb3,Bb3,G4/4b@0.80 Db3,Ab3,F4/4b@0.78 C3,G3,Eb4/4b@0.80 Bb2,F3,D4/4b@0.78 " * 4
    + "Eb3,Bb3,G4/4b@0.80 Bb2,F3,D4/4b@0.78 "
)  # 72b

B_PROPH_72 = (
    "Eb4/0.5b@0.84 F4/0.5b@0.82 G4/1b@0.86 Bb4/0.5b@0.88 C5/0.5b@0.84 Db5/1b@0.88 "
    "C5/0.5b@0.84 Bb4/0.5b@0.82 Ab4/1b@0.84 G4/1b@0.82 F4/1b@0.80 Eb4/1b@0.84 "
) * 9  # 72b

B_NORD_72 = (
    "r/0.5b Eb4/0.5b@0.80 Bb4/0.5b@0.82 G4/0.5b@0.78 r/1b F4/0.5b@0.80 Eb4/0.5b@0.78 " * 18
)  # 72b

B_DMX_72 = "Eb2/1b@0.88 r/1b Eb2/0.5b@0.82 r/1.5b " * 18  # 72b
B_LINN_72 = "r/1b Bb3/0.5b@0.84 r/1.5b Bb3/0.5b@0.82 r/0.5b " * 18  # 72b
B_SP12_72 = "r/0.5b G3/0.5b@0.78 r/0.5b G3/0.5b@0.76 r/1b G3/0.5b@0.80 r/0.5b " * 18  # 72b

tracks = [
    # 1. Bigband Filmbrass — symphonic brass foundation in A, D nocturne, A'
    {
        "name": "bigband_filmbrass_choir",
        "patch": "bigband-filmbrass",
        "gain": "-10.5dB",
        "score": (
            A_FILM_60
            + rest(132)
            + "C2,G2,Eb3/12b@0.78 Bb1,F2,D3/12b@0.76 Ab1,Eb2,C3/12b@0.78 G1,D2,B2/12b@0.76 "
            + rest(72)
            + "Eb2,Bb2,G3/12b@0.76 Db2,Ab2,F3/12b@0.70 C2,G2,Eb3/12b@0.62 Eb2,Bb2,G3/12b@0.48"
        ),
    },
    # 2. Bigband Saxsoli — lush 5-piece jazz sax choir in A, D, A'
    {
        "name": "bigband_saxsoli_melody",
        "patch": "bigband-saxsoli",
        "gain": "-10.0dB",
        "score": (
            A_SAX_60
            + rest(132)
            + "C4/4b@0.80 Eb4/2b@0.78 F4/2b@0.80 G4/4b@0.84 Bb4/4b@0.82 "
            "Ab4/4b@0.80 G4/2b@0.78 F4/2b@0.76 Eb4/4b@0.78 D4/4b@0.76 "
            "C4/4b@0.78 G4/4b@0.80 F4/4b@0.76 Eb4/4b@0.74 "
            + rest(72)
            + "Eb4/2b@0.78 F4/1b@0.76 G4/2b@0.80 Bb4/1b@0.82 C5/3b@0.80 Bb4/3b@0.76 "
            "Ab4/2b@0.72 G4/2b@0.68 F4/2b@0.64 Eb4/6b@0.60 "
            "G4/6b@0.54 F4/6b@0.48 Eb4/12b@0.40"
        ),
    },
    # 3. MuRF Moog105 — 8-band animated resonant filter pad in A, D, A'
    {
        "name": "murf_moog105_pad",
        "patch": "murf-moog105",
        "gain": "-9.5dB",
        "score": (
            A_MOOG_60
            + rest(132)
            + "C3,Eb3,G3/12b@0.76 Bb2,D3,F3/12b@0.74 Ab2,C3,Eb3/12b@0.76 G2,Bb2,D3/12b@0.74 "
            + rest(72)
            + "Eb3,G3,Bb3/12b@0.74 Db3,F3,Ab3/12b@0.68 C3,Eb3,G3/12b@0.60 Eb3,G3,Bb3/12b@0.44"
        ),
    },
    # 4. Inline VAM VL1 — expressive 1994 Yamaha VL1 Virtual Acoustic lead in A, C, D, A'
    {
        "name": "z97_vam_vl1_solo",
        "patch": {
            "synth": {"layers": [{"type": "vam", "vam": {"kind": "vl1", "excite": 0.72, "morph": 0.54, "growl": 0.28, "body": 0.64, "damp": 0.34, "spread": 0.56}}], "amp": "14ms 0 1 220ms"},
        },
        "gain": "-10.5dB",
        "score": (
            A_VL1_60
            + rest(72)
            + ("Eb5/1.5b@0.84 Db5/1.5b@0.80 C5/1.5b@0.82 Bb4/1.5b@0.80 Ab4/1.5b@0.80 G4/1.5b@0.78 F4/1.5b@0.78 Eb4/1.5b@0.80 " * 5)
            + "G4/4b@0.80 Bb4/4b@0.82 C5/8b@0.84 Bb4/4b@0.80 Ab4/4b@0.78 G4/8b@0.76 "
            "F4/4b@0.76 Eb4/4b@0.74 D4/4b@0.72 C4/4b@0.72 "
            + rest(72)
            + "Bb4/3b@0.76 C5/1.5b@0.74 Db5/1.5b@0.76 C5/3b@0.72 Bb4/3b@0.68 "
            "G4/6b@0.62 Ab4/6b@0.58 G4/6b@0.52 F4/6b@0.46 Eb4/12b@0.38"
        ),
    },
    # 5. Inline VAM V-Synth — 2003 Roland VariPhrase vocal-formant pad in A, D, A'
    {
        "name": "z97_vam_vsynth_pad",
        "patch": {
            "synth": {"layers": [{"type": "vam", "vam": {"kind": "vsynth", "excite": 0.62, "morph": 0.64, "growl": 0.24, "body": 0.58, "damp": 0.30, "spread": 0.78}}], "amp": "22ms 0 1 280ms"},
        },
        "gain": "-11.5dB",
        "score": (
            "Eb3,Bb3/12b@0.72 Db3,Ab3/12b@0.70 C3,G3/12b@0.72 Ab2,Eb3/12b@0.70 Bb2,F3/12b@0.70 "
            + rest(132)
            + "C3,G3/12b@0.76 Bb2,F3/12b@0.74 Ab2,Eb3/12b@0.76 G2,D3/12b@0.74 "
            + rest(72)
            + "Eb3,Bb3/12b@0.70 Db3,Ab3/12b@0.62 C3,G3/12b@0.54 Eb3,Bb3/12b@0.40"
        ),
    },
    # 6. MuRF Obi-Wah — 1975 Oberheim VCF rhythmic bass in B, C 6/8 dance, and exact B' return
    {
        "name": "murf_obiwah_bass",
        "patch": "murf-obiwah",
        "gain": "-9.0dB",
        "score": (
            rest(60)
            + B_OBI_72
            + ("Eb2/1.5b@0.86 Bb2/1.5b@0.82 Db2/1.5b@0.84 Ab2/1.5b@0.80 C2/1.5b@0.84 G2/1.5b@0.80 Bb1/1.5b@0.84 F2/1.5b@0.80 " * 5)
            + rest(48)
            + B_OBI_72
            + rest(48)
        ),
    },
    # 7. Bigband Stax — Memphis soul-funk 5-piece horns in B & exact B' return
    {
        "name": "bigband_stax_horns",
        "patch": "bigband-stax",
        "gain": "-10.5dB",
        "score": rest(60) + B_STAX_72 + rest(108) + B_STAX_72 + rest(48),
    },
    # 8. Bigband Fanfare — paired golden twin trumpets in B, C 6/8 dance, and B' return
    {
        "name": "bigband_fanfare_trumpets",
        "patch": "bigband-fanfare",
        "gain": "-11.0dB",
        "score": (
            rest(60)
            + B_FAN_72
            + ("Eb4,G4/1.5b@0.84 F4,Ab4/1.5b@0.82 G4,Bb4/1.5b@0.86 Bb4,Db5/1.5b@0.86 C5,Eb5/3b@0.88 Bb4,Db5/3b@0.84 " * 5)
            + rest(48)
            + B_FAN_72
            + rest(48)
        ),
    },
    # 9. Bigband Balkan — Eastern European brass & clarinet fanfare in C 6/8 dance
    {
        "name": "bigband_balkan_dance",
        "patch": "bigband-balkan",
        "gain": "-10.0dB",
        "score": (
            rest(132)
            + (
                "Eb4/1b@0.86 G4/0.5b@0.82 Ab4/1b@0.84 Bb4/0.5b@0.86 C5/1b@0.88 Bb4/0.5b@0.84 Ab4/1b@0.82 G4/0.5b@0.80 "
                "F4/1b@0.84 G4/0.5b@0.82 Ab4/1b@0.84 G4/0.5b@0.82 F4/1b@0.82 Eb4/0.5b@0.80 D4/1b@0.80 Eb4/0.5b@0.82 "
                * 5
            )
            + rest(168)
        ),
    },
    # 10. Inline VAM WSA1 — 1995 Technics Acoustic Modeling mallet/wood resonator in C 6/8 dance
    {
        "name": "z97_vam_wsa1_dance",
        "patch": {
            "synth": {"layers": [{"type": "vam", "vam": {"kind": "wsa1", "excite": 0.78, "morph": 0.58, "growl": 0.30, "body": 0.70, "damp": 0.30, "spread": 0.72}}], "amp": "4ms 0 1 200ms"},
        },
        "gain": "-10.5dB",
        "score": (
            rest(132)
            + ("Eb4/0.5b@0.82 Bb4/0.5b@0.78 G4/0.5b@0.80 Db5/0.5b@0.84 C5/0.5b@0.80 Bb4/0.5b@0.78 " * 20)
            + rest(168)
        ),
    },
    # 11. MuRF Seek-Wah — 8-step resonant clavinet funk in B & exact B' return
    {
        "name": "murf_seekwah_clav",
        "patch": "murf-seekwah",
        "gain": "-10.5dB",
        "score": rest(60) + B_SEEK_72 + rest(108) + B_SEEK_72 + rest(48),
    },
    # 12. MuRF AdrenaLinn — beat-stepped resonant guitar arp in B & exact B' return
    {
        "name": "murf_adrenalinn_guitar",
        "patch": "murf-adrenalinn",
        "gain": "-10.5dB",
        "score": rest(60) + B_ADREN_72 + rest(108) + B_ADREN_72 + rest(48),
    },
    # 13. MuRF Slicer — Boss SL-20 dual-band stereo harmonic Juno slicer in B & B' return
    {
        "name": "murf_slicer_juno",
        "patch": "murf-slicer",
        "gain": "-8.5dB",
        "score": rest(60) + B_SLICE_72 + rest(108) + B_SLICE_72 + rest(48),
    },
    # 14. Inline VAM Prophecy — 1995 Korg Prophecy MOSS VPM brass-lip lead in B & B' return
    {
        "name": "z97_vam_prophecy_lead",
        "patch": {
            "synth": {"layers": [{"type": "vam", "vam": {"kind": "prophecy", "excite": 0.76, "morph": 0.62, "growl": 0.44, "body": 0.56, "damp": 0.28, "spread": 0.60}}], "amp": "6ms 0 1 180ms"},
        },
        "gain": "-11.5dB",
        "score": rest(60) + B_PROPH_72 + rest(108) + B_PROPH_72 + rest(48),
    },
    # 15. Inline VAM Nord G2 — 2003 Clavia Nord Modular G2 VA+FM Karplus pluck in B & B' return
    {
        "name": "z97_vam_nordg2_pluck",
        "patch": {
            "synth": {"layers": [{"type": "vam", "vam": {"kind": "nordg2", "excite": 0.74, "morph": 0.55, "growl": 0.34, "body": 0.62, "damp": 0.32, "spread": 0.68}}], "amp": "3ms 0 1 180ms"},
        },
        "gain": "-11.5dB",
        "score": rest(60) + B_NORD_72 + rest(108) + B_NORD_72 + rest(48),
    },
    # 16-18. Z96 EPROM rhythm section (DMX kick, LinnDrum snare, SP-12 perc) in B, C, B'
    {
        "name": "eprom_dmx_kick",
        "patch": "eprom-dmx",
        "gain": "-9.5dB",
        "score": (
            rest(60)
            + B_DMX_72
            + ("Eb2/1.5b@0.84 r/1.5b Eb2/1.5b@0.80 r/1.5b " * 10)
            + rest(48)
            + B_DMX_72
            + rest(48)
        ),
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
        "score": (
            rest(60)
            + B_SP12_72
            + ("r/0.5b G3/0.5b@0.78 r/0.5b G3/0.5b@0.76 r/0.5b G3/0.5b@0.80 " * 20)
            + rest(48)
            + B_SP12_72
            + rest(48)
        ),
    },
]

song = {
    "meta": {
        "title": "Big-Band Horn Sections, MuRF Step-Filters & Virtual Acoustic Modeling",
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
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
