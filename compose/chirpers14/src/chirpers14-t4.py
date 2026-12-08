#!/usr/bin/env python3
"""Generate chirpers14-t4 v8: 'Vintage Electra Keyboards, Echo Chambers, African Griot Harps & Studio Mics' (z95).

Keeps chirpers14-t4's Eb Mixolydian / C Dorian 6/8 + 4/4 world (360 beats, ~226 s) in a clear
A - B - C - D - B' - A' rondo form showcasing all 4 newly live z95 engines (all 20 modes):
- 10 new libguard-clean additive patches strictly under electra-* (x5) and chamber-* (x5);
- Inline griot (kora, ngoni, krar, valiha, nyatiti) and mic (u47, ribbon44, c12, sm57, bullet).
"""
import json, pathlib

OUT = pathlib.Path.home() / ".config" / "chirp" / "songs" / "chirpers14-t4.yaml"


def rest(beats):
    out = []
    n = beats
    while n >= 4:
        out.append("r/4b")
        n -= 4
    if n > 0:
        out.append(f"r/{n}b")
    return " ".join(out) + (" " if out else "")


# 360 beats (~226 s) in Eb Mixolydian / C Dorian across balanced A - B - C - D - B' - A' rondo:
# A  (  0.. 60b,  84 bpm 6/8): Luminous dawn — Capitol Grand, Valiha+C12, CP-30, Musikverein Strings, Rhodes Bass
# B  ( 60..124b, 118 bpm 4/4): 64-beat groove — RMI 368x, Claviset, Rhodes Bass, Kora+U47, Ngoni+SM57, Nyatiti+Bullet, Goldstar Vibes
# C  (124..184b, 132 bpm 6/8): 60-beat East African & Hall 6/8 dance — Krar+Ribbon44, Hohner T, EMT 250 Guitar, Valiha+C12
# D  (184..236b,  82 bpm 4/4): 52-beat cathedral nocturne — Lexicon 480L Choir, Musikverein Strings, Hohner T, Kora+U47
# B' (236..300b, 118 bpm 4/4): Exact 64-beat return of B groove (RMI / Claviset / Kora / Ngoni / Nyatiti / Goldstar)
# A' (300..360b,  84 bpm 6/8): Full 60-beat return of A (48 beats clear theme reprise + gentle 12-beat coda)

A_RHODES = (
    "Eb2/6b@0.80 Db2/6b@0.78 C2/6b@0.78 Bb1/6b@0.76 Eb2/6b@0.80 Ab1/6b@0.78 Bb1/6b@0.76 "
    "Eb2/6b@0.80 Db2/6b@0.78 C2/6b@0.76 "
)  # 60 beats

A_CAPITOL = (
    "Eb3,G3,Bb3,Db4/6b@0.78 Db3,F3,Ab3,C4/6b@0.76 C3,Eb3,G3,Bb3/6b@0.76 Bb2,D3,F3,Ab3/6b@0.74 "
    "Eb3,G3,Bb3,Db4/6b@0.80 Ab2,C3,Eb3,G3/6b@0.78 Bb2,D3,F3,Ab3/6b@0.76 "
    "Eb3,G3,Bb3/6b@0.78 Db3,F3,Ab3/6b@0.76 C3,Eb3,G3/6b@0.74 "
)  # 60 beats

A_CP30 = (
    rest(6)
    + "Eb4/3b@0.82 G4/1.5b@0.80 Bb4/1.5b@0.84 Db5/3b@0.86 C5/1.5b@0.82 Bb4/1.5b@0.80 "
    "G4/3b@0.80 F4/3b@0.78 Eb4/6b@0.76 "
    "G4/3b@0.80 Bb4/1.5b@0.82 C5/1.5b@0.84 Eb5/3b@0.86 Db5/3b@0.82 "
    "C5/3b@0.80 Bb4/3b@0.78 G4/3b@0.76 F4/3b@0.74 Eb4/6b@0.72 "
)  # 60 beats

A_STRINGS = "Eb3,Bb3,G4/12b@0.74 C3,G3,Eb4/12b@0.72 Eb3,Bb3,G4/12b@0.74 Ab2,Eb3,C4/12b@0.72 Bb2,F3,D4/12b@0.70 "  # 60b
A_VALIHA = "Eb4/1.5b@0.80 Bb4/1.5b@0.78 G4/1.5b@0.82 Db5/1.5b@0.80 " * 10  # 60 beats

B_RHODES = (
    "Eb2/1.5b@0.84 r/0.5b Eb2/1b@0.80 F2/1b@0.82 "
    "G2/1.5b@0.84 r/0.5b Bb2/1b@0.82 G2/1b@0.80 "
    "Db2/1.5b@0.84 r/0.5b Eb2/1b@0.80 F2/1b@0.82 "
    "C2/1.5b@0.84 r/0.5b G2/1b@0.80 Bb2/1b@0.78 "
) * 4  # 64 beats

B_RMI = (
    "Eb4/0.5b@0.84 G4/0.5b@0.80 Bb4/1b@0.86 Db5/0.5b@0.86 C5/0.5b@0.82 Bb4/1b@0.82 "
    "G4/0.5b@0.80 F4/0.5b@0.78 Eb4/1b@0.82 r/1b F4/0.5b@0.80 G4/0.5b@0.82 Bb4/1b@0.84 "
) * 8  # 64 beats

B_CLAVISET = (
    "Eb3,G3,Bb3/1.5b@0.80 r/2.5b Db3,F3,Ab3/1.5b@0.78 r/2.5b "
    "C3,Eb3,G3/1.5b@0.80 r/2.5b Bb2,D3,F3/1.5b@0.78 r/2.5b "
) * 4  # 64 beats

B_GOLDSTAR = "r/2b G4,Bb4,Db5/2b@0.78 r/2b F4,Ab4,C5/2b@0.76 " * 8  # 64 beats

B_KORA = (
    "Eb4/0.5b@0.78 Bb3/0.5b@0.74 G4/0.5b@0.80 Eb4/0.5b@0.76 Db4/0.5b@0.78 Bb3/0.5b@0.74 F4/0.5b@0.78 Db4/0.5b@0.76 "
    "C4/0.5b@0.78 G3/0.5b@0.74 Eb4/0.5b@0.80 C4/0.5b@0.76 Bb3/0.5b@0.78 F3/0.5b@0.74 D4/0.5b@0.78 Bb3/0.5b@0.74 "
) * 8  # 64 beats

B_NGONI = (
    "Eb3/0.75b@0.82 r/0.25b G3/0.5b@0.78 Bb3/0.5b@0.80 Db4/1b@0.82 r/1b "
    "C3/0.75b@0.80 r/0.25b Eb3/0.5b@0.76 G3/0.5b@0.78 Bb3/1b@0.80 r/1b "
) * 8  # 64 beats

B_NYATITI = "Eb2/1b@0.86 r/0.5b Bb2/0.5b@0.80 C2/1b@0.84 r/0.5b G2/0.5b@0.78 " * 16  # 64 beats

tracks = [
    # 1. Electra Rhodes Piano Bass — A, B, C, D, B', A'
    {
        "name": "electra_rhodesbass",
        "patch": "electra-rhodesbass",
        "gain": "-8.5dB",
        "score": (
            A_RHODES
            + B_RHODES
            + ("Eb2/3b@0.80 Bb2/3b@0.76 Db2/3b@0.78 Ab2/3b@0.74 C2/3b@0.78 G2/3b@0.74 " * 3) + "Eb2/6b@0.76 "
            + "C2/8b@0.76 Bb1/8b@0.74 Ab1/8b@0.74 G1/8b@0.72 C2/8b@0.76 Bb1/6b@0.72 Eb2/6b@0.72 "
            + B_RHODES
            + "Eb2/6b@0.80 Db2/6b@0.78 C2/6b@0.78 Bb1/6b@0.76 Eb2/6b@0.80 Ab1/6b@0.76 Bb1/6b@0.72 "
            "Eb2/6b@0.68 Db2/6b@0.58 Eb2/6b@0.46"
        ),
    },
    # 2. Chamber Capitol Studios Grand Piano — lifted cleanly in A and A' return
    {
        "name": "chamber_capitol_piano",
        "patch": "chamber-capitol",
        "gain": "-7.0dB",
        "score": (
            A_CAPITOL
            + rest(240)
            + "Eb3,G3,Bb3,Db4/6b@0.78 Db3,F3,Ab3,C4/6b@0.76 C3,Eb3,G3,Bb3/6b@0.76 Bb2,D3,F3,Ab3/6b@0.74 "
            "Eb3,G3,Bb3,Db4/6b@0.80 Ab2,C3,Eb3,G3/6b@0.76 Bb2,D3,F3,Ab3/6b@0.72 "
            "Eb3,G3,Bb3/6b@0.68 Db3,F3,Ab3/6b@0.56 Eb3,G3,Bb3/6b@0.44"
        ),
    },
    # 3. Electra Yamaha CP-30 — lifted cleanly in A and A' return
    {
        "name": "electra_cp30_motif",
        "patch": "electra-cp30",
        "gain": "-7.5dB",
        "score": (
            A_CP30
            + rest(240)
            + rest(6)
            + "Eb4/3b@0.82 G4/1.5b@0.80 Bb4/1.5b@0.84 Db5/3b@0.86 C5/1.5b@0.82 Bb4/1.5b@0.80 "
            "G4/3b@0.80 F4/3b@0.78 Eb4/6b@0.76 "
            "G4/3b@0.78 Bb4/1.5b@0.78 C5/1.5b@0.80 Eb5/3b@0.80 Db5/3b@0.74 "
            "C5/3b@0.70 Bb4/3b@0.64 G4/3b@0.56 F4/3b@0.48 Eb4/6b@0.40"
        ),
    },
    # 4. Chamber Musikverein Golden Hall Strings — lifted in A, D nocturne, and A' return
    {
        "name": "chamber_musikverein_strings",
        "patch": "chamber-musikverein",
        "gain": "-8.5dB",
        "score": (
            A_STRINGS
            + rest(124)
            + "C3,G3,Eb4/16b@0.76 Ab2,Eb3,C4/16b@0.74 Bb2,F3,D4/10b@0.72 Eb3,Bb3,G4/10b@0.72 "
            + rest(64)
            + "Eb3,Bb3,G4/12b@0.74 C3,G3,Eb4/12b@0.72 Eb3,Bb3,G4/12b@0.72 Ab2,Eb3,C4/12b@0.64 Eb3,Bb3,G4/12b@0.44"
        ),
    },
    # 5. Inline Griot Valiha + Mic AKG C12 — lifted in A, C 6/8, and A' return
    {
        "name": "z95_griot_valiha_c12",
        "patch": {
            "synth": {
                "layers": [{"type": "griot", "griot": {"kind": "valiha", "buzz": 0.18, "tone": 0.72, "knock": 0.25, "decay": 0.74, "body": 0.62, "spread": 0.78}}],
                "amp": "3ms 0 1 260ms",
            },
            "fx": [{"type": "mic", "kind": "c12", "proximity": 0.35, "axis": 0.88, "tube": 0.34, "hpf": 0.20, "spread": 0.56, "mix": 0.90}],
        },
        "gain": "-8.0dB",
        "score": (
            A_VALIHA
            + rest(64)
            + ("Eb4/1b@0.76 G4/1b@0.74 Bb4/1b@0.78 Db5/1b@0.80 C5/1b@0.76 Bb4/1b@0.74 " * 10)
            + rest(116)
            + ("Eb4/1.5b@0.80 Bb4/1.5b@0.78 G4/1.5b@0.82 Db5/1.5b@0.80 " * 8)
            + "Eb4/3b@0.68 Bb4/3b@0.58 Eb4/6b@0.42"
        ),
    },
    # 6. Electra RMI 368x — trimmed gently so B sits seamlessly with A/C/D; exact B & B'
    {
        "name": "electra_rmi_lead",
        "patch": "electra-rmi",
        "gain": "-8.5dB",
        "score": rest(60) + B_RMI + rest(112) + B_RMI + rest(60),
    },
    # 7. Electra Weltmeister Claviset — exact B & B'
    {
        "name": "electra_claviset_stabs",
        "patch": "electra-claviset",
        "gain": "-12.0dB",
        "score": rest(60) + B_CLAVISET + rest(112) + B_CLAVISET + rest(60),
    },
    # 8. Chamber Gold Star Studios Vibraphone — exact B & B'
    {
        "name": "chamber_goldstar_vibes",
        "patch": "chamber-goldstar",
        "gain": "-10.5dB",
        "score": rest(60) + B_GOLDSTAR + rest(112) + B_GOLDSTAR + rest(60),
    },
    # 9. Inline Griot Kora + Mic Neumann U47 — exact B & B', warm solo in D
    {
        "name": "z95_griot_kora_u47",
        "patch": {
            "synth": {
                "layers": [{"type": "griot", "griot": {"kind": "kora", "buzz": 0.30, "tone": 0.64, "knock": 0.40, "decay": 0.70, "body": 0.72, "spread": 0.76}}],
                "amp": "3ms 0 1 240ms",
            },
            "fx": [{"type": "mic", "kind": "u47", "proximity": 0.52, "axis": 0.85, "tube": 0.42, "hpf": 0.12, "spread": 0.50, "mix": 0.90}],
        },
        "gain": "-11.0dB",
        "score": (
            rest(60)
            + B_KORA
            + rest(60)
            + "C4/2b@0.82 G4/2b@0.80 Eb4/2b@0.82 Bb4/2b@0.84 Ab4/4b@0.80 r/4b "
            "G4/2b@0.80 F4/2b@0.78 Eb4/4b@0.78 D4/4b@0.76 C4/4b@0.76 r/4b "
            "Eb4/2b@0.80 G4/2b@0.82 Bb4/4b@0.82 Ab4/4b@0.78 G4/4b@0.76 F4/4b@0.74 "
            + B_KORA
            + rest(60)
        ),
    },
    # 10. Inline Griot Ngoni + Mic Shure SM57 — exact B & B'
    {
        "name": "z95_griot_ngoni_sm57",
        "patch": {
            "synth": {
                "layers": [{"type": "griot", "griot": {"kind": "ngoni", "buzz": 0.36, "tone": 0.66, "knock": 0.55, "decay": 0.58, "body": 0.70, "spread": 0.64}}],
                "amp": "3ms 0 1 180ms",
            },
            "fx": [{"type": "mic", "kind": "sm57", "proximity": 0.48, "axis": 0.86, "tube": 0.30, "hpf": 0.25, "spread": 0.44, "mix": 0.90}],
        },
        "gain": "-11.5dB",
        "score": rest(60) + B_NGONI + rest(112) + B_NGONI + rest(60),
    },
    # 11. Inline Griot Nyatiti + Mic Green Bullet — exact B & B'
    {
        "name": "z95_griot_nyatiti_bullet",
        "patch": {
            "synth": {
                "layers": [{"type": "griot", "griot": {"kind": "nyatiti", "buzz": 0.56, "tone": 0.58, "knock": 0.64, "decay": 0.56, "body": 0.76, "spread": 0.58}}],
                "amp": "3ms 0 1 160ms",
            },
            "fx": [{"type": "mic", "kind": "bullet", "proximity": 0.62, "axis": 0.76, "tube": 0.55, "hpf": 0.30, "spread": 0.40, "mix": 0.82}],
        },
        "gain": "-12.5dB",
        "score": rest(60) + B_NYATITI + rest(112) + B_NYATITI + rest(60),
    },
    # 12. Inline Griot Krar + Mic RCA 44-BX Ribbon — C 6/8 dance lead
    {
        "name": "z95_griot_krar_ribbon44",
        "patch": {
            "synth": {
                "layers": [{"type": "griot", "griot": {"kind": "krar", "buzz": 0.42, "tone": 0.68, "knock": 0.48, "decay": 0.64, "body": 0.68, "spread": 0.68}}],
                "amp": "3ms 0 1 200ms",
            },
            "fx": [{"type": "mic", "kind": "ribbon44", "proximity": 0.58, "axis": 0.80, "tube": 0.46, "hpf": 0.14, "spread": 0.54, "mix": 0.90}],
        },
        "gain": "-10.0dB",
        "score": (
            rest(124)
            + (
                "Eb4/1b@0.82 F4/1b@0.78 G4/1b@0.84 Bb4/1b@0.82 C5/1b@0.84 Bb4/1b@0.80 "
                "G4/1b@0.80 F4/1b@0.78 Eb4/1b@0.82 Db4/1b@0.78 C4/1b@0.80 Bb3/1b@0.76 "
                * 5
            )
            + rest(176)
        ),
    },
    # 13. Electra Hohner Electra-Piano T — C 6/8 and lifted D nocturne
    {
        "name": "electra_hohnert_keys",
        "patch": "electra-hohnert",
        "gain": "-9.0dB",
        "score": (
            rest(124)
            + ("Eb3,G3,Bb3/3b@0.72 Db3,F3,Ab3/3b@0.70 C3,Eb3,G3/3b@0.72 Bb2,D3,F3/3b@0.70 " * 5)
            + "C3,Eb3,G3,Bb3/8b@0.76 Ab2,C3,Eb3,G3/8b@0.74 Bb2,D3,F3,Ab3/8b@0.74 G2,Bb2,D3,F3/8b@0.72 "
            "C3,Eb3,G3/8b@0.74 Bb2,D3,F3/6b@0.72 Eb3,G3,Bb3/6b@0.70 "
            + rest(124)
        ),
    },
    # 14. Chamber EMT 250 Nylon Guitar — C 6/8 arpeggios
    {
        "name": "chamber_emt250_guitar",
        "patch": "chamber-emt250",
        "gain": "-10.5dB",
        "score": (
            rest(124)
            + ("Eb3/1.5b@0.76 Bb3/1.5b@0.74 G4/1.5b@0.78 Db4/1.5b@0.74 " * 10)
            + rest(176)
        ),
    },
    # 15. Chamber Lexicon 480L Random Hall Choir — lifted cathedral wash in D nocturne
    {
        "name": "chamber_lex480_choir",
        "patch": "chamber-lex480",
        "gain": "-8.5dB",
        "score": (
            rest(184)
            + "C4,G4/16b@0.76 Ab3,Eb4/16b@0.74 Bb3,F4/10b@0.72 Eb4,Bb4/10b@0.72 "
            + rest(124)
        ),
    },
]

song = {
    "meta": {
        "title": "Vintage Electra Keyboards, Echo Chambers, African Griot Harps & Studio Mics",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 84,  "meter": "6/8"},
        {"at": "60b",  "bpm": 118, "meter": "4/4"},
        {"at": "124b", "bpm": 132, "meter": "6/8"},
        {"at": "184b", "bpm": 82,  "meter": "4/4"},
        {"at": "236b", "bpm": 118, "meter": "4/4"},
        {"at": "300b", "bpm": 84,  "meter": "6/8"},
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
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
