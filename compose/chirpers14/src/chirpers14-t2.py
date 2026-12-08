#!/usr/bin/env python3
"""Generate chirpers14-t2 v18: 'Electric Basses, Studio ADT Doubling, Tapped Stick & Casio Phase-Distortion' (z99).

Keeps chirpers14-t2's D minor world, 6-movement 4/4 + 126 bpm 3/4 waltz A-B-C-D-B'-A' rondo arc,
and signature D4-F4-G4-A4-C5-A4-G4-F4 motif while showcasing all 4 newly live z99 engines (all 20 modes):
- 10 new libguard-clean additive patches: ebass-* (x5), adt-* (x5);
- 10 inline tapstick (x5) and czsynth (x5) tracks, supported by clean EPROM percussion in B/B'.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (
    pathlib.Path.home() / ".config" / "chirp" / "songs" / "chirpers14-t2.yaml"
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


# 324 beats (~201.6 s) in D minor across clear A - B - C - D - B' - A' rondo:
# A  (  0.. 56b,  76 bpm 4/4): Warm dawn — Hofner bass, Abbey Road ADT guitar motif, Tight ADT pad, Overdub choir, Sustainer halo
# B  ( 56..116b, 114 bpm 4/4): Slap-funk & Casio PD drive — StingRay, P-Bass, Rick 4001, Sunslap clav, Quad synth, Chapman Stick, Bass VI, CZ-101, CZ-5000 res, HT-700, EPROM pocket
# C  (116..176b, 126 bpm 3/4): Psychedelic 3/4 Waltz — Wal Mk1 bass, Rickenbacker 360/12 jangle, Coral Sitar melody, CZ-1 ring bells, VZ-1 glass, Tight ADT
# D  (176..232b,  92 bpm 4/4): Hushed midnight nocturne — soft Hofner, Overdub choir, Sustainer solo, VZ-1 glass (deliberate quiet contrast!)
# B' (232..288b, 114 bpm 4/4): Exact 56-beat reprise of B funk/PD groove
# A' (288..324b,  76 bpm 4/4): Warm reprise of A dawn fading cleanly to silence

A_BASS = "D2/8b@0.76 C2/8b@0.74 Bb1/8b@0.74 A1/8b@0.72 D2/8b@0.76 G1/8b@0.74 A1/8b@0.72 "  # 56b
B_STING = (
    "D2/0.75b@0.86 r/0.25b D3/0.5b@0.82 r/0.5b F2/1b@0.84 G2/0.5b@0.82 A2/0.5b@0.84 "
    "C2/0.75b@0.84 r/0.25b C3/0.5b@0.80 r/0.5b Bb1/1b@0.82 A1/1b@0.82 "
) * 7  # 56b
B_PBASS = "D1/2b@0.82 F1/2b@0.80 C1/2b@0.80 Bb1/1b@0.78 A1/1b@0.78 " * 7  # 56b
B_RICK = (
    "r/1b D3/0.5b@0.82 F3/0.5b@0.80 G3/1b@0.84 r/1b "
    "r/1b C3/0.5b@0.80 E3/0.5b@0.78 G3/1b@0.82 r/1b "
) * 7  # 56b
B_SUNSLAP = (
    "D3,F3,A3/0.75b@0.84 r/0.25b D3,F3,A3/0.5b@0.76 r/0.5b C3,E3,G3/1b@0.82 r/1b "
    "Bb2,D3,F3/0.75b@0.84 r/0.25b Bb2,D3,F3/0.5b@0.76 r/0.5b A2,C3,E3/1b@0.82 r/1b "
) * 7  # 56b
B_QUAD = "D3,A3,F4/2b@0.78 r/2b Bb2,F3,D4/2b@0.76 r/2b " * 7  # 56b
B_CHAPMAN = (
    "D2/0.5b@0.82 A3/0.5b@0.80 F4/0.5b@0.82 D4/0.5b@0.78 G2/0.5b@0.80 D4/0.5b@0.78 Bb3/1b@0.80 "
    "C2/0.5b@0.80 G3/0.5b@0.78 E4/0.5b@0.80 C4/0.5b@0.78 A2/0.5b@0.80 E4/0.5b@0.78 C#4/1b@0.80 "
) * 7  # 56b
B_BASSVI = "D2/1b@0.80 r/1b F2/0.5b@0.78 G2/0.5b@0.78 A2/1b@0.82 C2/1b@0.78 r/1b Bb1/1b@0.78 A1/1b@0.78 " * 7  # 56b
B_CZ101 = (
    "D4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 A4/0.5b@0.88 C5/0.5b@0.84 A4/1b@0.82 "
    "G4/0.5b@0.82 F4/0.5b@0.80 E4/1b@0.82 D4/1b@0.84 r/1b "
    "F4/0.5b@0.84 G4/0.5b@0.82 A4/1b@0.86 Bb4/1b@0.86 A4/1b@0.82 "
) * 4 + "D4/1b@0.84 F4/1b@0.82 G4/1b@0.84 A4/1b@0.86 C5/1b@0.84 A4/1b@0.80 G4/1b@0.78 F4/1b@0.76 "  # 56b
B_CZRES = (
    "D3/0.5b@0.78 A3/0.5b@0.76 F4/0.5b@0.80 A3/0.5b@0.76 G3/0.5b@0.78 Bb3/0.5b@0.76 D4/0.5b@0.80 Bb3/0.5b@0.76 "
    "C3/0.5b@0.78 G3/0.5b@0.76 E4/0.5b@0.80 G3/0.5b@0.76 A2/0.5b@0.78 E3/0.5b@0.76 C4/0.5b@0.80 E3/0.5b@0.76 "
) * 7  # 56b
B_HT700 = "r/1.5b D3,F3,A3/0.5b@0.80 r/2b r/1.5b Bb2,D3,F3/0.5b@0.78 r/2b " * 7  # 56b

B_DMX = "D2/1b@0.86 r/1b D2/0.5b@0.80 r/1.5b " * 14  # 56b
B_LINN = "r/1b G3/0.5b@0.84 r/1.5b G3/0.5b@0.82 r/0.5b " * 14  # 56b
B_SP12 = "r/0.5b E3/0.5b@0.76 r/0.5b E3/0.5b@0.74 r/1b E3/0.5b@0.78 r/0.5b " * 14  # 56b

tracks = [
    # 1. Ebass Hofner 500/1 — warm hollow bass in A, hushed D, and A' coda
    {
        "name": "ebass_hofner_dawn",
        "patch": "ebass-hofner",
        "gain": "-9.5dB",
        "score": (
            A_BASS
            + rest(120)
            + "D2/8b@0.54 C2/8b@0.52 Bb1/8b@0.52 A1/8b@0.50 D2/8b@0.54 G1/8b@0.52 A1/8b@0.50 "
            + rest(56)
            + "D2/8b@0.72 C2/8b@0.66 Bb1/8b@0.60 D2/12b@0.44"
        ),
    },
    # 2. Ebass StingRay — punchy active slap/pop funk bass in B and exact B' return
    {
        "name": "ebass_stingray_funk",
        "patch": "ebass-stingray",
        "gain": "-10.0dB",
        "score": rest(56) + B_STING + "D2/2b@0.82 A1/2b@0.80 " + rest(116) + B_STING + rest(36),
    },
    # 3. Ebass P-Bass — Motown flatwound low-end sub foundation in B and B'
    {
        "name": "ebass_pbass_pocket",
        "patch": "ebass-pbass",
        "gain": "-11.0dB",
        "score": rest(56) + B_PBASS + rest(120) + B_PBASS + rest(36),
    },
    # 4. Ebass Rickenbacker 4001 — stereo Rick-O-Sound upper bass riff in B and B'
    {
        "name": "ebass_rick4001_growl",
        "patch": "ebass-rick4001",
        "gain": "-12.0dB",
        "score": rest(56) + B_RICK + rest(120) + B_RICK + rest(36),
    },
    # 5. Ebass Wal Mk1 — resonant studio walking bass in C 3/4 waltz
    {
        "name": "ebass_walbass_waltz",
        "patch": "ebass-walbass",
        "gain": "-9.5dB",
        "score": (
            rest(116)
            + ("D2/1.5b@0.82 A2/1.5b@0.78 F2/1.5b@0.80 C2/1.5b@0.78 Bb1/1.5b@0.80 F2/1.5b@0.78 A1/1.5b@0.80 E2/1.5b@0.76 " * 5)
            + rest(148)
        ),
    },
    # 6. ADT Abbey Road — varispeed electric guitar singing D4-F4-G4-A4-C5-A4-G4-F4 motif in A & A'
    {
        "name": "adt_abbey_motif",
        "patch": "adt-abbey",
        "gain": "-8.0dB",
        "score": (
            rest(8)
            + "D4/2b@0.82 F4/1b@0.80 G4/1b@0.82 A4/2b@0.86 C5/1b@0.84 A4/1b@0.82 "
            "G4/2b@0.80 F4/2b@0.78 D4/4b@0.76 "
            "F4/2b@0.80 G4/1b@0.80 A4/1b@0.82 D5/2b@0.86 C5/2b@0.82 "
            "Bb4/2b@0.80 A4/2b@0.78 G4/2b@0.76 A4/6b@0.74 "
            + rest(232)
            + "D4/2b@0.80 F4/1b@0.78 G4/1b@0.80 A4/2b@0.84 C5/1b@0.82 A4/1b@0.78 "
            "G4/2b@0.74 F4/2b@0.70 D4/4b@0.64 "
            "F4/2b@0.60 G4/2b@0.56 A4/4b@0.50 F4/4b@0.44 D4/8b@0.38"
        ),
    },
    # 7. ADT Tight — phase-safe Juno pad in A, C waltz, and A'
    {
        "name": "adt_tight_pad",
        "patch": "adt-tight",
        "gain": "-9.5dB",
        "score": (
            "D3,A3,F4/8b@0.76 C3,G3,E4/8b@0.74 Bb2,F3,D4/8b@0.74 A2,E3,C4/8b@0.72 "
            "D3,A3,F4/8b@0.78 G2,D3,Bb3/8b@0.76 A2,E3,C4/8b@0.74 "
            + rest(60)
            + ("D3,F3,A3/3b@0.74 C3,E3,G3/3b@0.72 Bb2,D3,F3/3b@0.74 A2,C3,E3/3b@0.72 " * 5)
            + rest(112)
            + "D3,A3,F4/8b@0.74 C3,G3,E4/8b@0.68 Bb2,F3,D4/8b@0.60 D3,A3,F4/12b@0.42"
        ),
    },
    # 8. ADT Overdub — loose human choral overdub halo in A, hushed D, and A'
    {
        "name": "adt_overdub_choir",
        "patch": "adt-overdub",
        "gain": "-10.5dB",
        "score": (
            "D4,A4/16b@0.70 Bb3,F4/16b@0.68 D4,A4/16b@0.70 A3,E4/8b@0.66 "
            + rest(120)
            + "D4,A4/16b@0.52 G3,D4/16b@0.50 Bb3,F4/16b@0.50 A3,E4/8b@0.48 "
            + rest(56)
            + "D4,A4/16b@0.66 Bb3,F4/8b@0.56 D4,A4/12b@0.40"
        ),
    },
    # 9. ADT Sunslap — 1954 Sun Studio slapback clavinet funk comps in B and B'
    {
        "name": "adt_sunslap_clav",
        "patch": "adt-sunslap",
        "gain": "-11.0dB",
        "score": rest(56) + B_SUNSLAP + rest(120) + B_SUNSLAP + rest(36),
    },
    # 10. ADT Quad — 4-take stereo quad-tracked Prophet-5 chords in B and B'
    {
        "name": "adt_quad_chords",
        "patch": "adt-quad",
        "gain": "-12.0dB",
        "score": rest(56) + B_QUAD + rest(120) + B_QUAD + rest(36),
    },
    # 11. Inline Tapstick Sustainer — Fernandes magnetic driver sustain in A, hushed D solo, and A'
    {
        "name": "z99_tapstick_sustainer",
        "patch": {
            "synth": {"layers": [{"type": "tapstick", "tapstick": {"kind": "sustainer", "tap": 0.35, "pickup": 0.62, "sustain": 0.85, "decay": 0.82, "bite": 0.28, "spread": 0.72}}], "amp": "22ms 0 1 320ms"},
        },
        "gain": "-10.5dB",
        "score": (
            "A4/16b@0.66 F4/16b@0.64 G4/16b@0.66 E4/8b@0.62 "
            + rest(120)
            + "D4/4b@0.62 F4/2b@0.60 G4/2b@0.64 A4/6b@0.66 r/2b "
            "C5/4b@0.64 A4/2b@0.60 G4/2b@0.58 F4/4b@0.56 D4/4b@0.54 "
            "F4/4b@0.58 G4/4b@0.60 A4/4b@0.62 G4/4b@0.56 F4/4b@0.54 D4/8b@0.50 "
            + rest(56)
            + "A4/12b@0.62 F4/12b@0.54 D4/12b@0.40"
        ),
    },
    # 12. Inline Tapstick Chapman — 1974 Chapman Stick two-hand tapped lines in B and B'
    {
        "name": "z99_tapstick_chapman",
        "patch": {
            "synth": {"layers": [{"type": "tapstick", "tapstick": {"kind": "chapman", "tap": 0.78, "pickup": 0.68, "sustain": 0.56, "decay": 0.66, "bite": 0.34, "spread": 0.84}}], "amp": "3ms 0 1 180ms"},
        },
        "gain": "-11.5dB",
        "score": rest(56) + B_CHAPMAN + rest(120) + B_CHAPMAN + rest(36),
    },
    # 13. Inline Tapstick Bass VI — 1961 Fender Bass VI tic-tac doubling in B and B'
    {
        "name": "z99_tapstick_bassvi",
        "patch": {
            "synth": {"layers": [{"type": "tapstick", "tapstick": {"kind": "bassvi", "tap": 0.72, "pickup": 0.74, "sustain": 0.45, "decay": 0.60, "bite": 0.40, "spread": 0.52}}], "amp": "3ms 0 1 180ms"},
        },
        "gain": "-12.5dB",
        "score": rest(56) + B_BASSVI + rest(120) + B_BASSVI + rest(36),
    },
    # 14. Inline Tapstick Rick12 — 1964 Rickenbacker 360/12 octave jangle in C 3/4 waltz
    {
        "name": "z99_tapstick_rick12",
        "patch": {
            "synth": {"layers": [{"type": "tapstick", "tapstick": {"kind": "rick12", "tap": 0.66, "pickup": 0.80, "sustain": 0.74, "decay": 0.72, "bite": 0.30, "spread": 0.82}}], "amp": "3ms 0 1 220ms"},
        },
        "gain": "-10.0dB",
        "score": (
            rest(116)
            + ("D4/1b@0.82 F4/1b@0.78 A4/1b@0.84 G4/1b@0.80 F4/1b@0.78 E4/1b@0.78 " * 10)
            + rest(148)
        ),
    },
    # 15. Inline Tapstick Coral Sitar — 1967 Danelectro buzz-bridge psychedelic melody in C 3/4 waltz
    {
        "name": "z99_tapstick_coralsitar",
        "patch": {
            "synth": {"layers": [{"type": "tapstick", "tapstick": {"kind": "coralsitar", "tap": 0.62, "pickup": 0.72, "sustain": 0.78, "decay": 0.74, "bite": 0.38, "spread": 0.74}}], "amp": "4ms 0 1 220ms"},
        },
        "gain": "-10.0dB",
        "score": (
            rest(116)
            + (
                "D4/1b@0.84 F4/1b@0.80 A4/1b@0.86 G4/1b@0.82 F4/1b@0.80 E4/1b@0.80 "
                "D4/1b@0.84 A4/1b@0.86 C5/1b@0.88 A4/1b@0.84 G4/1b@0.82 F4/1b@0.80 "
                * 5
            )
            + rest(148)
        ),
    },
    # 16. Inline Czsynth CZ-101 — 1984 Casio CZ-101 brassy DCW lead hook in B and exact B' return
    {
        "name": "z99_czsynth_cz101",
        "patch": {
            "synth": {"layers": [{"type": "czsynth", "czsynth": {"kind": "cz101", "dcw": 0.76, "detune": 0.42, "env_amt": 0.58, "wave": 0.24, "ring": 0.22, "spread": 0.74}}], "amp": "5ms 0 1 180ms"},
        },
        "gain": "-10.5dB",
        "score": rest(56) + B_CZ101 + rest(120) + B_CZ101 + rest(36),
    },
    # 17. Inline Czsynth CZ-5000 Res — 1985 resonant-window PD arp in B and B'
    {
        "name": "z99_czsynth_czres",
        "patch": {
            "synth": {"layers": [{"type": "czsynth", "czsynth": {"kind": "czres", "dcw": 0.72, "detune": 0.38, "env_amt": 0.54, "wave": 0.36, "ring": 0.32, "spread": 0.76}}], "amp": "4ms 0 1 160ms"},
        },
        "gain": "-12.0dB",
        "score": rest(56) + B_CZRES + rest(120) + B_CZRES + rest(36),
    },
    # 18. Inline Czsynth HT-700 — 1987 analog-VCF spectrum-dynamic stabs in B and B'
    {
        "name": "z99_czsynth_ht700",
        "patch": {
            "synth": {"layers": [{"type": "czsynth", "czsynth": {"kind": "ht700", "dcw": 0.68, "detune": 0.44, "env_amt": 0.52, "wave": 0.28, "ring": 0.45, "spread": 0.72}}], "amp": "4ms 0 1 180ms"},
        },
        "gain": "-12.5dB",
        "score": rest(56) + B_HT700 + rest(120) + B_HT700 + rest(36),
    },
    # 19. Inline Czsynth CZ-1 Ring — 1986 metallic glassy PD bells in C 3/4 waltz
    {
        "name": "z99_czsynth_czring",
        "patch": {
            "synth": {"layers": [{"type": "czsynth", "czsynth": {"kind": "czring", "dcw": 0.70, "detune": 0.34, "env_amt": 0.62, "wave": 0.48, "ring": 0.58, "spread": 0.78}}], "amp": "4ms 0 1 240ms"},
        },
        "gain": "-11.5dB",
        "score": (
            rest(116)
            + ("D5/3b@0.78 C5/3b@0.76 Bb4/3b@0.76 A4/3b@0.78 " * 5)
            + rest(148)
        ),
    },
    # 20. Inline Czsynth VZ-1 — 1988 interactive PD glass chords in C 3/4 waltz & hushed D nocturne
    {
        "name": "z99_czsynth_vz1",
        "patch": {
            "synth": {"layers": [{"type": "czsynth", "czsynth": {"kind": "vz1", "dcw": 0.60, "detune": 0.46, "env_amt": 0.44, "wave": 0.55, "ring": 0.35, "spread": 0.80}}], "amp": "12ms 0 1 260ms"},
        },
        "gain": "-11.5dB",
        "score": (
            rest(116)
            + ("D4,F4,A4/6b@0.74 C4,E4,G4/6b@0.72 " * 5)
            + "D3,F3,A3/8b@0.54 Bb2,D3,F3/8b@0.52 G2,Bb2,D3/8b@0.54 A2,C3,E3/8b@0.52 "
            "D3,F3,A3/8b@0.54 C3,E3,G3/8b@0.52 Bb2,D3,F3/8b@0.50 "
            + rest(92)
        ),
    },
    # 21..23. Clean EPROM drums anchoring the B / B' funk pocket
    {
        "name": "eprom_dmx_kick",
        "patch": "eprom-dmx",
        "gain": "-10.0dB",
        "score": rest(56) + B_DMX + rest(120) + B_DMX + rest(36),
    },
    {
        "name": "eprom_linndrum_snare",
        "patch": "eprom-linndrum",
        "gain": "-11.0dB",
        "score": rest(56) + B_LINN + rest(120) + B_LINN + rest(36),
    },
    {
        "name": "eprom_sp12_perc",
        "patch": "eprom-sp12",
        "gain": "-12.0dB",
        "score": rest(56) + B_SP12 + rest(120) + B_SP12 + rest(36),
    },
]

song = {
    "meta": {
        "title": "Electric Basses, Studio ADT Doubling, Tapped Stick & Casio Phase-Distortion",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 76,  "meter": "4/4"},
        {"at": "56b",  "bpm": 114, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 92,  "meter": "4/4"},
        {"at": "232b", "bpm": 114, "meter": "4/4"},
        {"at": "288b", "bpm": 76,  "meter": "4/4"},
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
print(f"Wrote {OUT} ({len(tracks)} tracks, 324 beats)")
