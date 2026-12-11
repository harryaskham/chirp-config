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
A_ROND_42 = A_MEL_42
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
        "title": "B-Phrygian Himalaya, Kandy, Sahara & Candombe Nocturne",
        "track": 6,
        "year": 2026,
        "genre": "B-Phrygian Himalaya, Kandy, Sahara & Candombe 7/4 Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 90, "meter": "7/4"},
        {"at": "56b", "bpm": 92, "meter": "4/4"},
        {"at": "120b", "bpm": 96, "meter": "5/4"},
        {"at": "170b", "bpm": 74, "meter": "12/8"},
        {"at": "202b", "bpm": 92, "meter": "4/4"},
        {"at": "266b", "bpm": 90, "meter": "7/4"},
    ],
    "tail": "3.0s",
    "master": {
        "fx": [
            {
                "type": "eq",
                "bands": [
                    {"kind": "peak", "cutoff": "160Hz", "q": 0.65, "gain": "+6.0dB"},
                    {"kind": "peak", "cutoff": "420Hz", "q": 0.7, "gain": "+1.8dB"},
                    {"kind": "highshelf", "cutoff": "3400Hz", "q": 0.707, "gain": "-9.5dB"},
                ],
            },
            {"type": "gain", "gain": "-1.6dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. A & A' motif & chords (20/20 live z125 modes: himalaya/kandy/sahara/candombe)
        {"name": "himalaya_dramyin_motif", "patch": {"synth": {"layers": [{"type": "himalaya", "himalaya": {"kind": "dramyin", "breath": 0.68, "ornament": 0.56, "bite": 0.58, "ridge": 0.54, "sustain": 0.74, "spread": 0.64}}], "amp": "3ms 0 1 260ms"}}, "gain": "-7.5dB", "score": A_MEL_56 + rest(210) + A_MEL_42},
        {"name": "sahara_ardin_body", "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "ardin", "sand": 0.54, "slide": 0.50, "bite": 0.58, "dunes": 0.60, "sustain": 0.78, "spread": 0.68}}], "amp": "4ms 0 1 280ms"}}, "gain": "-8.5dB", "score": A_ROND_56 + rest(64) + C_MEL_50 + rest(96) + A_ROND_42},
        {"name": "sahara_tehardent_a", "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "tehardent", "sand": 0.64, "slide": 0.58, "bite": 0.64, "dunes": 0.56, "sustain": 0.72, "spread": 0.64}}], "amp": "3ms 0 1 240ms"}}, "gain": "-9.5dB", "score": A_CHORD_56 + rest(210) + A_CHORD_42},
        {"name": "himalaya_piwang_a", "patch": {"synth": {"layers": [{"type": "himalaya", "himalaya": {"kind": "piwang", "breath": 0.70, "ornament": 0.58, "bite": 0.56, "ridge": 0.58, "sustain": 0.78, "spread": 0.66}}], "amp": "8ms 0 1 300ms"}}, "gain": "-8.0dB", "score": A_MEL_56 + rest(210) + A_MEL_42},
        {"name": "sahara_tidinit_a", "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "tidinit", "sand": 0.60, "slide": 0.54, "bite": 0.62, "dunes": 0.56, "sustain": 0.74, "spread": 0.62}}], "amp": "3ms 0 1 250ms"}}, "gain": "-9.0dB", "score": A_CHORD_56 + rest(210) + A_CHORD_42},
        {"name": "sahara_tinde_a", "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "tinde", "sand": 0.58, "slide": 0.62, "bite": 0.60, "dunes": 0.52, "sustain": 0.72, "spread": 0.54}}], "amp": "2ms 0 1 260ms"}}, "gain": "-9.5dB", "score": rest(14) + A_PED_42 + rest(210) + A_PED_42},
        # 2. Cumbia Tambora + Palmwine Gome + Forro Zabumba bass across A, B, C, B' & A'
        {"name": "candombe_tamborpiano_bass", "patch": "candombe-tamborpiano", "gain": "-3.5dB", "score": rest(14) + A_PED_42 + B_BASS_64 + C_BASS_50 + rest(32) + B_BASS_64 + A_PED_42},
        {"name": "kandy_yakbera_bass", "patch": "kandy-yakbera", "gain": "-5.5dB", "score": rest(14) + A_PED_42 + B_BASS_64 + C_BASS_50 + rest(32) + B_BASS_64 + A_PED_42},
        {"name": "candombe_bomboleguero_b", "patch": "candombe-bomboleguero", "gain": "-12.0dB", "score": rest(56) + B_BASS_64 + rest(82) + B_BASS_64 + rest(42)},
        # 3. Cumbia Alegre + Palmwine Atumpan + Mapuche Kultrun + top shakers/bells
        {"name": "kandy_getabera_ab", "patch": "kandy-getabera", "gain": "-15.0dB", "score": rest(14) + ("B2/1.5b@0.78 F#3/2b@0.74 B2/1.5b@0.78 E3/2b@0.74 " * 6) + B_909_64 + rest(82) + B_909_64 + ("B2/1.5b@0.78 F#3/2b@0.74 B2/1.5b@0.78 E3/2b@0.74 " * 6)},
        {"name": "candombe_repique_ab", "patch": "candombe-repique", "gain": "-15.5dB", "score": rest(14) + ("B1/3.5b@0.78 F#2/3.5b@0.74 " * 6) + B_SYNC_64 + rest(82) + B_SYNC_64 + ("B1/3.5b@0.78 F#2/3.5b@0.74 " * 6)},
        {"name": "himalaya_madal_b", "patch": {"synth": {"layers": [{"type": "himalaya", "himalaya": {"kind": "madal", "breath": 0.70, "ornament": 0.52, "bite": 0.62, "ridge": 0.48, "sustain": 0.68, "spread": 0.60}}], "amp": "2ms 0 1 220ms"}}, "gain": "-9.5dB", "score": rest(56) + B_STAB_64 + rest(82) + B_STAB_64 + rest(42)},
        {"name": "kandy_thammattama_b", "patch": "kandy-thammattama", "gain": "-14.0dB", "score": rest(56) + ("r/3.5b B4/0.5b@0.72 r/4b " * 8) + rest(82) + ("r/3.5b B4/0.5b@0.72 r/4b " * 8) + rest(42)},
        {"name": "candombe_tamborchico_b", "patch": "candombe-tamborchico", "gain": "-14.0dB", "score": rest(56) + ("B4/1b@0.76 r/1b F#4/1b@0.72 r/1b B4/1b@0.76 r/1b D#5/1b@0.74 r/1b " * 8) + rest(82) + ("B4/1b@0.76 r/1b F#4/1b@0.72 r/1b B4/1b@0.76 r/1b D#5/1b@0.74 r/1b " * 8) + rest(42)},
        {"name": "kandy_thalampata_c", "patch": "kandy-thalampata", "gain": "-12.0dB", "score": rest(120) + ("r/2b B4/0.5b@0.72 r/2.5b " * 10) + rest(138)},
        {"name": "candombe_chajchas_b", "patch": "candombe-chajchas", "gain": "-14.5dB", "score": rest(56) + ("r/1.5b F#4/0.5b@0.70 r/6b " * 8) + rest(82) + ("r/1.5b F#4/0.5b@0.70 r/6b " * 8) + rest(42)},
        # 4. 4/4 B & exact B' showcasing Palmwine Algaita, Cumbia Canademillo, Forro Sanfona, Mapuche Pifilka
        {"name": "kandy_horanawa_b", "patch": "kandy-horanawa", "gain": "-12.5dB", "score": rest(56) + B_LEAD_64 + rest(82) + B_LEAD_64 + rest(42)},
        {"name": "sahara_ardin_b", "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "ardin", "sand": 0.54, "slide": 0.50, "bite": 0.58, "dunes": 0.60, "sustain": 0.78, "spread": 0.68}}], "amp": "4ms 0 1 280ms"}}, "gain": "-9.0dB", "score": rest(56) + B_CHORD_64 + rest(82) + B_CHORD_64 + rest(42)},
        {"name": "himalaya_gyaling_b", "patch": {"synth": {"layers": [{"type": "himalaya", "himalaya": {"kind": "gyaling", "breath": 0.72, "ornament": 0.60, "bite": 0.60, "ridge": 0.56, "sustain": 0.76, "spread": 0.68}}], "amp": "8ms 0 1 260ms"}}, "gain": "-10.5dB", "score": rest(56) + B_RIFF_64 + rest(82) + B_RIFF_64 + rest(42)},
        {"name": "sahara_tbal_c", "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "tbal", "sand": 0.62, "slide": 0.54, "bite": 0.64, "dunes": 0.58, "sustain": 0.70, "spread": 0.62}}], "amp": "2ms 0 1 240ms"}}, "gain": "-13.5dB", "score": rest(120) + C_BELL_50 + rest(138)},
        # 5. C & hushed D whispers
        {"name": "himalaya_damphu_c", "patch": {"synth": {"layers": [{"type": "himalaya", "himalaya": {"kind": "damphu", "breath": 0.68, "ornament": 0.58, "bite": 0.62, "ridge": 0.52, "sustain": 0.66, "spread": 0.64}}], "amp": "2ms 0 1 200ms"}}, "gain": "-10.0dB", "score": rest(120) + C_CHORD_50 + rest(138)},
        {
            "name": "sahara_ardin_cd",
            "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "ardin", "sand": 0.54, "slide": 0.50, "bite": 0.58, "dunes": 0.60, "sustain": 0.78, "spread": 0.68}}], "amp": "4ms 0 1 280ms"}},
            "gain": "-8.5dB",
            "score": rest(120) + C_ARP_50 + "B3/4b@0.26 r/4b D#4/4b@0.28 r/4b F#4/4b@0.26 r/4b B3/4b@0.24 r/4b " + rest(106),
        },
        {
            "name": "sahara_tidinit_cd",
            "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "tidinit", "sand": 0.60, "slide": 0.54, "bite": 0.62, "dunes": 0.56, "sustain": 0.74, "spread": 0.62}}], "amp": "3ms 0 1 250ms"}},
            "gain": "-8.5dB",
            "score": rest(120) + C_HIGH_50 + "B3/8b@0.24 C4/8b@0.22 D#4/8b@0.24 B3/8b@0.20 " + rest(106),
        },
        # 6. Hushed smooth B-Phrygian midnight sine halo purely in D (170..202b @ 62 bpm 12/8)
        {
            "name": "midnight_phrygian_sine_halo",
            "patch": {"synth": {"layers": ["sine"], "amp": "120ms 0 1 600ms"}},
            "gain": "-18.0dB",
            "score": rest(170) + "B2,F#3/16b@0.48 C3,G3/16b@0.44 " + rest(106),
        },
    ],
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t6v16-probe/chirpers14-t6.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(song['tracks'])} tracks, 308 beats)")
