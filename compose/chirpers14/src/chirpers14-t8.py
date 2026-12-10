#!/usr/bin/env python3
"""Generate chirpers14-t8 v5: 'A Lydian-Dominant Nordic Crate, Heatbox & Freezer Fugue — Nordic Folk, Crate Kits, Heatboxes, Freezers & Bitcrushers' (live z117 pin 7f14fe03).

Upgrades chirpers14-t8 from z116 to live z117 while keeping its signature 347-beat (~188 s)
5/4 + 15/8 + 4/4 + 6/4 A-B-C-D-B'-A' rondo in A Lydian Dominant / C# Dorian / F#m9 / E Whole-Tone
and showcasing all 25 newly live z117 modes:
- 15 committed libguard-clean z117 library patches:
  - nordicfolk-* x5 (langeleik, kokle, hummel, seljefloyte, bukkehorn)
  - cratekit-* x5 (mpc3000, asr10, dustbreak, swampkit, jazzbrush)
  - heatbox-* x5 (sherman, mutator, analogheat, otoboum, frostwave)
- 5 inline freezebox sustainer pedals (ehxfreeze, superego, pluspedal, infinite, darkstar)
- 5 inline crushbox bitcrushers (biscuit, geiger, bitmap, ottobit, bugcrusher)
plus hushed E Whole-Tone sine sanctuary valley in D.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t8v5-probe/chirpers14-t8.yaml")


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
A_KIT_45 = ("C2,F#2/0.5b@0.78 F#2/1b@0.70 D2/0.5b@0.76 F#2/0.5b@0.70 C2/1b@0.78 F#2/0.5b@0.70 D2,A#2/1b@0.74 " * 9)

B_KIT_75 = (
    "C2,F#2/0.5b@0.88 F#2/0.5b@0.76 D2,F#2/0.5b@0.86 F#2/0.5b@0.74 "
    "C2,F#2/0.5b@0.86 F#2/0.5b@0.78 D2,A#2/0.5b@0.86 F#2/0.5b@0.76 "
    "C2,F#2/0.5b@0.88 F#2/0.5b@0.76 D2,F#2/0.5b@0.84 F#2/0.5b@0.74 "
    "C2,F#2/0.5b@0.86 D2,F#2/0.5b@0.84 A#2/0.5b@0.80 "
) * 10
B_SWAMP_75 = (
    "C2/1b@0.88 r/1b C2/0.5b@0.84 D2/1b@0.84 r/0.5b "
    "C2/1b@0.86 F2/1b@0.82 C2/0.5b@0.82 D2/0.5b@0.84 G2/0.5b@0.82 "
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
    # 1. Heatbox OTO BOUM P-Bass warming entering after 20b prelude, B, C, B' & A'
    {
        "name": "heatbox_otoboum_bass",
        "patch": "heatbox-otoboum",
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
            + B_BASS_75 + C_BASS_56 + rest(36) + B_BASS_75 + A_BASS_45
        ),
    },
    # 2. Nordicfolk Langeleik — Norwegian 8-string spruce box drone zither carrying A, C & A'
    {"name": "nordicfolk_langeleik_theme", "patch": "nordicfolk-langeleik", "gain": "-8.5dB", "score": A_MOTIF_60 + rest(75) + C_MEL_56 + rest(111) + A_MOTIF_45},
    # 3. Nordicfolk Seljefloyte — Norwegian willow overtone flute in A, hushed D & A'
    {
        "name": "nordicfolk_seljefloyte_duet",
        "patch": "nordicfolk-seljefloyte",
        "gain": "-10.5dB",
        "score": (
            A_MOTIF_60
            + rest(131)
            + "E4/3b@0.26 r/3b F#4/3b@0.28 r/3b G#4/3b@0.26 r/3b A#4/3b@0.26 r/3b C5/3b@0.24 r/3b G#4/3b@0.22 r/3b "
            + rest(75) + A_MOTIF_45
        ),
    },
    # 4. Heatbox Mutator — 1995 British stereo dual-VCF on Rhodes in A prelude, C & A'
    {"name": "heatbox_mutator_chords", "patch": "heatbox-mutator", "gain": "-10.0dB", "score": A_CHORD_60 + rest(75) + C_PAD_56 + rest(111) + A_CHORD_45},
    # 5. Heatbox Analog Heat — Elektron multimode analog warmth on Juno entering after 20b prelude & A'
    {
        "name": "heatbox_analogheat_bed",
        "patch": "heatbox-analogheat",
        "gain": "-11.0dB",
        "score": (
            rest(20)
            + "F#3,A3,C#4,E4/5b@0.70 G3,B3,D#4,F#4/5b@0.72 A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 "
            + "G3,B3,D#4,F#4/5b@0.72 A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 E3,G3,B3,D#4/5b@0.70 "
            + rest(242) + A_CHORD_45
        ),
    },
    # 6. Nordicfolk Kokle — Latvian carved Baltic spruce psaltery entering after 20b prelude, C & A'
    {
        "name": "nordicfolk_kokle_comp",
        "patch": "nordicfolk-kokle",
        "gain": "-9.0dB",
        "score": (
            rest(20)
            + ("r/1b A3,E4,B4/2b@0.74 r/2b r/1.5b B3,F#4,D#5/1.5b@0.76 r/2b r/1.5b C#4,G4,D#5/1.5b@0.76 r/2b " * 2)
            + "r/1b A3,E4,B4/2b@0.74 r/2b r/1.5b G3,D#4,B4/2b@0.74 r/1.5b "
            + rest(75) + C_ARP_56 + rest(111) + A_COMP_45
        ),
    },
    # 7. Cratekit Jazzbrush — smoky midnight brush kit in A (after 20b prelude) & A'
    {
        "name": "cratekit_jazzbrush_5_4",
        "patch": "cratekit-jazzbrush",
        "gain": "-7.5dB",
        "score": rest(20) + ("C2,F#2/0.5b@0.78 F#2/1b@0.70 D2/0.5b@0.76 F#2/0.5b@0.70 C2/1b@0.78 F#2/0.5b@0.70 D2,A#2/1b@0.74 " * 8) + rest(242) + A_KIT_45,
    },
    # 8. Inline Freezebox Pluspedal + Darkstar on Nordicfolk Bukkehorn in A prelude & A'
    {
        "name": "z117_bukkehorn_pluspedal",
        "patch": {
            "synth": {"layers": [{"type": "nordicfolk", "nordicfolk": {"kind": "bukkehorn", "wood": 0.76, "sustain": 0.78, "spread": 0.68, "pluck": 0.70, "drone": 0.40, "shimmer": 0.58}}], "amp": "10ms 0 1 280ms"},
            "fx": [{"type": "freezebox", "kind": "pluspedal", "sustain": 0.68, "gliss": 0.42, "tone": 0.66, "layer": 0.58, "spread": 0.70, "mix": 0.66}],
        },
        "gain": "-10.5dB",
        "score": rest(20) + ("A2/2.5b@0.78 E2/2.5b@0.74 " * 8) + rest(242) + ("A2/2.5b@0.78 E2/2.5b@0.74 " * 9),
    },
    # 9. Cratekit MPC3000 — warm woody boom-bap 15/8 kit in B & exact B'
    {"name": "cratekit_mpc3000_b", "patch": "cratekit-mpc3000", "gain": "-6.0dB", "score": rest(60) + B_KIT_75 + rest(92) + B_KIT_75 + rest(45)},
    # 10. Cratekit Swampkit — monolithic 50 Hz cellar thump accent kit in B & exact B'
    {"name": "cratekit_swampkit_b", "patch": "cratekit-swampkit", "gain": "-7.5dB", "score": rest(60) + B_SWAMP_75 + rest(92) + B_SWAMP_75 + rest(45)},
    # 11. Cratekit ASR-10 + Dustbreak — 12-bit dark basement & 45-rpm vinyl break layers in B & exact B'
    {"name": "cratekit_asr10_b", "patch": "cratekit-asr10", "gain": "-9.5dB", "score": rest(60) + B_SWAMP_75 + rest(92) + B_SWAMP_75 + rest(45)},
    {"name": "cratekit_dustbreak_b", "patch": "cratekit-dustbreak", "gain": "-9.0dB", "score": rest(60) + B_KIT_75 + rest(92) + B_KIT_75 + rest(45)},
    # 12. Heatbox Sherman — 1997 dual-VCF + FM sample-mangler lead in B & exact B'
    {"name": "heatbox_sherman_lead", "patch": "heatbox-sherman", "gain": "-10.5dB", "score": rest(60) + B_RIFF1_75 + rest(92) + B_RIFF1_75 + rest(45)},
    # 13. Heatbox Frostwave — Australian screaming resonant HP+LP counter-riff in B & exact B'
    {"name": "heatbox_frostwave_riff", "patch": "heatbox-frostwave", "gain": "-11.0dB", "score": rest(60) + B_RIFF2_75 + rest(92) + B_RIFF2_75 + rest(45)},
    # 14. Inline Crushbox Biscuit + Geiger + Bitmap on saw/epiano comps in B & exact B'
    {
        "name": "z117_crushbox_biscuit_b",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli"}}], "amp": "4ms 0 1 200ms"},
            "fx": [{"type": "crushbox", "kind": "biscuit", "bits": 0.64, "downsample": 0.50, "tone": 0.66, "drive": 0.54, "spread": 0.68, "mix": 0.84}],
        },
        "gain": "-10.5dB",
        "score": rest(60) + B_COMP_75 + rest(92) + B_COMP_75 + rest(45),
    },
    {
        "name": "z117_crushbox_geiger_b",
        "patch": {
            "synth": {"layers": ["saw"], "amp": "4ms 0 1 180ms"},
            "fx": [{"type": "crushbox", "kind": "geiger", "bits": 0.62, "downsample": 0.48, "tone": 0.64, "drive": 0.52, "spread": 0.68, "mix": 0.80}],
        },
        "gain": "-12.0dB",
        "score": rest(60) + B_SHIM_75 + rest(92) + B_SHIM_75 + rest(45),
    },
    {
        "name": "z117_crushbox_bitmap_b",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes"}}], "amp": "4ms 0 1 200ms"},
            "fx": [{"type": "crushbox", "kind": "bitmap", "bits": 0.60, "downsample": 0.46, "tone": 0.68, "drive": 0.50, "spread": 0.68, "mix": 0.82}],
        },
        "gain": "-11.5dB",
        "score": rest(60) + B_COMP_75 + rest(92) + B_COMP_75 + rest(45),
    },
    # 15. Inline Crushbox Ottobit + Bugcrusher accents in B & exact B'
    {
        "name": "z117_crushbox_ottobit_bugcrusher",
        "patch": {
            "synth": {"layers": ["saw"], "amp": "4ms 0 1 180ms"},
            "fx": [
                {"type": "crushbox", "kind": "ottobit", "bits": 0.60, "downsample": 0.46, "tone": 0.66, "drive": 0.48, "spread": 0.64, "mix": 0.72},
                {"type": "crushbox", "kind": "bugcrusher", "bits": 0.58, "downsample": 0.44, "tone": 0.66, "drive": 0.48, "spread": 0.64, "mix": 0.64},
            ],
        },
        "gain": "-12.0dB",
        "score": rest(60) + B_SHIM_75 + rest(92) + B_SHIM_75 + rest(45),
    },
    # 16. Nordicfolk Hummel — Swedish curved box zither purely in C F#m9 fugue
    {"name": "nordicfolk_hummel_fugue", "patch": "nordicfolk-hummel", "gain": "-9.0dB", "score": rest(135) + C_DRONE_56 + rest(156)},
    # 17. Inline Freezebox EHXFreeze + Superego + Infinite + Darkstar purely in C & hushed D whispers
    {
        "name": "z117_freezebox_ehx_superego_c",
        "patch": {
            "synth": {"layers": [{"type": "nordicfolk", "nordicfolk": {"kind": "kokle", "wood": 0.70, "sustain": 0.82, "spread": 0.74, "pluck": 0.66, "drone": 0.44, "shimmer": 0.70}}], "amp": "8ms 0 1 320ms"},
            "fx": [
                {"type": "freezebox", "kind": "ehxfreeze", "sustain": 0.70, "gliss": 0.44, "tone": 0.68, "layer": 0.60, "spread": 0.72, "mix": 0.64},
                {"type": "freezebox", "kind": "superego", "sustain": 0.68, "gliss": 0.52, "tone": 0.68, "layer": 0.58, "spread": 0.72, "mix": 0.56},
            ],
        },
        "gain": "-10.0dB",
        "score": rest(135) + C_ARP_56 + rest(156),
    },
    {
        "name": "z117_freezebox_infinite_darkstar_cd",
        "patch": {
            "synth": {"layers": [{"type": "nordicfolk", "nordicfolk": {"kind": "hummel", "wood": 0.74, "sustain": 0.84, "spread": 0.72, "pluck": 0.52, "drone": 0.58, "shimmer": 0.58}}], "amp": "18ms 0 1 380ms"},
            "fx": [
                {"type": "freezebox", "kind": "infinite", "sustain": 0.72, "gliss": 0.42, "tone": 0.66, "layer": 0.60, "spread": 0.74, "mix": 0.60},
                {"type": "freezebox", "kind": "darkstar", "sustain": 0.74, "gliss": 0.44, "tone": 0.58, "layer": 0.60, "spread": 0.74, "mix": 0.54},
            ],
        },
        "gain": "-11.0dB",
        "score": rest(135) + C_PAD_56 + "E4/6b@0.24 r/6b G#4/6b@0.22 r/6b C5/6b@0.22 r/6b " + rest(120),
    },
    # 18. Hushed E Whole-Tone smooth zero-tremulant sine sanctuary valley purely in D (191..227b @ 66 bpm 6/4)
    {"name": "valley_wholetone_sine", "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}}, "gain": "-18.0dB", "score": rest(191) + "E2,B2/18b@0.48 D2,A#2/18b@0.44 " + rest(120)},
]

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "A Lydian-Dominant Nordic Crate, Heatbox & Freezer Fugue — Nordic Folk, Crate Kits, Heatboxes, Freezers & Bitcrushers",
        "track": 8,
        "year": 2026,
        "genre": "Nordic Folk, Crate-Kit, Heatbox & Sound-Freezer 15/8 Rondo",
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
            {
                "type": "eq",
                "bands": [
                    {"kind": "lowshelf", "cutoff": "95Hz", "q": 0.707, "gain": "+4.5dB"},
                    {"kind": "highshelf", "cutoff": "5800Hz", "q": 0.707, "gain": "-5.5dB"},
                ],
            },
            {"type": "gain", "gain": "+2.6dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 347 beats)")
