#!/usr/bin/env python3
"""chirpers14-t2 v24 generator — D-Minor Pacific, Glass & Synth-Pedal Odyssey (live z116 pin 68a98dc2).

Upgrades chirpers14-t2 from z115 to live z116 while preserving its signature D-minor 6-movement
324-beat (76/114/126/92/114/76 bpm) A-B-C-D-B'-A' rondo and showcasing all 15 z116 modes:
- polynesia-* x5 (putorino, koauau, noseflute, toere, pate)
- synthpedal-* x5 (microsynth, bluebox, bitcommander, syb3, datacorrupter)
- glassharp-* x5 (glassharp, verrophone, glassmarimba, icebell, pyrophone)
plus REDDI bass, Compex TR-909 pocket in B/B', MiniPops-7 3/4 pulse in C, and hushed smooth D valley sine.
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


A_MEL_44 = (
    "D4/2b@0.82 F4/1b@0.78 G4/1b@0.80 A4/2b@0.84 C5/2b@0.80 "
    "A4/2b@0.82 G4/1b@0.76 F4/1b@0.78 D4/4b@0.80 "
    "F4/2b@0.82 G4/1b@0.78 A4/1b@0.82 Bb4/2b@0.84 A4/2b@0.80 "
    "G4/2b@0.80 F4/1b@0.76 E4/1b@0.78 D4/4b@0.82 "
    "D4/2b@0.84 F4/1b@0.80 A4/1b@0.84 C5/2b@0.86 D5/2b@0.84 "
    "A4/2b@0.82 G4/1b@0.78 F4/1b@0.78 "
)
A_MEL_52 = A_MEL_44 + "E4/2b@0.78 G4/2b@0.80 A4/4b@0.82 "
A_CHORD_44 = (
    "D3,A3,F4/4b@0.74 Bb2,F3,D4/4b@0.72 C3,G3,E4/4b@0.72 D3,A3,F4/4b@0.74 "
    "F3,C4,A4/4b@0.74 G3,D4,Bb4/4b@0.72 A2,E3,C4/4b@0.72 D3,A3,F4/4b@0.74 "
    "D3,A3,F4/4b@0.76 Bb2,F3,D4/4b@0.74 C3,G3,E4/4b@0.74 "
)
A_CHORD_52 = A_CHORD_44 + "A2,E3,C4/4b@0.72 D3,A3,F4/4b@0.74 "
A_ARP_44 = (
    "D3/1b@0.80 A3/1b@0.76 F4/1b@0.78 A3/1b@0.74 "
    "Bb2/1b@0.78 F3/1b@0.74 D4/1b@0.76 F3/1b@0.72 "
    "C3/1b@0.78 G3/1b@0.74 E4/1b@0.76 G3/1b@0.72 "
    "D3/1b@0.80 A3/1b@0.76 F4/1b@0.78 A3/1b@0.74 "
    "F3/1b@0.80 C4/1b@0.76 A4/1b@0.78 C4/1b@0.74 "
    "G3/1b@0.78 D4/1b@0.74 Bb4/1b@0.76 D4/1b@0.72 "
    "A2/1b@0.78 E3/1b@0.74 C4/1b@0.76 E3/1b@0.72 "
    "D3/1b@0.80 A3/1b@0.76 F4/1b@0.78 A3/1b@0.74 "
    "D3/1b@0.82 A3/1b@0.78 F4/1b@0.80 A3/1b@0.76 "
    "Bb2/1b@0.80 F3/1b@0.76 D4/1b@0.78 F3/1b@0.74 "
    "C3/1b@0.80 G3/1b@0.76 E4/1b@0.78 G3/1b@0.74 "
)
A_ARP_52 = A_ARP_44 + "A2/1b@0.78 E3/1b@0.74 C4/1b@0.76 E3/1b@0.72 D3/1b@0.80 A3/1b@0.76 F4/1b@0.78 A3/1b@0.74 "
A_BASS_44 = "D1/4b@0.86 Bb1/4b@0.82 C2/4b@0.82 D1/4b@0.86 F1/4b@0.84 G1/4b@0.82 A1/4b@0.82 D1/4b@0.86 D1/4b@0.86 Bb1/4b@0.84 C2/4b@0.82 "
A_BASS_52 = A_BASS_44 + "A1/4b@0.82 D1/4b@0.86 "

B_LEAD_64 = (
    "D4/0.5b@0.84 F4/0.5b@0.78 G4/0.5b@0.80 A4/0.5b@0.84 C5/0.5b@0.82 A4/0.5b@0.78 G4/0.5b@0.80 F4/0.5b@0.76 "
    "D4/0.5b@0.84 E4/0.5b@0.76 F4/0.5b@0.80 A4/0.5b@0.82 Bb4/0.5b@0.84 A4/0.5b@0.78 G4/0.5b@0.78 E4/0.5b@0.76 " * 8
)
B_RIFF_64 = "D3/1b@0.84 A3/0.5b@0.78 D4/0.5b@0.80 F3/1b@0.82 C4/1b@0.78 G3/1b@0.82 Bb3/0.5b@0.78 A3/0.5b@0.78 E3/1b@0.80 A3/1b@0.82 " * 8
B_HOOK_64 = "D4/1.5b@0.86 F4/0.5b@0.80 A4/1b@0.88 G4/1b@0.82 C5/1.5b@0.86 A4/0.5b@0.80 F4/1b@0.84 E4/1b@0.80 " * 8
B_STAB_64 = "r/1b D4,F4,A4/0.5b@0.82 r/0.5b C4,E4,G4/0.5b@0.80 r/1.5b r/1b Bb3,D4,F4/0.5b@0.82 r/0.5b A3,C4,E4/0.5b@0.80 r/1.5b " * 8
B_CHORD_64 = (
    "D3,F3,A3/1b@0.86 D3,F3,A3/1b@0.76 Bb2,D3,F3/1b@0.84 Bb2,D3,F3/1b@0.74 "
    "C3,E3,G3/1b@0.84 C3,E3,G3/1b@0.74 A2,C#3,E3/1b@0.86 A2,C#3,E3/1b@0.76 " * 8
)
B_POWER_64 = "D3,A3/1.5b@0.84 F3,C4/0.5b@0.78 G3,D4/1b@0.82 A3,E4/1b@0.80 " * 16
B_BASS_64 = "D1/1b@0.88 D2/0.5b@0.80 A1/0.5b@0.84 Bb1/1b@0.86 F1/1b@0.84 C2/1b@0.86 G1/0.5b@0.82 A1/0.5b@0.82 A1/1b@0.86 E1/1b@0.84 " * 8
B_909_64 = "C2,F#2/0.5b@0.88 F#2/0.5b@0.74 D2,F#2/0.5b@0.84 F#2/0.5b@0.78 C2,F#2/0.5b@0.86 C2,F#2/0.5b@0.78 D2,A#2/0.5b@0.88 F#2/0.5b@0.78 " * 16

C_MEL_60 = (
    "D4/1b@0.80 F4/0.5b@0.74 G4/0.5b@0.76 A4/1b@0.82 "
    "Bb4/1b@0.80 A4/0.5b@0.74 G4/0.5b@0.76 F4/1b@0.78 "
    "E4/1b@0.78 G4/0.5b@0.74 F4/0.5b@0.76 D4/1b@0.80 "
    "C4/1b@0.78 E4/0.5b@0.74 G4/0.5b@0.76 A4/1b@0.80 " * 5
)
C_CHIME_60 = (
    "D3,F3,A3/1b@0.82 A3,D4,F4/0.5b@0.76 D4/0.5b@0.74 A3,D4,F4/1b@0.78 "
    "Bb2,D3,F3/1b@0.80 F3,Bb3,D4/0.5b@0.74 Bb3/0.5b@0.72 F3,Bb3,D4/1b@0.76 "
    "C3,E3,G3/1b@0.80 G3,C4,E4/0.5b@0.74 C4/0.5b@0.72 G3,C4,E4/1b@0.76 "
    "A2,C#3,E3/1b@0.82 E3,A3,C#4/0.5b@0.76 A3/0.5b@0.74 E3,A3,C#4/1b@0.78 " * 5
)
C_PAD_60 = "D3,A3,F4/3b@0.76 Bb2,F3,D4/3b@0.74 C3,G3,E4/3b@0.74 A2,E3,C#4/3b@0.76 " * 5
C_MP_60 = "C2,F#2/1b@0.80 F#2/0.5b@0.72 D2/0.5b@0.74 F#2/0.5b@0.76 r/0.5b " * 20

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "D-Minor Nordic Crate, Heatbox & Freezer Odyssey — Nordic Folk, Crate Kits, Heatboxes, Freezers & Bitcrushers",
        "track": 2,
        "year": 2026,
        "genre": "D-Minor Nordic Folk, Crate-Kit, Heatbox & Sound-Freezer Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 76, "meter": "4/4"},
        {"at": "52b", "bpm": 114, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 92, "meter": "4/4"},
        {"at": "216b", "bpm": 114, "meter": "4/4"},
        {"at": "280b", "bpm": 76, "meter": "4/4"},
    ],
    "tail": "3.0s",
    "master": {
        "fx": [
            {
                "type": "eq",
                "bands": [
                    {"kind": "lowshelf", "cutoff": "105Hz", "q": 0.707, "gain": "+5.5dB"},
                    {"kind": "highshelf", "cutoff": "5200Hz", "q": 0.707, "gain": "-6.5dB"},
                ],
            },
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. Nordicfolk Langeleik — Norwegian spruce drone zither motif in A & A'
        {"name": "nordicfolk_langeleik_motif", "patch": "nordicfolk-langeleik", "gain": "-8.0dB", "score": A_MEL_52 + rest(228) + A_MEL_44},
        # 2. Nordicfolk Seljefloyte — Norwegian willow overtone flute filigree in A & A'
        {"name": "nordicfolk_seljefloyte_a", "patch": "nordicfolk-seljefloyte", "gain": "-9.5dB", "score": A_MEL_52 + rest(228) + A_MEL_44},
        # 3. Nordicfolk Kokle — Latvian carved Baltic spruce psaltery arps in A & A'
        {"name": "nordicfolk_kokle_arp", "patch": "nordicfolk-kokle", "gain": "-9.5dB", "score": A_ARP_52 + rest(228) + A_ARP_44},
        # 4. Heatbox Mutator — 1995 British dual stereo VCF bed in A & A'
        {"name": "heatbox_mutator_chords", "patch": "heatbox-mutator", "gain": "-10.5dB", "score": A_CHORD_52 + rest(228) + A_CHORD_44},
        # 5. Heatbox OTO BOUM — analog warming bass in A, B, B' & A'
        {"name": "heatbox_otoboum_bass", "patch": "heatbox-otoboum", "gain": "-7.0dB", "score": A_BASS_52 + B_BASS_64 + rest(100) + B_BASS_64 + A_BASS_44},
        # 6. Heatbox Analog Heat — Elektron multimode analog warmth pad in A & A'
        {"name": "heatbox_analogheat_pad", "patch": "heatbox-analogheat", "gain": "-11.5dB", "score": A_CHORD_52 + rest(228) + A_CHORD_44},
        # 7. Nordicfolk Bukkehorn through inline Freezebox Pluspedal + Darkstar glue in A & A'
        {
            "name": "z117_bukkehorn_pluspedal_darkstar",
            "patch": {
                "synth": {"layers": [{"type": "nordicfolk", "nordicfolk": {"kind": "bukkehorn", "wood": 0.74, "sustain": 0.80, "spread": 0.70, "pluck": 0.64, "drone": 0.44, "shimmer": 0.56}}], "amp": "12ms 0 1 320ms"},
                "fx": [
                    {"type": "freezebox", "kind": "pluspedal", "sustain": 0.70, "gliss": 0.42, "tone": 0.64, "layer": 0.58, "spread": 0.70, "mix": 0.54},
                    {"type": "freezebox", "kind": "darkstar", "sustain": 0.72, "gliss": 0.44, "tone": 0.58, "layer": 0.58, "spread": 0.70, "mix": 0.50},
                ],
            },
            "gain": "-11.5dB",
            "score": A_CHORD_52 + rest(228) + A_CHORD_44,
        },
        # 8. Heatbox Sherman — 1997 dual-VCF + FM sample-mangler lead in B & exact B'
        {"name": "heatbox_sherman_lead", "patch": "heatbox-sherman", "gain": "-10.0dB", "score": rest(52) + B_LEAD_64 + rest(100) + B_LEAD_64 + rest(44)},
        # 9. Heatbox Frostwave — Australian screaming resonant filter hook in B & exact B'
        {"name": "heatbox_frostwave_hook", "patch": "heatbox-frostwave", "gain": "-11.0dB", "score": rest(52) + B_HOOK_64 + rest(100) + B_HOOK_64 + rest(44)},
        # 10. Cratekit MPC3000 + ASR-10 + Dustbreak + Swampkit pocket in B & exact B'
        {"name": "cratekit_mpc3000_b", "patch": "cratekit-mpc3000", "gain": "-5.5dB", "score": rest(52) + B_909_64 + rest(100) + B_909_64 + rest(44)},
        {"name": "cratekit_asr10_b", "patch": "cratekit-asr10", "gain": "-9.0dB", "score": rest(52) + B_909_64 + rest(100) + B_909_64 + rest(44)},
        {"name": "cratekit_dustbreak_riff", "patch": "cratekit-dustbreak", "gain": "-9.0dB", "score": rest(52) + B_RIFF_64 + rest(100) + B_RIFF_64 + rest(44)},
        {"name": "cratekit_swampkit_power", "patch": "cratekit-swampkit", "gain": "-8.5dB", "score": rest(52) + B_POWER_64 + rest(100) + B_POWER_64 + rest(44)},
        # 11. Inline Crushbox x5 (biscuit, geiger, bitmap, ottobit, bugcrusher) in B & exact B'
        {
            "name": "z117_crushbox_biscuit_geiger",
            "patch": {
                "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli"}}], "amp": "4ms 0 1 180ms"},
                "fx": [
                    {"type": "crushbox", "kind": "biscuit", "bits": 0.64, "downsample": 0.48, "tone": 0.66, "drive": 0.52, "spread": 0.66, "mix": 0.78},
                    {"type": "crushbox", "kind": "geiger", "bits": 0.62, "downsample": 0.46, "tone": 0.64, "drive": 0.50, "spread": 0.66, "mix": 0.58},
                ],
            },
            "gain": "-11.0dB",
            "score": rest(52) + B_CHORD_64 + rest(100) + B_CHORD_64 + rest(44),
        },
        {
            "name": "z117_crushbox_bitmap_ottobit_bug",
            "patch": {
                "synth": {"layers": ["saw"], "amp": "4ms 0 1 180ms"},
                "fx": [
                    {"type": "crushbox", "kind": "bitmap", "bits": 0.62, "downsample": 0.46, "tone": 0.66, "drive": 0.50, "spread": 0.66, "mix": 0.68},
                    {"type": "crushbox", "kind": "ottobit", "bits": 0.60, "downsample": 0.44, "tone": 0.64, "drive": 0.48, "spread": 0.66, "mix": 0.58},
                    {"type": "crushbox", "kind": "bugcrusher", "bits": 0.58, "downsample": 0.42, "tone": 0.64, "drive": 0.48, "spread": 0.66, "mix": 0.52},
                ],
            },
            "gain": "-11.0dB",
            "score": rest(52) + B_STAB_64 + rest(100) + B_STAB_64 + rest(44),
        },
        # 12. Nordicfolk Hummel — Swedish curved box zither pastoral waltz purely in C 3/4
        {"name": "nordicfolk_hummel_waltz", "patch": "nordicfolk-hummel", "gain": "-8.5dB", "score": rest(116) + C_MEL_60 + rest(148)},
        # 13. Inline Freezebox EHXFreeze + Superego + Infinite on Nordicfolk Kokle purely in C 3/4
        {
            "name": "z117_kokle_freezebox_waltz",
            "patch": {
                "synth": {"layers": [{"type": "nordicfolk", "nordicfolk": {"kind": "kokle", "wood": 0.70, "sustain": 0.82, "spread": 0.74, "pluck": 0.64, "drone": 0.44, "shimmer": 0.72}}], "amp": "8ms 0 1 320ms"},
                "fx": [
                    {"type": "freezebox", "kind": "ehxfreeze", "sustain": 0.70, "gliss": 0.44, "tone": 0.66, "layer": 0.60, "spread": 0.72, "mix": 0.58},
                    {"type": "freezebox", "kind": "superego", "sustain": 0.68, "gliss": 0.50, "tone": 0.66, "layer": 0.58, "spread": 0.72, "mix": 0.52},
                    {"type": "freezebox", "kind": "infinite", "sustain": 0.72, "gliss": 0.42, "tone": 0.66, "layer": 0.60, "spread": 0.72, "mix": 0.50},
                ],
            },
            "gain": "-9.5dB",
            "score": rest(116) + C_CHIME_60 + rest(148),
        },
        # 14. Nordicfolk Langeleik shimmering counter-chime purely in C 3/4
        {"name": "nordicfolk_langeleik_waltz", "patch": "nordicfolk-langeleik", "gain": "-10.0dB", "score": rest(116) + C_CHIME_60 + rest(148)},
        # 15. Nordicfolk Seljefloyte — willow flute pad in C & hushed D whispers
        {
            "name": "nordicfolk_seljefloyte_cd",
            "patch": "nordicfolk-seljefloyte",
            "gain": "-10.5dB",
            "score": rest(116) + C_PAD_60 + "D4/4b@0.22 r/4b F4/4b@0.24 r/4b A4/4b@0.22 r/4b G4/4b@0.20 r/4b D4/4b@0.20 r/4b " + rest(108),
        },
        # 16. Cratekit Jazzbrush 3/4 pulse purely in C
        {"name": "cratekit_jazzbrush_3_4", "patch": "cratekit-jazzbrush", "gain": "-8.5dB", "score": rest(116) + C_MP_60 + rest(148)},
        # 17. Hushed D-minor smooth zero-tremulant sine sanctuary valley purely in D (176..216b @ 92 bpm)
        {"name": "valley_sanctuary_sine", "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}}, "gain": "-18.0dB", "score": rest(176) + "D2,A2/20b@0.48 Bb1,F2/20b@0.44 " + rest(108)},
    ],
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t2v24-probe/chirpers14-t2.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(song['tracks'])} tracks, 324 beats)")
