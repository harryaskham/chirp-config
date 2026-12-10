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
        "title": "D-Minor Pacific, Glass & Synth-Pedal Odyssey — Polynesian Aerophones, Singing Glass Harps & Analog Synth Pedals",
        "track": 2,
        "year": 2026,
        "genre": "D-Minor Pacific Aerophone, Crystallophone & Synth-Pedal Rondo",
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
                    {"kind": "lowshelf", "cutoff": "95Hz", "q": 0.707, "gain": "+3.5dB"},
                    {"kind": "highshelf", "cutoff": "6500Hz", "q": 0.707, "gain": "-4.5dB"},
                ],
            },
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. Polynesia Putorino — Maori carved wooden bugle-flute motif in A & A'
        {"name": "polynesia_putorino_motif", "patch": "polynesia-putorino", "gain": "-8.0dB", "score": A_MEL_52 + rest(228) + A_MEL_44},
        # 2. Glassharp Glassmarimba — percussive tempered glass filigree in A & A'
        {"name": "glassharp_glassmarimba_a", "patch": "glassharp-glassmarimba", "gain": "-9.5dB", "score": A_MEL_52 + rest(228) + A_MEL_44},
        # 3. Polynesia Koauau — Maori intimate wooden flute arps in A & A'
        {"name": "polynesia_koauau_arp", "patch": "polynesia-koauau", "gain": "-9.5dB", "score": A_ARP_52 + rest(228) + A_ARP_44},
        # 4. Glassharp (Glassharp) — wet-finger singing crystal bed in A & A'
        {"name": "glassharp_crystal_chords", "patch": "glassharp-glassharp", "gain": "-10.5dB", "score": A_CHORD_52 + rest(228) + A_CHORD_44},
        # 5. Synthpedal SYB-3 — Boss resonant bass synth in A, B, B' & A'
        {"name": "synthpedal_syb3_foundation", "patch": "synthpedal-syb3", "gain": "-10.5dB", "score": A_BASS_52 + B_BASS_64 + rest(100) + B_BASS_64 + A_BASS_44},
        # 6. Dibox REDDI P-Bass foundation in A, B, B' & A'
        {"name": "dibox_reddi_bass", "patch": "dibox-reddi", "gain": "-7.0dB", "score": A_BASS_52 + B_BASS_64 + rest(100) + B_BASS_64 + A_BASS_44},
        # 7. Glassharp Pyrophone — singing-flame glass pipes glue in A & A'
        {"name": "glassharp_pyrophone_pad", "patch": "glassharp-pyrophone", "gain": "-11.5dB", "score": A_CHORD_52 + rest(228) + A_CHORD_44},
        # 8. Synthpedal Microsynth — 1980 EHX sub-octave & resonant sweep lead in B & exact B'
        {"name": "synthpedal_microsynth_lead", "patch": "synthpedal-microsynth", "gain": "-10.0dB", "score": rest(52) + B_LEAD_64 + rest(100) + B_LEAD_64 + rest(44)},
        # 9. Polynesia Toere — Tahitian carved hardwood slit drum riff in B & exact B'
        {"name": "polynesia_toere_riff", "patch": "polynesia-toere", "gain": "-9.0dB", "score": rest(52) + B_RIFF_64 + rest(100) + B_RIFF_64 + rest(44)},
        # 10. Synthpedal Bit Commander — EQD four-voice square synth hook in B & exact B'
        {"name": "synthpedal_bitcommander_hook", "patch": "synthpedal-bitcommander", "gain": "-11.0dB", "score": rest(52) + B_HOOK_64 + rest(100) + B_HOOK_64 + rest(44)},
        # 11. Glassharp Icebell — spun-crystal high stabs in B & exact B'
        {"name": "glassharp_icebell_stab", "patch": "glassharp-icebell", "gain": "-10.5dB", "score": rest(52) + B_STAB_64 + rest(100) + B_STAB_64 + rest(44)},
        # 12. Synthpedal Blue Box — 1974 MXR two-octave-down CMOS glitch chords in B & exact B'
        {"name": "synthpedal_bluebox_chords", "patch": "synthpedal-bluebox", "gain": "-11.5dB", "score": rest(52) + B_CHORD_64 + rest(100) + B_CHORD_64 + rest(44)},
        # 13. Polynesia Pate — Samoan deep hollow log slit percussion power riff in B & exact B'
        {"name": "polynesia_pate_power", "patch": "polynesia-pate", "gain": "-9.0dB", "score": rest(52) + B_POWER_64 + rest(100) + B_POWER_64 + rest(44)},
        # 14. Synthpedal Data Corrupter — EQD PLL master/sub accents in B & exact B'
        {"name": "synthpedal_datacorrupter_crunch", "patch": "synthpedal-datacorrupter", "gain": "-12.0dB", "score": rest(52) + B_CHORD_64 + rest(100) + B_CHORD_64 + rest(44)},
        # 15. Limitbox Compex TR-909 pocket in B & exact B'
        {
            "name": "limitbox_compex_tr909",
            "patch": {
                "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 140ms"},
                "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.68, "release": 0.34, "tone": 0.72, "iron": 0.70, "spread": 0.44, "mix": 0.88}],
            },
            "gain": "-5.5dB",
            "score": rest(52) + B_909_64 + rest(100) + B_909_64 + rest(44),
        },
        # 16. Polynesia Noseflute — Polynesian bamboo nose flute pastoral waltz purely in C 3/4
        {"name": "polynesia_noseflute_waltz", "patch": "polynesia-noseflute", "gain": "-8.5dB", "score": rest(116) + C_MEL_60 + rest(148)},
        # 17. Glassharp Glassmarimba — sparkling glass counter-chime purely in C 3/4
        {"name": "glassharp_glassmarimba_waltz", "patch": "glassharp-glassmarimba", "gain": "-9.0dB", "score": rest(116) + C_CHIME_60 + rest(148)},
        # 18. Glassharp Verrophone — vertical borosilicate tube organ waltz chords purely in C 3/4
        {"name": "glassharp_verrophone_waltz", "patch": "glassharp-verrophone", "gain": "-10.0dB", "score": rest(116) + C_CHIME_60 + rest(148)},
        # 19. Polynesia Koauau — wooden flute pad in C & hushed D whispers
        {
            "name": "polynesia_koauau_cd",
            "patch": "polynesia-koauau",
            "gain": "-10.5dB",
            "score": rest(116) + C_PAD_60 + "D4/4b@0.22 r/4b F4/4b@0.24 r/4b A4/4b@0.22 r/4b G4/4b@0.20 r/4b D4/4b@0.20 r/4b " + rest(108),
        },
        # 20. MiniPops-7 3/4 pulse purely in C
        {"name": "drumbox_minipops_3_4", "patch": {"synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "minipops"}}], "amp": "2ms 0 1 160ms"}}, "gain": "-8.5dB", "score": rest(116) + C_MP_60 + rest(148)},
        # 21. Hushed D-minor smooth zero-tremulant sine sanctuary valley purely in D (176..216b @ 92 bpm)
        {"name": "valley_sanctuary_sine", "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}}, "gain": "-18.0dB", "score": rest(176) + "D2,A2/20b@0.48 Bb1,F2/20b@0.44 " + rest(108)},
    ],
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t2v24-probe/chirpers14-t2.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(song['tracks'])} tracks, 324 beats)")
