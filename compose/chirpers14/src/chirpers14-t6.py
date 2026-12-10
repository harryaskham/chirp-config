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
A_CHORD_30 = "B2,F#3,D#4/7b@0.72 A2,E3,C4/7b@0.68 B2,F#3,D#4/7b@0.74 G2,D3,B3/7b@0.70 B2,F#3,D#4/2b@0.70 "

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
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 E5/1b@0.80 D#5/2b@0.82 B4/2b@0.80 "
    "B4/2b@0.84 C5/1b@0.80 D#5/2b@0.86 F#5/2b@0.84 "
    "E5/2b@0.80 D#5/1b@0.78 C5/2b@0.80 B4/4b@0.78 "
)

A_PED_42 = "B1/7b@0.84 A1/7b@0.80 B1/7b@0.86 G1/7b@0.82 F#1/7b@0.84 B1/7b@0.86 "
A_PED_30 = "B1/7b@0.84 A1/7b@0.80 B1/7b@0.86 G1/7b@0.82 B1/2b@0.82 "
A_ROND_56 = "B3/7b@0.70 r/7b D#4/7b@0.68 r/7b F#4/7b@0.70 r/7b B3/7b@0.72 r/7b "
A_ROND_30 = "B3/7b@0.70 r/7b D#4/7b@0.68 r/7b B3/2b@0.68 "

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
        "title": "B Phrygian Radiolab, Maghreb, Siam & Alpen Rondo — Splitbox, Radiolab, Maghreb, Siam & Alpen",
        "track": 6,
        "year": 2026,
        "genre": "BBC Radiolab, Maghreb Gnawa, Siam, Alpen & Splitbox 7/4 Rondo",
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
                    {"kind": "lowshelf", "cutoff": "110Hz", "q": 0.707, "gain": "+2.5dB"},
                    {"kind": "highshelf", "cutoff": "4800Hz", "q": 0.707, "gain": "-3.5dB"},
                ],
            },
            {"type": "gain", "gain": "+1.6dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. A & A' motif & chords (aligned A_MEL_30/A_CHORD_30/A_PED_30 for crisp recurrence!)
        {"name": "maghreb_imzad_motif", "patch": "maghreb-imzad", "gain": "-8.5dB", "score": A_MEL_56 + rest(210) + A_MEL_30},
        {"name": "siam_sawduang_body", "patch": "siam-sawduang", "gain": "-9.0dB", "score": A_ROND_56 + rest(64) + C_MEL_50 + rest(96) + A_ROND_30},
        {"name": "splitbox_lathecut_a", "patch": "splitbox-lathecut", "gain": "-8.5dB", "score": A_CHORD_56 + rest(210) + A_CHORD_30},
        {"name": "alpen_schwyzer_a", "patch": "alpen-schwyzer", "gain": "-10.5dB", "score": rest(14) + A_CHORD_42 + rest(210) + A_CHORD_30},
        {"name": "maghreb_mandole_a", "patch": "maghreb-mandole", "gain": "-9.0dB", "score": rest(14) + A_MEL_42 + rest(210) + A_MEL_30},
        # 2. Splitbox Cellar P-Bass + Maghreb Guembri bass across A, B, C, B' & A'
        {"name": "splitbox_cellar_bass", "patch": "splitbox-cellar", "gain": "-3.5dB", "score": rest(14) + A_PED_42 + B_BASS_64 + C_BASS_50 + rest(32) + B_BASS_64 + A_PED_30},
        {"name": "maghreb_guembri_bass", "patch": "maghreb-guembri", "gain": "-5.0dB", "score": rest(14) + A_PED_42 + B_BASS_64 + C_BASS_50 + rest(32) + B_BASS_64 + A_PED_30},
        # 3. Maghreb Qraqeb + Alpen Trychle percussion driving A, B & B', A'
        {"name": "maghreb_qraqeb_ab", "patch": "maghreb-qraqeb", "gain": "-13.5dB", "score": rest(14) + ("B2/1.5b@0.78 F#3/2b@0.74 B2/1.5b@0.78 E3/2b@0.74 " * 6) + B_909_64 + rest(82) + B_909_64 + ("B2/1.5b@0.78 F#3/2b@0.74 B2/1.5b@0.78 E3/2b@0.74 " * 4) + "B2/1b@0.76 F#3/1b@0.72 "},
        {"name": "alpen_trychle_ab", "patch": "alpen-trychle", "gain": "-13.5dB", "score": rest(14) + ("B1/3.5b@0.78 F#2/3.5b@0.74 " * 6) + B_SYNC_64 + rest(82) + B_SYNC_64 + ("B1/3.5b@0.78 F#2/3.5b@0.74 " * 4) + "B1/2b@0.76 "},
        # 4. 4/4 B & exact B' showcasing ALL remaining z120 modes
        {"name": "maghreb_ghaita_b", "patch": "maghreb-ghaita", "gain": "-10.0dB", "score": rest(56) + B_LEAD_64 + rest(82) + B_LEAD_64 + rest(30)},
        {"name": "alpen_schalmei_b", "patch": "alpen-schalmei", "gain": "-10.5dB", "score": rest(56) + B_RIFF_64 + rest(82) + B_RIFF_64 + rest(30)},
        {"name": "alpen_buechel_b", "patch": "alpen-buechel", "gain": "-10.5dB", "score": rest(56) + ("B1/8b@0.80 " * 8) + rest(82) + ("B1/8b@0.80 " * 8) + rest(30)},
        {"name": "alpen_raffele_b", "patch": "alpen-raffele", "gain": "-10.0dB", "score": rest(56) + B_STAB_64 + rest(82) + B_STAB_64 + rest(30)},
        {"name": "splitbox_ukgarage_b", "patch": "splitbox-ukgarage", "gain": "-10.0dB", "score": rest(56) + B_LEAD_64 + rest(82) + B_LEAD_64 + rest(30)},
        {"name": "splitbox_dubsplit_b", "patch": "splitbox-dubsplit", "gain": "-10.0dB", "score": rest(56) + B_CHORD_64 + rest(82) + B_CHORD_64 + rest(30)},
        {"name": "splitbox_optimod_b", "patch": "splitbox-optimod", "gain": "-10.5dB", "score": rest(56) + B_STAB_64 + rest(82) + B_STAB_64 + rest(30)},
        {"name": "radiolab_wobbulator_b", "patch": "radiolab-wobbulator", "gain": "-11.0dB", "score": rest(56) + B_RIFF_64 + rest(82) + B_RIFF_64 + rest(30)},
        {"name": "radiolab_lampshade_b", "patch": "radiolab-lampshade", "gain": "-10.5dB", "score": rest(56) + ("B3/1b@0.76 r/1b F#3/1b@0.72 r/1b B3/1b@0.76 r/1b D#4/1b@0.74 r/1b " * 8) + rest(82) + ("B3/1b@0.76 r/1b F#3/1b@0.72 r/1b B3/1b@0.76 r/1b D#4/1b@0.74 r/1b " * 8) + rest(30)},
        {"name": "radiolab_wireharp_b", "patch": "radiolab-wireharp", "gain": "-10.5dB", "score": rest(56) + B_CHORD_64 + rest(82) + B_CHORD_64 + rest(30)},
        {"name": "siam_phin_b", "patch": "siam-phin", "gain": "-10.0dB", "score": rest(56) + B_RIFF_64 + rest(82) + B_RIFF_64 + rest(30)},
        {"name": "siam_chapei_b", "patch": "siam-chapei", "gain": "-10.0dB", "score": rest(56) + B_CHORD_64 + rest(82) + B_CHORD_64 + rest(30)},
        # 5. C & hushed D whispers: Radiolab Tapemelt + Testbank + Siam Khlui + Dannguyet
        {"name": "radiolab_tapemelt_c", "patch": "radiolab-tapemelt", "gain": "-9.5dB", "score": rest(120) + C_CHORD_50 + rest(126)},
        {"name": "siam_dannguyet_c", "patch": "siam-dannguyet", "gain": "-9.5dB", "score": rest(120) + C_BELL_50 + rest(126)},
        {
            "name": "siam_khlui_cd",
            "patch": "siam-khlui",
            "gain": "-9.0dB",
            "score": rest(120) + C_ARP_50 + "B3/4b@0.26 r/4b D#4/4b@0.28 r/4b F#4/4b@0.26 r/4b B3/4b@0.24 r/4b " + rest(94),
        },
        {
            "name": "radiolab_testbank_cd",
            "patch": "radiolab-testbank",
            "gain": "-9.5dB",
            "score": rest(120) + C_HIGH_50 + "B3/8b@0.24 C4/8b@0.22 D#4/8b@0.24 B3/8b@0.20 " + rest(94),
        },
        # 6. Hushed smooth zero-tremulant B-Phrygian midnight sine halo purely in D (170..202b @ 62 bpm 12/8)
        {
            "name": "midnight_phrygian_sine_halo",
            "patch": {"synth": {"layers": ["sine"], "amp": "120ms 0 1 600ms"}},
            "gain": "-18.0dB",
            "score": rest(170) + "B2,F#3/16b@0.48 C3,G3/16b@0.44 " + rest(94),
        },
    ],
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t6v12-probe/chirpers14-t6.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(song['tracks'])} tracks, 296 beats)")
