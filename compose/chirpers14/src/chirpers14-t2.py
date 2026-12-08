#!/usr/bin/env python3
"""chirpers14-t2 v20 generator — Silk-Road Echoes & Vintage Acoustics (z105 pin 40f73d35).

Showcases all 15 newly live z105 modes across t2's D-minor 6-movement 324-beat
(4/4 -> 4/4 -> 3/4 -> 4/4 -> 4/4 -> 4/4, tempo 76/114/126/92/114/76) A-B-C-D-B'-A' rondo:
- 10 new libguard-clean additive patches: ragastring-veena/esraj/rubab/baglama/setar
  and echobox-memoryman/dm2/sde3000/tc2290/pcm42;
- 5 inline acguitar (d28/j45/om28/gypsy/blanca) tracks plus ebass and bright drumbox
  air/hat anchors for album cohesion.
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


# Section beats (324 total):
# A  :   0.. 52 (52b @ 76 bpm, 4/4)
# B  :  52..116 (64b @114 bpm, 4/4)
# C  : 116..176 (60b @126 bpm, 3/4)
# D  : 176..216 (40b @ 92 bpm, 4/4 — hushed Esraj/OM-28/PCM-42 valley)
# B' : 216..280 (64b @114 bpm, 4/4 — exact repeat of B)
# A' : 280..324 (44b @ 76 bpm, 4/4 — faithful reprise of A)

A_VEENA_44 = (
    "D4/2b@0.82 F4/1b@0.78 G4/1b@0.80 A4/2b@0.84 C5/2b@0.80 "
    "A4/2b@0.82 G4/1b@0.76 F4/1b@0.78 D4/4b@0.80 "
    "F4/2b@0.82 G4/1b@0.78 A4/1b@0.82 Bb4/2b@0.84 A4/2b@0.80 "
    "G4/2b@0.80 F4/1b@0.76 E4/1b@0.78 D4/4b@0.82 "
    "D4/2b@0.84 F4/1b@0.80 A4/1b@0.84 C5/2b@0.86 D5/2b@0.84 "
    "A4/2b@0.82 G4/1b@0.78 F4/1b@0.78 "
)
A_VEENA_52 = A_VEENA_44 + "E4/2b@0.78 G4/2b@0.80 A4/4b@0.82 "

A_MM_44 = (
    "D3,A3,F4/4b@0.74 Bb2,F3,D4/4b@0.72 C3,G3,E4/4b@0.72 D3,A3,F4/4b@0.74 "
    "F3,C4,A4/4b@0.74 G3,D4,Bb4/4b@0.72 A2,E3,C4/4b@0.72 D3,A3,F4/4b@0.74 "
    "D3,A3,F4/4b@0.76 Bb2,F3,D4/4b@0.74 C3,G3,E4/4b@0.74 "
)
A_MM_52 = A_MM_44 + "A2,E3,C4/4b@0.72 D3,A3,F4/4b@0.74 "

A_D28_44 = (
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
A_D28_52 = A_D28_44 + (
    "A2/1b@0.78 E3/1b@0.74 C4/1b@0.76 E3/1b@0.72 "
    "D3/1b@0.80 A3/1b@0.76 F4/1b@0.78 A3/1b@0.74 "
)

A_BASS_44 = "D1/4b@0.86 Bb1/4b@0.82 C2/4b@0.82 D1/4b@0.86 F1/4b@0.84 G1/4b@0.82 A1/4b@0.82 D1/4b@0.86 D1/4b@0.86 Bb1/4b@0.84 C2/4b@0.82 "
A_BASS_52 = A_BASS_44 + "A1/4b@0.82 D1/4b@0.86 "

# Section B (64 beats, exact repeat in B')
B_BAG_64 = (
    "D4/0.5b@0.86 F4/0.5b@0.80 G4/0.5b@0.82 A4/0.5b@0.86 C5/0.5b@0.84 A4/0.5b@0.80 G4/0.5b@0.82 F4/0.5b@0.78 "
    "D4/0.5b@0.86 E4/0.5b@0.78 F4/0.5b@0.82 A4/0.5b@0.84 Bb4/0.5b@0.86 A4/0.5b@0.80 G4/0.5b@0.80 E4/0.5b@0.78 " * 8
)
B_RUB_64 = (
    "D3/1b@0.86 A3/0.5b@0.80 D4/0.5b@0.82 F3/1b@0.84 C4/1b@0.80 "
    "G3/1b@0.84 Bb3/0.5b@0.80 A3/0.5b@0.80 E3/1b@0.82 A3/1b@0.84 " * 8
)
B_TC_64 = (
    "D4/1.5b@0.86 F4/0.5b@0.80 A4/1b@0.88 G4/1b@0.82 "
    "C5/1.5b@0.86 A4/0.5b@0.80 F4/1b@0.84 E4/1b@0.80 " * 8
)
B_DM2_64 = (
    "r/1b D4,F4,A4/0.5b@0.84 r/0.5b C4,E4,G4/0.5b@0.82 r/1.5b "
    "r/1b Bb3,D4,F4/0.5b@0.84 r/0.5b A3,C4,E4/0.5b@0.82 r/1.5b " * 8
)
B_GYP_64 = (
    "D3,F3,A3/1b@0.86 D3,F3,A3/1b@0.76 Bb2,D3,F3/1b@0.84 Bb2,D3,F3/1b@0.74 "
    "C3,E3,G3/1b@0.84 C3,E3,G3/1b@0.74 A2,C#3,E3/1b@0.86 A2,C#3,E3/1b@0.76 " * 8
)
B_J45_64 = (
    "D3,A3/1.5b@0.84 F3,C4/0.5b@0.78 G3,D4/1b@0.82 A3,E4/1b@0.80 " * 16
)
B_BASS_64 = (
    "D1/1b@0.88 D2/0.5b@0.80 A1/0.5b@0.84 Bb1/1b@0.86 F1/1b@0.84 "
    "C2/1b@0.86 G1/0.5b@0.82 A1/0.5b@0.82 A1/1b@0.86 E1/1b@0.84 " * 8
)
B_909_64 = (
    "C2,F#2/0.5b@0.88 F#2/0.5b@0.74 D2,F#2/0.5b@0.84 F#2/0.5b@0.78 "
    "C2,F#2/0.5b@0.86 C2,F#2/0.5b@0.78 D2,A#2/0.5b@0.88 F#2/0.5b@0.78 " * 16
)

# Section C (60 beats @ 126 bpm, 3/4 Persian-Flamenco waltz — -2.5 dB under B)
C_SET_60 = (
    "D4/1b@0.80 F4/0.5b@0.74 G4/0.5b@0.76 A4/1b@0.82 "
    "Bb4/1b@0.80 A4/0.5b@0.74 G4/0.5b@0.76 F4/1b@0.78 "
    "E4/1b@0.78 G4/0.5b@0.74 F4/0.5b@0.76 D4/1b@0.80 "
    "C4/1b@0.78 E4/0.5b@0.74 G4/0.5b@0.76 A4/1b@0.80 " * 5
)
C_BLAN_60 = (
    "D3,F3,A3/1b@0.82 A3,D4,F4/0.5b@0.76 D4/0.5b@0.74 A3,D4,F4/1b@0.78 "
    "Bb2,D3,F3/1b@0.80 F3,Bb3,D4/0.5b@0.74 Bb3/0.5b@0.72 F3,Bb3,D4/1b@0.76 "
    "C3,E3,G3/1b@0.80 G3,C4,E4/0.5b@0.74 C4/0.5b@0.72 G3,C4,E4/1b@0.76 "
    "A2,C#3,E3/1b@0.82 E3,A3,C#4/0.5b@0.76 A3/0.5b@0.74 E3,A3,C#4/1b@0.78 " * 5
)
C_SDE_60 = (
    "D3,A3,F4/3b@0.76 Bb2,F3,D4/3b@0.74 C3,G3,E4/3b@0.74 A2,E3,C#4/3b@0.76 " * 5
)
C_MP_60 = (
    "C2,F#2/1b@0.80 F#2/0.5b@0.72 D2/0.5b@0.74 F#2/1b@0.76 " * 20
)

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "Silk-Road Echoes & Vintage Acoustics — Sympathetic Raga Strings, BBD/Rack Echoes & Acoustic Guitars",
        "track": 2,
        "year": 2026,
        "genre": "Silk-Road Acoustic Echo Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 76, "meter": "4/4"},
        {"at": "52b", "bpm": 114, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 92, "meter": "4/4"},
        {"at": "216b", "bpm": 114, "meter": "4/4"},
        {"at": "280b", "bpm": 76, "meter": "4/4"},
    ],
    "master": {
        "fx": [
            {"type": "gain", "gain": "+2.4dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. Ragastring Veena — Carnatic Saraswati Veena singing D-minor motif in A & A'
        {
            "name": "ragastring_veena_motif",
            "patch": "ragastring-veena",
            "gain": "-9.0dB",
            "score": A_VEENA_52 + rest(228) + A_VEENA_44,
        },
        # 2. Echobox Deluxe Memory Man — warm MN3005 BBD chorused Strat chords in A & A'
        {
            "name": "echobox_memoryman_chords",
            "patch": "echobox-memoryman",
            "gain": "-8.5dB",
            "score": A_MM_52 + rest(228) + A_MM_44,
        },
        # 3. Inline Acguitar Martin D-28 — 1937 Herringbone Dreadnought arpeggio in A & A'
        {
            "name": "z105_acguitar_d28",
            "patch": {
                "synth": {"layers": [{"type": "acguitar", "acguitar": {"kind": "d28", "pickpos": 0.52, "mute": 0.0, "body": 0.78, "pick": 0.62, "sustain": 0.76, "spread": 0.74}}], "amp": "3ms 0 1 240ms"},
            },
            "gain": "-8.5dB",
            "score": A_D28_52 + rest(228) + A_D28_44,
        },
        # 4. Warm P-Bass foundation in A, B, B', A'
        {
            "name": "ebass_foundation",
            "patch": {
                "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "4ms 0 1 220ms"},
            },
            "gain": "-6.5dB",
            "score": A_BASS_52 + B_BASS_64 + rest(100) + B_BASS_64 + A_BASS_44,
        },
        # 5. Ragastring Baglama — Anatolian triple-course steel Saz lead in B & B'
        {
            "name": "ragastring_baglama_lead",
            "patch": "ragastring-baglama",
            "gain": "-10.0dB",
            "score": rest(52) + B_BAG_64 + rest(100) + B_BAG_64 + rest(44),
        },
        # 6. Ragastring Rubab — Afghan carved mulberry skin-belly counter-riff in B & B'
        {
            "name": "ragastring_rubab_riff",
            "patch": "ragastring-rubab",
            "gain": "-9.5dB",
            "score": rest(52) + B_RUB_64 + rest(100) + B_RUB_64 + rest(44),
        },
        # 7. Echobox TC 2290 — 1985 dynamic ducking pan-mod Les Paul lead in B & B'
        {
            "name": "echobox_tc2290_lead",
            "patch": "echobox-tc2290",
            "gain": "-8.5dB",
            "score": rest(52) + B_TC_64 + rest(100) + B_TC_64 + rest(44),
        },
        # 8. Echobox Boss DM-2 — 1981 dark MN3005 Telecaster slapback offbeats in B & B'
        {
            "name": "echobox_dm2_stabs",
            "patch": "echobox-dm2",
            "gain": "-9.5dB",
            "score": rest(52) + B_DM2_64 + rest(100) + B_DM2_64 + rest(44),
        },
        # 9. Inline Acguitar Gypsy — 1936 Selmer Maccaferri Django la pompe rhythm in B & B'
        {
            "name": "z105_acguitar_gypsy",
            "patch": {
                "synth": {"layers": [{"type": "acguitar", "acguitar": {"kind": "gypsy", "pickpos": 0.72, "mute": 0.28, "body": 0.72, "pick": 0.78, "sustain": 0.56, "spread": 0.72}}], "amp": "2ms 0 1 180ms"},
            },
            "gain": "-9.5dB",
            "score": rest(52) + B_GYP_64 + rest(100) + B_GYP_64 + rest(44),
        },
        # 10. Inline Acguitar Gibson J-45 — 1942 Slope-Shoulder mahogany drive in B & B'
        {
            "name": "z105_acguitar_j45",
            "patch": {
                "synth": {"layers": [{"type": "acguitar", "acguitar": {"kind": "j45", "pickpos": 0.58, "mute": 0.14, "body": 0.76, "pick": 0.68, "sustain": 0.68, "spread": 0.70}}], "amp": "3ms 0 1 200ms"},
            },
            "gain": "-10.5dB",
            "score": rest(52) + B_J45_64 + rest(100) + B_J45_64 + rest(44),
        },
        # 11. Crisp TR-909 pocket in B & B' for upper-band air & album cohesion
        {
            "name": "drumbox_tr909_pocket",
            "patch": "drumbox-tr909",
            "gain": "-6.5dB",
            "score": rest(52) + B_909_64 + rest(100) + B_909_64 + rest(44),
        },
        # 12. Ragastring Setar — Persian classical fingernail riz waltz melody purely in C 3/4
        {
            "name": "ragastring_setar_waltz",
            "patch": "ragastring-setar",
            "gain": "-10.0dB",
            "score": rest(116) + C_SET_60 + rest(148),
        },
        # 13. Inline Acguitar Blanca — 1955 Santos Hernandez cypress flamenco comp purely in C 3/4
        {
            "name": "z105_acguitar_blanca",
            "patch": {
                "synth": {"layers": [{"type": "acguitar", "acguitar": {"kind": "blanca", "pickpos": 0.78, "mute": 0.12, "body": 0.70, "pick": 0.82, "sustain": 0.60, "spread": 0.74}}], "amp": "2ms 0 1 180ms"},
            },
            "gain": "-10.5dB",
            "score": rest(116) + C_BLAN_60 + rest(148),
        },
        # 14. Echobox Roland SDE-3000 — 1983 12-bit modulated Rhodes waltz chords purely in C 3/4
        {
            "name": "echobox_sde3000_waltz",
            "patch": "echobox-sde3000",
            "gain": "-11.0dB",
            "score": rest(116) + C_SDE_60 + rest(148),
        },
        # 15. Crisp MiniPops-7 air/hat waltz pulse purely in C 3/4
        {
            "name": "drumbox_minipops_waltz",
            "patch": "drumbox-minipops",
            "gain": "-8.5dB",
            "score": rest(116) + C_MP_60 + rest(148),
        },
        # 16. Ragastring Esraj — North-Indian bowed skin-belly + tarab hushed sparse solo in D valley
        {
            "name": "ragastring_esraj_valley",
            "patch": "ragastring-esraj",
            "gain": "-14.5dB",
            "score": rest(176) + "D4/3b@0.48 r/7b F4/3b@0.46 r/7b A4/3b@0.48 r/7b G4/3b@0.44 r/7b " + rest(108),
        },
        # 17. Inline Acguitar Martin OM-28 — 1930 Fingerstyle sparse breathing chimes in D valley
        {
            "name": "z105_acguitar_om28_valley",
            "patch": {
                "synth": {"layers": [{"type": "acguitar", "acguitar": {"kind": "om28", "pickpos": 0.24, "mute": 0.0, "body": 0.82, "pick": 0.30, "sustain": 0.86, "spread": 0.72}}], "amp": "6ms 0 1 320ms"},
            },
            "gain": "-13.5dB",
            "score": rest(176) + "r/5b A3/2b@0.48 r/8b Bb3/2b@0.46 r/8b C4/2b@0.46 r/8b D4/2b@0.44 r/3b " + rest(108),
        },
        # 18. Echobox Lexicon PCM-42 — hushed low D-minor soft-clipping Juno nave halo in D valley
        {
            "name": "echobox_pcm42_valley",
            "patch": "echobox-pcm42",
            "gain": "-15.0dB",
            "score": rest(176) + "D2,A2/20b@0.48 Bb1,F2/20b@0.46 " + rest(108),
        },
    ],
}

out_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t2-v20/chirpers14-t2.yaml")
out_path.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out_path} ({len(song['tracks'])} tracks, 324 beats)")
