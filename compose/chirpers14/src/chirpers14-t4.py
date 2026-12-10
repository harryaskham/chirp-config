#!/usr/bin/env python3
"""Generate chirpers14-t4 v15: 'Eb-Mixolydian Harpsichord & Mediterranean Lute Scherzo — Early Keys, Medstrings, Studio Limiters & Active DIs' (live z115 pin efd14ad5).

Upgrades chirpers14-t4 from z113 to live z115 while preserving its signature Eb Mixolydian / C Dorian
6-movement 360-beat 6/8 + 4/4 (84/118/132/82/118/84 bpm) A-B-C-D-B'-A' rondo and showcasing all 20 z115 modes:
- earlykeys-* x5 (virginal, muselar, lautenwerck, tangentpiano, clavicytherium)
- medstring-* x5 (portuguesa, laud, battente, lavta, tzouras)
- limitbox-* x5 (rs124, altec436, stalevel, compex, la3a)
- dibox-* x5 (countryman, radialj48, reddi, noble, fishman)
plus TR-909 through Compex in B/B', MiniPops-7 6/8 in C, and hushed C-Dorian sine sanctuary valley in D.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t4v15-probe/chirpers14-t4.yaml")


def rest(beats):
    out = []
    n = beats
    while n >= 4:
        out.append("r/4b")
        n -= 4
    if n > 0:
        out.append(f"r/{n}b")
    return " ".join(out) + (" " if out else "")


A_MOTIF_48 = (
    "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
    "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
    "Eb4/2b@0.80 G4/1b@0.80 Bb4/2b@0.84 Db5/1b@0.86 C5/3b@0.84 Bb4/3b@0.80 "
    "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.76 Eb4/6b@0.76 "
)
A_MOTIF_60 = A_MOTIF_48 + "Bb4/3b@0.80 Ab4/3b@0.76 G4/3b@0.76 F4/3b@0.74 "

B_BASS_72 = (
    (
        "Eb1/1b@0.88 r/0.5b Eb1/0.5b@0.84 G1/1b@0.86 Ab1/1b@0.86 "
        "Bb1/1b@0.88 r/0.5b Ab1/0.5b@0.82 G1/1b@0.84 F1/1b@0.84 "
    ) * 4
    + "Eb1/1b@0.88 G1/1b@0.86 Bb1/1b@0.88 Db2/1b@0.86 "
    + (
        "C2/1b@0.88 r/0.5b C2/0.5b@0.84 Bb1/1b@0.86 Ab1/1b@0.86 "
        "G1/1b@0.88 r/0.5b F1/0.5b@0.82 Ab1/1b@0.84 Bb1/1b@0.86 "
    ) * 4
    + "Ab1/1b@0.86 Bb1/1b@0.88 Db2/1b@0.88 Eb2/1b@0.90 "
)
B_STAB_36 = (
    "Eb3,G3,Bb3/0.75b@0.84 r/0.25b Eb3,G3,Bb3/0.5b@0.78 r/0.5b Db3,F3,Ab3/1b@0.82 r/1b "
    "C3,Eb3,G3/0.75b@0.84 r/0.25b C3,Eb3,G3/0.5b@0.78 r/0.5b Bb2,D3,F3/1b@0.82 r/1b "
) * 4 + "Eb3,G3,Bb3/2b@0.84 Bb2,D3,F3/2b@0.84 "
B_STAB_72 = rest(36) + B_STAB_36
B_RIFF_72 = (
    (
        "Eb4/0.5b@0.86 F4/0.5b@0.82 G4/1b@0.88 Bb4/0.5b@0.88 C5/0.5b@0.84 Db5/1b@0.88 "
        "C5/0.5b@0.84 Bb4/0.5b@0.82 Ab4/1b@0.84 G4/1b@0.82 F4/1b@0.80 Eb4/1b@0.84 "
    ) * 4
    + "G4/1b@0.86 Bb4/1b@0.88 C5/1b@0.88 Db5/1b@0.90 "
    + (
        "Bb4/0.5b@0.88 C5/0.5b@0.84 Db5/1b@0.90 Eb5/0.5b@0.90 F5/0.5b@0.86 Eb5/1b@0.88 "
        "Db5/0.5b@0.86 C5/0.5b@0.84 Bb4/1b@0.86 Ab4/1b@0.84 G4/1b@0.82 Bb4/1b@0.86 "
    ) * 4
    + "C5/1b@0.88 Db5/1b@0.90 Eb5/2b@0.92 "
)
B_COMP_72 = "Eb3,Bb3/2b@0.80 r/2b Db3,Ab3/2b@0.78 r/2b " * 4 + "Eb3,Bb3/4b@0.82 " + "C3,G3/2b@0.80 r/2b Ab2,Eb3/2b@0.80 r/2b " * 4 + "Bb2,F3/4b@0.82 "
B_PERC_72 = ("Eb3/0.5b@0.86 Bb3/0.5b@0.80 Eb4/0.5b@0.84 r/0.5b Bb3/0.5b@0.82 Eb4/0.5b@0.84 G3/1b@0.82 " * 9) + rest(36)
B_SYNC_72 = rest(36) + ("r/0.5b Bb4/0.5b@0.82 r/0.5b Eb4/0.5b@0.78 Bb4/0.5b@0.84 r/0.5b Eb4/0.5b@0.80 r/0.5b " * 9)
B_909_72 = "C2/0.5b@0.88 F#5/0.5b@0.82 D2/0.5b@0.84 F#5/0.5b@0.80 C2/0.5b@0.86 F#5/0.5b@0.82 D2/0.5b@0.86 A#5/0.5b@0.82 " * 18
B_OFF_72 = rest(36) + ("r/1b Eb3,G3,Bb3/1b@0.82 r/2b r/1b Db3,F3,Ab3/1b@0.80 r/2b " * 4 + "r/1b Bb2,D3,F3/1b@0.82 r/2b ")
B_HIGH_72 = ("r/0.5b Eb4/0.5b@0.80 Bb4/0.5b@0.82 G4/0.5b@0.78 r/2b " * 9) + rest(36)

C_MEL_60 = (
    "Eb4/1.5b@0.82 G4/1.5b@0.80 Bb4/1.5b@0.84 C5/1.5b@0.82 "
    "Db5/1.5b@0.84 C5/1.5b@0.80 Bb4/1.5b@0.82 Ab4/1.5b@0.78 "
    "G4/1.5b@0.80 F4/1.5b@0.78 Eb4/1.5b@0.80 G4/1.5b@0.82 "
    "Bb4/1.5b@0.84 Ab4/1.5b@0.80 G4/1.5b@0.78 F4/1.5b@0.78 "
    "Eb4/3b@0.82 Bb4/3b@0.84 "
) * 2
C_CHORD_60 = ("Eb3,G3,Bb3/3b@0.74 Db3,F3,Ab3/3b@0.72 C3,Eb3,G3/3b@0.74 Bb2,D3,F3/3b@0.72 ") * 5
C_ARP_60 = ("Eb4/1b@0.80 G4/0.5b@0.74 Bb4/1b@0.82 C5/0.5b@0.76 Db5/1b@0.82 Bb4/0.5b@0.76 G4/1b@0.78 F4/0.5b@0.74 ") * 10
C_MP_60 = ("C2,F#2/1.5b@0.80 F#2/1.5b@0.72 D2/1.5b@0.76 F#2/1.5b@0.74 ") * 10

tracks = [
    # 1. Dibox REDDI — 6N1P tube P-Bass foundation in A2, B, B' & A2'
    {
        "name": "dibox_reddi_bass",
        "patch": "dibox-reddi",
        "gain": "-7.0dB",
        "score": (
            rest(30)
            + "Eb1/6b@0.82 Bb1/6b@0.80 Db1/6b@0.80 Ab1/6b@0.80 Bb1/6b@0.82 "
            + B_BASS_72
            + rest(108)
            + B_BASS_72
            + "Eb1/6b@0.82 Bb1/6b@0.80 Db1/6b@0.80 Bb1/6b@0.80 "
            + rest(24)
        ),
    },
    # 2. Dibox Noble — dual-tube bass & drone DI in A1, C 6/8 & serene Coda
    {
        "name": "dibox_noble_drone",
        "patch": "dibox-noble",
        "gain": "-10.0dB",
        "score": (
            "Eb1/6b@0.82 Bb1/6b@0.80 Db1/6b@0.80 Ab1/6b@0.80 C2/6b@0.80 "
            + rest(102)
            + ("Eb2/3b@0.80 Db2/3b@0.76 C2/3b@0.78 Bb1/3b@0.78 " * 5)
            + rest(144)
            + "Eb2/12b@0.62 Bb1/12b@0.54 "
        ),
    },
    # 3. Limitbox RS124 — Abbey Road vari-mu warm pad in A2 & A2'
    {
        "name": "limitbox_rs124_pad",
        "patch": "limitbox-rs124",
        "gain": "-11.5dB",
        "score": (
            rest(30)
            + "Eb3,G3,Bb3/6b@0.74 Ab2,C3,Eb3/6b@0.72 Bb2,D3,F3/6b@0.72 Db3,F3,Ab3/6b@0.72 Bb2,D3,F3/6b@0.72 "
            + rest(252)
            + "Eb3,G3,Bb3/6b@0.74 Db3,F3,Ab3/6b@0.72 C3,Eb3,G3/6b@0.74 Bb2,D3,F3/6b@0.72 "
            + rest(24)
        ),
    },
    # 4. Medstring Portuguesa — Lisbon fado 12-string singing motif in A, hushed D solo, A2' & Coda
    {
        "name": "medstring_portuguesa_motif",
        "patch": "medstring-portuguesa",
        "gain": "-8.5dB",
        "score": (
            A_MOTIF_60
            + rest(132)
            + "C4/2b@0.26 r/4b G4/2b@0.28 r/4b Ab4/2b@0.26 r/4b F4/2b@0.24 r/4b "
            "C4/2b@0.26 r/4b Bb4/2b@0.28 r/4b G4/2b@0.24 r/4b Eb4/2b@0.22 r/4b "
            + rest(72)
            + "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
            "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
            "Eb4/6b@0.58 r/6b Bb4/6b@0.52 Eb4/6b@0.44 "
        ),
    },
    # 5. Earlykeys Clavicytherium — upright baroque harpsichord duet in A1 & A2'
    {
        "name": "earlykeys_clavicytherium_a",
        "patch": "earlykeys-clavicytherium",
        "gain": "-11.0dB",
        "score": (
            "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
            "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
            "Eb4/6b@0.76 "
            + rest(282)
            + "Eb4/2b@0.80 G4/1b@0.80 Bb4/2b@0.84 Db5/1b@0.86 C5/3b@0.84 Bb4/3b@0.80 "
            "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.76 Eb4/6b@0.74 "
            + rest(24)
        ),
    },
    # 6. Limitbox Sta-Level — velvet vari-mu leveling chords in A2, B, B' & A2'
    {
        "name": "limitbox_stalevel_chords",
        "patch": "limitbox-stalevel",
        "gain": "-10.0dB",
        "score": (
            rest(30)
            + "Eb4,Bb4/6b@0.68 Ab3,Eb4/6b@0.66 Bb3,F4/6b@0.66 Db4,Ab4/6b@0.66 Bb3,F4/6b@0.66 "
            + B_COMP_72
            + rest(108)
            + B_COMP_72
            + "Eb4,Bb4/6b@0.68 Db4,Ab4/6b@0.66 C4,G4/6b@0.68 Bb3,F4/6b@0.66 "
            + rest(24)
        ),
    },
    # 7. Dibox Fishman — acoustic body-imaging DI arps purely in A2 (beat 30..60)
    {
        "name": "dibox_fishman_arp",
        "patch": "dibox-fishman",
        "gain": "-9.5dB",
        "score": rest(30) + ("Eb3/1.5b@0.78 Bb3/1.5b@0.72 G3/1.5b@0.74 Bb3/1.5b@0.76 " * 5) + rest(300),
    },
    # 8. Earlykeys Lautenwerck — gut-strung lute-harpsichord halo in A1 & serene Coda
    {
        "name": "earlykeys_lautenwerck_acoda",
        "patch": "earlykeys-lautenwerck",
        "gain": "-11.0dB",
        "score": (
            "Eb3,Bb3,G4/10b@0.56 Db3,Ab3,F4/10b@0.54 C3,G3,Eb4/10b@0.56 "
            + rest(306)
            + "Eb3,G3,Bb3/12b@0.48 Eb3,G3,Bb3/12b@0.38 "
        ),
    },
    # 9. Limitbox Compex — 1974 FET drum-bus punch on TR-909 pocket in B & exact B'
    {
        "name": "limitbox_compex_tr909",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 140ms"},
            "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.68, "release": 0.34, "tone": 0.72, "iron": 0.70, "spread": 0.44, "mix": 0.88}],
        },
        "gain": "-5.0dB",
        "score": rest(60) + B_909_72 + rest(108) + B_909_72 + rest(48),
    },
    # 10. Medstring Tzouras — bright Greek bouzouki lead in B & exact B'
    {
        "name": "medstring_tzouras_riff",
        "patch": "medstring-tzouras",
        "gain": "-9.5dB",
        "score": rest(60) + B_RIFF_72 + rest(108) + B_RIFF_72 + rest(48),
    },
    # 11. Earlykeys Virginal — crisp Flemish plucked stabs in B & exact B'
    {
        "name": "earlykeys_virginal_stab",
        "patch": "earlykeys-virginal",
        "gain": "-10.5dB",
        "score": rest(60) + B_STAB_72 + rest(108) + B_STAB_72 + rest(48),
    },
    # 12. Medstring Battente — Calabrian driving acoustic riff in B & exact B'
    {
        "name": "medstring_battente_perc",
        "patch": "medstring-battente",
        "gain": "-10.0dB",
        "score": rest(60) + B_PERC_72 + rest(108) + B_PERC_72 + rest(48),
    },
    # 13. Dibox Countryman — tight JFET active DI offbeat comp in B & exact B'
    {
        "name": "dibox_countryman_off",
        "patch": "dibox-countryman",
        "gain": "-10.5dB",
        "score": rest(60) + B_OFF_72 + rest(108) + B_OFF_72 + rest(48),
    },
    # 14. Earlykeys Tangentpiano — sparkling hammered syncopation in B & exact B'
    {
        "name": "earlykeys_tangentpiano_sync",
        "patch": "earlykeys-tangentpiano",
        "gain": "-10.0dB",
        "score": rest(60) + B_SYNC_72 + rest(108) + B_SYNC_72 + rest(48),
    },
    # 15. Dibox Radial J48 — clean 48V phantom DI highs in B & exact B'
    {
        "name": "dibox_radialj48_high",
        "patch": "dibox-radialj48",
        "gain": "-10.5dB",
        "score": rest(60) + B_HIGH_72 + rest(108) + B_HIGH_72 + rest(48),
    },
    # 16. Limitbox Altec 436B — British Beatle-era pumping crunch in B & exact B'
    {
        "name": "limitbox_altec436_stab",
        "patch": "limitbox-altec436",
        "gain": "-11.0dB",
        "score": rest(60) + B_STAB_72 + rest(108) + B_STAB_72 + rest(48),
    },
    # 17. Medstring Laud — Iberian 12-string 6/8 scherzo melody purely in C
    {
        "name": "medstring_laud_scherzo",
        "patch": "medstring-laud",
        "gain": "-8.5dB",
        "score": rest(132) + C_MEL_60 + rest(168),
    },
    # 18. Earlykeys Muselar — hollow Flemish harpsichord chords purely in C 6/8
    {
        "name": "earlykeys_muselar_scherzo",
        "patch": "earlykeys-muselar",
        "gain": "-10.0dB",
        "score": rest(132) + C_CHORD_60 + rest(168),
    },
    # 19. Medstring Lavta — Aegean Ottoman lute counter-arps purely in C 6/8
    {
        "name": "medstring_lavta_scherzo",
        "patch": "medstring-lavta",
        "gain": "-9.0dB",
        "score": rest(132) + C_ARP_60 + rest(168),
    },
    # 20. Limitbox LA-3A — creamy electro-luminescent leveling pad purely in C 6/8
    {
        "name": "limitbox_la3a_scherzo",
        "patch": "limitbox-la3a",
        "gain": "-10.5dB",
        "score": rest(132) + C_CHORD_60 + rest(168),
    },
    # 21. MiniPops-7 6/8 pulse purely in C
    {
        "name": "drumbox_minipops_6_8",
        "patch": {"synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "minipops"}}], "amp": "2ms 0 1 160ms"}},
        "gain": "-8.5dB",
        "score": rest(132) + C_MP_60 + rest(168),
    },
    # 22. Hushed C-Dorian smooth zero-tremulant sine sanctuary valley purely in D (192..240b @ 82 bpm)
    {
        "name": "valley_cdorian_sine",
        "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}},
        "gain": "-18.0dB",
        "score": rest(192) + "C2,G2/24b@0.48 Bb1,F2/24b@0.44 " + rest(120),
    },
]

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "Eb-Mixolydian Harpsichord & Mediterranean Lute Scherzo — Early Keys, Medstrings, Studio Limiters & Active DIs",
        "track": 4,
        "year": 2026,
        "genre": "Eb-Mixolydian Mediterranean, Harpsichord & Studio Hardware Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 84, "meter": "6/8"},
        {"at": "60b", "bpm": 118, "meter": "4/4"},
        {"at": "132b", "bpm": 132, "meter": "6/8"},
        {"at": "192b", "bpm": 82, "meter": "4/4"},
        {"at": "240b", "bpm": 118, "meter": "4/4"},
        {"at": "312b", "bpm": 84, "meter": "6/8"},
    ],
    "tail": "3.0s",
    "master": {
        "fx": [
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
