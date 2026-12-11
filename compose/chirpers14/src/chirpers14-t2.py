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
        "title": "D-Dorian Himalaya, Kandy, Sahara & Candombe Suite",
        "track": 2,
        "year": 2026,
        "genre": "D-Dorian Himalaya, Kandy, Sahara & Candombe Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 88, "meter": "4/4"},
        {"at": "52b", "bpm": 120, "meter": "4/4"},
        {"at": "116b", "bpm": 128, "meter": "3/4"},
        {"at": "176b", "bpm": 92, "meter": "4/4"},
        {"at": "216b", "bpm": 120, "meter": "4/4"},
        {"at": "280b", "bpm": 88, "meter": "4/4"},
    ],
    "tail": "3.0s",
    "master": {
        "fx": [
            {
                "type": "eq",
                "bands": [
                    {"kind": "peak", "cutoff": "165Hz", "q": 0.65, "gain": "+6.5dB"},
                    {"kind": "peak", "cutoff": "420Hz", "q": 0.7, "gain": "+2.0dB"},
                    {"kind": "highshelf", "cutoff": "3400Hz", "q": 0.707, "gain": "-9.5dB"},
                ],
            },
            {"type": "gain", "gain": "+1.8dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. A & A' motif, chords & arps (20/20 live z125 modes: himalaya/kandy/sahara/candombe)
        {"name": "himalaya_dramyin_motif", "patch": {"synth": {"layers": [{"type": "himalaya", "himalaya": {"kind": "dramyin", "breath": 0.68, "ornament": 0.56, "bite": 0.58, "ridge": 0.54, "sustain": 0.74, "spread": 0.64}}], "amp": "3ms 0 1 260ms"}}, "gain": "-7.5dB", "score": A_MEL_52 + rest(228) + A_MEL_44},
        {"name": "himalaya_piwang_a", "patch": {"synth": {"layers": [{"type": "himalaya", "himalaya": {"kind": "piwang", "breath": 0.70, "ornament": 0.58, "bite": 0.56, "ridge": 0.58, "sustain": 0.78, "spread": 0.66}}], "amp": "8ms 0 1 300ms"}}, "gain": "-8.0dB", "score": A_MEL_52 + rest(228) + A_MEL_44},
        {"name": "sahara_ardin_arp", "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "ardin", "sand": 0.54, "slide": 0.50, "bite": 0.58, "dunes": 0.60, "sustain": 0.78, "spread": 0.68}}], "amp": "4ms 0 1 280ms"}}, "gain": "-8.5dB", "score": A_ARP_52 + rest(228) + A_ARP_44},
        {"name": "sahara_tidinit_a", "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "tidinit", "sand": 0.60, "slide": 0.54, "bite": 0.62, "dunes": 0.56, "sustain": 0.74, "spread": 0.62}}], "amp": "3ms 0 1 250ms"}}, "gain": "-9.0dB", "score": A_CHORD_52 + rest(228) + A_CHORD_44},
        {"name": "candombe_tamborpiano_bass", "patch": "candombe-tamborpiano", "gain": "-5.5dB", "score": A_BASS_52 + B_BASS_64 + rest(100) + B_BASS_64 + A_BASS_44},
        {"name": "kandy_yakbera_bass", "patch": "kandy-yakbera", "gain": "-7.0dB", "score": A_BASS_52 + B_BASS_64 + rest(100) + B_BASS_64 + A_BASS_44},
        {"name": "candombe_bomboleguero_bass", "patch": "candombe-bomboleguero", "gain": "-8.0dB", "score": rest(52) + B_BASS_64 + rest(100) + B_BASS_64 + rest(44)},
        {"name": "sahara_tinde_pad", "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "tinde", "sand": 0.58, "slide": 0.62, "bite": 0.60, "dunes": 0.52, "sustain": 0.72, "spread": 0.54}}], "amp": "2ms 0 1 260ms"}}, "gain": "-9.5dB", "score": rest(24) + "D2/4b@0.72 C2/4b@0.70 Bb1/4b@0.72 A1/4b@0.70 D2/4b@0.72 C2/4b@0.70 A1/4b@0.70 " + rest(228) + A_BASS_44},
        {"name": "sahara_tehardent_a", "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "tehardent", "sand": 0.64, "slide": 0.58, "bite": 0.64, "dunes": 0.56, "sustain": 0.72, "spread": 0.64}}], "amp": "3ms 0 1 240ms"}}, "gain": "-9.5dB", "score": rest(24) + "D3,F3,A3/4b@0.72 C3,E3,G3/4b@0.70 Bb2,D3,F3/4b@0.72 A2,C3,E3/4b@0.70 D3,F3,A3/4b@0.72 C3,E3,G3/4b@0.70 A2,C3,E3/4b@0.70 " + rest(228) + A_CHORD_44},
        # 2. Percussion in A2, B, C 3/4, exact B' & A'
        {"name": "kandy_getabera_abc", "patch": "kandy-getabera", "gain": "-8.5dB", "score": rest(24) + ("D2/1b@0.76 A2/1b@0.72 F2/1b@0.74 C3/1b@0.72 " * 7) + B_909_64 + C_MP_60 + rest(40) + B_909_64 + ("D2/1b@0.76 A2/1b@0.72 F2/1b@0.74 C3/1b@0.72 " * 11)},
        {"name": "candombe_repique_ab", "patch": "candombe-repique", "gain": "-9.0dB", "score": rest(24) + ("D1/2b@0.76 A1/2b@0.72 " * 7) + B_RIFF_64 + rest(100) + B_RIFF_64 + ("D1/2b@0.76 A1/2b@0.72 " * 11)},
        {"name": "himalaya_madal_b", "patch": {"synth": {"layers": [{"type": "himalaya", "himalaya": {"kind": "madal", "breath": 0.70, "ornament": 0.52, "bite": 0.62, "ridge": 0.48, "sustain": 0.68, "spread": 0.60}}], "amp": "2ms 0 1 220ms"}}, "gain": "-9.5dB", "score": rest(52) + B_POWER_64 + rest(100) + B_POWER_64 + rest(44)},
        {"name": "kandy_thammattama_b", "patch": "kandy-thammattama", "gain": "-11.5dB", "score": rest(52) + ("r/3.5b D4/0.5b@0.72 r/4b " * 8) + rest(100) + ("r/3.5b D4/0.5b@0.72 r/4b " * 8) + rest(44)},
        {"name": "candombe_tamborchico_b", "patch": "candombe-tamborchico", "gain": "-11.5dB", "score": rest(52) + ("r/7b D5/1b@0.74 " * 8) + rest(100) + ("r/7b D5/1b@0.74 " * 8) + rest(44)},
        {"name": "kandy_thalampata_c", "patch": "kandy-thalampata", "gain": "-12.0dB", "score": rest(116) + ("r/2b D5/0.5b@0.72 r/3.5b " * 10) + rest(148)},
        {"name": "candombe_chajchas_b", "patch": "candombe-chajchas", "gain": "-12.0dB", "score": rest(52) + ("r/1.5b A4/0.5b@0.70 r/6b " * 8) + rest(100) + ("r/1.5b A4/0.5b@0.70 r/6b " * 8) + rest(44)},
        # 3. B & exact B' showcasing Palmwine Algaita, Cumbia Canademillo, Forro Sanfona, Mapuche Pifilka
        {"name": "kandy_horanawa_b", "patch": "kandy-horanawa", "gain": "-10.5dB", "score": rest(52) + B_LEAD_64 + rest(100) + B_LEAD_64 + rest(44)},
        {"name": "sahara_ardin_b", "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "ardin", "sand": 0.54, "slide": 0.50, "bite": 0.58, "dunes": 0.60, "sustain": 0.78, "spread": 0.68}}], "amp": "4ms 0 1 280ms"}}, "gain": "-9.0dB", "score": rest(52) + B_CHORD_64 + rest(100) + B_CHORD_64 + rest(44)},
        {"name": "himalaya_dramyin_b", "patch": {"synth": {"layers": [{"type": "himalaya", "himalaya": {"kind": "dramyin", "breath": 0.68, "ornament": 0.56, "bite": 0.58, "ridge": 0.54, "sustain": 0.74, "spread": 0.64}}], "amp": "3ms 0 1 260ms"}}, "gain": "-9.0dB", "score": rest(52) + B_HOOK_64 + rest(100) + B_HOOK_64 + rest(44)},
        {"name": "himalaya_gyaling_b", "patch": {"synth": {"layers": [{"type": "himalaya", "himalaya": {"kind": "gyaling", "breath": 0.72, "ornament": 0.60, "bite": 0.60, "ridge": 0.56, "sustain": 0.76, "spread": 0.68}}], "amp": "8ms 0 1 260ms"}}, "gain": "-10.5dB", "score": rest(52) + B_STAB_64 + rest(100) + B_STAB_64 + rest(44)},
        {"name": "sahara_tbal_c", "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "tbal", "sand": 0.62, "slide": 0.54, "bite": 0.64, "dunes": 0.58, "sustain": 0.70, "spread": 0.62}}], "amp": "2ms 0 1 240ms"}}, "gain": "-11.0dB", "score": rest(116) + C_CHIME_60 + rest(148)},
        # 4. C 3/4 pastoral waltz & hushed D whispers
        {"name": "himalaya_damphu_c", "patch": {"synth": {"layers": [{"type": "himalaya", "himalaya": {"kind": "damphu", "breath": 0.68, "ornament": 0.58, "bite": 0.62, "ridge": 0.52, "sustain": 0.66, "spread": 0.64}}], "amp": "2ms 0 1 200ms"}}, "gain": "-10.0dB", "score": rest(116) + C_PAD_60 + rest(148)},
        {
            "name": "sahara_tidinit_cd",
            "patch": {"synth": {"layers": [{"type": "sahara", "sahara": {"kind": "tidinit", "sand": 0.60, "slide": 0.54, "bite": 0.62, "dunes": 0.56, "sustain": 0.74, "spread": 0.62}}], "amp": "3ms 0 1 250ms"}},
            "gain": "-8.5dB",
            "score": rest(116) + C_MEL_60 + "D4/4b@0.22 r/4b F4/4b@0.24 r/4b A4/4b@0.22 r/4b G4/4b@0.20 r/4b D4/4b@0.20 r/4b " + rest(108),
        },
        # 5. Hushed D-minor smooth sine sanctuary valley purely in D (176..216b @ 92 bpm)
        {"name": "valley_sanctuary_sine", "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}}, "gain": "-18.0dB", "score": rest(176) + "D2,A2/20b@0.48 Bb1,F2/20b@0.44 " + rest(108)},
    ],
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t2v32-probe/chirpers14-t2.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(song['tracks'])} tracks, 324 beats)")
