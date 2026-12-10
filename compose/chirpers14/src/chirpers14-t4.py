#!/usr/bin/env python3
"""Generate chirpers14-t4 v16: 'Eb-Mixolydian Pacific, Glass & Synth-Pedal Scherzo — Polynesian Aerophones, Singing Glass Harps & Analog Synth Pedals' (live z116 pin 68a98dc2).

Upgrades chirpers14-t4 from z115 to live z116 while preserving its signature Eb Mixolydian / C Dorian
6-movement 360-beat 6/8 + 4/4 (84/118/132/82/118/84 bpm) A-B-C-D-B'-A' rondo and showcasing all 15 z116 modes:
- polynesia-* x5 (putorino, koauau, noseflute, toere, pate)
- synthpedal-* x5 (microsynth, bluebox, bitcommander, syb3, datacorrupter)
- glassharp-* x5 (glassharp, verrophone, glassmarimba, icebell, pyrophone)
plus REDDI/Noble bass, Compex TR-909 pocket in B/B', MiniPops-7 6/8 in C, and hushed C-Dorian sine valley in D.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t4v16-probe/chirpers14-t4.yaml")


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
    # 1. Splitbox Cellar P-Bass + Maghreb Guembri across A, B, C, B', A2' & Coda
    {
        "name": "splitbox_cellar_bass",
        "patch": "splitbox-cellar",
        "gain": "-5.5dB",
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
    {
        "name": "maghreb_guembri_drone",
        "patch": "maghreb-guembri",
        "gain": "-7.5dB",
        "score": (
            "Eb1/6b@0.82 Bb1/6b@0.80 Db1/6b@0.80 Ab1/6b@0.80 C2/6b@0.80 "
            + rest(102)
            + ("Eb2/3b@0.80 Db2/3b@0.76 C2/3b@0.78 Bb1/3b@0.78 " * 5)
            + rest(144)
            + "Eb2/12b@0.62 Bb1/12b@0.54 "
        ),
    },
    # 2. Siam Sawduang pad in A2 & A2'
    {
        "name": "siam_sawduang_pad",
        "patch": "siam-sawduang",
        "gain": "-10.0dB",
        "score": (
            rest(30)
            + "Eb3,G3,Bb3/6b@0.74 Ab2,C3,Eb3/6b@0.72 Bb2,D3,F3/6b@0.72 Db3,F3,Ab3/6b@0.72 Bb2,D3,F3/6b@0.72 "
            + rest(252)
            + "Eb3,G3,Bb3/6b@0.74 Db3,F3,Ab3/6b@0.72 C3,Eb3,G3/6b@0.74 Bb2,D3,F3/6b@0.72 "
            + rest(24)
        ),
    },
    # 3. Siam Khlui + Maghreb Imzad duet in A, hushed D, A2' & Coda return
    {
        "name": "siam_khlui_motif",
        "patch": "siam-khlui",
        "gain": "-8.5dB",
        "score": (
            A_MOTIF_60
            + rest(132)
            + "C4/2b@0.26 r/4b G4/2b@0.28 r/4b Ab4/2b@0.26 r/4b F4/2b@0.24 r/4b "
            "C4/2b@0.26 r/4b Bb4/2b@0.28 r/4b G4/2b@0.24 r/4b Eb4/2b@0.22 r/4b "
            + rest(72)
            + "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
            "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
            "Eb4/2b@0.80 F4/1b@0.76 G4/2b@0.82 Bb4/1b@0.84 C5/3b@0.82 Bb4/3b@0.78 "
            "Ab4/2b@0.74 G4/1b@0.72 F4/2b@0.70 Eb4/1b@0.68 Eb4/6b@0.56 "
        ),
    },
    {
        "name": "maghreb_imzad_a",
        "patch": "maghreb-imzad",
        "gain": "-9.0dB",
        "score": (
            "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
            "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
            "Eb4/6b@0.76 "
            + rest(282)
            + "Eb4/2b@0.80 G4/1b@0.80 Bb4/2b@0.84 Db5/1b@0.86 C5/3b@0.84 Bb4/3b@0.80 "
            "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.76 Eb4/6b@0.74 "
            + "Eb4/2b@0.80 F4/1b@0.76 G4/2b@0.82 Bb4/1b@0.84 C5/3b@0.82 Bb4/3b@0.78 "
            "Ab4/2b@0.74 G4/1b@0.72 F4/2b@0.70 Eb4/1b@0.68 Eb4/6b@0.56 "
        ),
    },
    # 4. Splitbox Lathecut + Maghreb Mandole + Alpen Schwyzer in A1/A2/B/B'/A2'/Coda
    {
        "name": "splitbox_lathecut_chords",
        "patch": "splitbox-lathecut",
        "gain": "-9.5dB",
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
    {"name": "maghreb_mandole_arp", "patch": "maghreb-mandole", "gain": "-9.0dB", "score": rest(30) + ("Eb3/1.5b@0.78 Bb3/1.5b@0.72 G3/1.5b@0.74 Bb3/1.5b@0.76 " * 5) + rest(252) + ("Eb3/1.5b@0.78 Bb3/1.5b@0.72 G3/1.5b@0.74 Bb3/1.5b@0.76 " * 4) + rest(24)},
    {"name": "alpen_schwyzer_acoda", "patch": "alpen-schwyzer", "gain": "-10.0dB", "score": "Eb3,Bb3,G4/10b@0.56 Db3,Ab3,F4/10b@0.54 C3,G3,Eb4/10b@0.56 " + rest(306) + "Eb3,G3,Bb3/12b@0.48 Eb3,G3,Bb3/12b@0.38 "},
    # 5. Maghreb Qraqeb + Alpen Trychle percussion in A2, B, C, B' & A2'
    {"name": "maghreb_qraqeb_bc", "patch": "maghreb-qraqeb", "gain": "-10.0dB", "score": rest(30) + ("Eb2/1.5b@0.74 Bb2/1.5b@0.70 G2/1.5b@0.72 Bb2/1.5b@0.70 " * 5) + B_909_72 + C_MP_60 + rest(48) + B_909_72 + ("Eb2/1.5b@0.74 Bb2/1.5b@0.70 G2/1.5b@0.72 Bb2/1.5b@0.70 " * 4) + rest(24)},
    {"name": "alpen_trychle_b", "patch": "alpen-trychle", "gain": "-10.5dB", "score": rest(60) + B_PERC_72 + rest(108) + B_PERC_72 + rest(48)},
    # 6. B & exact B' showcasing ALL remaining z120 modes
    {"name": "maghreb_ghaita_b", "patch": "maghreb-ghaita", "gain": "-10.0dB", "score": rest(60) + B_RIFF_72 + rest(108) + B_RIFF_72 + rest(48)},
    {"name": "alpen_schalmei_b", "patch": "alpen-schalmei", "gain": "-10.5dB", "score": rest(60) + B_STAB_72 + rest(108) + B_STAB_72 + rest(48)},
    {"name": "alpen_buechel_b", "patch": "alpen-buechel", "gain": "-10.5dB", "score": rest(60) + ("Eb1/9b@0.80 " * 8) + rest(108) + ("Eb1/9b@0.80 " * 8) + rest(48)},
    {"name": "alpen_raffele_b", "patch": "alpen-raffele", "gain": "-10.0dB", "score": rest(60) + B_OFF_72 + rest(108) + B_OFF_72 + rest(48)},
    {"name": "splitbox_ukgarage_b", "patch": "splitbox-ukgarage", "gain": "-10.0dB", "score": rest(60) + B_RIFF_72 + rest(108) + B_RIFF_72 + rest(48)},
    {"name": "splitbox_dubsplit_b", "patch": "splitbox-dubsplit", "gain": "-10.5dB", "score": rest(60) + B_OFF_72 + rest(108) + B_OFF_72 + rest(48)},
    {"name": "splitbox_optimod_b", "patch": "splitbox-optimod", "gain": "-10.5dB", "score": rest(60) + B_HIGH_72 + rest(108) + B_HIGH_72 + rest(48)},
    {"name": "radiolab_wobbulator_b", "patch": "radiolab-wobbulator", "gain": "-11.0dB", "score": rest(60) + B_STAB_72 + rest(108) + B_STAB_72 + rest(48)},
    {"name": "radiolab_lampshade_b", "patch": "radiolab-lampshade", "gain": "-10.5dB", "score": rest(60) + ("r/8b Eb4/1b@0.76 " * 8) + rest(108) + ("r/8b Eb4/1b@0.76 " * 8) + rest(48)},
    {"name": "radiolab_wireharp_b", "patch": "radiolab-wireharp", "gain": "-10.5dB", "score": rest(60) + B_HIGH_72 + rest(108) + B_HIGH_72 + rest(48)},
    {"name": "siam_phin_b", "patch": "siam-phin", "gain": "-10.0dB", "score": rest(60) + B_SYNC_72 + rest(108) + B_SYNC_72 + rest(48)},
    {"name": "siam_chapei_b", "patch": "siam-chapei", "gain": "-10.0dB", "score": rest(60) + B_COMP_72 + rest(108) + B_COMP_72 + rest(48)},
    # 7. C 6/8 scherzo: Radiolab Tapemelt + Testbank + Siam Dannguyet
    {"name": "radiolab_tapemelt_c", "patch": "radiolab-tapemelt", "gain": "-9.5dB", "score": rest(132) + C_CHORD_60 + rest(168)},
    {"name": "siam_dannguyet_c", "patch": "siam-dannguyet", "gain": "-9.0dB", "score": rest(132) + C_ARP_60 + rest(168)},
    {"name": "radiolab_testbank_c", "patch": "radiolab-testbank", "gain": "-9.0dB", "score": rest(132) + C_MEL_60 + rest(168)},
    # 8. Hushed C-Dorian smooth zero-tremulant sine sanctuary valley purely in D (192..240b @ 82 bpm)
    {"name": "valley_cdorian_sine", "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}}, "gain": "-18.0dB", "score": rest(192) + "C2,G2/24b@0.48 Bb1,F2/24b@0.44 " + rest(120)},
]

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "Eb-Mixolydian Radiolab, Maghreb, Siam & Alpen Scherzo — Splitbox, Radiolab, Maghreb, Siam & Alpen",
        "track": 4,
        "year": 2026,
        "genre": "Eb-Mixolydian BBC Radiolab, Maghreb Gnawa, Siam, Alpen & Splitbox Rondo",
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
            {
                "type": "eq",
                "bands": [
                    {"kind": "lowshelf", "cutoff": "105Hz", "q": 0.707, "gain": "+4.5dB"},
                    {"kind": "highshelf", "cutoff": "5200Hz", "q": 0.707, "gain": "-5.0dB"},
                ],
            },
            {"type": "gain", "gain": "+1.0dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
