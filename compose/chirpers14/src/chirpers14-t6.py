#!/usr/bin/env python3
"""chirpers14-t6 v5 generator — B Phrygian Imperial Court, Virtual-Analog Synths, Talkboxes & Orchestral Pit (z107 pin e6d3d12b).

Keeps chirpers14-t6's B Phrygian Dominant (B-C-D#-E-F#-G-A) 6-movement 296-beat (7/4 + 4/4 + 5/8 + 12/8)
A-B-C-D-B'-A' rondo while showcasing all 4 newly live z107 engines (all 20 modes):
- 15 new libguard-clean additive patches:
  - vasynth-* (x5: nordlead, waldorfq, supernova, an1x, jd800)
  - talkbox-* (x5: heil, banshee, humanizer, korgvocal, robotalk)
  - gagaku-* (x5: biwa, hichiriki, ryuteki, ajaeng, dungchen)
- 5 inline orchperc modes (chimes, glockenspiel, xylophone, castanets, templeblock),
  plus a warm P-Bass / TR-909 pocket and smooth hushed D sanctuary halo.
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


# Section beats (296 total):
# A  :   0.. 56 (56b @ 68 bpm, 7/4)
# B  :  56..120 (64b @ 98 bpm, 4/4)
# C  : 120..170 (50b @116 bpm, 5/8)
# D  : 170..202 (32b @ 62 bpm, 12/8 — hushed zero-tremulant midnight court valley)
# B' : 202..266 (64b @ 98 bpm, 4/4 — exact repeat of B)
# A' : 266..296 (30b @ 68 bpm, 7/4 — faithful reprise of A)

A_SUP_56 = (
    "B2,F#3,D#4/7b@0.72 C3,G3,E4/7b@0.70 B2,F#3,D#4/7b@0.72 A2,E3,C4/7b@0.68 "
    "B2,F#3,D#4/7b@0.74 G2,D3,B3/7b@0.70 F#2,C#3,A#3/7b@0.72 B2,F#3,D#4/7b@0.74 "
)
A_SUP_30 = "B2,F#3,D#4/7b@0.74 C3,G3,E4/7b@0.72 B2,F#3,D#4/8b@0.74 F#2,D#3,B3/8b@0.70 "

A_HICH_56 = (
    "B4/2b@0.82 C5/1b@0.78 D#5/2b@0.84 E5/2b@0.80 "
    "D#5/2b@0.80 C5/1b@0.76 B4/2b@0.82 A4/2b@0.76 "
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 E5/1b@0.80 D#5/2b@0.82 B4/2b@0.80 "
    "B4/2b@0.84 C5/1b@0.80 D#5/2b@0.86 F#5/2b@0.84 "
    "E5/2b@0.80 D#5/1b@0.78 C5/2b@0.80 B4/2b@0.78 "
    "A4/2b@0.78 G4/1b@0.76 F#4/2b@0.80 A4/2b@0.78 "
    "B4/3b@0.84 D#5/2b@0.82 B4/2b@0.80 "
)
A_HICH_30 = (
    "B4/2b@0.82 C5/1b@0.78 D#5/2b@0.84 E5/2b@0.80 "
    "D#5/2b@0.80 C5/1b@0.76 B4/2b@0.82 A4/2b@0.76 "
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 B4/3b@0.82 B4/4b@0.78 "
)

A_DUNG_56 = "B1/7b@0.84 C2/7b@0.82 B1/7b@0.84 A1/7b@0.80 B1/7b@0.86 G1/7b@0.82 F#1/7b@0.84 B1/7b@0.86 "
A_DUNG_30 = "B1/7b@0.86 C2/7b@0.84 B1/8b@0.86 B1/8b@0.82 "

A_CHIME_56 = (
    "B3/7b@0.72 r/7b D#4/7b@0.70 r/7b "
    "F#4/7b@0.72 r/7b B3/7b@0.74 r/7b "
)
A_CHIME_30 = "B3/7b@0.72 r/7b D#4/8b@0.72 B3/8b@0.68 "

# Section B (64 beats, exact repeat in B')
B_NORD_64 = (
    "B4/1b@0.84 C5/0.5b@0.78 D#5/1.5b@0.86 E5/1b@0.82 "
    "D#5/1b@0.82 C5/0.5b@0.76 B4/1.5b@0.84 A4/1b@0.78 " * 8
)
B_WALD_64 = (
    "B3,D#4,F#4/4b@0.82 C4,E4,G4/4b@0.80 D#4,F#4,B4/4b@0.84 A3,C4,E4/4b@0.78 " * 4
)
B_HEIL_64 = (
    "B2,F#3/1.5b@0.86 B2,F#3/0.5b@0.78 C3,G3/1b@0.84 D#3,A#3/1b@0.82 "
    "E3,B3/1.5b@0.84 D#3,A#3/0.5b@0.78 C3,G3/1b@0.82 B2,F#3/1b@0.84 " * 8
)
B_BANS_64 = (
    "r/1b D#4,F#4,B4/0.5b@0.80 r/0.5b E4,G4,C5/0.5b@0.78 r/1.5b "
    "r/1b C4,E4,A4/0.5b@0.78 r/0.5b B3,D#4,F#4/0.5b@0.82 r/1.5b " * 8
)
B_HUM_64 = (
    "B3/0.5b@0.78 r/0.5b F#4/0.5b@0.80 G4/0.5b@0.78 B3/0.5b@0.80 D#4/0.5b@0.82 E4/0.5b@0.78 F#4/0.5b@0.80 " * 16
)
B_AJA_64 = (
    "B1/1b@0.88 B1/0.5b@0.80 F#2/0.5b@0.84 C2/1b@0.86 G2/1b@0.84 "
    "B1/1b@0.88 A1/0.5b@0.82 G1/0.5b@0.82 F#1/1b@0.86 A1/1b@0.84 " * 8
)
B_CAST_64 = (
    "r/0.5b B4/0.5b@0.78 r/0.5b B4/0.5b@0.76 B4/0.5b@0.80 r/0.5b B4/0.5b@0.76 r/0.5b " * 16
)
B_TEMP_64 = (
    "B3/0.5b@0.80 r/0.5b D#4/0.5b@0.78 F#4/0.5b@0.80 r/0.5b E4/0.5b@0.78 D#4/0.5b@0.80 r/0.5b " * 16
)
B_909_64 = (
    "C2,F#2/0.5b@0.86 F#2/0.5b@0.72 D2,F#2/0.5b@0.84 F#2/0.5b@0.74 "
    "C2,F#2/0.5b@0.86 C2,F#2/0.5b@0.78 D2,A#2/0.5b@0.86 F#2/0.5b@0.74 " * 16
)

# Section C (50 beats @ 116 bpm, 5/8 agile Imperial-Synth scherzo)
C_AN1X_50 = (
    "B3/1b@0.80 C4/0.5b@0.74 D#4/1b@0.82 E4/1b@0.78 F#4/1.5b@0.82 "
    "G4/1b@0.80 F#4/0.5b@0.74 E4/1b@0.78 D#4/1b@0.80 B3/1.5b@0.80 " * 5
)
C_JD800_50 = (
    "B3,D#4,F#4/2.5b@0.72 C4,E4,G4/2.5b@0.70 A3,C4,E4/2.5b@0.70 B3,D#4,F#4/2.5b@0.72 " * 5
)
C_BIWA_50 = (
    "B3/0.5b@0.80 D#4/0.5b@0.76 F#4/0.5b@0.82 E4/0.5b@0.76 D#4/0.5b@0.78 "
    "C4/0.5b@0.76 B3/0.5b@0.78 A3/0.5b@0.74 G3/0.5b@0.76 F#3/0.5b@0.78 " * 10
)
C_RYU_50 = (
    "B4/1.5b@0.76 D#5/1b@0.78 F#5/1.5b@0.80 E5/1b@0.76 " * 10
)
C_ROBO_50 = (
    "B1/1b@0.86 F#2/0.5b@0.78 B2/1b@0.82 C2/1b@0.82 G2/1.5b@0.80 "
    "A1/1b@0.82 E2/0.5b@0.78 G1/1b@0.80 F#1/1b@0.82 A1/1.5b@0.80 " * 5
)
C_XYLO_50 = (
    "B4/0.5b@0.74 D#5/0.5b@0.72 F#5/0.5b@0.76 r/1b "
    "E5/0.5b@0.74 D#5/0.5b@0.72 C5/0.5b@0.72 r/1b " * 10
)

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "B Phrygian Imperial Court — Virtual-Analog Synths, Talkboxes, Gagaku & Orchestral Pit",
        "track": 6,
        "year": 2026,
        "genre": "Imperial Court Virtual-Analog Phrygian Noir",
    },
    "tempo": [
        {"at": "0b", "bpm": 68, "meter": "7/4"},
        {"at": "56b", "bpm": 98, "meter": "4/4"},
        {"at": "120b", "bpm": 116, "meter": "5/8"},
        {"at": "170b", "bpm": 62, "meter": "12/8"},
        {"at": "202b", "bpm": 98, "meter": "4/4"},
        {"at": "266b", "bpm": 68, "meter": "7/4"},
    ],
    "tail": "2.8s",
    "master": {
        "fx": [
            {
                "type": "eq",
                "bands": [
                    {"kind": "peak", "cutoff": "240Hz", "q": 0.85, "gain": "+5.5dB"},
                    {"kind": "highshelf", "cutoff": "5500Hz", "q": 0.707, "gain": "-7.0dB"},
                ],
            },
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. Vasynth Supernova II — lush British 7-osc supersaw chorus in A & A'
        {
            "name": "vasynth_supernova_chorus",
            "patch": "vasynth-supernova",
            "gain": "-10.5dB",
            "score": A_SUP_56 + rest(210) + A_SUP_30,
        },
        # 2. Talkbox Korg Vocal — warm 1979 Korg VC-10 vocal-formant pad aligned across A & A'
        {
            "name": "talkbox_korgvocal_halo",
            "patch": "talkbox-korgvocal",
            "gain": "-13.5dB",
            "score": (
                "B3/7b@0.72 C4/7b@0.70 B3/7b@0.72 A3/7b@0.68 "
                "B3/7b@0.74 G3/7b@0.70 F#3/7b@0.72 B3/7b@0.74 "
                + rest(210)
                + "B3/7b@0.72 C4/7b@0.70 B3/8b@0.72 A3/8b@0.68 "
            ),
        },
        # 3. Gagaku Hichiriki — haunting Japanese Imperial double-reed singing B Phrygian motif in A & A'
        {
            "name": "gagaku_hichiriki_motif",
            "patch": "gagaku-hichiriki",
            "gain": "-9.0dB",
            "score": A_HICH_56 + rest(210) + A_HICH_30,
        },
        # 4. Gagaku Dungchen — Tibetan 3-meter copper temple long horn sub-pedal in A, B, B', A'
        {
            "name": "gagaku_dungchen_pedal",
            "patch": "gagaku-dungchen",
            "gain": "-7.5dB",
            "score": A_DUNG_56 + B_AJA_64 + rest(82) + B_AJA_64 + A_DUNG_30,
        },
        # 5. Warm P-Bass foundation in A, B, B', A' to anchor low-end album cohesion
        {
            "name": "ebass_pbass_anchor",
            "patch": {"synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "6ms 0 1 220ms"}},
            "gain": "-6.0dB",
            "score": A_DUNG_56 + B_AJA_64 + rest(82) + B_AJA_64 + A_DUNG_30,
        },
        # 6. Inline Orchperc Chimes — concert orchestral tubular bells tolling in A & A'
        {
            "name": "z107_orchperc_chimes",
            "patch": {
                "synth": {"layers": [{"type": "orchperc", "orchperc": {"kind": "chimes", "mallet": 0.56, "damp": 0.08, "bright": 0.62, "resonator": 0.78, "hall": 0.52, "spread": 0.76}}], "amp": "4ms 0 1 420ms"},
            },
            "gain": "-11.5dB",
            "score": A_CHIME_56 + rest(210) + A_CHIME_30,
        },
        # 7. Vasynth Nord Lead 2 — Swedish virtual-analog FM lead in B & exact B'
        {
            "name": "vasynth_nordlead_lead",
            "patch": "vasynth-nordlead",
            "gain": "-10.5dB",
            "score": rest(56) + B_NORD_64 + rest(82) + B_NORD_64 + rest(30),
        },
        # 8. Vasynth Waldorf Q — German resonant comb chords in B & exact B'
        {
            "name": "vasynth_waldorfq_chords",
            "patch": "vasynth-waldorfq",
            "gain": "-11.5dB",
            "score": rest(56) + B_WALD_64 + rest(82) + B_WALD_64 + rest(30),
        },
        # 9. Talkbox Heil — 1973 Heil HT-1 Les Paul talking power-riff in B & exact B'
        {
            "name": "talkbox_heil_riff",
            "patch": "talkbox-heil",
            "gain": "-12.0dB",
            "score": rest(56) + B_HEIL_64 + rest(82) + B_HEIL_64 + rest(30),
        },
        # 10. Talkbox Banshee — Rocktron high-gain tube-throat stabs in B & exact B'
        {
            "name": "talkbox_banshee_stabs",
            "patch": "talkbox-banshee",
            "gain": "-13.5dB",
            "score": rest(56) + B_BANS_64 + rest(82) + B_BANS_64 + rest(30),
        },
        # 11. Talkbox Humanizer — Boss AW-3 vocal-formant clavinet comp in B & exact B'
        {
            "name": "talkbox_humanizer_clav",
            "patch": "talkbox-humanizer",
            "gain": "-13.0dB",
            "score": rest(56) + B_HUM_64 + rest(82) + B_HUM_64 + rest(30),
        },
        # 12. Gagaku Ajaeng — Korean bowed thick-silk bass zither growl in B, C & exact B'
        {
            "name": "gagaku_ajaeng_bow",
            "patch": "gagaku-ajaeng",
            "gain": "-8.5dB",
            "score": rest(56) + B_AJA_64 + C_ROBO_50 + rest(32) + B_AJA_64 + rest(30),
        },
        # 13. Inline Orchperc Castanets — Spanish grenadilla concert click in B & exact B'
        {
            "name": "z107_orchperc_castanets",
            "patch": {
                "synth": {"layers": [{"type": "orchperc", "orchperc": {"kind": "castanets", "mallet": 0.68, "damp": 0.14, "bright": 0.64, "resonator": 0.70, "hall": 0.36, "spread": 0.72}}], "amp": "2ms 0 1 160ms"},
            },
            "gain": "-12.5dB",
            "score": rest(56) + B_CAST_64 + rest(82) + B_CAST_64 + rest(30),
        },
        # 14. Inline Orchperc Templeblock — carved camphorwood 5-pitch groove in B & exact B'
        {
            "name": "z107_orchperc_templeblock",
            "patch": {
                "synth": {"layers": [{"type": "orchperc", "orchperc": {"kind": "templeblock", "mallet": 0.64, "damp": 0.12, "bright": 0.62, "resonator": 0.74, "hall": 0.38, "spread": 0.72}}], "amp": "2ms 0 1 180ms"},
            },
            "gain": "-11.5dB",
            "score": rest(56) + B_TEMP_64 + rest(82) + B_TEMP_64 + rest(30),
        },
        # 15. Crisp TR-909 pocket in B & B'
        {
            "name": "drumbox_tr909_pocket",
            "patch": "drumbox-tr909",
            "gain": "-8.5dB",
            "score": rest(56) + B_909_64 + rest(82) + B_909_64 + rest(30),
        },
        # 16. Vasynth AN1x — Yamaha sync-edge virtual analog purely in C 5/8 scherzo
        {
            "name": "vasynth_an1x_scherzo",
            "patch": "vasynth-an1x",
            "gain": "-11.0dB",
            "score": rest(120) + C_AN1X_50 + rest(126),
        },
        # 17. Vasynth JD-800 — Roland detuned supersaw pads purely in C 5/8 scherzo
        {
            "name": "vasynth_jd800_scherzo",
            "patch": "vasynth-jd800",
            "gain": "-11.5dB",
            "score": rest(120) + C_JD800_50 + rest(126),
        },
        # 18. Gagaku Biwa — Japanese carved mulberry lute sawari plucks purely in C 5/8
        {
            "name": "gagaku_biwa_scherzo",
            "patch": "gagaku-biwa",
            "gain": "-9.0dB",
            "score": rest(120) + C_BIWA_50 + rest(126),
        },
        # 19. Gagaku Ryuteki — smoked-bamboo dragon flute in C 5/8 & sparse hushed D valley
        {
            "name": "gagaku_ryuteki_flute",
            "patch": "gagaku-ryuteki",
            "gain": "-10.5dB",
            "score": (
                rest(120)
                + C_RYU_50
                + "B4/3b@0.42 r/5b D#5/3b@0.40 r/5b C5/3b@0.40 r/5b B4/3b@0.38 r/5b "
                + rest(94)
            ),
        },
        # 20. Talkbox Robotalk — StingRay electro-funk talkbox bass purely in C 5/8
        {
            "name": "talkbox_robotalk_bass",
            "patch": "talkbox-robotalk",
            "gain": "-11.5dB",
            "score": rest(120) + C_ROBO_50 + rest(126),
        },
        # 21. Inline Orchperc Xylophone — Honduran rosewood concert xylophone purely in C 5/8
        {
            "name": "z107_orchperc_xylophone",
            "patch": {
                "synth": {"layers": [{"type": "orchperc", "orchperc": {"kind": "xylophone", "mallet": 0.66, "damp": 0.10, "bright": 0.64, "resonator": 0.72, "hall": 0.42, "spread": 0.76}}], "amp": "2ms 0 1 200ms"},
            },
            "gain": "-12.5dB",
            "score": rest(120) + C_XYLO_50 + rest(126),
        },
        # 22. Inline Orchperc Glockenspiel — sparse crystalline concert steel chimes in hushed D sanctuary
        {
            "name": "z107_orchperc_glockenspiel",
            "patch": {
                "synth": {"layers": [{"type": "orchperc", "orchperc": {"kind": "glockenspiel", "mallet": 0.46, "damp": 0.06, "bright": 0.58, "resonator": 0.74, "hall": 0.54, "spread": 0.78}}], "amp": "3ms 0 1 380ms"},
            },
            "gain": "-16.5dB",
            "score": (
                rest(170)
                + "r/4b F#5/2b@0.44 r/6b D#5/2b@0.42 r/6b C5/2b@0.40 r/6b B4/2b@0.38 r/2b "
                + rest(94)
            ),
        },
        # 23. Smooth zero-tremulant B Phrygian low sine sanctuary halo purely in hushed D valley
        {
            "name": "sanctuary_sine_halo",
            "patch": {"synth": {"layers": [{"type": "osc", "wave": "sine"}], "amp": "80ms 0 1 560ms"}},
            "gain": "-15.5dB",
            "score": rest(170) + "B1,F#2/16b@0.54 C2,G2/16b@0.50 " + rest(94),
        },
    ],
}

out_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t6v5-probe/chirpers14-t6.yaml")
out_path.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out_path} ({len(song['tracks'])} tracks, 296 beats)")
