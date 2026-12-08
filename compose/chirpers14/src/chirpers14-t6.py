#!/usr/bin/env python3
"""Generate chirpers14-t6 v3: 'B Phrygian Brass Noir — Symphonic Brass, Analog Drum Machines, Hex Guitar Synths & SP-404 DJFX' (z101).

Keeps chirpers14-t6's distinct B Phrygian Dominant 7/4 + 4/4 + 5/8 + 12/8 desert-noir world and
B4-C5-D#5-E5-D#5-C5-B4-A4-G4-F#4-B4 motif while showcasing all 4 newly live z101 engines (all 20 modes):
- 10 new libguard-clean additive patches: orchbrass-* (x5), djfx-* (x5);
- 10 inline drumbox (x5: tr808/tr909/cr78/minipops/dr110) and guitarsynth (x5: gr300/gr500/gr700/synthaxe/vg8) tracks.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (
    pathlib.Path.home() / ".config" / "chirp" / "songs" / "chirpers14-t6.yaml"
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


# 296 beats (~212 s) in B Phrygian Dominant across clear A - B - C - D - B' - A' rondo:
# A  (  0.. 56b,  68 bpm  7/4): Symphonic Brass & SynthAxe Desert Dawn — Lowbrass pedal, Horns6 motif, Wagner Tuba, VinylSim Rhodes, SynthAxe, Mini-Pops 7/4
# B  ( 56..120b,  98 bpm  4/4): Analog Drumbox, Hex Guitar-Synth & SP-404/DJM Dub — TR-808, TR-909, DR-110, GR-300, GR-500, GR-700, Harmon-Mute, Isolator, Spiral, Jet, Cassette404
# C  (120..170b, 116 bpm  5/8): 5/8 British Flugelchoir, CR-78 Bongo & Roland VG-8 Dance
# D  (170..202b,  62 bpm 12/8): Hushed Film-Noir Harmon-Mute & Wagner Tuba Valley (deliberate quiet contrast!)
# B' (202..266b,  98 bpm  4/4): Exact 64-beat return of B!
# A' (266..296b,  68 bpm  7/4): Faithful 30-beat reprise of A closing coda

A_LOW_28 = "B1/7b@0.76 C2/7b@0.74 B1/7b@0.76 A1/7b@0.72 "  # 28b
A_LOW_56 = A_LOW_28 + "G1/7b@0.74 F#1/7b@0.72 C2/7b@0.74 B1/7b@0.72 "  # 56b
A_WAG_28 = "B2,F#3,D#4/7b@0.74 C3,G3,E4/7b@0.72 B2,F#3,D#4/7b@0.74 A2,E3,C4/7b@0.70 "  # 28b
A_WAG_56 = A_WAG_28 + "G2,D3,B3/7b@0.72 F#2,C#3,A3/7b@0.70 C3,G3,E4/7b@0.72 B2,F#3,D#4/7b@0.70 "  # 56b
A_HORNS_28 = (
    "B4/2b@0.80 C5/1.5b@0.78 D#5/1.5b@0.82 E5/2b@0.84 "
    "D#5/2b@0.80 C5/1.5b@0.78 B4/1.5b@0.78 A4/2b@0.76 "
    "G4/2b@0.76 F#4/2b@0.74 B4/3b@0.78 "
    "C5/2b@0.80 D#5/2b@0.82 E5/3b@0.84 "
)  # 28b
A_HORNS_56 = A_HORNS_28 + (
    "F#5/2b@0.84 E5/1.5b@0.80 D#5/1.5b@0.78 C5/2b@0.76 "
    "B4/2b@0.78 A4/2b@0.74 G4/3b@0.74 "
    "F#4/2b@0.72 A4/2b@0.74 B4/3b@0.76 "
    "D#5/2b@0.76 C5/2b@0.74 B4/3b@0.74 "
)  # 56b
A_VINYL_28 = "B2,F#3/7b@0.76 C3,G3/7b@0.74 B2,F#3/7b@0.76 A2,E3/7b@0.72 "  # 28b
A_VINYL_56 = A_VINYL_28 + "G2,D3/7b@0.74 F#2,C#3/7b@0.72 C3,G3/7b@0.74 B2,F#3/7b@0.72 "  # 56b
A_SAX_28 = "B3/1b@0.74 r/1b F#3/1b@0.70 D#4/1b@0.76 r/1b C4/1b@0.72 B3/1b@0.70 " * 4  # 28b
A_SAX_56 = A_SAX_28 * 2  # 56b
A_MPOPS_28 = "B1/1b@0.72 G3/1b@0.66 E5/1b@0.64 G3/1b@0.66 B1/1b@0.70 E5/1b@0.64 G3/1b@0.66 " * 4  # 28b
A_MPOPS_56 = A_MPOPS_28 * 2  # 56b

B_GR500_64 = (
    "B1/1.5b@0.86 r/0.5b B1/1b@0.82 C2/1b@0.84 "
    "B1/1.5b@0.86 r/0.5b A1/1b@0.82 G1/1b@0.84 "
    "F#1/1.5b@0.86 r/0.5b G1/1b@0.82 A1/1b@0.84 "
    "C2/1.5b@0.86 r/0.5b B1/1b@0.82 F#1/1b@0.80 "
) * 4  # 64b
B_GR300_64 = (
    "B3/0.5b@0.84 C4/0.5b@0.82 D#4/1b@0.86 E4/0.5b@0.86 D#4/0.5b@0.82 C4/1b@0.82 "
    "B3/0.5b@0.84 A3/0.5b@0.80 G3/1b@0.82 F#3/1b@0.80 B3/1b@0.84 "
    "C4/0.5b@0.84 D#4/0.5b@0.82 E4/1b@0.86 D#4/1b@0.84 C4/1b@0.82 B3/2b@0.84 "
) * 4  # 64b
B_GR700_64 = "B2,F#3,D#4/4b@0.78 C3,G3,E4/4b@0.76 A2,E3,C4/4b@0.76 B2,F#3,D#4/4b@0.78 " * 4  # 64b
B_HARM_64 = "r/1b B3,D#4,F#4/1b@0.82 r/2b r/1b C4,E4,G4/1b@0.80 r/2b " * 8  # 64b
B_ISO_64 = "B2,F#3/2b@0.80 r/2b C3,G3/2b@0.78 r/2b " * 8  # 64b
B_SPIRAL_64 = "r/0.5b B3/0.5b@0.80 D#4/0.5b@0.78 F#4/0.5b@0.82 r/2b " * 16  # 64b
B_JET_64 = "B3,F#4/4b@0.76 C4,G4/4b@0.74 " * 8  # 64b
B_CASS_64 = "B3/0.5b@0.80 r/0.5b C4/0.5b@0.78 D#4/0.5b@0.82 r/1b B3/0.5b@0.78 r/0.5b " * 16  # 64b

B_808_64 = "B1/1b@0.88 D5/0.5b@0.72 r/0.5b B1/0.5b@0.82 D5/0.5b@0.74 B1/0.5b@0.80 D5/0.5b@0.72 " * 16  # 64b
B_909_64 = "r/1b F#3/0.5b@0.84 r/1.5b F#3/0.5b@0.82 r/0.5b " * 16  # 64b
B_110_64 = "r/1.5b G3/0.5b@0.80 r/1b G3/0.5b@0.78 r/0.5b " * 16  # 64b

tracks = [
    # 1. Orchbrass Lowbrass — 3 Trombones + Bass Trombone + Tuba dark foundation in A, C 5/8, A'
    {
        "name": "orchbrass_lowbrass_pedal",
        "patch": "orchbrass-lowbrass",
        "gain": "-11.5dB",
        "score": (
            A_LOW_56
            + rest(64)
            + ("B1/2b@0.82 C2/1.5b@0.78 B1/1.5b@0.80 G1/2b@0.80 F#1/1.5b@0.78 C2/1.5b@0.78 " * 5)
            + rest(96)
            + A_LOW_28 + "B1/2b@0.66"
        ),
    },
    # 2. Orchbrass Horns6 — 6-player Viennese/Berlin French Horns singing Phrygian motif in A, C 5/8, A'
    {
        "name": "orchbrass_horns6_motif",
        "patch": "orchbrass-horns6",
        "gain": "-9.5dB",
        "score": (
            A_HORNS_56
            + rest(64)
            + ("B4/2b@0.82 C5/1.5b@0.78 D#5/1.5b@0.84 E5/2b@0.84 D#5/1.5b@0.80 C5/1.5b@0.78 " * 5)
            + rest(96)
            + A_HORNS_28 + "B4/2b@0.66"
        ),
    },
    # 3. Orchbrass Wagner Tuba — brooding dark Bayreuth quartet in A, hushed D valley, A'
    {
        "name": "orchbrass_wagnertuba_bed",
        "patch": "orchbrass-wagnertuba",
        "gain": "-9.5dB",
        "score": (
            A_WAG_56
            + rest(114)
            + "B2,F#3,D#4/8b@0.54 G2,D3,B3/8b@0.52 C3,G3,E4/8b@0.52 B2,F#3,D#4/8b@0.50 "
            + rest(64)
            + A_WAG_28 + "B2,F#3,D#4/2b@0.62"
        ),
    },
    # 4. Orchbrass Harmon-Mute — Miles Davis / Gil Evans film-noir brass in B, hushed D solo, B'
    {
        "name": "orchbrass_harmonmute_noir",
        "patch": "orchbrass-harmonmute",
        "gain": "-9.5dB",
        "score": (
            rest(56)
            + B_HARM_64
            + rest(50)
            + "B4/8b@0.56 C5/4b@0.54 D#5/4b@0.56 E5/8b@0.56 B4/8b@0.50 "
            + B_HARM_64
            + rest(30)
        ),
    },
    # 5. Orchbrass Flugelchoir — British symphonic flugelhorn/euphonium velvet choir in C 5/8 dance
    {
        "name": "orchbrass_flugelchoir_58",
        "patch": "orchbrass-flugelchoir",
        "gain": "-9.0dB",
        "score": (
            rest(120)
            + (
                "B3/1b@0.84 C4/1b@0.82 D#4/1b@0.86 E4/1b@0.86 D#4/1b@0.82 "
                "C4/1b@0.82 B3/1b@0.84 A3/1b@0.80 G3/1b@0.80 F#3/1b@0.80 "
                * 5
            )
            + rest(126)
        ),
    },
    # 6. DJFX VinylSim — 2005 SP-404 SX pumping warm Rhodes in A, hushed D, A'
    {
        "name": "djfx_vinylsim_rhodes",
        "patch": "djfx-vinylsim",
        "gain": "-8.0dB",
        "score": (
            A_VINYL_56
            + rest(114)
            + "B2,F#3/16b@0.52 C3,G3/16b@0.48 "
            + rest(64)
            + A_VINYL_28 + "B2,F#3/2b@0.62"
        ),
    },
    # 7. DJFX Isolator — 1970s Bozak/DJM 3-band rotary isolator chords in B & exact B'
    {
        "name": "djfx_isolator_dub",
        "patch": "djfx-isolator",
        "gain": "-10.5dB",
        "score": rest(56) + B_ISO_64 + rest(82) + B_ISO_64 + rest(30),
    },
    # 8. DJFX Spiral — Pioneer DJM-900 pitch-bending spiral echo clavinet in B & B'
    {
        "name": "djfx_spiral_clav",
        "patch": "djfx-spiral",
        "gain": "-10.5dB",
        "score": rest(56) + B_SPIRAL_64 + rest(82) + B_SPIRAL_64 + rest(30),
    },
    # 9. DJFX Jet — through-zero resonant stereo jet flanger Juno in B & B'
    {
        "name": "djfx_jet_juno",
        "patch": "djfx-jet",
        "gain": "-11.5dB",
        "score": rest(56) + B_JET_64 + rest(82) + B_JET_64 + rest(30),
    },
    # 10. DJFX Cassette404 — SP-303/404 crunchy lo-fi tape comp guitar in B & B'
    {
        "name": "djfx_cassette404_guitar",
        "patch": "djfx-cassette404",
        "gain": "-9.5dB",
        "score": rest(56) + B_CASS_64 + rest(82) + B_CASS_64 + rest(30),
    },
    # 11. Inline Guitarsynth SynthAxe — 1985 Holdsworth legato fusion countermelody in A & A'
    {
        "name": "z101_guitarsynth_synthaxe",
        "patch": {
            "synth": {"layers": [{"type": "guitarsynth", "guitarsynth": {"kind": "synthaxe", "cutoff": 0.68, "hex": 0.86, "sweep": 0.56, "res": 0.42, "glide": 0.48, "spread": 0.74}}], "amp": "14ms 0 1 240ms"},
        },
        "gain": "-10.0dB",
        "score": A_SAX_56 + rest(210) + A_SAX_28 + "B3/2b@0.62",
    },
    # 12. Inline Guitarsynth GR-300 — 1980 Roland hex sawtooth dub lead in B & exact B'
    {
        "name": "z101_guitarsynth_gr300",
        "patch": {
            "synth": {"layers": [{"type": "guitarsynth", "guitarsynth": {"kind": "gr300", "cutoff": 0.74, "hex": 0.88, "sweep": 0.50, "res": 0.44, "glide": 0.40, "spread": 0.76}}], "amp": "4ms 0 1 200ms"},
        },
        "gain": "-10.0dB",
        "score": rest(56) + B_GR300_64 + rest(82) + B_GR300_64 + rest(30),
    },
    # 13. Inline Guitarsynth GR-500 — 1977 hex-fuzz octave bass in B & exact B'
    {
        "name": "z101_guitarsynth_gr500",
        "patch": {
            "synth": {"layers": [{"type": "guitarsynth", "guitarsynth": {"kind": "gr500", "cutoff": 0.56, "hex": 0.84, "sweep": 0.44, "res": 0.36, "glide": 0.30, "spread": 0.52}}], "amp": "3ms 0 1 180ms"},
        },
        "gain": "-10.0dB",
        "score": rest(56) + B_GR500_64 + rest(82) + B_GR500_64 + rest(30),
    },
    # 14. Inline Guitarsynth GR-700 — 1984 JX-3P stereo chorus pad in B & B'
    {
        "name": "z101_guitarsynth_gr700",
        "patch": {
            "synth": {"layers": [{"type": "guitarsynth", "guitarsynth": {"kind": "gr700", "cutoff": 0.66, "hex": 0.88, "sweep": 0.46, "res": 0.40, "glide": 0.34, "spread": 0.80}}], "amp": "10ms 0 1 240ms"},
        },
        "gain": "-11.5dB",
        "score": rest(56) + B_GR700_64 + rest(82) + B_GR700_64 + rest(30),
    },
    # 15. Inline Guitarsynth VG-8 — 1995 COSM bowed/12-string shimmer in C 5/8 & hushed D
    {
        "name": "z101_guitarsynth_vg8",
        "patch": {
            "synth": {"layers": [{"type": "guitarsynth", "guitarsynth": {"kind": "vg8", "cutoff": 0.72, "hex": 0.86, "sweep": 0.52, "res": 0.44, "glide": 0.38, "spread": 0.82}}], "amp": "8ms 0 1 260ms"},
        },
        "gain": "-10.5dB",
        "score": (
            rest(120)
            + ("B4/0.5b@0.80 F#4/0.5b@0.76 D#4/0.5b@0.78 C5/0.5b@0.82 B4/0.5b@0.78 " * 20)
            + "B3,F#4/16b@0.50 C4,G4/16b@0.48 "
            + rest(94)
        ),
    },
    # 16. Inline Drumbox Mini-Pops 7 — 1966 Jarre soft analog brush/woodblock in A & A'
    {
        "name": "z101_drumbox_minipops",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "minipops", "snappy": 0.58, "tone": 0.54, "drive": 0.24, "decay": 0.48, "accent": 0.42, "spread": 0.64}}], "amp": "1ms 0 1 160ms"},
        },
        "gain": "-12.0dB",
        "score": A_MPOPS_56 + rest(210) + A_MPOPS_28 + "B1/2b@0.54",
    },
    # 17. Inline Drumbox TR-808 — 1980 bridged-T booming sub-kick & metallic hat in B & B'
    {
        "name": "z101_drumbox_tr808",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr808", "snappy": 0.70, "tone": 0.56, "drive": 0.34, "decay": 0.64, "accent": 0.62, "spread": 0.62}}], "amp": "1ms 0 1 200ms"},
        },
        "gain": "-8.5dB",
        "score": rest(56) + B_808_64 + rest(82) + B_808_64 + rest(30),
    },
    # 18. Inline Drumbox TR-909 — 1983 punchy snare in B & B'
    {
        "name": "z101_drumbox_tr909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909", "snappy": 0.76, "tone": 0.66, "drive": 0.38, "decay": 0.52, "accent": 0.58, "spread": 0.68}}], "amp": "1ms 0 1 180ms"},
        },
        "gain": "-10.0dB",
        "score": rest(56) + B_909_64 + rest(82) + B_909_64 + rest(30),
    },
    # 19. Inline Drumbox DR-110 — 1983 Boss 4-burst analog handclap in B & B'
    {
        "name": "z101_drumbox_dr110",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "dr110", "snappy": 0.78, "tone": 0.62, "drive": 0.42, "decay": 0.50, "accent": 0.56, "spread": 0.70}}], "amp": "1ms 0 1 180ms"},
        },
        "gain": "-11.0dB",
        "score": rest(56) + B_110_64 + rest(82) + B_110_64 + rest(30),
    },
    # 20. Inline Drumbox CR-78 — 1978 CompuRhythm warm hollow bongo & metallic beat in C 5/8 dance
    {
        "name": "z101_drumbox_cr78",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "cr78", "snappy": 0.68, "tone": 0.60, "drive": 0.30, "decay": 0.54, "accent": 0.54, "spread": 0.68}}], "amp": "1ms 0 1 180ms"},
        },
        "gain": "-9.5dB",
        "score": (
            rest(120)
            + ("B1/1b@0.84 G3/0.5b@0.76 D5/0.5b@0.74 G3/1b@0.80 B1/1b@0.82 D5/1b@0.74 " * 10)
            + rest(126)
        ),
    },
]

song = {
    "meta": {
        "title": "B Phrygian Brass Noir — Symphonic Brass, Analog Drum Machines, Hex Guitar Synths & SP-404 DJFX",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 68,  "meter": "7/4"},
        {"at": "56b",  "bpm": 98,  "meter": "4/4"},
        {"at": "120b", "bpm": 116, "meter": "5/8"},
        {"at": "170b", "bpm": 62,  "meter": "12/8"},
        {"at": "202b", "bpm": 98,  "meter": "4/4"},
        {"at": "266b", "bpm": 68,  "meter": "7/4"},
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
print(f"Wrote {OUT} ({len(tracks)} tracks, 296 beats)")
