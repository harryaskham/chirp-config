#!/usr/bin/env python3
"""Generate chirpers14-t2 v19: 'Theater Organs, Boutique Overdrives & Vintage Diode Ring Modulators' (z102).

Keeps chirpers14-t2's D minor world, 6-movement 4/4 + 126 bpm 3/4 waltz A-B-C-D-B'-A' rondo arc,
and signature D4-F4-G4-A4-C5-A4-G4-F4 motif while showcasing all 3 newly live z102 engines (all 15 modes):
- 10 new libguard-clean additive patches: comboorgan-* (x5), overdrive-* (x5);
- 5 inline ringbank (x5: moog102/gonkulator/ehxring/ringstinger/dalek) tracks,
  supported by clean EPROM percussion in B/B'.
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
# A  (  0.. 56b,  76 bpm 4/4): Silent-Cinema Dawn — Wurlitzer Tibia, Philicorda bass, EP-3 motif, Zendrive counter, EHX Ring bell halo
# B  ( 56..116b, 114 bpm 4/4): Garage Combo Organ, Boutique Overdrive & Ring-Mod Drive — Gibson G-101, Yamaha YC-45D, Klon, Rangemaster, Bluesbreaker, Moog 102, Gonkulator, Ring Stinger + EPROM pocket
# C  (116..176b, 126 bpm 3/4): Psychedelic 3/4 Waltz — Lowrey marimba-repeat arps, Tibia waltz chords, Zendrive melody, EHX Ring chimes, BBC Dalek sideband
# D  (176..232b,  92 bpm 4/4): Hushed Midnight Theater Organ & EP-3 Nocturne (deliberate quiet contrast!)
# B' (232..288b, 114 bpm 4/4): Exact 56-beat reprise of B!
# A' (288..324b,  76 bpm 4/4): Faithful 36-beat closing reprise of A!

A_BASS_36 = "D2/8b@0.76 C2/8b@0.74 Bb1/8b@0.74 A1/8b@0.72 D2/4b@0.70 "  # 36b
A_BASS_56 = A_BASS_36 + "D2/4b@0.74 G1/8b@0.74 A1/8b@0.72 "  # 56b
A_TIBIA_36 = "D3,A3,F4/8b@0.76 C3,G3,E4/8b@0.74 Bb2,F3,D4/8b@0.74 A2,E3,C4/8b@0.72 D3,A3,F4/4b@0.70 "  # 36b
A_TIBIA_56 = A_TIBIA_36 + "D3,A3,F4/4b@0.76 G2,D3,Bb3/8b@0.74 A2,E3,C4/8b@0.72 "  # 56b
A_MOTIF_36 = (
    "D4/2b@0.82 F4/1b@0.80 G4/1b@0.82 A4/2b@0.86 C5/1b@0.84 A4/1b@0.82 "
    "G4/2b@0.80 F4/2b@0.78 D4/4b@0.76 "
    "F4/2b@0.80 G4/1b@0.80 A4/1b@0.82 D5/2b@0.86 C5/2b@0.82 "
    "Bb4/2b@0.78 A4/2b@0.76 G4/2b@0.74 A4/6b@0.70 "
)  # 36b
A_MOTIF_56 = rest(8) + A_MOTIF_36 + "G4/2b@0.76 F4/2b@0.74 E4/4b@0.72 D4/4b@0.72 "  # 56b
A_ZEN_36 = "A3/8b@0.70 G3/8b@0.68 F3/8b@0.68 E3/8b@0.66 D3/4b@0.62 "  # 36b
A_ZEN_56 = A_ZEN_36 + "F3/8b@0.70 G3/8b@0.68 E3/4b@0.66 "  # 56b

B_YC_56 = (
    "D2/0.75b@0.86 r/0.25b D3/0.5b@0.82 r/0.5b F2/1b@0.84 G2/0.5b@0.82 A2/0.5b@0.84 "
    "C2/0.75b@0.84 r/0.25b C3/0.5b@0.80 r/0.5b Bb1/1b@0.82 A1/1b@0.82 "
) * 7  # 56b
B_GIB_56 = (
    "D4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 A4/0.5b@0.88 C5/0.5b@0.84 A4/1b@0.82 "
    "G4/0.5b@0.82 F4/0.5b@0.80 E4/1b@0.82 D4/1b@0.84 r/1b "
    "F4/0.5b@0.84 G4/0.5b@0.82 A4/1b@0.86 Bb4/1b@0.86 A4/1b@0.82 "
) * 4 + "D4/1b@0.84 F4/1b@0.82 G4/1b@0.84 A4/1b@0.86 C5/1b@0.84 A4/1b@0.80 G4/1b@0.78 F4/1b@0.76 "  # 56b
B_KLON_56 = (
    "D3,F3,A3/0.75b@0.84 r/0.25b D3,F3,A3/0.5b@0.78 r/0.5b C3,E3,G3/1b@0.82 r/1b "
    "Bb2,D3,F3/0.75b@0.84 r/0.25b Bb2,D3,F3/0.5b@0.78 r/0.5b A2,C3,E3/1b@0.82 r/1b "
) * 7  # 56b
B_RANGE_56 = (
    "r/1b D4/0.5b@0.82 F4/0.5b@0.80 A4/1b@0.84 r/1b "
    "r/1b C4/0.5b@0.80 E4/0.5b@0.78 G4/1b@0.82 r/1b "
) * 7  # 56b
B_BB_56 = "D3,A3,F4/2b@0.80 r/2b Bb2,F3,D4/2b@0.78 r/2b " * 7  # 56b
B_MOOG_56 = (
    "D3/0.5b@0.80 A3/0.5b@0.78 F4/0.5b@0.82 A3/0.5b@0.78 G3/0.5b@0.80 Bb3/0.5b@0.78 D4/0.5b@0.82 Bb3/0.5b@0.78 "
    "C3/0.5b@0.80 G3/0.5b@0.78 E4/0.5b@0.82 G3/0.5b@0.78 A2/0.5b@0.80 E3/0.5b@0.78 C4/0.5b@0.82 E3/0.5b@0.78 "
) * 7  # 56b
B_GONK_56 = "r/1.5b D3,F3/0.5b@0.80 r/2b r/1.5b C3,E3/0.5b@0.78 r/2b " * 7  # 56b
B_STING_56 = "D1/2b@0.84 F1/2b@0.82 C1/2b@0.82 Bb1/1b@0.80 A1/1b@0.80 " * 7  # 56b

B_DMX_56 = "D2/1b@0.86 r/1b D2/0.5b@0.80 r/1.5b " * 14  # 56b
B_LINN_56 = "r/1b G3/0.5b@0.84 r/1.5b G3/0.5b@0.82 r/0.5b " * 14  # 56b
B_SP12_56 = "r/0.5b E3/0.5b@0.76 r/0.5b E3/0.5b@0.74 r/1b E3/0.5b@0.78 r/0.5b " * 14  # 56b

tracks = [
    # 1. Comboorgan Philicorda — 1963 Philips Dutch tube organ bass in A & A'
    {
        "name": "comboorgan_philicorda_bass",
        "patch": "comboorgan-philicorda",
        "gain": "-11.0dB",
        "score": A_BASS_56 + rest(232) + A_BASS_36,
    },
    # 2. Comboorgan Tibia — 1927 Wurlitzer Hope-Jones theater pipe organ chords in A, C waltz & A'
    {
        "name": "comboorgan_tibia_chords",
        "patch": "comboorgan-tibia",
        "gain": "-10.5dB",
        "score": (
            A_TIBIA_56
            + rest(60)
            + ("D3,F3,A3/3b@0.78 C3,E3,G3/3b@0.76 Bb2,D3,F3/3b@0.78 A2,C3,E3/3b@0.76 " * 5)
            + rest(112)
            + A_TIBIA_36
        ),
    },
    # 3. Comboorgan Lowrey — 1967 Lowrey Berkshire marimba-repeat psychedelic arps in C 3/4 waltz & hushed D pad
    {
        "name": "comboorgan_lowrey_waltz",
        "patch": "comboorgan-lowrey",
        "gain": "-8.0dB",
        "score": (
            rest(116)
            + ("D4/1b@0.84 F4/1b@0.80 A4/1b@0.86 G4/1b@0.82 F4/1b@0.80 E4/1b@0.80 " * 10)
            + "G2,D3,Bb3/16b@0.48 C3,G3,E4/16b@0.46 Bb2,F3,D4/16b@0.46 A2,E3,C4/8b@0.44 "
            + rest(92)
        ),
    },
    # 4. Comboorgan Gibson G-101 — 1967 Doors smoky biting combo organ lead in B & exact B'
    {
        "name": "comboorgan_gibson101_lead",
        "patch": "comboorgan-gibson101",
        "gain": "-9.0dB",
        "score": rest(56) + B_GIB_56 + "D4/2b@0.82 A3/2b@0.80 " + rest(116) + B_GIB_56 + rest(36),
    },
    # 5. Comboorgan Yamaha YC-45D — 1970 reedy transistor rock bass in B & exact B'
    {
        "name": "comboorgan_yamahayc_bass",
        "patch": "comboorgan-yamahayc",
        "gain": "-10.5dB",
        "score": rest(56) + B_YC_56 + rest(120) + B_YC_56 + rest(36),
    },
    # 6. Overdrive EP-3 — 1970 Maestro Echoplex JFET guitar singing D-minor motif in A & A'
    {
        "name": "overdrive_ep3_motif",
        "patch": "overdrive-ep3",
        "gain": "-8.5dB",
        "score": A_MOTIF_56 + rest(232) + A_MOTIF_36,
    },
    # 7. Overdrive Zendrive — Dumble-style fluid sustain countermelody in A, C 3/4 waltz, hushed D solo & A'
    {
        "name": "overdrive_zendrive_lead",
        "patch": "overdrive-zendrive",
        "gain": "-9.0dB",
        "score": (
            A_ZEN_56
            + rest(60)
            + (
                "D4/1b@0.84 F4/1b@0.80 A4/1b@0.86 G4/1b@0.82 F4/1b@0.80 E4/1b@0.80 "
                "D4/1b@0.84 A4/1b@0.86 C5/1b@0.88 A4/1b@0.84 G4/1b@0.82 F4/1b@0.80 "
                * 5
            )
            + "G4/4b@0.54 Bb4/4b@0.52 A4/4b@0.54 F4/4b@0.50 "
            "E4/4b@0.50 G4/4b@0.52 F4/4b@0.50 D4/4b@0.48 "
            "Bb3/8b@0.48 C4/8b@0.48 A3/8b@0.46 "
            + rest(56)
            + A_ZEN_36
        ),
    },
    # 8. Overdrive Klon Centaur — clean-blend midrange crunch guitar comps in B & exact B'
    {
        "name": "overdrive_klon_crunch",
        "patch": "overdrive-klon",
        "gain": "-10.5dB",
        "score": rest(56) + B_KLON_56 + rest(120) + B_KLON_56 + rest(36),
    },
    # 9. Overdrive Dallas Rangemaster — 1966 Germanium treble-boost chime riff in B & exact B'
    {
        "name": "overdrive_rangemaster_chime",
        "patch": "overdrive-rangemaster",
        "gain": "-9.5dB",
        "score": rest(56) + B_RANGE_56 + rest(120) + B_RANGE_56 + rest(36),
    },
    # 10. Overdrive Marshall Bluesbreaker — transparent singing chords in B & exact B'
    {
        "name": "overdrive_bluesbreaker_chords",
        "patch": "overdrive-bluesbreaker",
        "gain": "-10.5dB",
        "score": rest(56) + B_BB_56 + rest(120) + B_BB_56 + rest(36),
    },
    # 11. Inline Ringbank Moog MF-102 — warm germanium-diode synth riff in B, hushed D halo, B'
    {
        "name": "z102_ringbank_moog102",
        "patch": {
            "synth": {"layers": [{"type": "analog", "analog": {"kind": "prophet5", "cutoff": 0.78, "res": 0.24, "drive": 0.26, "spread": 0.48}}], "amp": "5ms 0 1 200ms"},
            "fx": [{"type": "ringbank", "kind": "moog102", "freq": 0.54, "lfo": 0.28, "tone": 0.84, "drive": 0.44, "spread": 0.74, "mix": 0.68}],
        },
        "gain": "-11.0dB",
        "score": (
            rest(56)
            + B_MOOG_56
            + rest(64)
            + "G2,D3/16b@0.50 C3,G3/16b@0.48 Bb2,F3/16b@0.48 A2,E3/8b@0.46 "
            + B_MOOG_56
            + rest(36)
        ),
    },
    # 12. Inline Ringbank DOD Gonkulator — bright metallic sideband syncopation in B & B'
    {
        "name": "z102_ringbank_gonkulator",
        "patch": {
            "synth": {"layers": [{"type": "guitar", "guitar": {"kind": "electric", "pickup": 0.68, "body": 0.42}}], "amp": "3ms 0 1 180ms"},
            "fx": [{"type": "ringbank", "kind": "gonkulator", "freq": 0.66, "lfo": 0.24, "tone": 0.88, "drive": 0.56, "spread": 0.74, "mix": 0.68}],
        },
        "gain": "-11.0dB",
        "score": rest(56) + B_GONK_56 + rest(120) + B_GONK_56 + rest(36),
    },
    # 13. Inline Ringbank Lovetone Ring Stinger — octave-fuzz ring bass in B & B'
    {
        "name": "z102_ringbank_ringstinger",
        "patch": {
            "synth": {"layers": [{"type": "analog", "analog": {"kind": "ms20", "cutoff": 0.68, "res": 0.22, "drive": 0.34, "spread": 0.36}}], "amp": "4ms 0 1 180ms"},
            "fx": [{"type": "ringbank", "kind": "ringstinger", "freq": 0.48, "lfo": 0.20, "tone": 0.82, "drive": 0.52, "spread": 0.56, "mix": 0.60}],
        },
        "gain": "-10.5dB",
        "score": rest(56) + B_STING_56 + rest(120) + B_STING_56 + rest(36),
    },
    # 14. Inline Ringbank EHX Frequency Analyzer — sparkling High-Filter bell shimmer in A, C waltz, A'
    {
        "name": "z102_ringbank_ehxring",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes"}}], "amp": "6ms 0 1 240ms"},
            "fx": [{"type": "ringbank", "kind": "ehxring", "freq": 0.82, "lfo": 0.20, "tone": 0.94, "drive": 0.38, "spread": 0.82, "mix": 0.72}],
        },
        "gain": "-9.5dB",
        "score": (
            "A4/8b@0.70 F4/8b@0.68 G4/8b@0.70 E4/8b@0.66 A4/8b@0.70 F4/8b@0.68 G4/8b@0.66 "
            + rest(60)
            + ("D5/1.5b@0.82 A5/1.5b@0.78 F5/1.5b@0.80 C6/1.5b@0.80 " * 10)
            + rest(112)
            + "A4/12b@0.66 F4/12b@0.60 D4/12b@0.54"
        ),
    },
    # 15. Inline Ringbank BBC Dalek — 1963 Radiophonic Workshop sparkling pulse in C 3/4 waltz
    {
        "name": "z102_ringbank_dalek",
        "patch": {
            "synth": {"layers": [{"type": "analog", "analog": {"kind": "juno", "cutoff": 0.80, "res": 0.26, "drive": 0.26, "spread": 0.54}}], "amp": "5ms 0 1 200ms"},
            "fx": [{"type": "ringbank", "kind": "dalek", "freq": 0.56, "lfo": 0.28, "tone": 0.86, "drive": 0.46, "spread": 0.74, "mix": 0.66}],
        },
        "gain": "-10.5dB",
        "score": (
            rest(116)
            + ("D2/1.5b@0.82 A2/1.5b@0.78 F2/1.5b@0.80 C2/1.5b@0.78 Bb1/1.5b@0.80 F2/1.5b@0.78 A1/1.5b@0.80 E2/1.5b@0.76 " * 5)
            + rest(148)
        ),
    },
    # 16. Drumbox Mini-Pops 7 — airy analog brush shimmer across A, C 3/4 waltz & A'
    {
        "name": "drumbox_minipops_air",
        "patch": "drumbox-minipops",
        "gain": "-6.5dB",
        "score": (
            ("E5/1b@0.76 r/1b F#5/1b@0.74 r/1b " * 14)
            + rest(60)
            + ("E5/0.5b@0.80 r/0.5b F#5/0.5b@0.78 r/0.5b E5/0.5b@0.78 r/0.5b " * 20)
            + rest(112)
            + ("E5/1b@0.72 r/1b F#5/1b@0.70 r/1b " * 9)
        ),
    },
    # 17-19. Crisp Drumbox TR-808 & TR-909 pocket (tight kick, crisp snare & sparkling 6-16 kHz hi-hats) in B & B'
    {
        "name": "drumbox_tr808_pocket",
        "patch": "drumbox-tr808",
        "gain": "-6.5dB",
        "score": (
            rest(56)
            + ("D2/0.5b@0.84 F#5/0.5b@0.82 D5/0.5b@0.80 F#5/0.5b@0.82 D2/0.5b@0.82 F#5/0.5b@0.82 D5/0.5b@0.80 F#5/0.5b@0.82 " * 14)
            + rest(120)
            + ("D2/0.5b@0.84 F#5/0.5b@0.82 D5/0.5b@0.80 F#5/0.5b@0.82 D2/0.5b@0.82 F#5/0.5b@0.82 D5/0.5b@0.80 F#5/0.5b@0.82 " * 14)
            + rest(36)
        ),
    },
    {
        "name": "drumbox_tr909_snare",
        "patch": "drumbox-tr909",
        "gain": "-8.5dB",
        "score": rest(56) + B_LINN_56 + rest(120) + B_LINN_56 + rest(36),
    },
    {
        "name": "drumbox_dr110_clap",
        "patch": "drumbox-dr110",
        "gain": "-10.0dB",
        "score": rest(56) + B_SP12_56 + rest(120) + B_SP12_56 + rest(36),
    },
]

song = {
    "meta": {
        "title": "Theater Organs, Boutique Overdrives & Vintage Diode Ring Modulators",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 76},
        {"at": "56b",  "bpm": 114},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 92,  "meter": "4/4"},
        {"at": "232b", "bpm": 114},
        {"at": "288b", "bpm": 76},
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
print(f"Wrote {OUT} ({len(tracks)} tracks, 324 beats)")
