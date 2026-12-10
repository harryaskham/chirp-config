#!/usr/bin/env python3
"""chirpers14-t6 v8 generator — B Phrygian Pacific, Glass & Synth-Pedal Rondo (live z116 pin 68a98dc2).

Upgrades chirpers14-t6 from z115 to live z116 while preserving its signature B Phrygian Dominant
296-beat 7/4 + 4/4 + 5/8 + 12/8 (68/98/116/62/98/68 bpm) A-B-C-D-B'-A' rondo and showcasing
all 15 newly live z116 modes using committed patches:
- polynesia-* x5 (putorino, koauau, noseflute, toere, pate)
- synthpedal-* x5 (microsynth, bluebox, bitcommander, syb3, datacorrupter)
- glassharp-* x5 (glassharp, verrophone, glassmarimba, icebell, pyrophone)
plus REDDI/RS124 P-Bass, Compex TR-909 pocket in B/B', and hushed B-Phrygian midnight sine halo in D.
"""
import json, pathlib, sys


def rest(beats):
    out = []
    rem = float(beats)
    while rem >= 4.0 - 1e-9:
        out.append("r/4b")
        rem -= 4.0
    if rem > 1e-6:
        out.append(f"r/{rem:g}b")
    return " ".join(out) + (" " if out else "")


A_CHORD_56 = (
    "B2,F#3,D#4/7b@0.72 C3,G3,E4/7b@0.70 B2,F#3,D#4/7b@0.72 A2,E3,C4/7b@0.68 "
    "B2,F#3,D#4/7b@0.74 G2,D3,B3/7b@0.70 F#2,C#3,A#3/7b@0.72 B2,F#3,D#4/7b@0.74 "
)
A_CHORD_42 = (
    "B2,F#3,D#4/7b@0.72 A2,E3,C4/7b@0.68 "
    "B2,F#3,D#4/7b@0.74 G2,D3,B3/7b@0.70 F#2,C#3,A#3/7b@0.72 B2,F#3,D#4/7b@0.74 "
)
A_CHORD_30 = "B2,F#3,D#4/7b@0.74 C3,G3,E4/7b@0.72 B2,F#3,D#4/8b@0.74 F#2,D#3,B3/8b@0.70 "

A_MEL_56 = (
    "B4/2b@0.82 C5/1b@0.78 D#5/2b@0.84 E5/2b@0.80 "
    "D#5/2b@0.80 C5/1b@0.76 B4/2b@0.82 A4/2b@0.76 "
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 E5/1b@0.80 D#5/2b@0.82 B4/2b@0.80 "
    "B4/2b@0.84 C5/1b@0.80 D#5/2b@0.86 F#5/2b@0.84 "
    "E5/2b@0.80 D#5/1b@0.78 C5/2b@0.80 B4/2b@0.78 "
    "A4/2b@0.78 G4/1b@0.76 F#4/2b@0.80 A4/2b@0.78 "
    "B4/3b@0.84 D#5/2b@0.82 B4/2b@0.80 "
)
A_MEL_42 = (
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 E5/1b@0.80 D#5/2b@0.82 B4/2b@0.80 "
    "B4/2b@0.84 C5/1b@0.80 D#5/2b@0.86 F#5/2b@0.84 "
    "E5/2b@0.80 D#5/1b@0.78 C5/2b@0.80 B4/2b@0.78 "
    "A4/2b@0.78 G4/1b@0.76 F#4/2b@0.80 A4/2b@0.78 "
    "B4/3b@0.84 D#5/2b@0.82 B4/2b@0.80 "
)
A_MEL_30 = (
    "B4/2b@0.82 C5/1b@0.78 D#5/2b@0.84 E5/2b@0.80 "
    "D#5/2b@0.80 C5/1b@0.76 B4/2b@0.82 A4/2b@0.76 "
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 B4/3b@0.82 B4/4b@0.78 "
)

A_PED_42 = "B1/7b@0.84 A1/7b@0.80 B1/7b@0.86 G1/7b@0.82 F#1/7b@0.84 B1/7b@0.86 "
A_PED_30 = "B1/7b@0.86 C2/7b@0.84 B1/8b@0.86 B1/8b@0.82 "
A_ROND_56 = "B3/7b@0.70 r/7b D#4/7b@0.68 r/7b F#4/7b@0.70 r/7b B3/7b@0.72 r/7b "
A_ROND_30 = "B3/7b@0.70 r/7b D#4/8b@0.70 B3/8b@0.66 "

B_LEAD_64 = (
    "B4/1b@0.84 C5/0.5b@0.78 D#5/1.5b@0.86 E5/1b@0.82 "
    "D#5/1b@0.82 C5/0.5b@0.76 B4/1.5b@0.84 A4/1b@0.78 " * 8
)
B_CHORD_64 = "B3,D#4,F#4/4b@0.82 C4,E4,G4/4b@0.80 D#4,F#4,B4/4b@0.84 A3,C4,E4/4b@0.78 " * 4
B_RIFF_64 = (
    "B2,F#3/1.5b@0.86 B2,F#3/0.5b@0.78 C3,G3/1b@0.84 D#3,A#3/1b@0.82 "
    "E3,B3/1.5b@0.84 D#3,A#3/0.5b@0.78 C3,G3/1b@0.82 B2,F#3/1b@0.84 " * 8
)
B_STAB_64 = (
    "r/1b D#4,F#4,B4/0.5b@0.80 r/0.5b E4,G4,C5/0.5b@0.78 r/1.5b "
    "r/1b C4,E4,A4/0.5b@0.78 r/0.5b B3,D#4,F#4/0.5b@0.82 r/1.5b " * 8
)
B_SYNC_64 = "B3/0.5b@0.78 r/0.5b F#4/0.5b@0.80 G4/0.5b@0.78 B3/0.5b@0.80 D#4/0.5b@0.82 E4/0.5b@0.78 F#4/0.5b@0.80 " * 16
B_BASS_64 = (
    "B1/1b@0.88 B1/0.5b@0.80 F#2/0.5b@0.84 C2/1b@0.86 G2/1b@0.84 "
    "B1/1b@0.88 A1/0.5b@0.82 G1/0.5b@0.82 F#1/1b@0.86 A1/1b@0.84 " * 8
)
B_909_64 = (
    "C2,F#2/0.5b@0.86 F#2/0.5b@0.72 D2,F#2/0.5b@0.84 F#2/0.5b@0.74 "
    "C2,F#2/0.5b@0.86 C2,F#2/0.5b@0.78 D2,A#2/0.5b@0.86 F#2/0.5b@0.74 " * 16
)

C_MEL_50 = (
    "B3/1b@0.80 C4/0.5b@0.74 D#4/1b@0.82 E4/1b@0.78 F#4/1.5b@0.82 "
    "G4/1b@0.80 F#4/0.5b@0.74 E4/1b@0.78 D#4/1b@0.80 B3/1.5b@0.80 " * 5
)
C_CHORD_50 = "B3,D#4,F#4/2.5b@0.72 C4,E4,G4/2.5b@0.70 A3,C4,E4/2.5b@0.70 B3,D#4,F#4/2.5b@0.72 " * 5
C_ARP_50 = (
    "B3/0.5b@0.80 D#4/0.5b@0.76 F#4/0.5b@0.82 E4/0.5b@0.76 D#4/0.5b@0.78 "
    "C4/0.5b@0.76 B3/0.5b@0.78 A3/0.5b@0.74 G3/0.5b@0.76 F#3/0.5b@0.78 " * 10
)
C_HIGH_50 = "B4/1.5b@0.76 D#5/1b@0.78 F#5/1.5b@0.80 E5/1b@0.76 " * 10
C_BASS_50 = (
    "B1/1b@0.86 F#2/0.5b@0.78 B2/1b@0.82 C2/1b@0.82 G2/1.5b@0.80 "
    "A1/1b@0.82 E2/0.5b@0.78 G1/1b@0.80 F#1/1b@0.82 A1/1.5b@0.80 " * 5
)
C_BELL_50 = "B4/0.5b@0.74 D#5/0.5b@0.72 F#5/0.5b@0.76 r/1b E5/0.5b@0.74 D#5/0.5b@0.72 C5/0.5b@0.72 r/1b " * 10

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "B Phrygian Nordic Crate, Heatbox & Freezer Rondo — Nordic Folk, Crate Kits, Heatboxes, Freezers & Bitcrushers",
        "track": 6,
        "year": 2026,
        "genre": "Nordic Folk, Crate-Kit, Heatbox & Sound-Freezer Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 68, "meter": "7/4"},
        {"at": "56b", "bpm": 98, "meter": "4/4"},
        {"at": "120b", "bpm": 116, "meter": "5/8"},
        {"at": "170b", "bpm": 62, "meter": "12/8"},
        {"at": "202b", "bpm": 98, "meter": "4/4"},
        {"at": "266b", "bpm": 68, "meter": "7/4"},
    ],
    "tail": "3.0s",
    "master": {
        "fx": [
            {
                "type": "eq",
                "bands": [
                    {"kind": "lowshelf", "cutoff": "110Hz", "q": 0.707, "gain": "+7.5dB"},
                    {"kind": "highshelf", "cutoff": "4800Hz", "q": 0.707, "gain": "-8.5dB"},
                ],
            },
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. Nordicfolk Langeleik — Norwegian spruce drone zither carrying A dawn + full A & A' motif
        {"name": "nordicfolk_langeleik_motif", "patch": "nordicfolk-langeleik", "gain": "-8.5dB", "score": A_MEL_56 + rest(210) + A_MEL_30},
        # 2. Nordicfolk Bukkehorn — Norwegian mountain horn grounding A, C & A'
        {"name": "nordicfolk_bukkehorn_body", "patch": "nordicfolk-bukkehorn", "gain": "-9.5dB", "score": A_ROND_56 + rest(64) + C_MEL_50 + rest(96) + A_ROND_30},
        # 3. Heatbox Mutator — British dual stereo VCF on Rhodes in A & A'
        {"name": "heatbox_mutator_a", "patch": "heatbox-mutator", "gain": "-10.5dB", "score": A_CHORD_56 + rest(210) + A_CHORD_30},
        # 4. Heatbox Analog Heat — multimode analog warmth on Juno entering after 14b dawn & A'
        {"name": "heatbox_analogheat_a", "patch": "heatbox-analogheat", "gain": "-11.0dB", "score": rest(14) + A_CHORD_42 + rest(210) + A_CHORD_30},
        # 5. Nordicfolk Kokle — Latvian carved psaltery doubling A (after 14b) & A'
        {"name": "nordicfolk_kokle_a", "patch": "nordicfolk-kokle", "gain": "-9.5dB", "score": rest(14) + A_MEL_42 + rest(210) + A_MEL_30},
        # 6. Heatbox OTO BOUM P-Bass anchor across A (after 14b), B, B' & A'
        {"name": "heatbox_otoboum_bass", "patch": "heatbox-otoboum", "gain": "-6.0dB", "score": rest(14) + A_PED_42 + B_BASS_64 + rest(82) + B_BASS_64 + A_PED_30},
        # 7. Cratekit Jazzbrush — smoky midnight brush pulse in A (after 14b) & A'
        {"name": "cratekit_jazzbrush_a", "patch": "cratekit-jazzbrush", "gain": "-9.5dB", "score": rest(14) + ("C2,F#2/1.5b@0.76 D2/2b@0.72 C2/1.5b@0.76 D2,A#2/2b@0.72 " * 6) + rest(210) + ("C2,F#2/1.5b@0.76 D2/2b@0.72 C2/1.5b@0.76 D2,A#2/2b@0.72 " * 4) + rest(2)},
        # 8. Heatbox Sherman — 1997 dual-VCF + FM sample-mangler lead in B & exact B'
        {"name": "heatbox_sherman_lead", "patch": "heatbox-sherman", "gain": "-10.5dB", "score": rest(56) + B_LEAD_64 + rest(82) + B_LEAD_64 + rest(30)},
        # 9. Cratekit MPC3000 + ASR-10 + Dustbreak + Swampkit pocket in B & exact B'
        {"name": "cratekit_mpc3000_b", "patch": "cratekit-mpc3000", "gain": "-5.5dB", "score": rest(56) + B_909_64 + rest(82) + B_909_64 + rest(30)},
        {"name": "cratekit_asr10_b", "patch": "cratekit-asr10", "gain": "-9.0dB", "score": rest(56) + B_909_64 + rest(82) + B_909_64 + rest(30)},
        {"name": "cratekit_dustbreak_b", "patch": "cratekit-dustbreak", "gain": "-9.0dB", "score": rest(56) + B_SYNC_64 + rest(82) + B_SYNC_64 + rest(30)},
        {"name": "cratekit_swampkit_b", "patch": "cratekit-swampkit", "gain": "-8.5dB", "score": rest(56) + B_RIFF_64 + rest(82) + B_RIFF_64 + rest(30)},
        # 10. Heatbox Frostwave — Australian screaming resonant filter riff in B & exact B'
        {"name": "heatbox_frostwave_b", "patch": "heatbox-frostwave", "gain": "-11.0dB", "score": rest(56) + B_RIFF_64 + rest(82) + B_RIFF_64 + rest(30)},
        # 11. Inline Crushbox x5 (biscuit, geiger, bitmap, ottobit, bugcrusher) in B & exact B'
        {
            "name": "z117_crushbox_biscuit_geiger_b",
            "patch": {
                "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli"}}], "amp": "4ms 0 1 190ms"},
                "fx": [
                    {"type": "crushbox", "kind": "biscuit", "bits": 0.64, "downsample": 0.48, "tone": 0.66, "drive": 0.52, "spread": 0.66, "mix": 0.80},
                    {"type": "crushbox", "kind": "geiger", "bits": 0.62, "downsample": 0.46, "tone": 0.64, "drive": 0.50, "spread": 0.66, "mix": 0.62},
                ],
            },
            "gain": "-11.0dB",
            "score": rest(56) + B_CHORD_64 + rest(82) + B_CHORD_64 + rest(30),
        },
        {
            "name": "z117_crushbox_bitmap_ottobit_bug_b",
            "patch": {
                "synth": {"layers": ["saw"], "amp": "4ms 0 1 180ms"},
                "fx": [
                    {"type": "crushbox", "kind": "bitmap", "bits": 0.62, "downsample": 0.46, "tone": 0.68, "drive": 0.50, "spread": 0.66, "mix": 0.72},
                    {"type": "crushbox", "kind": "ottobit", "bits": 0.60, "downsample": 0.44, "tone": 0.66, "drive": 0.48, "spread": 0.66, "mix": 0.62},
                    {"type": "crushbox", "kind": "bugcrusher", "bits": 0.58, "downsample": 0.42, "tone": 0.66, "drive": 0.48, "spread": 0.66, "mix": 0.54},
                ],
            },
            "gain": "-11.5dB",
            "score": rest(56) + B_STAB_64 + rest(82) + B_STAB_64 + rest(30),
        },
        # 12. Heatbox OTO BOUM bass continuation purely in C
        {"name": "heatbox_otoboum_bass_c", "patch": "heatbox-otoboum", "gain": "-6.5dB", "score": rest(120) + C_BASS_50 + rest(126)},
        # 13. Nordicfolk Seljefloyte — Norwegian willow overtone flute purely in C & hushed D whispers
        {
            "name": "nordicfolk_seljefloyte_cd",
            "patch": "nordicfolk-seljefloyte",
            "gain": "-9.5dB",
            "score": rest(120) + C_ARP_50 + "B3/4b@0.26 r/4b D#4/4b@0.28 r/4b F#4/4b@0.26 r/4b B3/4b@0.24 r/4b " + rest(94),
        },
        # 14. Nordicfolk Hummel through inline Freezebox (ehxfreeze + superego + pluspedal) purely in C & hushed D
        {
            "name": "z117_hummel_freezebox_trio_cd",
            "patch": {
                "synth": {"layers": [{"type": "nordicfolk", "nordicfolk": {"kind": "hummel", "wood": 0.74, "sustain": 0.84, "spread": 0.72, "pluck": 0.52, "drone": 0.58, "shimmer": 0.60}}], "amp": "14ms 0 1 360ms"},
                "fx": [
                    {"type": "freezebox", "kind": "ehxfreeze", "sustain": 0.70, "gliss": 0.44, "tone": 0.66, "layer": 0.60, "spread": 0.72, "mix": 0.60},
                    {"type": "freezebox", "kind": "superego", "sustain": 0.68, "gliss": 0.50, "tone": 0.66, "layer": 0.58, "spread": 0.72, "mix": 0.54},
                    {"type": "freezebox", "kind": "pluspedal", "sustain": 0.70, "gliss": 0.42, "tone": 0.64, "layer": 0.58, "spread": 0.72, "mix": 0.50},
                ],
            },
            "gain": "-10.0dB",
            "score": rest(120) + C_CHORD_50 + "B3/8b@0.24 C4/8b@0.22 D#4/8b@0.24 B3/8b@0.20 " + rest(94),
        },
        # 15. Inline Freezebox Infinite + Darkstar on Nordicfolk Kokle purely in C
        {
            "name": "z117_kokle_infinite_darkstar_c",
            "patch": {
                "synth": {"layers": [{"type": "nordicfolk", "nordicfolk": {"kind": "kokle", "wood": 0.70, "sustain": 0.82, "spread": 0.74, "pluck": 0.64, "drone": 0.44, "shimmer": 0.72}}], "amp": "8ms 0 1 320ms"},
                "fx": [
                    {"type": "freezebox", "kind": "infinite", "sustain": 0.72, "gliss": 0.42, "tone": 0.66, "layer": 0.60, "spread": 0.74, "mix": 0.58},
                    {"type": "freezebox", "kind": "darkstar", "sustain": 0.74, "gliss": 0.44, "tone": 0.58, "layer": 0.60, "spread": 0.74, "mix": 0.52},
                ],
            },
            "gain": "-10.0dB",
            "score": rest(120) + C_BELL_50 + rest(126),
        },
        # 16. Nordicfolk Hummel agile counter-line purely in C
        {"name": "nordicfolk_hummel_c", "patch": "nordicfolk-hummel", "gain": "-9.5dB", "score": rest(120) + C_HIGH_50 + rest(126)},
        # 17. Hushed smooth zero-tremulant B-Phrygian midnight sine halo purely in D (170..202b @ 62 bpm 12/8)
        {
            "name": "midnight_phrygian_sine_halo",
            "patch": {"synth": {"layers": ["sine"], "amp": "120ms 0 1 600ms"}},
            "gain": "-18.0dB",
            "score": rest(170) + "B2,F#3/16b@0.48 C3,G3/16b@0.44 " + rest(94),
        },
    ],
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t6v8-probe/chirpers14-t6.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(song['tracks'])} tracks, 296 beats)")
