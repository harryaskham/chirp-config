#!/usr/bin/env python3
"""Generate chirpers14-t6 v1: 'B Phrygian Desert Noir — Slow-Burn Swells, Vactrol Dub, 7/4 & 5/8 Automata' (z96).

Completely different world from chirpers14-t1..t4 (key, mode, meters, genre, tempo):
- Key/Mode: B Phrygian Dominant (B - C - D# - E - F# - G - A) & E Harmonic Minor
- Meters & Tempo: 68 bpm 7/4 hypnotic desert-noir opening -> 98 bpm 4/4 slow-burn EPROM/LPG dub
  -> 116 bpm 5/8 Mediterranean Carousel/Fuzz/Krar dance -> 62 bpm 12/8 cathedral Swell/Chamber valley
  -> 98 bpm 4/4 clean B' return -> 68 bpm 7/4 haunting A' return & coda (296 beats, ~205 s, 16 tracks)
- Signature B-Phrygian Desert Motif: B4 - C5 - D#5 - E5 - D#5 - C5 - B4 - A4 - G4 - F#4 - B4
- Showcases the newest live z96/z95 engines: swell (x5), lpg (x5), eprom (x5), carousel (x3),
  fuzz (x3), griot (kora, krar), mic (ribbon44, u47), and chamber (musikverein, lex480).
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (
    pathlib.Path.home() / ".config" / "chirp" / "songs" / "chirpers14-t6.yaml"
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


# 296 beats (~205 s) in B Phrygian Dominant across clear A - B - C - D - B' - A' rondo:
# A  (  0.. 56b,  68 bpm  7/4): 8 bars of 7/4 — Optomix sub drone, QPAS wind, Violinswell motif, Crystallo mirage, Duckbloom piano, Buchla 292e 7/4 pulse
# B  ( 56..120b,  98 bpm  4/4): 16 bars of 4/4 slow-burn dub — DMX kick, SP-12 snare, LinnDrum rim, Drumtraks tom, TR-707 accent, Serge hook, Vactrolcomb arp, Ampico+Fuzzface, Draaiorgel+Superfuzz, Kora+U47
# C  (120..170b, 116 bpm  5/8): 10 phrases of 5 beats (5/8 feel) — Gavioli+Velcro lead, Krar+Ribbon44, Buchla 292e 5-beat pulse, Optomix bass
# D  (170..202b,  62 bpm 12/8): 32 beats ultra-spacious cathedral nocturne — Tapebloom Juno, Slowgear Guitar, Lexicon 480L Choir, Musikverein Strings, Crystallo
# B' (202..266b,  98 bpm  4/4): Clean exact 64-beat return of B slow-burn desert dub groove
# A' (266..296b,  68 bpm  7/4): Haunting 30-beat return of A 7/4 Phrygian motif & fading desert coda

A_BASS_56 = (
    "B1/7b@0.78 C2/7b@0.76 B1/7b@0.78 A1/7b@0.74 "
    "G1/7b@0.76 F#1/7b@0.74 C2/7b@0.76 B1/7b@0.74 "
)  # 56b

A_QPAS_56 = (
    "B2,F#3,D#4/7b@0.74 C3,G3,E4/7b@0.72 B2,F#3,D#4/7b@0.74 A2,E3,C4/7b@0.70 "
    "G2,D3,B3/7b@0.72 F#2,C#3,A3/7b@0.70 C3,G3,E4/7b@0.72 B2,F#3,D#4/7b@0.70 "
)  # 56b

A_VIOLIN_56 = (
    rest(7)
    + "B4/2b@0.82 C5/1.5b@0.80 D#5/1.5b@0.84 E5/2b@0.86 "
    "D#5/2b@0.82 C5/1.5b@0.80 B4/1.5b@0.80 A4/2b@0.78 "
    "G4/2b@0.78 F#4/2b@0.76 B4/3b@0.80 "
    "C5/2b@0.82 D#5/2b@0.84 E5/3b@0.86 "
    "F#5/2b@0.86 E5/1.5b@0.82 D#5/1.5b@0.80 C5/2b@0.78 "
    "B4/2b@0.80 A4/2b@0.76 G4/3b@0.76 "
    "F#4/2b@0.74 A4/2b@0.76 B4/3b@0.78 "
)  # 56b

A_BUCHLA_56 = (
    "B3/1b@0.76 r/1b F#3/1b@0.72 D#4/1b@0.78 r/1b C4/1b@0.74 B3/1b@0.72 " * 8
)  # 56b

B_BASS_64 = (
    "B1/1.5b@0.86 r/0.5b B1/1b@0.82 C2/1b@0.84 "
    "B1/1.5b@0.86 r/0.5b A1/1b@0.82 G1/1b@0.84 "
    "F#1/1.5b@0.86 r/0.5b G1/1b@0.82 A1/1b@0.84 "
    "C2/1.5b@0.86 r/0.5b B1/1b@0.82 F#1/1b@0.80 "
) * 4  # 64b

B_SERGE_64 = (
    "B4/0.5b@0.84 C5/0.5b@0.82 D#5/1b@0.88 E5/0.5b@0.86 D#5/0.5b@0.84 C5/1b@0.82 "
    "B4/0.5b@0.84 A4/0.5b@0.80 G4/1b@0.82 F#4/1b@0.80 B4/1b@0.84 "
    "C5/0.5b@0.84 D#5/0.5b@0.82 E5/1b@0.86 D#5/1b@0.84 C5/1b@0.82 B4/2b@0.84 "
) * 4  # 64b

B_DMX_64 = "B1/1.5b@0.88 r/1.5b B1/0.5b@0.82 r/0.5b " * 16  # 64b
B_SP12_64 = "r/1b E3/0.5b@0.82 r/1.5b E3/0.5b@0.78 r/0.5b " * 16  # 64b
B_LINN_64 = "r/2b F#3/0.5b@0.84 r/1.5b " * 16  # 64b
B_TR707_64 = "r/0.5b B3/0.5b@0.76 r/1.5b D#4/0.5b@0.78 r/1b " * 16  # 64b
B_DTRAKS_64 = "r/3b F#2/0.5b@0.82 G2/0.5b@0.80 " * 16  # 64b

B_VCOMB_64 = (
    "B3/0.75b@0.80 r/0.25b C4/0.5b@0.78 D#4/0.5b@0.82 F#4/1b@0.82 r/1b "
    "C4/0.75b@0.80 r/0.25b E4/0.5b@0.78 G4/0.5b@0.80 F#4/1b@0.80 r/1b "
) * 8  # 64b

B_AMPICO_64 = (
    "B2,D#3,F#3/1.5b@0.80 r/2.5b C3,E3,G3/1.5b@0.78 r/2.5b "
    "A2,C3,E3/1.5b@0.78 r/2.5b B2,D#3,F#3/1.5b@0.80 r/2.5b "
) * 4  # 64b

B_DRAAI_64 = "B3/2b@0.78 C4/2b@0.76 D#4/2b@0.80 B3/2b@0.76 " * 8  # 64b

B_KORA_64 = (
    "B4/0.5b@0.78 F#4/0.5b@0.74 D#4/0.5b@0.80 C4/0.5b@0.76 B3/0.5b@0.78 F#4/0.5b@0.74 A4/0.5b@0.80 G4/0.5b@0.76 "
    * 16
)  # 64b

tracks = [
    # 1. LPG Optomix — deep Phrygian bass across A..A'
    {
        "name": "lpg_optomix_desert_bass",
        "patch": "lpg-optomix",
        "gain": "-10.5dB",
        "score": (
            A_BASS_56
            + B_BASS_64
            + ("B1/2b@0.82 C2/1.5b@0.78 B1/1.5b@0.80 G1/2b@0.80 F#1/1.5b@0.78 C2/1.5b@0.78 " * 5)
            + "B1/8b@0.74 G1/8b@0.72 C2/8b@0.72 B1/8b@0.70 "
            + B_BASS_64
            + "B1/7b@0.76 C2/7b@0.72 B1/7b@0.66 B1/9b@0.48"
        ),
    },
    # 2. LPG QPAS — shimmering Phrygian desert wind pad in A, D, A'
    {
        "name": "lpg_qpas_wind_pad",
        "patch": "lpg-qpas",
        "gain": "-9.5dB",
        "score": (
            A_QPAS_56
            + rest(114)
            + "B2,F#3,D#4/8b@0.74 G2,D3,B3/8b@0.72 C3,G3,E4/8b@0.72 B2,F#3,D#4/8b@0.70 "
            + rest(64)
            + "B2,F#3,D#4/7b@0.72 C3,G3,E4/7b@0.68 B2,F#3,D#4/7b@0.60 B2,F#3,D#4/9b@0.44"
        ),
    },
    # 3. Swell Violinswell — haunting weeping Phrygian guitar solo in A and A'
    {
        "name": "swell_violinswell_phrygian",
        "patch": "swell-violinswell",
        "gain": "-7.0dB",
        "score": (
            A_VIOLIN_56
            + rest(210)
            + "B4/2b@0.80 C5/1.5b@0.78 D#5/1.5b@0.82 E5/2b@0.84 "
            "D#5/2b@0.78 C5/1.5b@0.74 B4/1.5b@0.72 A4/2b@0.68 "
            "G4/2b@0.64 F#4/2b@0.60 B4/3b@0.56 "
            "C5/2b@0.52 D#5/2b@0.48 B4/5b@0.38"
        ),
    },
    # 4. Swell Crystallo — mirage octave shimmer in A, D cathedral, A'
    {
        "name": "swell_crystallo_mirage",
        "patch": "swell-crystallo",
        "gain": "-10.0dB",
        "score": (
            "B4,F#5/14b@0.70 C5,G5/14b@0.68 B4,F#5/14b@0.70 A4,E5/14b@0.66 "
            + rest(114)
            + "B4,F#5/16b@0.72 C5,G5/16b@0.68 "
            + rest(64)
            + "B4,F#5/14b@0.66 C5,G5/7b@0.56 B4,F#5/9b@0.40"
        ),
    },
    # 5. Swell Duckbloom — dark felt piano halo in A and A'
    {
        "name": "swell_duckbloom_noir",
        "patch": "swell-duckbloom",
        "gain": "-9.0dB",
        "score": (
            "B2,F#3,D#4/3b@0.78 r/4b C3,G3,E4/3b@0.76 r/4b B2,F#3,D#4/3b@0.78 r/4b A2,E3,C4/3b@0.74 r/4b "
            "G2,D3,B3/3b@0.76 r/4b F#2,C#3,A3/3b@0.74 r/4b C3,G3,E4/3b@0.76 r/4b B2,F#3,D#4/3b@0.74 r/4b "
            + rest(210)
            + "B2,F#3,D#4/3b@0.74 r/4b C3,G3,E4/3b@0.68 r/4b B2,F#3,D#4/3b@0.60 r/4b B2,F#3,D#4/4b@0.46 r/5b"
        ),
    },
    # 6. LPG Buchla 292e — hypnotic 7/4 pulse in A, 5-beat dance pulse in C, 7/4 return in A'
    {
        "name": "lpg_buchla292_pulse",
        "patch": "lpg-buchla292",
        "gain": "-10.0dB",
        "score": (
            A_BUCHLA_56
            + rest(64)
            + ("B3/1b@0.82 C4/1b@0.78 D#4/1b@0.84 F#4/1b@0.80 C4/1b@0.78 " * 10)
            + rest(96)
            + ("B3/1b@0.74 r/1b F#3/1b@0.68 D#4/1b@0.74 r/1b C4/1b@0.68 B3/1b@0.64 " * 3)
            + "B3/3b@0.56 r/6b"
        ),
    },
    # 7. Swell Slowgear + Tapebloom + Chambers — lush D 12/8 cathedral valley
    {
        "name": "swell_slowgear_valley",
        "patch": "swell-slowgear",
        "gain": "-8.0dB",
        "score": (
            rest(170)
            + "B3/4b@0.82 C4/2b@0.80 D#4/2b@0.84 E4/4b@0.86 D#4/4b@0.82 "
            "C4/4b@0.80 B3/4b@0.78 A3/4b@0.76 B3/4b@0.78 "
            + rest(94)
        ),
    },
    {
        "name": "swell_tapebloom_valley",
        "patch": "swell-tapebloom",
        "gain": "-10.5dB",
        "score": rest(170) + "B2,F#3/8b@0.74 G2,D3/8b@0.72 C3,G3/8b@0.74 B2,F#3/8b@0.72 " + rest(94),
    },
    {
        "name": "chamber_lex480_valley_choir",
        "patch": "chamber-lex480",
        "gain": "-10.5dB",
        "score": rest(170) + "B3,F#4/16b@0.74 C4,G4/8b@0.72 B3,F#4/8b@0.70 " + rest(94),
    },
    {
        "name": "chamber_musikverein_valley_strings",
        "patch": "chamber-musikverein",
        "gain": "-11.0dB",
        "score": rest(170) + "B2,D#3,F#3/16b@0.72 G2,B2,D3/8b@0.70 B2,D#3,F#3/8b@0.68 " + rest(94),
    },
    # 8. Slow-burn Desert Dub (B & exact B' return): EPROM kit (5 machines) + Serge + Vactrol Comb + Fuzz/Carousel + Kora/U47
    {
        "name": "eprom_dmx_dub_kick",
        "patch": "eprom-dmx",
        "gain": "-9.0dB",
        "score": rest(56) + B_DMX_64 + rest(82) + B_DMX_64 + rest(30),
    },
    {
        "name": "eprom_sp12_dub_snare",
        "patch": "eprom-sp12",
        "gain": "-10.5dB",
        "score": rest(56) + B_SP12_64 + rest(82) + B_SP12_64 + rest(30),
    },
    {
        "name": "eprom_linndrum_dub_rim",
        "patch": "eprom-linndrum",
        "gain": "-11.0dB",
        "score": rest(56) + B_LINN_64 + rest(82) + B_LINN_64 + rest(30),
    },
    {
        "name": "eprom_tr707_dub_hat",
        "patch": "eprom-tr707",
        "gain": "-12.0dB",
        "score": rest(56) + B_TR707_64 + rest(82) + B_TR707_64 + rest(30),
    },
    {
        "name": "eprom_drumtraks_dub_tom",
        "patch": "eprom-drumtraks",
        "gain": "-11.5dB",
        "score": rest(56) + B_DTRAKS_64 + rest(82) + B_DTRAKS_64 + rest(30),
    },
    {
        "name": "lpg_sergeres_dub_hook",
        "patch": "lpg-sergeres",
        "gain": "-9.5dB",
        "score": rest(56) + B_SERGE_64 + rest(82) + B_SERGE_64 + rest(30),
    },
    {
        "name": "lpg_vactrolcomb_dub_arp",
        "patch": "lpg-vactrolcomb",
        "gain": "-11.0dB",
        "score": rest(56) + B_VCOMB_64 + rest(82) + B_VCOMB_64 + rest(30),
    },
    {
        "name": "z96_ampico_fuzzface_dub",
        "patch": {
            "synth": {"layers": [{"type": "carousel", "carousel": {"kind": "ampico", "crank": 0.56, "register": 0.50, "age": 0.42, "perc": 0.55, "cabinet": 0.48, "spread": 0.68}}], "amp": "4ms 0 1 200ms"},
            "fx": [{"type": "fuzz", "kind": "fuzzface", "fuzz": 0.68, "bias": 0.48, "tone": 0.52, "sag": 0.42, "spread": 0.48, "mix": 0.65}],
        },
        "gain": "-13.5dB",
        "score": rest(56) + B_AMPICO_64 + rest(82) + B_AMPICO_64 + rest(30),
    },
    {
        "name": "z96_draaiorgel_superfuzz_dub",
        "patch": {
            "synth": {"layers": [{"type": "carousel", "carousel": {"kind": "draaiorgel", "crank": 0.58, "register": 0.54, "age": 0.40, "perc": 0.45, "cabinet": 0.52, "spread": 0.72}}], "amp": "6ms 0 1 220ms"},
            "fx": [{"type": "fuzz", "kind": "superfuzz", "fuzz": 0.64, "bias": 0.50, "tone": 0.50, "sag": 0.35, "spread": 0.50, "mix": 0.55}],
        },
        "gain": "-14.0dB",
        "score": rest(56) + B_DRAAI_64 + rest(82) + B_DRAAI_64 + rest(30),
    },
    {
        "name": "z95_kora_u47_dub",
        "patch": {
            "synth": {"layers": [{"type": "griot", "griot": {"kind": "kora", "buzz": 0.32, "tone": 0.66, "knock": 0.42, "decay": 0.70, "body": 0.72, "spread": 0.76}}], "amp": "3ms 0 1 220ms"},
            "fx": [{"type": "mic", "kind": "u47", "proximity": 0.50, "axis": 0.85, "tube": 0.42, "hpf": 0.14, "spread": 0.50, "mix": 0.90}],
        },
        "gain": "-11.5dB",
        "score": rest(56) + B_KORA_64 + rest(82) + B_KORA_64 + rest(30),
    },
    # 9. Mediterranean 5/8 Automata & Krar Dance (C: 120..170b)
    {
        "name": "z96_gavioli_velcro_58",
        "patch": {
            "synth": {"layers": [{"type": "carousel", "carousel": {"kind": "gavioli", "crank": 0.70, "register": 0.66, "age": 0.36, "perc": 0.62, "cabinet": 0.52, "spread": 0.78}}], "amp": "5ms 0 1 180ms"},
            "fx": [{"type": "fuzz", "kind": "velcro", "fuzz": 0.55, "bias": 0.46, "tone": 0.62, "sag": 0.38, "spread": 0.48, "mix": 0.42}],
        },
        "gain": "-11.0dB",
        "score": (
            rest(120)
            + (
                "B4/1b@0.84 C5/1b@0.82 D#5/1b@0.88 E5/1b@0.84 D#5/1b@0.82 "
                "C5/1b@0.82 B4/1b@0.84 A4/1b@0.80 G4/1b@0.82 F#4/1b@0.80 "
                * 5
            )
            + rest(126)
        ),
    },
    {
        "name": "z95_krar_ribbon44_58",
        "patch": {
            "synth": {"layers": [{"type": "griot", "griot": {"kind": "krar", "buzz": 0.44, "tone": 0.70, "knock": 0.50, "decay": 0.64, "body": 0.68, "spread": 0.70}}], "amp": "3ms 0 1 180ms"},
            "fx": [{"type": "mic", "kind": "ribbon44", "proximity": 0.56, "axis": 0.80, "tube": 0.44, "hpf": 0.14, "spread": 0.54, "mix": 0.90}],
        },
        "gain": "-10.0dB",
        "score": (
            rest(120)
            + ("B3/1.5b@0.82 F#4/1b@0.80 D#4/1.5b@0.84 C4/1b@0.78 " * 10)
            + rest(126)
        ),
    },
]

song = {
    "meta": {
        "title": "B Phrygian Desert Noir — Slow-Burn Swells, Vactrol Dub & 7/4 Automata",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 68,  "meter": "7/4"},
        {"at": "56b",  "bpm": 98,  "meter": "4/4"},
        {"at": "120b", "bpm": 116, "meter": "5/8"},
        {"at": "170b", "bpm": 62,  "meter": "12/8"},
        {"at": "202b", "bpm": 98,  "meter": "4/4"},
        {"at": "266b", "bpm": 68,  "meter": "7/4"},
    ],
    "tail": "3.0s",
    "master": {
        "fx": [
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 296 beats)")
