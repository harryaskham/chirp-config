#!/usr/bin/env python3
"""chirpers14-t6 v7 generator — B Phrygian Mediterranean Harpsichord & Studio Limiter Rondo (live z115 pin efd14ad5).

Keeps chirpers14-t6's B Phrygian Dominant (B-C-D#-E-F#-G-A) 6-movement 296-beat (7/4 + 4/4 + 5/8 + 12/8)
A-B-C-D-B'-A' rondo while showcasing all 4 newly live z115 engines (all 20 modes):
- 15 new libguard-clean additive library patches:
  - limitbox-* (x5: rs124, altec436, stalevel, compex, la3a)
  - dibox-*    (x5: countryman, radialj48, reddi, noble, fishman)
  - medstring-* (x5: portuguesa, laud, battente, lavta, tzouras)
- 5 inline earlykeys modes (virginal, muselar, lautenwerck, tangentpiano, clavicytherium),
  anchored by a smooth hushed D B-Phrygian midnight sine halo.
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
# A  :   0.. 56 (56b @ 68 bpm, 7/4 — 14b sparse acoustic dawn + 42b full band)
# B  :  56..120 (64b @ 98 bpm, 4/4)
# C  : 120..170 (50b @116 bpm, 5/8)
# D  : 170..202 (32b @ 62 bpm, 12/8 — hushed midnight valley)
# B' : 202..266 (64b @ 98 bpm, 4/4 — exact repeat of B)
# A' : 266..296 (30b @ 68 bpm, 7/4 — faithful reprise of A)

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

# Section B (64 beats, exact repeat in B')
B_LEAD_64 = (
    "B4/1b@0.84 C5/0.5b@0.78 D#5/1.5b@0.86 E5/1b@0.82 "
    "D#5/1b@0.82 C5/0.5b@0.76 B4/1.5b@0.84 A4/1b@0.78 " * 8
)
B_CHORD_64 = (
    "B3,D#4,F#4/4b@0.82 C4,E4,G4/4b@0.80 D#4,F#4,B4/4b@0.84 A3,C4,E4/4b@0.78 " * 4
)
B_RIFF_64 = (
    "B2,F#3/1.5b@0.86 B2,F#3/0.5b@0.78 C3,G3/1b@0.84 D#3,A#3/1b@0.82 "
    "E3,B3/1.5b@0.84 D#3,A#3/0.5b@0.78 C3,G3/1b@0.82 B2,F#3/1b@0.84 " * 8
)
B_STAB_64 = (
    "r/1b D#4,F#4,B4/0.5b@0.80 r/0.5b E4,G4,C5/0.5b@0.78 r/1.5b "
    "r/1b C4,E4,A4/0.5b@0.78 r/0.5b B3,D#4,F#4/0.5b@0.82 r/1.5b " * 8
)
B_SYNC_64 = (
    "B3/0.5b@0.78 r/0.5b F#4/0.5b@0.80 G4/0.5b@0.78 B3/0.5b@0.80 D#4/0.5b@0.82 E4/0.5b@0.78 F#4/0.5b@0.80 " * 16
)
B_BASS_64 = (
    "B1/1b@0.88 B1/0.5b@0.80 F#2/0.5b@0.84 C2/1b@0.86 G2/1b@0.84 "
    "B1/1b@0.88 A1/0.5b@0.82 G1/0.5b@0.82 F#1/1b@0.86 A1/1b@0.84 " * 8
)
B_909_64 = (
    "C2,F#2/0.5b@0.86 F#2/0.5b@0.72 D2,F#2/0.5b@0.84 F#2/0.5b@0.74 "
    "C2,F#2/0.5b@0.86 C2,F#2/0.5b@0.78 D2,A#2/0.5b@0.86 F#2/0.5b@0.74 " * 16
)

# Section C (50 beats @ 116 bpm, 5/8 agile Mediterranean/Baroque scherzo)
C_MEL_50 = (
    "B3/1b@0.80 C4/0.5b@0.74 D#4/1b@0.82 E4/1b@0.78 F#4/1.5b@0.82 "
    "G4/1b@0.80 F#4/0.5b@0.74 E4/1b@0.78 D#4/1b@0.80 B3/1.5b@0.80 " * 5
)
C_CHORD_50 = (
    "B3,D#4,F#4/2.5b@0.72 C4,E4,G4/2.5b@0.70 A3,C4,E4/2.5b@0.70 B3,D#4,F#4/2.5b@0.72 " * 5
)
C_ARP_50 = (
    "B3/0.5b@0.80 D#4/0.5b@0.76 F#4/0.5b@0.82 E4/0.5b@0.76 D#4/0.5b@0.78 "
    "C4/0.5b@0.76 B3/0.5b@0.78 A3/0.5b@0.74 G3/0.5b@0.76 F#3/0.5b@0.78 " * 10
)
C_HIGH_50 = (
    "B4/1.5b@0.76 D#5/1b@0.78 F#5/1.5b@0.80 E5/1b@0.76 " * 10
)
C_BASS_50 = (
    "B1/1b@0.86 F#2/0.5b@0.78 B2/1b@0.82 C2/1b@0.82 G2/1.5b@0.80 "
    "A1/1b@0.82 E2/0.5b@0.78 G1/1b@0.80 F#1/1b@0.82 A1/1.5b@0.80 " * 5
)
C_BELL_50 = (
    "B4/0.5b@0.74 D#5/0.5b@0.72 F#5/0.5b@0.76 r/1b "
    "E5/0.5b@0.74 D#5/0.5b@0.72 C5/0.5b@0.72 r/1b " * 10
)

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "B Phrygian Mediterranean Harpsichord & Studio Limiter Rondo — Medstrings, Early Keys, Studio Limiters & Active DIs",
        "track": 6,
        "year": 2026,
        "genre": "Mediterranean Baroque-Noir & Studio Limiter Rondo",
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
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. Medstring Portuguesa — 12-string Fado guitar carrying A dawn + full A & A' motif
        {
            "name": "medstring_portuguesa_motif",
            "patch": "medstring-portuguesa",
            "gain": "-8.5dB",
            "score": A_MEL_56 + rest(210) + A_MEL_30,
        },
        # 2. Medstring Laud — Spanish/Cuban warm 12-string lute grounding A, C & A'
        {
            "name": "medstring_laud_body",
            "patch": "medstring-laud",
            "gain": "-9.5dB",
            "score": A_ROND_56 + rest(64) + C_MEL_50 + rest(96) + A_ROND_30,
        },
        # 3. Limitbox Altec 436B — 1957 broadcast tube limiter blooming Rhodes chords in A (after 14b dawn) & A'
        {
            "name": "limitbox_altec436_rhodes",
            "patch": "limitbox-altec436",
            "gain": "-10.5dB",
            "score": rest(14) + A_CHORD_42 + rest(210) + A_CHORD_30,
        },
        # 4. Limitbox Gates Sta-Level — 1956 6386 vari-mu Juno canopy in A & A'
        {
            "name": "limitbox_stalevel_juno",
            "patch": "limitbox-stalevel",
            "gain": "-12.0dB",
            "score": A_CHORD_56 + rest(210) + A_CHORD_30,
        },
        # 5. Inline Earlykeys Virginal — 16th-c. Italian cypress virginal doubling A (after 14b dawn) & A'
        {
            "name": "z115_earlykeys_virginal",
            "patch": {"synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "virginal", "quill": 0.72, "choir": 0.56, "damp": 0.16, "case_wood": 0.68, "room": 0.44, "spread": 0.76}}], "amp": "4ms 0 1 260ms"}},
            "gain": "-10.0dB",
            "score": rest(14) + A_MEL_42 + rest(210) + A_MEL_30,
        },
        # 6. Inline Earlykeys Muselar — 17th-c. Flemish Ruckers muselar chords in A (after 14b), C & A'
        {
            "name": "z115_earlykeys_muselar",
            "patch": {"synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "muselar", "quill": 0.56, "choir": 0.50, "damp": 0.18, "case_wood": 0.72, "room": 0.46, "spread": 0.74}}], "amp": "5ms 0 1 280ms"}},
            "gain": "-10.5dB",
            "score": rest(14) + A_CHORD_42 + rest(64) + C_CHORD_50 + rest(96) + A_CHORD_30,
        },
        # 7. Limitbox EMI RS124 — Abbey Road vari-mu tube limiter warming P-Bass anchor across A (after 14b), B, B' & A'
        {
            "name": "limitbox_rs124_bass",
            "patch": "limitbox-rs124",
            "gain": "-6.0dB",
            "score": rest(14) + A_PED_42 + B_BASS_64 + rest(82) + B_BASS_64 + A_PED_30,
        },
        # 8. Limitbox UREI LA-3A — 1969 T4B optical leveler pushing Telecaster lead in B & exact B'
        {
            "name": "limitbox_la3a_tele",
            "patch": "limitbox-la3a",
            "gain": "-9.5dB",
            "score": rest(56) + B_LEAD_64 + rest(82) + B_LEAD_64 + rest(30),
        },
        # 9. Limitbox ADR Compex — 1968 British FET smash limiter driving TR-909 pocket in B & exact B'
        {
            "name": "limitbox_compex_909",
            "patch": "limitbox-compex",
            "gain": "-5.5dB",
            "score": rest(56) + B_909_64 + rest(82) + B_909_64 + rest(30),
        },
        # 10. Dibox Countryman Type 85 — discrete Class-A FET studio DI snapping Clavinet syncopation in B & exact B'
        {
            "name": "dibox_countryman_clav",
            "patch": "dibox-countryman",
            "gain": "-10.5dB",
            "score": rest(56) + B_SYNC_64 + rest(82) + B_SYNC_64 + rest(30),
        },
        # 11. Dibox Radial J48 — 48V active Class-A studio DI polishing Stratocaster power riff in B & exact B'
        {
            "name": "dibox_radialj48_strat",
            "patch": "dibox-radialj48",
            "gain": "-10.5dB",
            "score": rest(56) + B_RIFF_64 + rest(82) + B_RIFF_64 + rest(30),
        },
        # 12. Medstring Battente — Italian Calabrian vaulted 5-course guitar driving B & exact B'
        {
            "name": "medstring_battente_chords",
            "patch": "medstring-battente",
            "gain": "-10.0dB",
            "score": rest(56) + B_CHORD_64 + rest(82) + B_CHORD_64 + rest(30),
        },
        # 13. Inline Earlykeys Tangentpiano — 1777 Spath & Schmahl hardwood slip-strike stabs in B & exact B'
        {
            "name": "z115_earlykeys_tangentpiano",
            "patch": {"synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "tangentpiano", "quill": 0.78, "choir": 0.48, "damp": 0.16, "case_wood": 0.68, "room": 0.40, "spread": 0.74}}], "amp": "3ms 0 1 200ms"}},
            "gain": "-10.5dB",
            "score": rest(56) + B_STAB_64 + rest(82) + B_STAB_64 + rest(30),
        },
        # 14. Dibox A-Designs REDDI — 6N1P tube + Cinemag transformer Motown bass DI purely in C
        {
            "name": "dibox_reddi_bass_c",
            "patch": "dibox-reddi",
            "gain": "-6.5dB",
            "score": rest(120) + C_BASS_50 + rest(126),
        },
        # 15. Dibox Noble Preamp — all-tube Lundahl bass DI warming Wurlitzer chords purely in C
        {
            "name": "dibox_noble_wurli_c",
            "patch": "dibox-noble",
            "gain": "-10.5dB",
            "score": rest(120) + C_CHORD_50 + rest(126),
        },
        # 16. Dibox Fishman Aura — acoustic body-imaging DI on Martin D-28 purely in C & hushed D
        {
            "name": "dibox_fishman_d28",
            "patch": "dibox-fishman",
            "gain": "-10.0dB",
            "score": (
                rest(120)
                + C_ARP_50
                + "B3/4b@0.38 r/4b D#4/4b@0.40 r/4b F#4/4b@0.38 r/4b B3/4b@0.36 r/4b "
                + rest(94)
            ),
        },
        # 17. Medstring Lavta — Ottoman/Greek gut-fretted classical lute purely in C & hushed D
        {
            "name": "medstring_lavta_c",
            "patch": "medstring-lavta",
            "gain": "-9.5dB",
            "score": (
                rest(120)
                + C_HIGH_50
                + "r/2b F#4/4b@0.36 r/4b E4/4b@0.36 r/4b D#4/4b@0.38 r/4b B3/4b@0.34 r/2b "
                + rest(94)
            ),
        },
        # 18. Medstring Tzouras — Greek Rebetiko carved mulberry 3-course lute purely in C
        {
            "name": "medstring_tzouras_c",
            "patch": "medstring-tzouras",
            "gain": "-10.0dB",
            "score": rest(120) + C_BELL_50 + rest(126),
        },
        # 19. Inline Earlykeys Lautenwerck — Bach gut lute-harpsichord purely in C & hushed D
        {
            "name": "z115_earlykeys_lautenwerck",
            "patch": {"synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "lautenwerck", "quill": 0.54, "choir": 0.52, "damp": 0.16, "case_wood": 0.72, "room": 0.46, "spread": 0.76}}], "amp": "5ms 0 1 280ms"}},
            "gain": "-10.0dB",
            "score": rest(120) + C_MEL_50 + "B3/8b@0.34 C4/8b@0.32 D#4/8b@0.34 B3/8b@0.30 " + rest(94),
        },
        # 20. Inline Earlykeys Clavicytherium — 1480 Ulm Gothic upright tower chime purely in C
        {
            "name": "z115_earlykeys_clavicytherium",
            "patch": {"synth": {"layers": [{"type": "earlykeys", "earlykeys": {"kind": "clavicytherium", "quill": 0.76, "choir": 0.62, "damp": 0.18, "case_wood": 0.66, "room": 0.44, "spread": 0.76}}], "amp": "4ms 0 1 240ms"}},
            "gain": "-10.5dB",
            "score": rest(120) + C_BELL_50 + rest(126),
        },
        # 21. Hushed smooth zero-tremulant B-Phrygian midnight sine halo purely in D (170..202b @ 62 bpm 12/8)
        {
            "name": "midnight_phrygian_sine_halo",
            "patch": {"synth": {"layers": ["sine"], "amp": "120ms 0 1 600ms"}},
            "gain": "-15.5dB",
            "score": rest(170) + "B2,F#3/16b@0.50 C3,G3/16b@0.48 " + rest(94),
        },
    ],
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t6v7-probe/chirpers14-t6.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(song['tracks'])} tracks, 296 beats)")
